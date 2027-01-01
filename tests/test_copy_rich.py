"""Chuyển tin viết bằng Markdown sang HTML và chữ thường, chọn lệnh ghi clipboard theo máy. Không test nào ghi clipboard thật."""
import base64
import importlib.util
import pathlib
import re
import subprocess
import sys
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills/viet-nhu-nguoi/scripts/copy_rich.py"
spec = importlib.util.spec_from_file_location("copy_rich", SCRIPT)
rich = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rich)
URL = "https://git.example.com/kho/-/merge_requests/214/diffs?commit_id=8f31c2&view=inline"


class ToHtml(unittest.TestCase):
    def test_bold_and_named_link(self):
        page = rich.to_html(f"Nhờ anh xem **trước 17h** [MR 214]({URL}) ạ")
        self.assertEqual(page, "<p>Nhờ anh xem <strong>trước 17h</strong> "
                               f'<a href="{URL.replace("&", "&amp;")}">MR 214</a> ạ</p>')

    def test_text_is_escaped(self):
        self.assertEqual(rich.to_html("a < b & <script>x</script>"), "<p>a &lt; b &amp; &lt;script&gt;x&lt;/script&gt;</p>")

    def test_row_longer_than_header_keeps_every_cell(self):
        text = "| Kho | Lệch |\n|---|---:|\n| Gia Lâm | 358 | chưa so |"
        self.assertIn("chưa so", rich.to_html(text))
        self.assertIn("chưa so", rich.to_plain(text))

    def test_only_web_and_mail_links_become_links(self):
        self.assertNotIn("<a", rich.to_html("[bấm](javascript:alert(1))"))
        self.assertIn('href="mailto:a@example.com"', rich.to_html("[gửi mail](mailto:a@example.com)"))

    def test_link_cannot_break_out_of_the_attribute(self):
        page = rich.to_html('https://example.com/"onclick="x và [a](https://example.com/"onclick="x)')
        for tag in re.findall(r"<a [^>]*>", page):
            self.assertRegex(tag, r'^<a href="[^"]*">$')

    def test_stars_and_underscores_inside_words_stay(self):
        for text in ("2 * 3 * 4", "quy_doi_don_vi", "a*b*c", "file_1_2.xlsx"):
            self.assertEqual(rich.to_html(text), f"<p>{text}</p>")

    def test_code_and_url_keep_their_marks(self):
        self.assertIn("<code>**kwargs</code>", rich.to_html("dùng `**kwargs` nhé"))
        self.assertIn(">https://example.com/a_b_c</a>", rich.to_html("https://example.com/a_b_c"))

    def test_bare_link_drops_sentence_punctuation(self):
        self.assertIn('href="https://example.com/x"', rich.to_html("(xem https://example.com/x)."))
        self.assertIn('href="https://example.com/Huế_(thành_phố)"', rich.to_html("https://example.com/Huế_(thành_phố), nhé"))

    def test_bold_around_link(self):
        page = rich.to_html(f"**[MR 214]({URL})**")
        self.assertRegex(page, r"^<p><strong><a [^>]+>MR 214</a></strong></p>$")

    def test_lists(self):
        self.assertEqual(rich.to_html("- a\n  - b\n- c"), "<ul><li>a<ul><li>b</li></ul></li><li>c</li></ul>")
        self.assertEqual(rich.to_html("1. a\n\n2. b"), "<ol><li>a</li><li>b</li></ol>")
        self.assertEqual(rich.to_html("3. a\n4. b"), '<ol start="3"><li>a</li><li>b</li></ol>')
        self.assertEqual(rich.to_html("1. a\n   nối dòng"), "<ol><li>a<br>nối dòng</li></ol>")

    def test_list_right_after_a_line(self):
        self.assertEqual(rich.to_html("Còn hai việc:\n- a\n- b"), "<p>Còn hai việc:</p>\n<ul><li>a</li><li>b</li></ul>")

    def test_odd_indent_does_not_hang(self):
        for text in ("    - a\n  - b\n- c", "- a\n      - b\n   - c\n- d", "- a\n1. b\n- c"):
            page = rich.to_html(text)
            self.assertEqual(page.count("<li>"), text.count("\n") + 1, page)
            self.assertEqual(page.count("<ul>") + page.count("<ol>"), page.count("</ul>") + page.count("</ol>"))

    def test_table(self):
        page = rich.to_html("| Kho | Lệch |\n|---|---:|\n| Biên Hòa | **358** |\n| Gia Lâm |")
        self.assertEqual(page.count("<tr>"), 3)
        self.assertIn('text-align:right"><strong>358</strong></td>', page)
        self.assertEqual(page.count("<td"), 4)  # hàng thiếu ô vẫn đủ cột

    def test_heading_quote_code_block(self):
        page = rich.to_html("## Việc cần làm\n\n> lời khách\n\n```sql\nSELECT **1** < 2\n```")
        self.assertIn("<h2>Việc cần làm</h2>", page)
        self.assertIn("<blockquote><p>lời khách</p></blockquote>", page)
        self.assertIn("<pre><code>SELECT **1** &lt; 2</code></pre>", page)


class BlankLines(unittest.TestCase):
    """Teams xếp các <p> sát nhau, nên dòng trống trong tin phải thành một đoạn trống."""
    MESSAGE = "@Trần Minh Đức\nEm báo việc của hai người ạ.\n\nLan\n- Phòng 201: xong\n\nHòa\n- Phòng 405: đang làm"
    GAP = '<p style="margin:0">&nbsp;</p>'

    def test_blank_line_between_people_is_kept(self):
        page = rich.to_html(self.MESSAGE).split("\n")
        self.assertEqual(page[0], '<p style="margin:0">@Trần Minh Đức<br>Em báo việc của hai người ạ.</p>')
        self.assertEqual([i for i, x in enumerate(page) if x == self.GAP], [1, 4])
        self.assertTrue(page[3].startswith("<ul style="))  # danh sách đi sát tên, không có dòng trống xen vào

    def test_text_stays_close_to_the_tag(self):
        for tag in ("@Trần Minh Đức", "**@Trần Minh Đức**"):
            self.assertNotIn("&nbsp;", rich.to_html(f"{tag}\n\nEm báo việc ạ."))
        self.assertIn("&nbsp;", rich.to_html("@Lan phòng 201 xong rồi nhé.\n\n@Hòa phòng 405 sao rồi?"))

    def test_report_keeps_the_margins_of_word(self):
        page = rich.to_html("## Tồn kho\n\nBiên Hòa lệch.\n\nĐà Nẵng khớp.")
        self.assertNotIn("&nbsp;", page)
        self.assertNotIn("margin", page)

    def test_plain_text_keeps_the_same_blank_lines(self):
        self.assertEqual(rich.to_plain(self.MESSAGE), self.MESSAGE)
        self.assertEqual(rich.to_plain("a\n\n---\n\nb"), "a\n\nb")


class ToPlain(unittest.TestCase):
    def test_no_markdown_left(self):
        text = f"## Tồn kho\n\n**Biên Hòa** lệch [358 mã]({URL})\n\n| Kho | Lệch |\n|---|---|\n| Đà Nẵng | 6 |\n\n- `ton_kho` lỗi"
        plain = rich.to_plain(text)
        for mark in ("**", "##", "|", "`", "]("):
            self.assertNotIn(mark, plain)
        self.assertIn(f"358 mã: {URL}", plain)
        self.assertIn("- Đà Nẵng: Lệch 6", plain)


class Clipboard(unittest.TestCase):
    def pick(self, system, tools, env=None, release="6.8.0-generic"):
        return rich.command("<p>Tồn kho</p>", "Tồn kho", system=system, release=release, env=env or {},
                            which=lambda name: name if name in tools else None)

    def test_linux(self):
        both = {"wl-copy", "xclip"}
        self.assertEqual(self.pick("Linux", both, {"WAYLAND_DISPLAY": "wayland-0", "DISPLAY": ":0"})[0][0], "wl-copy")
        command, data = self.pick("Linux", both, {"DISPLAY": ":0"})
        self.assertEqual(command, ["xclip", "-selection", "clipboard", "-t", "text/html"])
        self.assertIn("Tồn kho", data.decode("utf-8"))
        self.assertIsNone(self.pick("Linux", both))  # máy chủ không có màn hình
        self.assertIsNone(self.pick("Linux", set(), {"DISPLAY": ":0"}))

    def test_macos_sends_hex_through_stdin(self):
        command, data = self.pick("Darwin", {"osascript"})
        self.assertEqual(command, ["osascript", "-"])
        self.assertIn("<p>Tồn kho</p>".encode().hex().upper(), data.decode("utf-8"))

    def test_windows_and_wsl(self):
        for system, release in (("Windows", "11"), ("Linux", "5.15.0-microsoft-standard-WSL2")):
            command, data = self.pick(system, {"powershell.exe"}, release=release)
            self.assertIn("-STA", command)  # clipboard của Windows cần luồng STA
            self.assertIn("HTML Format", base64.b64decode(command[-1]).decode("utf-16-le"))
            page, plain = [base64.b64decode(x).decode("utf-8") for x in data.decode("ascii").split("\n")]
            self.assertIn("<p>Tồn kho</p>", page)
            self.assertEqual(plain, "Tồn kho")

    def test_windows_offsets_count_bytes(self):
        raw = rich.cf_html("<p>Tồn kho</p>").encode("utf-8")
        at = {k: int(v) for k, v in (x.split(":") for x in raw.decode("utf-8").splitlines()[1:5])}
        self.assertEqual(raw[at["StartFragment"]:at["EndFragment"]].decode("utf-8"), "<p>Tồn kho</p>")
        self.assertTrue(raw[at["StartHTML"]:].startswith(b"<html>"))
        self.assertEqual(at["EndHTML"], len(raw))


    def test_failed_tool_is_not_reported_as_copied(self):
        with mock.patch.object(rich, "command", return_value=(["/nonexistent/xclip"], b"x")):
            self.assertIsNone(rich.copy("<p>x</p>", "x"))
        with mock.patch.object(rich, "command", return_value=([sys.executable, "-c", "raise SystemExit(1)"], b"x")):
            self.assertIsNone(rich.copy("<p>x</p>", "x"))
        with mock.patch.object(rich, "command", return_value=([sys.executable, "-c", "pass"], b"x")):
            self.assertEqual(rich.copy("<p>x</p>", "x"), sys.executable)


class CommandLine(unittest.TestCase):
    def run_script(self, text, *args, **env):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), "-", *args], input=text.encode("utf-8"),
                              capture_output=True, env=env or None)

    def test_modes(self):
        self.assertIn("<strong>gấp</strong>", self.run_script("**gấp**", "--html").stdout.decode("utf-8"))
        self.assertEqual(self.run_script("**gấp**", "--plain").stdout.decode("utf-8").strip(), "gấp")
        self.assertEqual(self.run_script("  \n", "--html").returncode, 2)

    @unittest.skipUnless(sys.platform.startswith("linux"), "chỉ Linux mới bỏ được clipboard bằng biến môi trường")
    def test_no_clipboard_writes_a_page(self):
        result = self.run_script("**gấp**", PATH="/nonexistent")
        self.assertEqual(result.returncode, 3)
        page = pathlib.Path(result.stderr.decode("utf-8").split("Mở ")[1].split(" bằng")[0])
        self.addCleanup(page.unlink)
        self.assertIn("<strong>gấp</strong>", page.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
