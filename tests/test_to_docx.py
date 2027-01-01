"""Xuất Markdown ra Word: cấu trúc file, tiêu đề, mục lục, bảng, danh sách, lề theo Nghị định 30."""
import pathlib
import random
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills/viet-nhu-nguoi/scripts/to_docx.py"
sys.path.insert(0, str(SCRIPT.parent))
import to_docx  # noqa: E402

W = "{%s}" % to_docx.W
REPORT = """# Báo cáo **kho** quý 4

Gia Lâm thiếu 358 mã, xem [biên bản](https://vd.test/a?b=1&c=2).

## Kết quả

Bảng 7: Chênh lệch & lý do

| Kho | Lệch |
|---|---:|
| A < B | 12 |

### Chi tiết

1. Đếm lại
   - Ca sáng
   - Ca chiều
2. Khớp sổ

## Việc tiếp theo

3. Ba
4. Bốn
"""


def val(node, path, name="val"):
    found = node.find(path.replace("w:", W))
    return None if found is None else found.get(W + name)


class ToDocx(unittest.TestCase):
    def parts(self, text=REPORT, *args, **kw):
        found = to_docx.build(text, *args, **kw)
        return {n: ET.fromstring(x.encode("utf-8")) for n, x in found.items()}  # phần nào hỏng XML thì lỗi ngay ở đây

    def paragraphs(self, parts):
        return [(val(p, "w:pPr/w:pStyle"), "".join(t.text or "" for t in p.iter(W + "t")), p)
                for p in parts["word/document.xml"].iter(W + "p")]

    def test_every_relationship_and_part_is_declared(self):
        parts = self.parts()
        rels = {r.get("Id"): r.get("Target") for r in parts["word/_rels/document.xml.rels"]}
        used = {v for x in parts["word/document.xml"].iter() for k, v in x.attrib.items() if k == "{%s}id" % to_docx.R}
        self.assertLessEqual(used, set(rels))
        self.assertIn("https://vd.test/a?b=1&c=2", rels.values())
        declared = {x.get("PartName") for x in parts["[Content_Types].xml"] if x.get("PartName")}
        self.assertEqual(declared, {"/" + n for n in parts if n.endswith(".xml") and n != "[Content_Types].xml"})

    def test_every_style_used_exists(self):
        parts = self.parts(toc=True)
        known = {s.get(W + "styleId") for s in parts["word/styles.xml"].iter(W + "style")}
        used = {x.get(W + "val") for t in ("pStyle", "rStyle", "tblStyle") for x in parts["word/document.xml"].iter(W + t)}
        self.assertLessEqual(used, known)

    def test_title_and_headings_are_real_styles(self):
        found = [(s, t) for s, t, _ in self.paragraphs(self.parts())]
        for item in (("Title", "Báo cáo kho quý 4"), ("Heading1", "Kết quả"), ("Heading2", "Chi tiết"), ("Heading1", "Việc tiếp theo")):
            self.assertIn(item, found)
        self.assertNotIn("**", "".join(t for _, t in found))

    def test_caption_sits_above_table_and_is_numbered_by_word(self):
        parts = self.parts()
        body = list(parts["word/document.xml"][0])
        at = next(i for i, x in enumerate(body) if x.tag == W + "tbl")
        self.assertEqual("".join(t.text for t in body[at - 1].iter(W + "t")), "Bảng 1. Chênh lệch & lý do")
        self.assertIn("SEQ Bảng", "".join(t.text for t in body[at - 1].iter(W + "instrText")))
        cells = list(body[at].iter(W + "tc"))
        self.assertEqual([val(c, "w:p/w:pPr/w:jc") for c in cells], ["left", "right"] * 2)
        self.assertEqual(len(list(body[at].iter(W + "tblHeader"))), 1)

    def test_sentence_about_a_table_is_not_a_caption(self):
        found = self.paragraphs(self.parts("Bảng dưới đây gồm hai kho.\n\n| A | B |\n|---|---|\n| 1 | 2 |"))
        self.assertNotIn("Caption", [s for s, _, _ in found])

    def test_toc_only_for_long_reports_unless_asked(self):
        has = lambda parts: any(s == "TOCHeading" for s, _, _ in self.paragraphs(parts))  # noqa: E731
        self.assertFalse(has(self.parts()))
        self.assertTrue(has(self.parts(toc=True)))
        long = "# Bài\n" + "".join(f"\n## Mục {i}\n\nChữ.\n" for i in range(5))
        self.assertTrue(has(self.parts(long)))
        self.assertFalse(has(self.parts(long, toc=False)))
        self.assertFalse(has(self.parts("Chỉ có chữ.", toc=True)))

    def test_toc_entries_point_at_bookmarks(self):
        doc = self.parts(toc=True)["word/document.xml"]
        marks = {b.get(W + "name") for b in doc.iter(W + "bookmarkStart")}
        anchors = {h.get(W + "anchor") for h in doc.iter(W + "hyperlink") if h.get(W + "anchor")}
        self.assertEqual(anchors, marks)
        kinds = [x.get(W + "fldCharType") for x in doc.iter(W + "fldChar")]
        self.assertEqual(kinds.count("begin"), kinds.count("end"))

    def test_lists_nest_and_keep_their_numbers(self):
        parts = self.parts()
        found = [(t, val(p, "w:pPr/w:numPr/w:ilvl"), val(p, "w:pPr/w:numPr/w:numId")) for s, t, p in self.paragraphs(parts)
                 if s == "ListParagraph"]
        self.assertEqual([x[1] for x in found], ["0", "1", "1", "0", "0", "0"])
        self.assertEqual(found[0][2], found[3][2])
        self.assertNotEqual(found[3][2], found[4][2])
        starts = {n.get(W + "numId"): val(n, "w:lvlOverride/w:startOverride") for n in parts["word/numbering.xml"].iter(W + "num")}
        self.assertEqual(starts[found[4][2]], "3")

    def test_official_layout_follows_decree_30(self):
        """Phụ lục I, phần I: mục I.1, I.3, I.4, I.7 và II.6.e."""
        parts = self.parts(REPORT, "hanh-chinh")
        doc, styles = parts["word/document.xml"], parts["word/styles.xml"]
        margin = next(doc.iter(W + "pgMar"))
        mm = {k: int(margin.get(W + k)) / 1440 * 25.4 for k in ("top", "bottom", "left", "right")}
        for side, low, high in (("top", 20, 25), ("bottom", 20, 25), ("left", 30, 35), ("right", 15, 20)):
            self.assertTrue(low - .1 <= mm[side] <= high + .1, (side, mm[side]))
        size = next(doc.iter(W + "pgSz"))
        self.assertEqual((size.get(W + "w"), size.get(W + "h")), ("11906", "16838"))
        self.assertEqual(next(styles.iter(W + "rFonts")).get(W + "ascii"), "Times New Roman")
        self.assertIn(next(styles.iter(W + "sz")).get(W + "val"), ("26", "28"))
        normal = next(s for s in styles.iter(W + "style") if s.get(W + "styleId") == "Normal")
        self.assertEqual(val(normal, "w:pPr/w:jc"), "both")
        self.assertAlmostEqual(int(val(normal, "w:pPr/w:ind", "firstLine")) / 567, 1, places=1)
        self.assertGreaterEqual(int(val(normal, "w:pPr/w:spacing", "after")), 120)
        self.assertTrue(240 <= int(val(normal, "w:pPr/w:spacing", "line")) <= 360)
        self.assertEqual(parts["word/number.xml"].tag, W + "hdr")
        self.assertIsNotNone(doc.find(f".//{W}titlePg"))

    def test_official_frame_has_no_borders(self):
        text = ("| PHÒNG GD&ĐT<br>**TRƯỜNG LÊ LỢI** | **CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM**<br>Độc lập - Tự do - Hạnh phúc |\n"
                "|:---:|:---:|\n| Số: ...... | *......, ngày ... tháng ...* |\n\n# BÁO CÁO\n\n| Mục | Số |\n|---|---:|\n| Mượn | 1.240 |")
        doc = self.parts(text, "hanh-chinh")["word/document.xml"]
        self.assertEqual([val(t, "w:tblPr/w:tblStyle") for t in doc.iter(W + "tbl")], ["TableNormal", "TableGrid"])
        frame = next(doc.iter(W + "tbl"))
        self.assertEqual(len(list(frame.iter(W + "br"))), 2)
        self.assertEqual(len(list(frame.iter(W + "shd"))), 0)
        self.assertNotIn("<br>", "".join(t.text for t in doc.iter(W + "t")))

    def test_row_longer_than_header_keeps_every_cell(self):
        doc = self.parts("| Kho | Lệch |\n|---|---:|\n| Gia Lâm | 358 | chưa so |")["word/document.xml"]
        self.assertIn("chưa so", [t.text for t in doc.iter(W + "t")])
        self.assertEqual(len(list(doc.iter(W + "gridCol"))), 3)

    def test_text_survives_odd_input(self):
        text = "a < b & c > d \x07 \"x\" 2 * 3 * 4 quy_doi_don_vi\n\n> trích\n\n```\nif a < b: **x**\n```"
        found = "".join(t for _, t, _ in self.paragraphs(self.parts(text)))
        self.assertIn('a < b & c > d  "x" 2 * 3 * 4 quy_doi_don_vi', found)
        self.assertIn("if a < b: **x**", found)

    def test_random_markdown_never_breaks_the_file(self):
        lines = ["Bảng: Số liệu", "| a1 | b1 |", "|---|---:|", "| x & y | <z> | dư |", "# Tên", "## Mục", "###### Sáu", "- một", "  - hai",
                 "      - sâu", "1. nhất", "3) bốn", "> trích", "```", "---", "", "", "Chữ **đậm *nghiêng* ** và `mã <b>`", "****",
                 '[tên `x`](https://a.b/c_(d)?e=1&f="2")', "https://a.b/x).", "\x0b\x00lạ\ufffe", "|", "\t- tab", "CỘNG HÒA XÃ HỘI"]
        rng = random.Random(7)
        for _ in range(150):
            text = "\n".join(rng.choice(lines) for _ in range(rng.randint(1, 25)))
            doc = self.parts(text, rng.choice(list(to_docx.STYLES)), rng.choice([None, True, False]))["word/document.xml"]
            seen = " ".join(t.text or "" for t in doc.iter(W + "t"))
            for word in ("dư", "Mục", "nhất", "bốn", "trích", "lạ", "sâu"):
                self.assertGreaterEqual(len(re.findall(word, seen)), text.count(word), (word, text))

    def test_run_properties_keep_schema_order(self):
        doc = self.parts("**[tên `mã`](https://vd.test/x)**\n\n| **A** |\n|---|\n| b |")["word/document.xml"]
        order = ["rStyle", "rFonts", "b", "i"]
        for props in doc.iter(W + "rPr"):
            names = [x.tag.replace(W, "") for x in props]
            self.assertEqual(names, sorted(set(names), key=order.index))

    def test_command_line(self):
        with tempfile.TemporaryDirectory() as d:
            source, out = pathlib.Path(d, "a.md"), pathlib.Path(d, "báo cáo.docx")
            source.write_text(REPORT, encoding="utf-8")
            run = lambda *a: subprocess.run([sys.executable, "-I", str(SCRIPT), str(source), *a], capture_output=True)  # noqa: E731
            self.assertEqual(run(str(out)).returncode, 0)
            with zipfile.ZipFile(out) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(z.namelist()[0], "[Content_Types].xml")
            self.assertNotEqual(run(str(out)).returncode, 0)  # không tự ghi đè
            self.assertEqual(run(str(out), "--ghi-de", "--hanh-chinh").returncode, 0)
            self.assertNotEqual(run(str(pathlib.Path(d, "a.txt"))).returncode, 0)


if __name__ == "__main__":
    unittest.main()
