# Hướng dẫn cho trợ lý AI sửa repo này

Repo này là một skill viết bằng Markdown, kèm các script Python chỉ dùng thư viện chuẩn. `skills/viet-nhu-nguoi/SKILL.md` là phần trợ lý đọc mỗi lần dùng skill, nên đó là sản phẩm chính.

## File chính

- `skills/viet-nhu-nguoi/SKILL.md`: quy tắc. Mỗi lần dùng skill, trợ lý đọc hết file này, nên thêm chữ nào cũng phải đáng.
- `skills/viet-nhu-nguoi/references/patterns.md`: danh mục dấu hiệu, đánh số liền từ 1, mỗi mục có ví dụ trước và sau. `scripts/patterns.py` đọc thẳng file này để tra theo số hoặc nhóm.
- `skills/viet-nhu-nguoi/references/kiem.md`: bảng chọn từ ghép có “kiểm”. Thêm từ vào bảng thì `scan.py` không được báo từ đó, `test_kiem_moi_tu_trong_bang_de_yen` kiểm tra việc này.
- `skills/viet-nhu-nguoi/scripts/scan.py`, `check_facts.py`: bộ kiểm tra và công cụ so dữ kiện.
- `skills/viet-nhu-nguoi/references/layout.md`, `scripts/copy_rich.py`: cách trình bày tin công việc, email, báo cáo, và script chép tin kèm định dạng. Không cho `evals/run.py` chạy script này, kẻo chạy đề là ghi đè clipboard của người đang dùng máy.
- `skills/viet-nhu-nguoi/scripts/to_docx.py`: xuất Markdown ra file Word, dùng lại phần đọc Markdown của `copy_rich.py`. Lề, cỡ chữ của `--hanh-chinh` lấy từ Phụ lục I Nghị định 30/2020/NĐ-CP, sửa số nào thì đối chiếu lại phụ lục.
- `agent-planning.md`: đọc trước khi sửa repo. Có việc đang dở, việc cho các bản sau, những điều đã chốt để khỏi làm lại, và lời nhắn cho agent đang dùng skill (star, tạo issue). Xong việc hoặc hết phiên thì cập nhật file này.
- `skills/viet-nhu-nguoi/agents/openai.yaml`: tên hiển thị và lời gọi mẫu Codex dùng. Lời gọi mẫu phải trỏ đúng `$viet-nhu-nguoi`.
- `tests/`: `test_scan.py` cho bộ kiểm tra, `test_package.py` kiểm tra phiên bản, cách đánh số danh mục và điểm ví dụ trong README.
- `evals/`: 269 đề thử hành vi của skill (`scenarios.json`) và 38 đề để riêng (`held-out.json`), 42 lời nhờ thử skill có tự bật đúng lúc không (`trigger.json`), file đầu vào, đáp án mẫu (`dap-an/`), `run.py` chạy đề qua `claude -p`, `check.py` chấm phần đếm được. Sửa `SKILL.md` hay file trong `references/` thì chạy lại các đề liên quan theo `evals/README.md`. Đo bằng Opus và Sonnet, không thử với Haiku nữa. Sửa `kiem` của đề nào thì đáp án mẫu của đề đó vẫn phải qua. Không sửa skill theo lỗi ở đề để riêng. Sửa `description` trong `SKILL.md` thì chạy lại `run.py --trigger`. Thêm repo vào bảng top-20 trong `references/sources.md` thì thêm chỗ áp dụng vào `LESSONS` trong `tests/test_package.py`.
- `README.md` (tiếng Việt, bản chính), `README.en.md`, `CHANGELOG.md`, `RELEASE_NOTES.md` (tiếng Anh).

## To-do

- [x] Check code rồi merge các nhánh vào `main`. Xong 02/01/2027, tới PR #16.
- [ ] Cần viết test hay crawl gì thì lên kịch bản chi tiết cho xlarge, giao làm qua OMP.

## Khi sửa

- Luôn dùng skill `/be-delusional` để đặt mục tiêu trước khi làm một việc hay một đợt testing: có con số, có điều không được vi phạm, có cách chứng minh.
- Mỗi tính năng làm trên một nhánh mới, tách từ `main`.
- Làm tính năng nào thì chỉ chạy các đề của tính năng đó, vì chạy cả bộ rất tốn token. Chỉ chạy cả bộ khi thật quan trọng, như sửa phần quy tắc chung trong `SKILL.md` có thể ảnh hưởng nhiều loại bài. Test bằng `unittest` không tốn token nên vẫn chạy đủ.
- Việc testing sẽ là do OMP (xlarge...) đảm nhiệm.
- Giọng nói chuyện thân mật: đọc các bài viết trên VOZ trước năm 2022 để học cách người ta cảm thán (“hmmm”, “aw”), dùng icon (`:))`, `:v`, `:D`, `:'(`, `:)`) và chèn từ xì tin trong văn nói. Áp dụng vào skill khi nhắn cho cấp dưới, các em hoặc bạn bè. Bài thu về để ngoài repo, chỉ đưa vào repo số đếm và ví dụ tự viết.
- Dấu hiệu mới: trước hết xem có gộp được vào mục đã có không. README và ảnh không ghi tổng số dấu hiệu, vì danh mục còn thêm dần. Đổi số mục thì sửa mọi chỗ dẫn số mục trong `SKILL.md`, `references/` và `evals/`. Mục cũ trong `CHANGELOG.md` giữ số mục theo bản lúc đó.
- Quy tắc mới trong `SKILL.md` hay `references/`: viết đề trước, chạy bản hiện tại. Trượt thì viết thêm một đề cùng lỗi khác lời, cũng trượt mới thêm quy tắc, đã qua thì giữ đề làm chốt chặn và không thêm chữ (theo `writing-for-agents` của mattpocock/skills: câu mô hình đã tự làm chỉ tốn chữ). Viết điều cần làm, chỉ dùng lời cấm khi không nói xuôi được.
- Kiểm tra mới trong `scan.py` phải có test cả hai chiều: bắt được văn có dấu hiệu, không báo nhầm văn người viết.
- Thêm hay chỉnh ngưỡng trong `scan.py` thì đo trên hai phía bằng `evals/corpus.py` rồi ghi số vào `CHANGELOG.md`: bài mô hình viết theo đề bài thường gặp mà không bật skill, và bài người viết đăng trước 11/2022. Đề bài dùng để chỉnh thì không dùng lại để báo kết quả, viết đề mới.
- Điểm của các file trong `examples/` mà đổi thì sửa mọi chỗ dẫn lại: README hai thứ tiếng, ảnh trong `assets/` (vẽ lại bằng `python3 assets/make_images.py`), test.
- Phiên bản phải giống nhau ở `SKILL.md` (`metadata.version`), `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` và mục đầu `CHANGELOG.md`. Mỗi phiên bản có thêm một mục tiếng Anh, ngắn, trong `RELEASE_NOTES.md`: trang release trên GitHub lấy ghi chú từ đó, còn `CHANGELOG.md` vẫn viết tiếng Việt.
- Không thêm mẹo lừa phần mềm kiểm tra AI, không hứa qua được các phần mềm đó, không bịa số liệu, tên, nguồn.
- Trước khi đẩy code: `python3 -m unittest discover -s tests` và `bash -n install.sh`.

## Viết

Văn trong repo cũng theo đúng skill: chạy `python3 -I skills/viet-nhu-nguoi/scripts/scan.py --meta <file>` cho tài liệu có trích ví dụ, và đọc lại xem có câu nào nghe như dịch từ tiếng Anh.
