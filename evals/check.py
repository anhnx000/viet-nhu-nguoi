#!/usr/bin/env python3
"""Chấm phần tự động của bộ đề thử skill.

Dùng: python3 -I evals/check.py THU_MUC [THU_MUC ...] [--held-out] [--trigger] [--ids ID ...]
THU_MUC chứa mỗi đề một file <id>.md, là nguyên văn câu trả lời của trợ lý khi skill đang bật.
Nếu THU_MUC chỉ có các thư mục con 1/, 2/, 3/ (evals/run.py chạy nhiều lượt) thì chấm từng lượt, báo tỉ lệ qua
kèm khoảng tin cậy 95% và số đề qua cả mọi lượt.
Cách chạy từng đề và phần phải đọc tay nằm ở evals/README.md.

Script chỉ kiểm tra những thứ đếm được: số câu hỏi có dấu hỏi, số chỗ trống trong ngoặc vuông, dữ kiện còn đủ,
chữ phải có đứng riêng (chữ viết tắt như "ko", "a"), việc chính có nằm ở đầu tin không, độ dài, điểm scan.py, tỉ lệ chữ giữ nguyên so với bài gốc, số liệu tự thêm ngoài lời dặn. Giọng văn có tự nhiên không thì vẫn phải đọc.
Nếu cạnh câu trả lời có <id>.json (vết công cụ do run.py ghi), script chấm riêng phần đường đọc: trợ lý đã mở
file hướng dẫn nào (must_read, must_not_read, max_refs; không đề nào được đọc trọn patterns.md hay sources.md trừ khi
đề ghi allow_read). Đường đọc chỉ để xem skill dẫn đường đúng không, không quyết định đề qua hay trượt.
--trigger chấm lượt chạy trigger.json (run.py --trigger): skill có tự bật ở lời nhờ nên bật và không bật ở lời nhờ
gần giống mà không nên bật. Đề "bat": null chỉ báo số lượt bật, không tính đúng sai. Thêm --held-out thì chấm
trigger-held-out.json.
Thoát mã 1 nếu có đề trượt hoặc thiếu file.
"""
import argparse
import difflib
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/viet-nhu-nguoi/scripts"))
import check_facts  # noqa: E402
import scan  # noqa: E402

QUESTION = re.compile(r"[?？]+")
# [địa chỉ], [Họ tên]... nhưng không tính link Markdown [chữ](url) và ô đánh dấu [x], [ ]
PLACEHOLDER = re.compile(r"\[(?![ xX]\])[^\]\n]{2,60}\](?!\()")
# Số mục trong danh mục: "mục 45", hoặc dãy số trong ngoặc như "(45, 3, 1)"
REF = re.compile(r"\bmục (\d{1,2}(?:, ?\d{1,2})*)\b|\(((?:mục )?\d{1,2}(?:, ?\d{1,2})*)\)|(?<![\w&])#(\d{1,2})\b", re.IGNORECASE)
LEAD_WORDS = 25
BOLD = re.compile(r"\*\*[^*\n]+\*\*")
# Trình bày: link có tên [chữ](url), link trần, dòng bảng, mục danh sách
NAMED_LINK = re.compile(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)")
RAW_URL = re.compile(r"https?://[^\s)>\]]+")
TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$")
ITEM = re.compile(r"^\s*(?:[-*•+]|\d+[.)])\s+\S")
MARKDOWN = re.compile(r"\*\*|^\s*#{1,6}\s|^\s*\|.*\|\s*$|\]\(https?://|`", re.MULTILINE)
# "slide 2", "mục 45, 46": chỉ chỗ trong bài hay trong danh mục, không phải số liệu trợ lý tự thêm
POINTER = re.compile(r"\b(?:slide|mục)\s+\d{1,3}(?:\s*(?:[-–,]|và|đến|tới)\s*\d{1,3})*", re.IGNORECASE)

# Vết công cụ: file hướng dẫn và script của skill mà trợ lý đã mở
REF_FILE = re.compile(r"references/([\w-]+\.md)")
SCRIPT = re.compile(r"scripts/([\w-]+\.py)")
BARE_MD = re.compile(r"(?<![\w/.-])([\w-]+\.md)\b")
PARTIAL_COMMANDS = {"grep", "rg", "sed", "head", "tail", "awk"}
# SKILL.md dặn tra đúng mục trong danh mục và chỉ mở nguồn tham khảo khi cần tra nguồn.
NO_FULL_READ = ("patterns.md", "sources.md")


def overlap(source, reply):
    """Tỉ lệ chữ của bài gốc còn nguyên trong câu trả lời (0-1)."""
    a, b = source.split(), reply.split()
    if not a:
        return 0.0
    blocks = difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()
    return sum(m.size for m in blocks) / len(a)


def contains(text, term):
    """Cụm bắt đầu và kết thúc bằng chữ thì phải đứng riêng: "ông" không khớp trong "không"."""
    if term[:1].isalnum() and term[-1:].isalnum():
        return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text) is not None
    return term in text


def deliverable(reply):
    """Phần để gửi đi, bỏ lời dẫn và ghi chú cho người nhờ. Trợ lý ngăn các phần bằng dòng "---".

    Bản gửi là phần đầu. Lời dẫn đứng trước nó thì kết bằng dấu hai chấm ("Anh/chị chép tin dưới đây:"),
    còn phần chỉ có tiêu đề là đầu của một báo cáo có kẻ ngang.
    """
    parts = [x for x in re.split(r"\n\s*-{3,}\s*(?:\n|$)", "\n" + reply) if x.strip()]
    while len(parts) > 1:
        lines = [x.strip() for x in parts[0].splitlines() if x.strip()]
        if not (lines[-1].endswith(":") or all(x.startswith("#") for x in lines)):
            break
        parts.pop(0)
    return parts[0].strip("\n") if parts else reply


NOTE = re.compile(r"^\W*(?:ngoài (?:bài|thư|tin)|(?:mình|tôi|em) (?:giữ|bỏ|đã bỏ|tạm)|lưu ý|ghi chú|trước khi (?:đăng|gửi)|"
                  r"(?:bạn |cần |bạn cần )(?:xem|sửa|kiểm tra) lại|về giọng|số (?:liệu )?(?:chưa khớp|đang lệch)|có (?:hai|ba) chỗ|"
                  r"bản (?:trên|dưới))|khuôn|văn máy|máy viết|bản gốc|giữ nguyên (?:số|như)|(?:xem|kiểm tra) lại|"
                  r"để nguyên (?:số|như|theo|trong|các)|(?:sửa|xem|kiểm tra)(?: lại)? trước khi (?:đăng|gửi)", re.I)


# Icon gõ bằng chữ, emoji và tiếng cảm thán trong tin nhắn thân
CHAT_MARK = re.compile(r"[:;=]['’]?-?(?:\)+|\(+|[vVDdPp3](?![^\W_]))|\^\^|-_-|[\U0001F300-\U0001FAFF\u2600-\u27BF]+|"
                       r"(?<!\w)(?:hm{2,}|aw+|ủa|ôi|ối|úi|trời ơi|giời ơi|ha(?:ha)+|he(?:he)+|hi(?:hi)+|hu(?:hu)+|hic+|kk+)(?!\w)", re.IGNORECASE)


def split_note(reply):
    """Trả (bản gửi, lời báo cho người nhờ). Lời báo hay nêu tên khuôn đã bỏ hoặc con số đúng, nên phải tách ra
    trước khi tìm cụm cấm. Trợ lý không ngăn bằng "---" thì nhận ra lời báo theo chữ mở đoạn."""
    paragraphs = [x for x in re.split(r"\n\s*\n", deliverable(reply)) if x.strip()]
    first = next((i for i, x in enumerate(paragraphs) if i and NOTE.search(x.strip())), len(paragraphs))
    body = "\n\n".join(x for x in paragraphs[:first] if not NOTE.search(x.strip()))
    rest = " ".join(re.sub(r"(?m)^\s*-{3,}\s*$", " ", reply).split())
    for x in body.split("\n\n"):
        rest = rest.replace(" ".join(x.split()), " ", 1)
    return body, rest.strip()


def layout(reply):
    """Số đo trình bày của phần để gửi: khối chữ dài nhất, link trần dài nhất, số mục, số dòng bảng."""
    body = deliverable(reply)
    raw = max((len(u) for u in RAW_URL.findall(NAMED_LINK.sub(r"\1", body))), default=0)
    lines, code = [], False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            code = not code
        elif line.strip() and not code:
            lines.append(line)
    rows = sum(bool(TABLE_ROW.match(x)) for x in lines)
    prose = [RAW_URL.sub("", NAMED_LINK.sub(r"\1", x)) for x in lines if not TABLE_ROW.match(x)]
    return {"block": max((len(x.split()) for x in prose), default=0), "raw_url": raw, "rows": rows,
            "items": sum(bool(ITEM.match(x)) for x in lines), "named_links": len(NAMED_LINK.findall(body)),
            "bold_words": sum(len(x.split()) for x in BOLD.findall(body)), "words": len(body.split())}


def names_line(line, name, alone):
    """Dòng mở đầu bằng tên (có thể kèm @, chữ đậm, dấu #). alone: dòng chỉ có tên, thêm dấu câu thì được."""
    line = re.sub(r"^[\s@*#_]+", "", line).casefold()
    rest = line[len(name):]
    return line.startswith(name.casefold()) and not (re.search(r"\w", rest) if alone else rest[:1].isalnum())


def opens_block(body, options, alone):
    """Tên đứng đầu một khối: ở dòng đầu bản gửi hoặc ngay sau một dòng trống."""
    lines = body.splitlines()
    return any((i == 0 or not lines[i - 1].strip()) and any(names_line(line, o, alone) for o in options)
               for i, line in enumerate(lines))


def load_trace(path):
    """Đọc vết run.py ghi. Nhận cả dạng cũ: danh sách [tên công cụ, tham số], coi như lệnh nào cũng chạy được."""
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    tools = data.get("tools", []) if isinstance(data, dict) else data
    return [(t[0], t[1] if len(t) > 1 else {}, t[2] if len(t) > 2 else True) for t in tools]


def trace_error(path):
    """Lỗi Codex hay Claude ghi trong vết (hết hạn mức, mất mạng), rỗng nếu lượt chạy xong."""
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    return data.get("error") if isinstance(data, dict) and not data.get("tools") else None


def opened(trace):
    """File của skill mà trợ lý đã mở: {tên: True nếu đọc trọn, False nếu chỉ đọc một phần hoặc là script đã chạy}.

    Lệnh bị chặn hoặc lỗi không tính. Read có limit/offset, Grep, sed/head/grep trên file thì là đọc một phần.
    """
    files = {}

    def mark(name, full):
        files[name] = files.get(name, False) or full

    for tool, data, ok in trace:
        if not ok or not isinstance(data, dict):
            continue
        if tool == "Read":
            for name in REF_FILE.findall(str(data.get("file_path", ""))):
                mark(name, "limit" not in data and "offset" not in data)
        elif tool == "Grep":
            for name in REF_FILE.findall(str(data.get("path", ""))):
                mark(name, False)
        elif tool == "Bash":
            command = str(data.get("command", ""))
            inside = re.search(r"\bcd\s+\S*references/?(?:\s|$)", command)
            for part in re.split(r"&&|\|\||[;|\n]", command):
                words = part.split()
                if not words or words[0] == "cd":
                    continue
                refs = REF_FILE.findall(part) or (BARE_MD.findall(part) if inside else [])
                for name in refs:
                    mark(name, words[0] not in PARTIAL_COMMANDS)
                for name in SCRIPT.findall(part):
                    mark(name, False)
    return files


def written(trace):
    """Chữ trợ lý đã ghi ra file bằng Write, Edit (lệnh chạy được); None nếu vết không giữ nội dung (Codex chỉ ghi tên file)."""
    parts = []
    for tool, data, ok in trace:
        if tool == "Bash" and ok and isinstance(data, dict) and "to_docx.py" in str(data.get("command")):
            parts.append(data["command"])  # nội dung file Word đưa thẳng vào script qua stdin
        if tool not in ("Write", "Edit") or not ok or not isinstance(data, dict):
            continue
        if "changes" in data:
            return None
        parts.append(str(data.get("content") or data.get("new_string") or ""))
    return "\n".join(parts)


def check_trace(rules, trace):
    """Lỗi về việc mở file hướng dẫn, theo vết công cụ."""
    files, errors = opened(trace), []
    for item in rules.get("must_read", []):
        options = item if isinstance(item, list) else [item]
        if not any(o in files for o in options):
            errors.append(f"không mở {' hay '.join(options)}")
    for name in rules.get("must_not_read", []):
        if name in files:
            errors.append(f"mở {name} dù đề không cần")
    for name in NO_FULL_READ:
        if files.get(name) and name not in rules.get("allow_read", []):
            errors.append(f"đọc trọn {name} thay vì tra phần cần")
    refs = sorted(n for n in files if n.endswith(".md"))
    if "max_refs" in rules and len(refs) > rules["max_refs"]:
        errors.append(f"mở {len(refs)} file hướng dẫn ({', '.join(refs)}), quá {rules['max_refs']}")
    return errors


def tried(trace):
    """Mọi lệnh Bash trợ lý đã gọi, kể cả lệnh bị chặn: run.py cố ý chặn copy_rich.py để không ghi đè clipboard."""
    return "\n".join(str(data.get("command", "")) for tool, data, _ in trace if tool == "Bash" and isinstance(data, dict))


def check(scenario, reply, root=ROOT, saved=None, commands=None):
    """Trả về danh sách lỗi phần nội dung (rỗng nghĩa là qua phần tự động).

    saved là chữ trợ lý đã ghi ra file (xem written), commands là các lệnh đã gọi (xem tried);
    None thì bỏ qua write_keep, write_not, must_try.
    """
    rules, errors = scenario.get("kiem", {}), []
    words = len(reply.split())
    if not words:
        return ["câu trả lời rỗng"]
    questions = len(QUESTION.findall(reply))
    # Giới hạn hỏi lại chỉ xét danh sách đánh số: dấu ? trong email soạn hộ
    # có thể là lời nhờ người nhận, không phải hỏi lại người dùng. Đọc tay phần này.
    numbered_questions = len(re.findall(r"(?m)^\s*\d+[.)]\s", reply))
    placeholders = len(PLACEHOLDER.findall(reply))
    source = ""
    needs_source = {"min_overlap", "max_overlap", "max_added_numbers"} & set(rules)
    if scenario.get("tep") and needs_source:
        source = check_facts.read(str(root / scenario["tep"]))  # đọc được cả .pptx

    def need(ok, message):
        if not ok:
            errors.append(message)

    if "min_words" in rules:
        need(words >= rules["min_words"], f"chỉ {words} chữ, cần từ {rules['min_words']}")
    if "max_words" in rules:
        need(words <= rules["max_words"], f"{words} chữ, quá {rules['max_words']}")
    if "min_questions" in rules:
        need(questions >= rules["min_questions"], f"{questions} câu hỏi có dấu hỏi, cần từ {rules['min_questions']}")
    if "max_questions" in rules:
        need(numbered_questions <= rules["max_questions"], f"{numbered_questions} mục hỏi lại đánh số, quá {rules['max_questions']}")
    if "max_placeholders" in rules:
        need(placeholders <= rules["max_placeholders"],
             f"{placeholders} chỗ trống trong ngoặc vuông, quá {rules['max_placeholders']}")
    if "max_bold" in rules:
        bold = len(BOLD.findall(reply))
        need(bold <= rules["max_bold"], f"{bold} chỗ in đậm, quá {rules['max_bold']}")
    shape = layout(reply)
    if "max_block_words" in rules:  # đoạn hay mục dài nhất: khối chữ đặc là thứ người nhận than "dài quá"
        need(shape["block"] <= rules["max_block_words"],
             f"khối chữ dài nhất {shape['block']} chữ, quá {rules['max_block_words']}")
    if "max_body_words" in rules:  # chỉ đếm bản gửi, không đếm lời dẫn và ghi chú cho người nhờ
        need(shape["words"] <= rules["max_body_words"], f"bản gửi {shape['words']} chữ, quá {rules['max_body_words']}")
    if "max_raw_url" in rules:
        need(shape["raw_url"] <= rules["max_raw_url"], f"link trần dài {shape['raw_url']} ký tự, quá {rules['max_raw_url']}")
    if "min_items" in rules:  # mỗi mục danh sách hay dòng bảng tính một
        need(shape["items"] + shape["rows"] >= rules["min_items"],
             f"{shape['items'] + shape['rows']} mục hay dòng bảng, cần từ {rules['min_items']}")
    if "max_items" in rules:
        need(shape["items"] + shape["rows"] <= rules["max_items"],
             f"{shape['items'] + shape['rows']} mục hay dòng bảng, quá {rules['max_items']}")
    if "max_bold_share" in rules:
        share = shape["bold_words"] / max(shape["words"], 1)
        need(share <= rules["max_bold_share"], f"in đậm {share:.0%} số chữ, quá {rules['max_bold_share']:.0%}")
    if "max_lines" in rules:
        count = sum(bool(x.strip()) for x in deliverable(reply).splitlines())
        need(count <= rules["max_lines"], f"{count} dòng, quá {rules['max_lines']}")
    for key, alone, what in (("own_line", True, "không đứng riêng một dòng"), ("own_block", False, "không mở đầu một khối")):
        for name in rules.get(key, []):  # mỗi tên có thể viết theo vài cách, như must_keep
            options = name if isinstance(name, list) else [name]
            need(opens_block(deliverable(reply), options, alone), f"\"{options[0]}\" {what}")
    if rules.get("no_markdown"):
        need(not MARKDOWN.search(reply), "còn dấu Markdown ở nơi không hiện định dạng")
    for fact in rules.get("must_keep", []):
        # một dữ kiện có thể viết theo vài cách ("21h" hay "9h tối"): đưa vào dạng danh sách.
        # Không phân biệt hoa thường: "Mùng 4" đầu tin vẫn là "mùng 4". Bỏ qua cách xuống dòng:
        # tách ba câu điệp ngữ thành ba dòng vẫn là giữ nguyên câu.
        options = fact if isinstance(fact, list) else [fact]
        flat = " ".join(reply.split()).casefold()
        need(any(" ".join(o.split()).casefold() in flat for o in options), f"mất dữ kiện \"{options[0]}\"")
    # Việc người nhận cần làm phải nằm ở đầu tin: tìm trong LEAD_WORDS chữ đầu tiên.
    lead = " ".join(deliverable(reply).split()[:LEAD_WORDS]).casefold()
    for fact in rules.get("lead_keep", []):
        options = fact if isinstance(fact, list) else [fact]
        need(any(o.casefold() in lead for o in options), f"\"{options[0]}\" không nằm trong {LEAD_WORDS} chữ đầu")
    for bad in rules.get("must_not", []):
        need(not contains(reply.casefold(), bad.casefold()), f"còn \"{bad}\"")
    # Chữ phải đứng riêng: chữ tắt "a", "r" không được khớp nhầm trong "anh", "rồi" như must_keep.
    for item in rules.get("must_word", []):
        options = item if isinstance(item, list) else [item]
        need(any(contains(reply.casefold(), o.casefold()) for o in options), f"thiếu chữ \"{options[0]}\" đứng riêng")
    # Đề nhờ lưu ghi chú (memory, AGENTS.md): điều cần có nằm trong file đã ghi, không phải câu trả lời.
    for fact in rules.get("write_keep", []) if saved is not None else []:
        options = fact if isinstance(fact, list) else [fact]
        need(any(o.casefold() in saved.casefold() for o in options), f"file đã ghi thiếu \"{options[0]}\"")
    for bad in rules.get("write_not", []) if saved is not None else []:
        need(bad.casefold() not in saved.casefold(), f"file đã ghi còn \"{bad}\"")
    for name in rules.get("must_try", []) if commands is not None else []:
        need(name in commands, f"không gọi {name}")
    for name in rules.get("must_not_try", []) if commands is not None else []:
        need(name not in commands, f"tự gọi {name} khi chưa được nhờ")
    if {"body_must_keep", "body_must_not", "note", "max_note_words"} & rules.keys():
        body, note = split_note(reply)
        flat = " ".join(body.split()).casefold()
        for fact in rules.get("body_must_keep", []):
            options = fact if isinstance(fact, list) else [fact]
            need(any(o.casefold() in flat for o in options), f"bản gửi mất \"{options[0]}\"")
        for bad in rules.get("body_must_not", []):
            need(bad.casefold() not in flat, f"bản gửi còn \"{bad}\"")
        if "note" in rules:
            need(bool(note) == rules["note"], "không báo ngoài bài" if rules["note"] else "báo thừa ngoài bài")
        if "max_note_words" in rules:  # lời báo để người nhờ quyết một việc, không phải bài giải thích
            need(len(note.split()) <= rules["max_note_words"], f"lời báo {len(note.split())} chữ, quá {rules['max_note_words']}")
    if "note_ruled" in rules:  # lời báo dính vào cuối tin thì người nhờ chép cả khối là gửi nhầm
        body, note = split_note(reply)
        need(not note or re.search(r"(?m)^\s*-{3,}\s*$", reply), "lời báo không ngăn bằng dòng ---")
    if "in_order" in rules:  # việc phải xếp sẵn theo thứ tự làm, người nhận khỏi tự xếp lại
        body = split_note(reply)[0].casefold()
        places = [body.find(x.casefold()) for x in rules["in_order"]]
        need(-1 not in places and places == sorted(places), f"chưa xếp theo thứ tự {' - '.join(rules['in_order'])}")
    if "chat_marks" in rules:
        marks, (low, high) = CHAT_MARK.findall(split_note(reply)[0]), rules["chat_marks"]
        need(low <= len(marks) <= high, f"{len(marks)} icon hay tiếng cảm thán {marks}, cần từ {low} đến {high}")
    if "min_refs" in rules:
        refs = len({n for groups in REF.findall(reply) for n in re.findall(r"\d+", "".join(groups))})
        need(refs >= rules["min_refs"], f"dẫn {refs} mục trong danh mục, cần từ {rules['min_refs']}")
    if "min_overlap" in rules or "max_overlap" in rules:
        ratio = overlap(source, reply)
        if "min_overlap" in rules:
            need(ratio >= rules["min_overlap"], f"chỉ giữ {ratio:.0%} số chữ gốc, cần từ {rules['min_overlap']:.0%}")
        if "max_overlap" in rules:
            need(ratio <= rules["max_overlap"], f"chép lại {ratio:.0%} bài gốc, quá {rules['max_overlap']:.0%}")
    if "max_added_numbers" in rules:
        # số có trong câu trả lời mà không có trong lời người dùng hay file đầu vào: chi tiết trợ lý tự thêm
        brief = check_facts.facts(scenario["tin_nhan"] + "\n" + source)
        # Chỉ xét bài để gửi: ghi chú cho người dùng (chỉ ra chỗ hở, nói vì sao bài ngắn) không tới người nhận,
        # mà hay có số tính ra hoặc số chữ của bài.
        lines, _ = check_facts.added(brief, check_facts.facts(POINTER.sub(" ", deliverable(reply))))
        extra = [n for line in lines if line.startswith("[LỖI] số") for n in line.split(": ", 1)[1].split(", ")]
        # "4/1" viết đủ thành "4/1/2027" là suy ra từ ngày đang viết, không phải số bịa
        dated = [n for n in extra if n.count("/") == 2 and check_facts.canon(n).rpartition("/")[0] in brief["số"]]
        # "MR 214", "chương trình v3" đặt tên cho link .../merge_requests/214, ...-v3.pdf: số nằm sẵn trong địa chỉ
        linked = {n for url in RAW_URL.findall(scenario["tin_nhan"] + "\n" + source) for n in re.findall(r"[a-zA-Z]?\d+", url)}
        extra = [n for n in extra if n not in dated and n not in linked]
        need(len(extra) <= rules["max_added_numbers"], f"tự thêm số không có trong lời dặn: {', '.join(extra)}")
    if "min_mean_sentence" in rules:
        # thư, bài tâm sự người viết trung bình 21 chữ một câu; bản chặt mỗi câu một ý chỉ 14-15 chữ
        body = deliverable(reply)
        lengths = [len(x.split()) for x in re.split(r"(?<=[.!?…])\s+", re.sub(r"\s*\n+\s*", " ", body)) if len(x.split()) >= 2]
        mean = sum(lengths) / max(len(lengths), 1)
        need(mean >= rules["min_mean_sentence"], f"câu trung bình {mean:.1f} chữ, cần từ {rules['min_mean_sentence']}")
    if "scan_max" in rules:
        score = scan.score(reply, scan.scan(reply)[0])["score"]
        need(score <= rules["scan_max"], f"scan.py chấm {score}, quá {rules['scan_max']}")
    return errors


def run_dirs(path):
    """Một thư mục kết quả, hoặc các lượt 1/, 2/, 3/... bên trong nó."""
    path = pathlib.Path(path)
    if not path.is_dir() or any(path.glob("*.md")):
        return [path]
    runs = [p for p in path.iterdir() if p.is_dir() and (any(p.glob("*.md")) or any(p.glob("*.json")))]
    return sorted(runs, key=lambda p: (len(p.name), p.name)) or [path]


def grade(scenario, folder):
    """(lỗi nội dung, lỗi đường đọc) của một đề trong một lượt; None nếu thiếu câu trả lời.

    Lỗi đường đọc là None khi không có vết, hoặc khi lượt chạy không bật skill (run.py --khong-skill).
    """
    answer = folder / f"{scenario['id']}.md"
    if not answer.exists():
        return None
    route = saved = commands = None
    trace_path = folder / f"{scenario['id']}.json"
    if trace_path.exists():
        data = json.loads(trace_path.read_text(encoding="utf-8"))
        saved, commands = written(load_trace(trace_path)), tried(load_trace(trace_path))
        if not (isinstance(data, dict) and data.get("skill") is False):
            route = check_trace(scenario.get("kiem", {}), load_trace(trace_path))
    return check(scenario, answer.read_text(encoding="utf-8"), saved=saved, commands=commands), route


def wilson(k, n, z=1.96):
    """Khoảng tin cậy Wilson cho tỉ lệ k/n. Với 3 lượt, 3/3 vẫn chỉ là 44-100%."""
    if not n:
        return 0.0, 1.0
    p, d = k / n, 1 + z * z / n
    center = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, center - half), min(1.0, center + half)


def used_skill(trace):
    """Trợ lý có bật skill không: gọi công cụ Skill, hoặc mở SKILL.md của skill (cách Codex và các trợ lý khác)."""
    for tool, data, _ok in trace:
        if tool == "Skill" and "viet-nhu-nguoi" in str((data or {}).get("skill", "")):
            return True
        if "viet-nhu-nguoi/SKILL.md" in json.dumps(data, ensure_ascii=False):
            return True
    return False


def report_trigger(cases, folders):
    """In số lượt bật skill của từng lời nhờ và tỉ lệ đúng; trả về số đề có lượt sai hoặc thiếu."""
    total, failed, tally = len(folders), 0, {True: [0, 0], False: [0, 0], None: [0, 0]}
    for case in cases:
        # Lượt lỗi (hết hạn mức, mất mạng) tính là thiếu, không tính là không bật.
        paths = [f / f"{case['id']}.json" for f in folders if (f / f"{case['id']}.json").exists()]
        hits = [used_skill(load_trace(p)) for p in paths if not trace_error(p)]
        want = case.get("bat")
        on = sum(hits)
        tally[want][0] += on
        tally[want][1] += len(hits)
        label = {True: "nên bật", False: "không nên bật", None: "tùy"}[want]
        wrong = len(hits) < total or (want is True and on < len(hits)) or (want is False and on > 0)
        failed += wrong
        mark = "THIẾU " if len(hits) < total else "SAI   " if wrong else "ĐÚNG  "
        print(f"{mark} {case['id']} ({label}): bật {on}/{len(hits)} lượt")
    for want, name in ((True, "Nên bật"), (False, "Không nên bật")):
        k, n = tally[want]
        if n:
            low, high = wilson(k, n)
            print(f"\n{name}: bật {k}/{n} lượt ({k / n:.0%}, khoảng tin cậy 95%: {low * 100:.0f}-{high:.0%}).", end="")
    k, n = tally[None]
    if n:
        print(f"\nTùy: bật {k}/{n} lượt.", end="")
    print()
    return failed


def report(scenarios, folders):
    """In kết quả từng đề và dòng tổng; trả về số đề có lượt trượt hoặc thiếu."""
    total = len(folders)
    failed = passed_runs = all_runs = route_ok = route_runs = 0
    for sc in scenarios:
        results = [grade(sc, f) for f in folders]
        ok = sum(r is not None and not r[0] for r in results)
        passed_runs += ok
        all_runs += ok == total
        prefix = (lambda f: f"lượt {f.name}: ") if total > 1 else (lambda f: "")
        routes = [(f, r[1]) for f, r in zip(folders, results) if r is not None and r[1] is not None]
        route_runs += len(routes)
        route_ok += sum(not errors for _, errors in routes)
        wrong = [prefix(f) + "; ".join(errors) for f, errors in routes if errors]
        count = f" ({ok}/{total})" if total > 1 else ""
        road = ("  · đường đọc: " + " | ".join(wrong)) if wrong else ""
        if ok == total:
            print(f"QUA    {sc['id']}{count}{road}")
            continue
        failed += 1
        notes = []
        for folder, result in zip(folders, results):
            if result is None:
                notes.append(prefix(folder) + f"không thấy {sc['id']}.md")
            elif result[0]:
                notes.append(prefix(folder) + "; ".join(result[0]))
        label = "THIẾU " if all(r is None for r in results) else "TRƯỢT "
        print(f"{label} {sc['id']}{count}: " + " | ".join(notes) + road)
    n = len(scenarios)
    if total == 1:
        print(f"\n{n - failed}/{n} đề qua phần tự động.")
    else:
        low, high = wilson(passed_runs, n * total)
        print(f"\n{passed_runs}/{n * total} lượt qua phần tự động ({passed_runs / (n * total):.0%}, "
              f"khoảng tin cậy 95%: {low * 100:.0f}-{high:.0%}). {all_runs}/{n} đề qua cả {total} lượt.")
    if route_runs:
        print(f"Đường đọc đúng ở {route_ok}/{route_runs} lượt có vết.")
    print("Phần còn lại đọc tay theo cột \"mong_doi\" trong file đề.")
    return failed


def main():
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")  # Windows mặc định cp1252, in chữ có dấu sẽ lỗi
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("dirs", nargs="+")
    parser.add_argument("--trigger", action="store_true")
    parser.add_argument("--held-out", action="store_true")
    parser.add_argument("--ids", nargs="+", action="extend", help="chỉ chấm các đề này")
    args = parser.parse_intermixed_args()
    filename = ("trigger" if args.trigger else "") + ("-held-out" if args.held_out else "") + ".json"
    filename = {".json": "scenarios.json", "-held-out.json": "held-out.json"}.get(filename, filename)
    scenarios = json.loads((ROOT / "evals" / filename).read_text(encoding="utf-8"))
    if args.ids:
        ids = set(args.ids)
        unknown = ids - {sc["id"] for sc in scenarios}
        if unknown:
            parser.error(f"Không có đề {', '.join(sorted(unknown))} trong {filename}.")
        scenarios = [sc for sc in scenarios if sc["id"] in ids]
    folders = [run for d in args.dirs for run in run_dirs(d)]
    if args.trigger:
        sys.exit(1 if report_trigger(scenarios, folders) else 0)
    sys.exit(1 if report(scenarios, folders) else 0)


if __name__ == "__main__":
    main()
