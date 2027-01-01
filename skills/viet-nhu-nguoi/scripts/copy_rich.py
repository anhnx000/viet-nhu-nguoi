#!/usr/bin/env python3
"""Chép tin nhắn, email, báo cáo viết bằng Markdown vào clipboard kèm định dạng, để dán vào Teams, Outlook, Word.

Dùng: python3 -I scripts/copy_rich.py <file.md | ->            chép kèm định dạng
      python3 -I scripts/copy_rich.py <file.md | -> --html     in HTML, cho công cụ gửi tin nhận HTML
      python3 -I scripts/copy_rich.py <file.md | -> --plain    in chữ thường, cho Zalo, Facebook, SMS

Dán thẳng chữ Markdown vào Teams thì ** nằm nguyên và link [tên](địa chỉ) hỏng, vì Teams gộp cả dấu ")" vào địa chỉ.
Dán HTML thì chữ đậm, danh sách, bảng, link có tên đều hiện đúng.

Đọc được: đoạn văn, tiêu đề, danh sách (lồng nhau), bảng, trích dẫn, khối code, chữ đậm, nghiêng, code trong dòng, link.
Clipboard: wl-copy hoặc xclip trên Linux, osascript trên macOS, PowerShell trên Windows và WSL. Máy không có công cụ nào
thì script ghi file HTML và chỉ cách chép từ trình duyệt, thoát mã 3.
Chỉ dùng thư viện chuẩn, không gửi gì ra mạng.
"""
import argparse
import base64
import html
import os
import pathlib
import platform
import re
import shutil
import subprocess
import sys
import tempfile

FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
RULE = re.compile(r"^\s{0,3}([-*_])(?:\s*\1){2,}\s*$")
ITEM = re.compile(r"^(\s*)([-*+•]|\d{1,3}[.)])\s+(.*)$")
TABLE_LINE = re.compile(r"^\s*\|.*\|\s*$")
TABLE_SPLIT = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
QUOTE = re.compile(r"^\s{0,3}>\s?(.*)$")
# Địa chỉ trong link được có một cặp ngoặc lồng, như .../Hà_Nội_(tỉnh)
LINK = re.compile(r"\[([^\]\n]+)\]\(((?:https?://|mailto:)(?:[^\s()]|\([^\s()]*\))+)\)")
BARE = re.compile(r"https?://[^\s<>\"\x00]+")
CODE = re.compile(r"`([^`\n]+)`")
BOLD = re.compile(r"\*\*(?=\S)(.+?)(?<=\S)\*\*")
ITALIC = re.compile(r"(?<![\w*])\*(?=[^\s*])([^*\n]+?)(?<=[^\s*])\*(?![\w*])|(?<!\w)_(?=[^\s_])([^_\n]+?)(?<=[^\s_])_(?!\w)")
# Dòng chỉ có tag, như "@Trần Minh Đức" hay "**@Trần Minh Đức**": nội dung đi sát ngay bên dưới
TAG_LINE = re.compile(r"^[*_]*@[^\W\d_][^@:.,;!?]*[*_]*$")
CELL = "border:1px solid #bfbfbf;padding:4px 8px;text-align:"


def inline(text):
    """Định dạng trong một dòng. Code và link cất riêng trước để dấu * hay _ bên trong không bị đổi."""
    kept = []

    def keep(markup):
        kept.append(markup)
        return f"\x00{len(kept) - 1}\x00"

    def anchor(label, url):
        return f'<a href="{html.escape(url, quote=True)}">{label}</a>'

    def bare(match):
        url = match.group(0)
        tail = re.search(r"[.,;:!?…)\]'*]*$", url).group(0)
        if ")" in tail and url.count("(") >= url.count(")"):  # ngoặc thuộc về địa chỉ
            tail = tail[tail.rfind(")") + 1:]
        url = url[:len(url) - len(tail)] if tail else url
        return keep(anchor(html.escape(url), url)) + tail

    text = text.replace("\x00", "")
    text = CODE.sub(lambda m: keep(f"<code>{html.escape(m.group(1))}</code>"), text)
    text = LINK.sub(lambda m: keep(anchor(marks(html.escape(m.group(1), quote=False)), m.group(2))), text)
    text = BARE.sub(bare, text)
    text = marks(html.escape(text, quote=False))
    while "\x00" in text:  # tên link có thể chứa code đã cất
        text = re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], text)
    return text


def marks(text):
    text = BOLD.sub(r"<strong>\1</strong>", text)
    return ITALIC.sub(lambda m: f"<em>{m.group(1) or m.group(2)}</em>", text)


def cells(line):
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    return [c.replace("\\|", "|").strip() for c in re.split(r"(?<!\\)\|", body)]


def table(lines):
    head, sides = cells(lines[0]), []
    for mark in cells(lines[1]):
        sides.append("right" if mark.endswith(":") and not mark.startswith(":") else
                     "center" if mark.endswith(":") else "left")
    head += [""] * (max(len(cells(x)) for x in lines) - len(head))  # hàng dài hơn đầu bảng thì thêm cột, không bỏ chữ
    sides += ["left"] * (len(head) - len(sides))

    def row(values, tag):
        values = (values + [""] * len(head))[:len(head)]
        return "<tr>" + "".join(f'<{tag} style="{CELL}{side}">{inline(v)}</{tag}>' for v, side in zip(values, sides)) + "</tr>"

    body = "".join(row(cells(line), "td") for line in lines[2:])
    return f'<table style="border-collapse:collapse"><thead>{row(head, "th")}</thead><tbody>{body}</tbody></table>'


def item_list(lines):
    """Danh sách lồng nhau theo độ thụt. Dòng không có dấu đầu dòng là phần nối của mục trên."""
    items = []
    for line in lines:
        match = ITEM.match(line)
        if match:
            items.append([len(match.group(1).expandtabs(4)), match.group(2), [match.group(3)]])
        else:
            items[-1][2].append(line.strip())

    def build(start, depth):
        ordered = items[start][1][0].isdigit()
        number = int(re.match(r"\d+", items[start][1]).group(0)) if ordered else 1
        tag = "ol" if ordered else "ul"
        out, i = [f'<ol start="{number}">' if ordered and number != 1 else f"<{tag}>"], start
        while i < len(items) and items[i][0] >= depth:
            if items[i][0] == depth and items[i][1][0].isdigit() != ordered:
                break
            out.append("<li>" + "<br>".join(inline(x) for x in items[i][2]))
            i += 1
            while i < len(items) and items[i][0] > depth + 1:
                nested, i = build(i, items[i][0])
                out.append(nested)
            out.append("</li>")
            if i < len(items) and items[i][0] < depth:
                break
        return "".join(out) + f"</{tag}>", i

    parts, i = [], 0
    while i < len(items):
        part, i = build(i, items[i][0])
        parts.append(part)
    return "".join(parts)


def blocks(text):
    """Tách bài thành (loại, các dòng, có dòng trống phía trên không)."""
    lines, i, out = text.replace("\r\n", "\n").expandtabs(4).split("\n"), 0, []

    def add(kind, body, start):
        after_tag = out and out[-1][0] == "text" and len(out[-1][1]) == 1 and TAG_LINE.match(out[-1][1][0])
        out.append((kind, body, bool(out) and not after_tag and not lines[start - 1].strip()))

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif FENCE.match(line):
            mark, j = FENCE.match(line).group(1), i + 1
            while j < len(lines) and not lines[j].strip().startswith(mark):
                j += 1
            add("code", lines[i + 1:j], i)
            i = j + 1
        elif HEADING.match(line):
            add("heading", [line], i)
            i += 1
        elif RULE.match(line):
            add("rule", [], i)
            i += 1
        elif TABLE_LINE.match(line) and i + 1 < len(lines) and TABLE_SPLIT.match(lines[i + 1]):
            j = i + 2
            while j < len(lines) and TABLE_LINE.match(lines[j]):
                j += 1
            add("table", lines[i:j], i)
            i = j
        elif QUOTE.match(line):
            j = i
            while j < len(lines) and QUOTE.match(lines[j]):
                j += 1
            add("quote", [QUOTE.match(x).group(1) for x in lines[i:j]], i)
            i = j
        elif ITEM.match(line):
            j = i + 1
            while j < len(lines):
                follow = lines[j]
                if ITEM.match(follow) or (follow.strip() and follow.startswith("  ")):
                    j += 1
                elif not follow.strip() and j + 1 < len(lines) and ITEM.match(lines[j + 1]):
                    j += 1  # danh sách cách dòng vẫn là một danh sách
                else:
                    break
            add("list", [x for x in lines[i:j] if x.strip()], i)
            i = j
        else:
            j = i
            while j < len(lines) and lines[j].strip() and (j == i or not starts_block(lines, j)):
                j += 1
            add("text", [x.strip() for x in lines[i:j]], i)
            i = j
    return out


def starts_block(lines, i):
    line = lines[i]
    return bool(FENCE.match(line) or HEADING.match(line) or RULE.match(line) or QUOTE.match(line) or ITEM.match(line)
                or (TABLE_LINE.match(line) and i + 1 < len(lines) and TABLE_SPLIT.match(lines[i + 1])))


def to_html(text):
    """Teams không chừa khoảng giữa hai thẻ <p>, nên dòng trống trong tin phải thành một đoạn trống.
    Lề đặt về 0 để Outlook, Word không cách thêm lần nữa. Bài có tiêu đề là báo cáo, để lề theo nơi dán."""
    parts = blocks(text)
    message = not any(kind == "heading" for kind, _, _ in parts) and any(gap for _, _, gap in parts)
    flat = ' style="margin:0"' if message else ""
    out = []
    for kind, lines, gap in parts:
        if message and gap:
            out.append(f"<p{flat}>&nbsp;</p>")
        if kind == "code":
            out.append("<pre><code>" + html.escape("\n".join(lines), quote=False) + "</code></pre>")
        elif kind == "heading":
            marks_, title = HEADING.match(lines[0]).groups()
            level = min(len(marks_), 4)
            out.append(f"<h{level}>{inline(title)}</h{level}>")
        elif kind == "rule":
            out.append("<hr>")
        elif kind == "table":
            out.append(table(lines))
        elif kind == "quote":
            out.append(f"<blockquote>{to_html(chr(10).join(lines))}</blockquote>")
        elif kind == "list":
            page = item_list(lines)
            out.append(re.sub(r"^<([uo]l)", r'<\1 style="margin-top:0;margin-bottom:0"', page) if message else page)
        else:
            out.append(f"<p{flat}>" + "<br>".join(inline(x) for x in lines) + "</p>")
    return "\n".join(out)


def plain_inline(text):
    text = LINK.sub(lambda m: m.group(1) if m.group(1) == m.group(2) else f"{m.group(1)}: {m.group(2)}", text)
    text = BOLD.sub(r"\1", CODE.sub(r"\1", text))
    return ITALIC.sub(lambda m: m.group(1) or m.group(2), text)


def to_plain(text):
    """Chữ thường cho nơi không hiện định dạng: bỏ dấu Markdown, bảng thành mỗi hàng một dòng."""
    out = []
    for kind, lines, gap in blocks(text):
        out.append("\n\n" if gap else "\n")
        if kind == "code":
            out.append("\n".join(lines))
        elif kind == "heading":
            out.append(plain_inline(HEADING.match(lines[0]).group(2)))
        elif kind == "table":
            head = [plain_inline(c) for c in cells(lines[0])]
            rows = []
            for line in lines[2:]:
                row = [plain_inline(c) for c in cells(line)]
                head += [""] * (len(row) - len(head))
                rows.append(f"- {row[0]}: " + ", ".join(f"{h} {v}" if h else v for h, v in zip(head[1:], row[1:]) if v))
            out.append("\n".join(rows))
        elif kind == "quote":
            out.append(to_plain("\n".join(lines)))
        elif kind != "rule":
            out.append("\n".join(plain_inline(x) for x in lines))
    return re.sub(r"\n{3,}", "\n\n", "".join(out)).strip("\n")


ONE_FORMAT = ("wl-copy", "xclip")  # hai công cụ này mỗi lần chỉ đưa một dạng dữ liệu vào clipboard


def cf_html(fragment):
    """Khung "HTML Format" của Windows: bốn vị trí tính bằng byte UTF-8, không phải số ký tự."""
    head = "Version:0.9\r\nStartHTML:{:010d}\r\nEndHTML:{:010d}\r\nStartFragment:{:010d}\r\nEndFragment:{:010d}\r\n"
    before, after = "<html><body><!--StartFragment-->", "<!--EndFragment--></body></html>"
    start = len(head.format(0, 0, 0, 0))
    first = start + len(before)
    last = first + len(fragment.encode("utf-8"))
    return head.format(start, last + len(after), first, last) + before + fragment + after


POWERSHELL = """
$lines = [Console]::In.ReadToEnd() -split "`n"
Add-Type -AssemblyName System.Windows.Forms
$data = New-Object System.Windows.Forms.DataObject
$rich = New-Object System.IO.MemoryStream(,[Convert]::FromBase64String($lines[0].Trim()))
$data.SetData('HTML Format', $rich)
$data.SetData('UnicodeText', [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($lines[1].Trim())))
[System.Windows.Forms.Clipboard]::SetDataObject($data, $true)
"""


def command(fragment, plain, system=None, release=None, env=None, which=shutil.which):
    """Lệnh ghi clipboard hợp với máy này: (danh sách lệnh, dữ liệu đưa vào stdin), hoặc None nếu không có công cụ."""
    system = system or platform.system()
    release = (platform.release() if release is None else release).lower()
    env = os.environ if env is None else env
    if system == "Darwin" and which("osascript"):
        pair = "«class HTML»:«data HTML{}», «class utf8»:«data utf8{}»".format(
            fragment.encode("utf-8").hex().upper(), plain.encode("utf-8").hex().upper())
        return ["osascript", "-"], ("set the clipboard to {" + pair + "}\n").encode("utf-8")
    if system == "Windows" or "microsoft" in release:
        shell = which("powershell.exe") or which("powershell")
        if shell:
            script = base64.b64encode(POWERSHELL.encode("utf-16-le")).decode()
            payload = [base64.b64encode(x.encode("utf-8")).decode() for x in (cf_html(fragment), plain)]
            return [shell, "-NoProfile", "-STA", "-EncodedCommand", script], "\n".join(payload).encode("ascii")
    page = f'<meta charset="utf-8">{fragment}'.encode("utf-8")
    if env.get("WAYLAND_DISPLAY") and which("wl-copy"):
        return ["wl-copy", "--type", "text/html"], page
    if env.get("DISPLAY") and which("xclip"):
        return ["xclip", "-selection", "clipboard", "-t", "text/html"], page
    return None


def copy(fragment, plain):
    """Tên công cụ đã chép, hoặc None nếu không chép được."""
    found = command(fragment, plain)
    if not found:
        return None
    try:
        # wl-copy và xclip chạy nền để giữ clipboard, nên không được chờ đầu ra của chúng
        subprocess.run(found[0], input=found[1], check=True, timeout=30,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        return None
    return found[0][0]


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Chép tin viết bằng Markdown kèm định dạng, để dán vào Teams, Outlook, Word.")
    parser.add_argument("file", help="file Markdown, hoặc - để đọc từ stdin")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--html", action="store_true", help="in HTML thay vì chép")
    mode.add_argument("--plain", action="store_true", help="in chữ thường, bỏ hết dấu Markdown")
    args = parser.parse_args()
    raw = sys.stdin.buffer.read() if args.file == "-" else pathlib.Path(args.file).read_bytes()
    text = raw.decode("utf-8-sig")
    if not text.strip():
        parser.error("bài rỗng, không có gì để chép")
    if args.html:
        print(to_html(text))
        return 0
    if args.plain:
        print(to_plain(text))
        return 0
    fragment = to_html(text)
    tool = copy(fragment, to_plain(text))
    if tool:
        print("Đã chép kèm định dạng. Dán bằng Ctrl+V (macOS: Cmd+V) vào Teams, Outlook, Word.")
        if tool in ONE_FORMAT:
            print("Trên Linux chỉ chép được dạng có định dạng. Cần dán vào ô chữ thường như Zalo thì dùng --plain.")
        return 0
    with tempfile.NamedTemporaryFile("w", suffix=".html", prefix="tin-", delete=False, encoding="utf-8") as f:
        f.write(f'<!doctype html><meta charset="utf-8">{fragment}')
    print(f"Máy này không có công cụ ghi clipboard. Mở {f.name} bằng trình duyệt, chọn hết rồi chép.", file=sys.stderr)
    return 3


if __name__ == "__main__":
    sys.exit(main())
