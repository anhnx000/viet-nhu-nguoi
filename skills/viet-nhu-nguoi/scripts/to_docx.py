#!/usr/bin/env python3
"""Xuất báo cáo viết bằng Markdown ra file Word (.docx) có tiêu đề, mục lục, danh sách, bảng kèm chú thích.

Dùng: python3 -I scripts/to_docx.py <file.md | -> <ra.docx>
      --hanh-chinh   trình bày theo Phụ lục I Nghị định 30/2020/NĐ-CP (phần lời văn, lề, số trang)
      --muc-luc      thêm mục lục; bài có từ 5 tiêu đề mục trở lên thì tự thêm
      --khong-muc-luc
      --ghi-de       cho phép ghi đè file đã có

Dòng # đầu tiên là tên báo cáo. ##, ###, #### thành Heading 1, 2, 3 của Word, nên hiện trong khung điều hướng và mục lục.
Dòng "Bảng: Chi phí theo quý" đứng ngay trên một bảng thành chú thích có số tự đánh. Người viết ghi sẵn "Bảng 2: ..." thì
số vẫn do Word đánh theo thứ tự trong bài.
Bảng có Quốc hiệu hay "Nơi nhận" thành khung hai cột không viền. Trong ô, <br> là xuống dòng.
Số trang trong mục lục do Word tính: lần đầu mở file, Word hỏi có cập nhật các trường không, chọn Có.
Chỉ dùng thư viện chuẩn, không gửi gì ra mạng.
"""
import argparse
import pathlib
import re
import sys
import zipfile
from xml.sax.saxutils import escape, quoteattr

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from copy_rich import BARE, BOLD, CODE, HEADING, ITALIC, ITEM, LINK, blocks, cells  # noqa: E402

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/"
DOC = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
CAPTION = re.compile(r"^\s*(?:\*\*|_|\*)?Bảng(?:\s+\d+)?\s*[:.]\s*(.+?)(?:\*\*|_|\*)?\s*$", re.IGNORECASE)
# Bảng chứa Quốc hiệu hay nơi nhận là khung xếp hai cột của văn bản hành chính, không phải bảng số liệu
FRAME = re.compile(r"cộng h(?:òa|oà) xã hội|nơi nhận", re.IGNORECASE)
BREAK = re.compile(r"\s*<br\s*/?>\s*", re.IGNORECASE)
CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]")  # ký tự XML không nhận
MM = 1440 / 25.4  # một milimét bằng bao nhiêu twip
TOC_FROM = 5

# Lề theo mm: trên, phải, dưới, trái. Cỡ chữ theo nửa điểm. Khoảng cách theo twip (20 twip = 1pt).
# hanh-chinh: Phụ lục I, Nghị định 30/2020/NĐ-CP, phần I, mục I.1-I.7 và II.6.e: A4, trên dưới 20-25 mm, trái 30-35 mm,
# phải 15-20 mm, Times New Roman cỡ 13-14, canh đều hai lề, lùi đầu dòng 1 hoặc 1,27 cm, đoạn cách nhau ít nhất 6pt,
# dòng từ đơn tới 1,5, số trang cỡ 13-14 ở giữa lề trên, không hiện ở trang đầu.
STYLES = {
    "thuong": {"margin": (25, 20, 25, 25), "font": "Calibri", "size": 22, "title": 36, "heads": (28, 24, 22),
               "after": 120, "line": 276, "indent": 0, "justify": "left", "number": "footer", "color": "1F3864"},
    "hanh-chinh": {"margin": (20, 15, 20, 30), "font": "Times New Roman", "size": 28, "title": 28, "heads": (28, 28, 28),
                   "after": 120, "line": 276, "indent": 567, "justify": "both", "number": "header", "color": "000000"},
}


def text_run(text, props=""):
    if not text:
        return ""
    # Lược đồ của Word bắt rStyle, rFonts đứng trước chữ đậm, nghiêng; lặp thẻ (đậm trong đầu bảng) cũng là lỗi
    marks = list(dict.fromkeys(re.findall(r"<[^>]+>", props)))
    props = "".join(sorted(marks, key=lambda m: [m.startswith(x) for x in ("<w:rStyle", "<w:rFonts", "<w:b/", "<w:i/")].index(True)))
    props = f"<w:rPr>{props}</w:rPr>" if props else ""
    return f'<w:r>{props}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


class Writer:
    """Gom thân bài và các phần phải khai riêng: link, danh sách đánh số, tiêu đề."""

    def __init__(self, style):
        self.style, self.links, self.ordered, self.starts = style, [], 0, []
        self.heads, self.marks, self.tables = [], 0, 0

    def link(self, url):
        if url not in self.links:
            self.links.append(url)
        return f"rLink{self.links.index(url) + 1}"

    def inline(self, text, props=""):
        """Chữ đậm, nghiêng, code, link trong một dòng thành các run. Lấy dấu đứng sớm nhất rồi xử lý phần còn lại."""
        out = ""
        while text:
            found = [(m.start(), i, m) for i, m in enumerate(p.search(text) for p in (CODE, LINK, BARE, BOLD, ITALIC)) if m]
            if not found:
                return out + text_run(text, props)
            _, kind, match = min(found, key=lambda x: x[:2])
            out += text_run(text[:match.start()], props)
            end = match.end()
            if kind == 0:
                out += text_run(match.group(1), props + '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>')
            elif kind in (1, 2):
                label, url = match.groups() if kind == 1 else (None, match.group(0))
                if kind == 2:
                    bare = url.rstrip(".,;:!?…'*]")
                    while bare.endswith(")") and bare.count(")") > bare.count("("):
                        bare = bare[:-1].rstrip(".,;:!?…'*]")
                    end -= len(url) - len(bare)
                    label = url = bare
                inner = (self.inline(label, props + '<w:rStyle w:val="Hyperlink"/>') if kind == 1 else
                         text_run(label, props + '<w:rStyle w:val="Hyperlink"/>'))
                out += f'<w:hyperlink r:id="{self.link(url)}">{inner}</w:hyperlink>'
            elif kind == 3:
                out += self.inline(match.group(1), props + "<w:b/>")
            else:
                out += self.inline(match.group(1) or match.group(2), props + "<w:i/>")
            text = text[end:]
        return out

    def paragraph(self, text, style="", extra=""):
        props = (f'<w:pStyle w:val="{style}"/>' if style else "") + extra
        lines = text if isinstance(text, list) else [text]
        body = "<w:r><w:br/></w:r>".join(self.inline(x) for x in lines)
        return f"<w:p>{f'<w:pPr>{props}</w:pPr>' if props else ''}{body}</w:p>"

    def heading(self, level, title):
        self.marks += 1
        name = f"_Toc{self.marks:08d}"
        plain = re.sub(r"\x00", "", BOLD.sub(r"\1", CODE.sub(r"\1", LINK.sub(r"\1", title))))
        plain = ITALIC.sub(lambda m: m.group(1) or m.group(2), plain)
        self.heads.append((level, plain, name))
        return (f'<w:p><w:pPr><w:pStyle w:val="Heading{level}"/></w:pPr><w:bookmarkStart w:id="{self.marks}" w:name="{name}"/>'
                f'{self.inline(title)}<w:bookmarkEnd w:id="{self.marks}"/></w:p>')

    def items(self, lines):
        """Mỗi mục một đoạn. Cấp tính theo độ thụt; mỗi danh sách đánh số có bộ đếm riêng để số không nối từ danh sách trước."""
        parsed = []
        for line in lines:
            match = ITEM.match(line)
            if match:
                parsed.append([len(match.group(1)), match.group(2), [match.group(3)]])
            else:
                parsed[-1][2].append(line.strip())
        out, stack = [], []  # stack: (độ thụt, có đánh số, numId)
        for indent, mark, texts in parsed:
            number = mark[0].isdigit()
            while stack and indent < stack[-1][0]:
                stack.pop()
            if stack and indent <= stack[-1][0] + 1 and stack[-1][1] != number:
                stack.pop()
            if not stack or indent > stack[-1][0] + 1:
                if number:
                    self.ordered += 1
                    self.starts.append((int(re.match(r"\d+", mark).group(0)), min(len(stack), 8)))
                stack.append((indent, number, self.ordered + 1 if number else 1))
            level = min(len(stack) - 1, 8)
            out.append(self.paragraph(texts, "ListParagraph",
                                      f'<w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="{stack[-1][2]}"/></w:numPr>'))
        return "".join(out)

    def caption(self, text):
        self.tables += 1
        field = (f'<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> SEQ Bảng \\* ARABIC </w:instrText></w:r>'
                 f'<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>{self.tables}</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>')
        return (f'<w:p><w:pPr><w:pStyle w:val="Caption"/></w:pPr>{text_run("Bảng ")}{field}{text_run(". ")}'
                f'{self.inline(text)}</w:p>')

    def table(self, lines):
        head, rows = cells(lines[0]), [cells(x) for x in lines[2:]]
        sides = ["right" if m.endswith(":") and not m.startswith(":") else "center" if m.endswith(":") else "left"
                 for m in cells(lines[1])]
        n = max(len(r) for r in [head] + rows)  # hàng dài hơn đầu bảng thì thêm cột, không bỏ chữ
        head += [""] * (n - len(head))
        sides = (sides + ["left"] * n)[:n]
        rows = [(r + [""] * n)[:n] for r in rows]
        frame = any(FRAME.search(line) for line in lines)
        top, right, _, left = self.style["margin"]
        total = round((210 - left - right) * MM)
        # Cột rộng theo ô dài nhất, chặn hai đầu để cột ghi chú không nuốt cột số
        weight = [(5, 7)[i % 2] if frame and n == 2 else min(max(max(len(x) for r in [head] + rows for x in BREAK.split(r[i])), 6), 40) for i in range(n)]
        widths = [round(total * w / sum(weight)) for w in weight]

        def row(values, is_head=False):
            props = "<w:cantSplit/>" + ("<w:tblHeader/>" if is_head and not frame else "")
            out = f"<w:tr><w:trPr>{props}</w:trPr>"
            for value, side, width in zip(values, sides, widths):
                shade = '<w:shd w:val="clear" w:color="auto" w:fill="EDEDED"/>' if is_head and not frame else ""
                body = "<w:r><w:br/></w:r>".join(self.inline(x, "<w:b/>" if is_head and not frame else "") for x in BREAK.split(value))
                out += (f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shade}</w:tcPr><w:p><w:pPr><w:pStyle w:val="{"FrameText" if frame else "TableText"}"/>'
                        f'{"<w:keepNext/>" if is_head else ""}<w:jc w:val="{side}"/></w:pPr>{body}</w:p></w:tc>')
            return out + "</w:tr>"

        grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
        return (f'<w:tbl><w:tblPr><w:tblStyle w:val="{"TableNormal" if frame else "TableGrid"}"/><w:tblW w:w="{sum(widths)}" w:type="dxa"/>'
                f'<w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{row(head, True)}'
                f'{"".join(row(r) for r in rows if not frame or any(r))}</w:tbl><w:p><w:pPr><w:pStyle w:val="TableGap"/></w:pPr></w:p>')

    def body(self, text):
        found, out, title = blocks(text), [], ""
        levels = [len(HEADING.match(x[0]).group(1)) for k, x, _ in found if k == "heading"]
        # Một dấu # đứng đầu, duy nhất là tên bài; không thì # cũng là tiêu đề mục
        named = bool(levels) and levels[0] == 1 and levels.count(1) == 1
        base = min(levels[1:] if named else levels, default=1)
        for i, (kind, lines, _) in enumerate(found):
            if kind == "heading":
                marks, words = HEADING.match(lines[0]).groups()
                if named and not title and len(marks) == 1:
                    title = words
                    out.append(self.paragraph(words, "Title"))
                    out.append("\x00TOC\x00")
                else:
                    out.append(self.heading(min(len(marks) - base + 1, 3), words))
            elif kind == "table":
                out.append(self.table(lines))
            elif kind == "list":
                out.append(self.items(lines))
            elif kind == "code":
                out.append(self.code(lines))
            elif kind == "quote":
                out.append(self.paragraph([x for x in lines if x.strip()], "Quote"))
            elif kind == "text":
                caption = CAPTION.match(lines[-1]) if i + 1 < len(found) and found[i + 1][0] == "table" else None
                if caption:
                    lines = lines[:-1]
                if lines:
                    out.append(self.paragraph(lines))
                if caption:
                    out.append(self.caption(caption.group(1)))
        body = "".join(out)
        return (body if "\x00TOC\x00" in body else "\x00TOC\x00" + body), title

    def code(self, lines):
        runs = "<w:r><w:br/></w:r>".join(text_run(x) for x in lines)
        return f'<w:p><w:pPr><w:pStyle w:val="CodeBlock"/></w:pPr>{runs}</w:p>'

    def toc(self):
        """Trường TOC của Word, điền sẵn tên mục để trình xem không cập nhật trường vẫn có mục lục bấm được."""
        out = [self.paragraph("Mục lục", "TOCHeading")]
        start = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u '
                 '</w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>')
        for i, (level, title, name) in enumerate(self.heads):
            end = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if i == len(self.heads) - 1 else ""
            out.append(f'<w:p><w:pPr><w:pStyle w:val="TOC{level}"/></w:pPr>{start if i == 0 else ""}'
                       f'<w:hyperlink w:anchor="{name}">{text_run(title)}</w:hyperlink>{end}</w:p>')
        return "".join(out) + '<w:p><w:pPr><w:pStyle w:val="TableGap"/></w:pPr></w:p>'


def paragraph_style(sid, name, ppr="", rpr="", based="Normal", follow="Normal", default=False):
    return (f'<w:style w:type="paragraph"{" w:default=" + chr(34) + "1" + chr(34) if default else ""} w:styleId="{sid}"><w:name w:val="{name}"/>'
            + (f'<w:basedOn w:val="{based}"/><w:next w:val="{follow}"/>' if not default else "")
            + f'<w:qFormat/><w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>')


def styles_xml(s):
    font, size = s["font"], s["size"]
    color = f'<w:color w:val="{s["color"]}"/>'
    official = s["number"] == "header"
    sz = lambda n: f'<w:sz w:val="{n}"/><w:szCs w:val="{n}"/>'  # noqa: E731
    flat = '<w:ind w:firstLine="0"/>'
    out = [f'<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:eastAsia="{font}" w:cs="{font}"/>'
           f'{sz(size)}<w:lang w:val="vi-VN"/></w:rPr></w:rPrDefault><w:pPrDefault/></w:docDefaults>',
           paragraph_style("Normal", "Normal", f'<w:spacing w:after="{s["after"]}" w:line="{s["line"]}" w:lineRule="auto"/>'
                           f'<w:ind w:firstLine="{s["indent"]}"/><w:jc w:val="{s["justify"]}"/>', default=True),
           paragraph_style("Title", "Title", f'<w:spacing w:before="0" w:after="240"/>{flat}<w:jc w:val="{"center" if official else "left"}"/>',
                           f'<w:b/>{color}{sz(s["title"])}')]
    for i, n in enumerate(s["heads"], 1):
        italic = "<w:i/>" if i == 3 else ""
        out.append(paragraph_style(f"Heading{i}", f"heading {i}", f'<w:keepNext/><w:keepLines/><w:spacing w:before="{240 if i == 1 else 160}" '
                                   f'w:after="80"/>{flat}<w:jc w:val="left"/><w:outlineLvl w:val="{i - 1}"/>', f"<w:b/>{italic}{color}{sz(n)}"))
        out.append(paragraph_style(f"TOC{i}", f"toc {i}", f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{width(s)}"/></w:tabs>'
                                   f'<w:spacing w:after="40"/><w:ind w:left="{(i - 1) * 284}" w:firstLine="0"/><w:jc w:val="left"/>'))
    small = max(size - 2, 20)
    out += [paragraph_style("TOCHeading", "TOC Heading", f'<w:keepNext/><w:spacing w:before="120" w:after="80"/>{flat}<w:jc w:val="left"/>', "<w:b/>"),
            paragraph_style("ListParagraph", "List Paragraph", f'<w:spacing w:after="60"/><w:jc w:val="{s["justify"]}"/>'),
            paragraph_style("Caption", "caption", f'<w:keepNext/><w:spacing w:before="120" w:after="60"/>{flat}<w:jc w:val="left"/>', f"<w:b/>{sz(small)}"),
            paragraph_style("TableText", "Table Text", f'<w:spacing w:before="40" w:after="40" w:line="240" w:lineRule="auto"/>{flat}<w:jc w:val="left"/>', sz(small)),
            paragraph_style("FrameText", "Frame Text", f'<w:spacing w:after="0" w:line="240" w:lineRule="auto"/>{flat}<w:jc w:val="left"/>', sz(26 if official else size)),
            paragraph_style("TableGap", "Table Gap", f'<w:spacing w:after="0" w:line="160" w:lineRule="exact"/>{flat}'),
            paragraph_style("Quote", "Quote", '<w:ind w:left="567" w:right="567" w:firstLine="0"/>', "<w:i/>"),
            paragraph_style("CodeBlock", "Code Block", f'<w:spacing w:line="240" w:lineRule="auto"/>{flat}<w:jc w:val="left"/>',
                            '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>' + sz(18)),
            paragraph_style("PageNumber", "Page Number Line", f'<w:spacing w:after="0"/>{flat}<w:jc w:val="center"/>', sz(28 if official else 18)),
            '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="0563C1"/><w:u w:val="single"/></w:rPr></w:style>',
            '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblCellMar>'
            '<w:left w:w="100" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>',
            '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:basedOn w:val="TableNormal"/><w:tblPr><w:tblBorders>'
            + "".join(f'<w:{x} w:val="single" w:sz="4" w:space="0" w:color="A6A6A6"/>' for x in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + "</w:tblBorders></w:tblPr></w:style>"]
    return f'{HEAD}<w:styles xmlns:w="{W}">{"".join(out)}</w:styles>'


def width(s):
    return round((210 - s["margin"][1] - s["margin"][3]) * MM)


def numbering_xml(starts):
    def levels(ordered):
        out = ""
        for i in range(9):
            mark = f"%{i + 1}." if ordered else "•–▪"[i % 3]
            out += (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="{"decimal" if ordered else "bullet"}"/><w:lvlText w:val="{mark}"/>'
                    f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="{567 + i * 425}" w:hanging="340"/></w:pPr></w:lvl>')
        return out

    out = (f'<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/>{levels(False)}</w:abstractNum>'
           f'<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="hybridMultilevel"/>{levels(True)}</w:abstractNum>'
           '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>')
    for i, (start, level) in enumerate(starts, 2):
        out += (f'<w:num w:numId="{i}"><w:abstractNumId w:val="1"/><w:lvlOverride w:ilvl="{level}"><w:startOverride w:val="{start}"/>'
                "</w:lvlOverride></w:num>")
    return f'{HEAD}<w:numbering xmlns:w="{W}">{out}</w:numbering>'


def build(text, kind="thuong", toc=None):
    """Trả nội dung file .docx dưới dạng {đường dẫn trong gói: chữ XML}."""
    s = STYLES[kind]
    w = Writer(s)
    body, title = w.body(CONTROL.sub("", text))
    toc = (len(w.heads) >= TOC_FROM if toc is None else toc) and bool(w.heads)
    body = body.replace("\x00TOC\x00", w.toc() if toc else "", 1)
    top, right, bottom, left = (round(x * MM) for x in s["margin"])
    place = s["number"]
    section = (f'<w:sectPr><w:{place}Reference w:type="default" r:id="rNumber"/><w:pgSz w:w="11906" w:h="16838"/>'
               f'<w:pgMar w:top="{top}" w:right="{right}" w:bottom="{bottom}" w:left="{left}" w:header="567" w:footer="567" w:gutter="0"/>'
               f'<w:pgNumType w:start="1"/><w:titlePg/></w:sectPr>')
    tag = "hdr" if place == "header" else "ftr"
    number = (f'{HEAD}<w:{tag} xmlns:w="{W}"><w:p><w:pPr><w:pStyle w:val="PageNumber"/></w:pPr><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
              '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
              f'<w:r><w:t>2</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:{tag}>')
    parts = [("styles", "styles"), ("numbering", "numbering"), ("settings", "settings"), ("number", place)]
    kinds = "application/vnd.openxmlformats-officedocument.wordprocessingml."
    rels = "".join(f'<Relationship Id="{"rNumber" if f == "number" else "r" + f}" Type="{DOC}{t}" Target="{f}.xml"/>' for f, t in parts)
    rels += "".join(f'<Relationship Id="rLink{i}" Type="{DOC}hyperlink" Target={quoteattr(u)} TargetMode="External"/>'
                    for i, u in enumerate(w.links, 1))
    plain_title = ITALIC.sub(lambda m: m.group(1) or m.group(2), BOLD.sub(r"\1", CODE.sub(r"\1", LINK.sub(r"\1", title))))
    return {
        "[Content_Types].xml": f'{HEAD}<Types xmlns="{PKG}content-types"><Default Extension="rels" '
                               f'ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
                               f'<Override PartName="/word/document.xml" ContentType="{kinds}document.main+xml"/>'
                               + "".join(f'<Override PartName="/word/{f}.xml" ContentType="{kinds}{t}+xml"/>' for f, t in parts)
                               + '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>',
        "_rels/.rels": f'{HEAD}<Relationships xmlns="{PKG}relationships"><Relationship Id="r1" Type="{DOC}officeDocument" Target="word/document.xml"/>'
                       f'<Relationship Id="r2" Type="{PKG}relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>',
        "docProps/core.xml": f'{HEAD}<cp:coreProperties xmlns:cp="{PKG}metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/">'
                             f"<dc:title>{escape(plain_title)}</dc:title><dc:language>vi-VN</dc:language></cp:coreProperties>",
        "word/document.xml": f'{HEAD}<w:document xmlns:w="{W}" xmlns:r="{R}"><w:body>{body}{section}</w:body></w:document>',
        "word/_rels/document.xml.rels": f'{HEAD}<Relationships xmlns="{PKG}relationships">{rels}</Relationships>',
        "word/styles.xml": styles_xml(s),
        "word/numbering.xml": numbering_xml(w.starts),
        "word/settings.xml": f'{HEAD}<w:settings xmlns:w="{W}">{"<w:updateFields w:val=" + chr(34) + "true" + chr(34) + "/>" if toc else ""}'
                             '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>',
        "word/number.xml": number,
    }


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Xuất báo cáo Markdown ra file Word.")
    parser.add_argument("file", help="file Markdown, hoặc - để đọc từ stdin")
    parser.add_argument("out", type=pathlib.Path, help="file .docx cần tạo")
    parser.add_argument("--hanh-chinh", action="store_true", help="lề, cỡ chữ, số trang theo Phụ lục I Nghị định 30/2020/NĐ-CP")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--muc-luc", dest="toc", action="store_true", default=None, help="luôn thêm mục lục")
    group.add_argument("--khong-muc-luc", dest="toc", action="store_false", help="không thêm mục lục")
    parser.add_argument("--ghi-de", action="store_true", help="ghi đè nếu file đã có")
    args = parser.parse_args()
    raw = sys.stdin.buffer.read() if args.file == "-" else pathlib.Path(args.file).read_bytes()
    text = raw.decode("utf-8-sig")
    if not text.strip():
        parser.error("bài rỗng, không có gì để xuất")
    if args.out.suffix.lower() != ".docx":
        parser.error("tên file xuất ra phải kết thúc bằng .docx")
    if args.out.exists() and not args.ghi_de:
        parser.error(f"{args.out} đã có. Chọn tên khác hoặc thêm --ghi-de.")
    parts = build(text, "hanh-chinh" if args.hanh_chinh else "thuong", args.toc)
    with zipfile.ZipFile(args.out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in parts.items():
            z.writestr(name, data.encode("utf-8"))
    print(f"Đã ghi {args.out}.")
    if "updateFields" in parts["word/settings.xml"]:
        print("Mục lục có sẵn tên mục. Lần đầu mở, Word hỏi cập nhật trường thì chọn Có để hiện số trang.")
    if args.hanh_chinh:
        print("Mới theo Nghị định 30 ở lề, phông, cỡ chữ, đoạn văn, số trang. Quốc hiệu, số ký hiệu, nơi nhận phải tự thêm theo mẫu.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
