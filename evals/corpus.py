#!/usr/bin/env python3
"""Đo bộ kiểm tra trên hai kho văn: văn người viết và văn mô hình viết.

Dùng khi thêm hay chỉnh ngưỡng trong scan.py (xem AGENTS.md). Kho văn là thư mục chứa file .md hoặc .txt, mỗi file
một bài. File .txt thì dòng đầu là tiêu đề, bị bỏ khi chấm. Bài trùng nội dung chỉ tính một lần. Script không
tải gì từ mạng: văn người viết đăng trước 11/2022 và văn mô hình viết thì tự thu, để ngoài repo hoặc trong
evals/results/ (đã có trong .gitignore).

  python3 -I evals/corpus.py diem  NGUOI/ MAY/ [--scan scan_cu.py ...]   tỉ lệ bài từ 10 điểm, so nhiều bản scan.py
  python3 -I evals/corpus.py nhom  --nguoi A/ B/ --may C/ D/             mỗi nhóm dấu hiệu gặp ở bao nhiêu % bài mỗi bên
  python3 -I evals/corpus.py cum   --nguoi A/ --may C/ [--n 2,3]          cụm chữ hay gặp ở văn máy mà hiếm ở văn người
"""
import argparse
import collections
import hashlib
import importlib.util
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCAN = ROOT / "skills/viet-nhu-nguoi/scripts/scan.py"
WORD = re.compile(r"[^\W\d_]+")


def load_scan(path):
    spec = importlib.util.spec_from_file_location(f"scan_{abs(hash(str(path)))}", path)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(pathlib.Path(path).parent))  # scan.py nạp slides.py cạnh nó
    spec.loader.exec_module(module)
    return module


def texts(folder):
    """Bài trong thư mục, bỏ tiêu đề của file .txt, bỏ bài trùng và bài dưới 20 chữ."""
    seen, out = set(), []
    for path in sorted(pathlib.Path(folder).rglob("*")):
        if path.suffix not in (".md", ".txt") or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".txt" and "\n" in text:
            text = text.split("\n", 1)[1]
        text = text.strip()
        key = hashlib.md5(text.encode("utf-8")).hexdigest()
        if key in seen or len(text.split()) < 20:
            continue
        seen.add(key)
        out.append(text)
    return out


def cmd_diem(args):
    scans = [load_scan(p) for p in [SCAN, *args.scan]]
    names = ["hiện tại"] + [pathlib.Path(p).name for p in args.scan]
    print(f"{'thư mục':40}" + "".join(f"{n[:18]:>20}" for n in names))
    for folder in args.thu_muc:
        docs = texts(folder)
        if not docs:
            continue
        row = f"{str(folder)[-40:]:40}"
        for scan in scans:
            scores = [scan.score(t, scan.scan(t)[0])["score"] for t in docs]
            row += f"{sum(s >= 10 for s in scores) / len(scores):11.1%} tb {sum(scores) / len(scores):4.1f}"
        print(row + f"   n={len(docs)}")


def cmd_nhom(args):
    scan = load_scan(SCAN)
    sides = {name: [t for f in folders for t in texts(f)] for name, folders in (("người", args.nguoi), ("máy", args.may))}
    counts = {name: collections.Counter(g for t in docs for g in scan.scan(t)[0]) for name, docs in sides.items()}
    n_h, n_m = len(sides["người"]), len(sides["máy"])
    rows = []
    for group in set(counts["người"]) | set(counts["máy"]):
        ph, pm = counts["người"][group] / n_h, counts["máy"][group] / n_m
        if max(ph, pm) >= 0.005:
            rows.append((pm / max(ph, 1e-4), group, ph, pm))
    print(f"người {n_h} bài, máy {n_m} bài; nhóm có tỉ lệ máy/người dưới 1 thì bắt người nhiều hơn máy")
    for ratio, group, ph, pm in sorted(rows):
        print(f"{group:38} người {ph:6.1%}   máy {pm:6.1%}   máy/người {ratio:6.1f}")


def cmd_cum(args):
    sizes = [int(x) for x in args.n.split(",")]

    def grams(text):
        found = set()
        for sentence in re.split(r"[.!?\n:;]+", text.lower()):
            words = WORD.findall(sentence)
            for n in sizes:
                found.update(" ".join(words[i:i + n]) for i in range(len(words) - n + 1))
        return found

    sides = {}
    for name, folders in (("người", args.nguoi), ("máy", args.may)):
        docs = [t for f in folders for t in texts(f)]
        sides[name] = (collections.Counter(g for t in docs for g in grams(t)), len(docs))
    (human, n_h), (machine, n_m) = sides["người"], sides["máy"]
    rows = [(math.log((c / n_m) / ((human.get(g, 0) + 0.5) / n_h)), g, c, human.get(g, 0))
            for g, c in machine.items() if c >= args.min]
    print(f"máy {n_m} bài, người {n_h} bài. Cụm trùng chủ đề đề bài thì bỏ qua; cụm nào định dùng phải đo lại trên kho khác.")
    for score, gram, c, h in sorted(rows, reverse=True)[:args.top]:
        print(f"{score:5.2f}  máy {c:4}/{n_m} ({c / n_m:4.0%})   người {h:5}/{n_h} ({h / n_h:5.1%})   {gram}")


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")  # Windows mặc định cp1252, in chữ có dấu sẽ lỗi
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="lenh", required=True)
    p = sub.add_parser("diem", help="tỉ lệ bài từ 10 điểm")
    p.add_argument("thu_muc", nargs="+")
    p.add_argument("--scan", nargs="*", default=[], help="bản scan.py khác để so, ví dụ bản lấy từ git show")
    p.set_defaults(func=cmd_diem)
    p = sub.add_parser("nhom", help="tỉ lệ bài có từng nhóm dấu hiệu")
    p.add_argument("--nguoi", nargs="+", required=True)
    p.add_argument("--may", nargs="+", required=True)
    p.set_defaults(func=cmd_nhom)
    p = sub.add_parser("cum", help="cụm chữ văn máy hay dùng, văn người hiếm dùng")
    p.add_argument("--nguoi", nargs="+", required=True)
    p.add_argument("--may", nargs="+", required=True)
    p.add_argument("--n", default="2,3")
    p.add_argument("--min", type=int, default=5, help="số bài máy tối thiểu có cụm")
    p.add_argument("--top", type=int, default=60)
    p.set_defaults(func=cmd_cum)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
