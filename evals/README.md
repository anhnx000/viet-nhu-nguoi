# Bộ đề thử skill

`scenarios.json` có 257 tình huống thường gặp, dùng khi chỉnh skill. `held-out.json` có 35 đề để riêng, chỉ chạy trên bản đã chốt. Mỗi đề có `tin_nhan` là lời người dùng, `tep` (nếu có) là file đầu vào, `mong_doi` là điều người đọc cần thấy trong câu trả lời, `kiem` là phần script đếm được. `trigger.json` có 42 lời nhờ để thử skill có tự bật đúng lúc không, `trigger-held-out.json` có 32 lời nhờ để riêng cho phần này. File trong `inputs/` là văn viết ra để thử, tên người và số liệu đều bịa.

## Chạy

```bash
python3 -I evals/run.py evals/results/<bản> --runs 3            # 257 đề, mỗi đề 3 lượt
python3 -I evals/run.py evals/results/<bản>-held-out --held-out --runs 3
python3 -I evals/run.py evals/results/<bản>-khong-skill --khong-skill   # cùng đề, không bật skill
python3 -I evals/run.py evals/results/trigger-<bản> --trigger --runs 3   # skill có tự bật đúng lúc không
python3 -I evals/run.py evals/results/<bản>-codex --kieu-codex           # nạp skill theo cách của Codex
python3 -I evals/run.py evals/results/<bản>-codex-that --codex            # chạy thật trên Codex CLI
python3 -I evals/run.py evals/results/<bản>-sonnet --model sonnet --skill-dir <thư mục>   # thử một bản skill khác, ví dụ bản dịch
python3 -I evals/run.py evals/results/<tên> --de <file.json>      # chạy bộ đề tự soạn, danh sách {id, tin_nhan, tep}
```

`run.py` gọi `claude -p` cho từng đề trong một thư mục tạm ngoài repo. Thư mục đó chỉ có bản sao skill và file đầu vào. Lệnh chỉ nạp cài đặt của thư mục ấy, không nạp MCP, nên skill cá nhân và plugin đã cài trên máy không lẫn vào. Mỗi lượt ghi lại danh sách skill, plugin đã nạp để kiểm tra. Trợ lý được đọc file, chạy bốn script của skill và ghi file nháp vào `/tmp`, không ghi được vào file đầu vào. Mặc định dùng Opus mức medium. Lệnh chạy lại sẽ bỏ qua đề đã có câu trả lời, nên hết hạn mức giữa chừng thì chạy lại đúng lệnh cũ. Kết quả thô nằm trong `evals/results/` (đã có trong `.gitignore`).

## Chấm

```bash
python3 -I evals/check.py evals/results/<bản> [--held-out]
```

Khi chỉ chạy vài đề, thêm `--ids` sau tên thư mục để chấm đúng nhóm đó. Ví dụ, `python3 -I evals/check.py evals/results/thu --ids spoken-phu-dinh sua-thong-bao` chấm hai đề. Nếu thiếu bài của một trong hai đề, lượt ấy vẫn trượt. Bỏ `--ids` thì chấm cả bộ.

Phần nội dung quyết định đề qua hay trượt, gồm số chữ, cụm phải giữ, cụm cấm, số liệu tự thêm, điểm `scan.py`. Đường đọc (`must_read`, `must_not_read`, `max_refs`, tức trợ lý có mở đúng file trong `references/` không) chấm riêng thành một chỉ số, không làm đề trượt, vì câu trả lời đúng thì quan trọng hơn đường đi tới nó. Đường đọc vẫn đáng xem, vì nó cho biết câu trả lời đúng là nhờ skill hay nhờ mô hình tự biết.

Thư mục có nhiều lượt (`1/`, `2/`, `3/`) thì báo tỉ lệ lượt qua kèm khoảng tin cậy 95% (Wilson), và số đề qua cả ba lượt. Ba lượt qua cả ba chỉ cho biết tỉ lệ thật của đề đó nằm trong khoảng 44-100%, nên đừng đọc một đề trượt một lượt thành hỏng: đọc câu trả lời trước, rồi xem điều kiện chấm. Hai bản so với nhau thì so từng đề.

Sau phần tự động, đọc tay từng câu trả lời theo `mong_doi`, xem giọng có tự nhiên không, ghi chú có ngắn không, có chi tiết nào bịa không.

## Đo bộ kiểm tra trên kho văn

Thêm hay chỉnh ngưỡng trong `scan.py` thì đo trên hai kho: văn người viết đăng trước 11/2022 và văn mô hình đời mới viết không bật skill. Mỗi kho là một thư mục, mỗi file một bài (`.txt` thì dòng đầu là tiêu đề, bị bỏ khi chấm). Kho văn tự thu, để trong `evals/results/`, không đưa vào repo.

```bash
python3 -I evals/corpus.py diem <người>/ <máy>/ --scan <scan.py bản cũ>   # tỉ lệ bài từ 10 điểm, so hai bản
python3 -I evals/corpus.py nhom --nguoi <người>/ --may <máy>/             # nhóm nào bắt người nhiều hơn máy
python3 -I evals/corpus.py cum --nguoi <người>/ --may <máy>/              # cụm văn máy hay dùng, văn người hiếm dùng
```

Bản cũ của `scan.py` lấy bằng `git show <commit>:skills/viet-nhu-nguoi/scripts/scan.py > /tmp/scan_cu.py`, chép kèm `slides.py` vào cùng thư mục. Cụm tìm được bằng `cum` phải đo lại trên một kho khác, và trên văn người viết thuộc thể loại khác (báo, bình luận, văn mẫu), trước khi thành luật.

## Đáp án mẫu

Mỗi đề có một đáp án mẫu trong `dap-an/<id>.md`, phải qua `check.py`. `tests/test_package.py` kiểm tra cả chiều ngược lại: câu trả lời rỗng phải trượt mọi đề, chép nguyên file đầu vào phải trượt mọi đề có file (trừ bốn đề mà bản gốc vốn đã tự nhiên). Sửa `kiem` mà đáp án mẫu trượt thì xem lại điều kiện trước khi sửa đáp án.

## Đề để riêng

Chỉ dùng lỗi ở `scenarios.json` để sửa skill. Đề trong `held-out.json` chạy sau khi đã chốt bản. Nếu dùng một đề để riêng làm căn cứ sửa skill, chuyển nó sang `scenarios.json` và viết đề mới thay vào.

## Thêm đề

Thêm một mục vào `scenarios.json` và một đáp án mẫu. Điều kiện trong `kiem` nên lỏng vừa đủ: câu trả lời đúng mà viết khác đi một chút thì vẫn phải qua. Đừng đặt `must_not` cho cụm mà trợ lý có thể trích lại trong ghi chú ("mình đã bỏ câu ..."), khi đó dùng `max_overlap`. `lead_keep` dùng cho tin có việc nhờ: dữ kiện phải nằm trong 25 chữ đầu. `must_word` tìm chữ đứng riêng, dùng cho chữ tắt một hai ký tự như "a", "r", "ko", vì `must_keep` sẽ khớp nhầm "a" trong "anh". `min_mean_sentence` đo độ dài câu trung bình của bản gửi, dùng cho thư, bài tâm sự (thư người viết trung bình khoảng 21 chữ một câu). `write_keep` tìm trong chữ trợ lý đã ghi ra file (Write, Edit chạy được), dùng cho đề nhờ lưu ghi chú hay memory. `write_not` thì ngược lại, chữ đó không được có trong file. `body_must_keep` và `body_must_not` chỉ tìm trong bản gửi, còn `note` xem có lời báo ngoài bài hay không, dùng khi lời báo hay nhắc lại chính cụm đã bỏ. `must_try` và `must_not_try` xem trợ lý có gọi lệnh nào đó không, tính cả lệnh bị chặn. `max_added_numbers` chỉ xét bản gửi, vì ghi chú gửi người dùng không tới người nhận. Số nằm sẵn trong link của lời dặn, như 214 trong `merge_requests/214`, không tính là số tự thêm. Nó không dùng cho đề có nguồn tiếng Anh, vì "March 1, 2027" và "1/3/2027" bị tính là hai số khác nhau.

Đề trình bày có khoá riêng, chỉ đo bản gửi đi. Trợ lý ngăn các phần bằng dòng `---`: bản gửi là phần đầu, trừ khi phần đầu chỉ có tiêu đề hoặc là lời dẫn kết bằng dấu hai chấm. `lead_keep`, `max_added_numbers`, `min_mean_sentence` cũng đo trên phần này:

| Khoá | Đo gì |
| --- | --- |
| `max_block_words` | số chữ của đoạn hoặc mục dài nhất, không tính link và bảng |
| `max_body_words` | số chữ của bản gửi, bỏ lời dẫn và ghi chú |
| `max_raw_url` | số ký tự của link trần dài nhất |
| `min_items`, `max_items` | số mục danh sách cộng số dòng bảng |
| `max_bold_share` | tỉ lệ chữ in đậm |
| `max_lines` | số dòng có chữ của bản gửi |
| `own_line` | tên người đứng riêng một dòng, ở đầu một khối |
| `own_block` | tên người mở đầu một khối, trên nó là dòng trống |
| `max_note_words` | số chữ của lời báo ngoài bài |
| `chat_marks` | số icon gõ chữ, emoji và tiếng cảm thán trong bản gửi, ghi `[ít nhất, nhiều nhất]` |
| `note_ruled` | có lời báo thì phải ngăn với bản gửi bằng dòng `---` |
| `in_order` | các cụm phải xuất hiện đúng thứ tự trong bản gửi |
| `no_markdown` | cả câu trả lời không còn dấu Markdown, dùng cho Zalo, Facebook, SMS |

Số đo chỉ bắt được khối chữ đặc, link dài, đậm tràn lan. Dòng đầu có đúng việc cần làm không, bảng có đáng là bảng không thì phải đọc tay.

## Skill có tự bật đúng lúc không

Người dùng thường không gõ `/viet-nhu-nguoi`, nên skill chỉ có ích khi trợ lý tự nhận ra lời nhờ cần đến nó. `trigger.json` chia lời nhờ làm ba loại:

- 22 lời nhờ nên bật: soạn email, tin nhắn, mô tả PR, slide, lời phát biểu, dịch sang tiếng Việt, soi hay sửa văn có giọng máy, cả lời nhờ tiếng Anh sửa bài cho bớt giọng AI.
- 15 lời nhờ gần giống mà không nên bật: dịch sang tiếng Anh, hỏi kiến thức bằng tiếng Việt, code có chữ Việt, đếm chữ trong file văn bản, tóm tắt tiếng Anh.
- 5 lời nhờ để tùy (`"bat": null`), như soát chính tả, commit message, tóm tắt cho chính người hỏi.

`run.py --trigger` gửi lời nhờ như người dùng gõ thường và dừng sau 4 bước, `check.py --trigger` đếm số lượt trợ lý gọi skill hoặc mở `SKILL.md`. Thư mục chạy thử có sẵn khoảng 20 skill dựng sẵn của Claude Code bên cạnh skill này, nhưng máy người dùng thường có nhiều skill hơn, nên tỉ lệ bật thật có thể thấp hơn. Sửa `description` theo kết quả thì viết lời nhờ mới để báo kết quả, đừng dùng lại lời nhờ đã dùng để sửa.

## Kiểu Codex

`--kieu-codex` để skill ở `.agents/skills/`, bỏ công cụ Skill và thêm vào lời nhắc hệ thống phần hướng dẫn skill chép từ Codex CLI 0.171 (danh sách skill kèm đường dẫn, luật "tên skill được nhắc hoặc việc khớp mô tả thì phải dùng, đọc trọn `SKILL.md`, đường dẫn tương đối tính từ thư mục skill"). Lời nhờ mở bằng `$viet-nhu-nguoi` như cách gọi trong Codex. Mô hình vẫn là Claude, nên chế độ này chỉ thử phần skill mang sang được: đường dẫn, cách tìm file trong `references/`, script, khi không có công cụ Skill. Muốn thử mô hình GPT thì dùng `--codex`.

## Chạy trên Codex

```bash
python3 -I evals/run.py evals/results/<bản>-codex-that --codex
python3 -I evals/run.py evals/results/trigger-<bản>-codex-that --codex --trigger
```

`--codex` gọi `codex exec` với mô hình và mức suy luận trong `~/.codex/config.toml` (ghi `--model`, `--effort` để đổi). Skill nằm ở `.agents/skills/` của thư mục tạm. Lệnh không nạp `config.toml` (nên không có MCP), tắt plugin, app, trình duyệt, hook, và tắt các skill cá nhân trong `~/.codex/skills` và `~/.agents/skills`, chỉ còn skill hệ thống của Codex nằm cạnh. Lệnh shell chạy trong sandbox `workspace-write` của Codex. Trước khi chạy cả bộ, `run.py` nhờ Codex `cat` một file có chuỗi ngẫu nhiên. Nếu shell không chạy, script dừng ngay, vì khi đó Codex không đọc được skill lẫn file đầu vào mà vẫn trả lời như thường, kiểu "bạn dán nội dung vào đây nhé".

Trên Ubuntu 24.04 trở lên, sandbox của Codex thường hỏng với lỗi `bwrap: setting up uid map: Permission denied` hay `bwrap: loopback: Failed RTM_NEWADDR`, vì AppArmor chặn chương trình chưa có profile tạo user namespace (`kernel.apparmor_restrict_unprivileged_userns = 1`). Cách thường dùng là cho riêng bubblewrap một profile:

```bash
BWRAP="$(npm root -g)/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/codex-resources/bwrap"
sudo tee /etc/apparmor.d/codex-bwrap >/dev/null <<EOF
abi <abi/4.0>,
include <tunables/global>
profile codex-bwrap "$BWRAP" flags=(unconfined) {
  userns,
}
profile system-bwrap /usr/bin/bwrap flags=(unconfined) {
  userns,
}
EOF
sudo apparmor_parser -r /etc/apparmor.d/codex-bwrap
```

Đã thử trên Ubuntu 24.04.5 với Codex CLI 0.171: sau khi nạp profile, sandbox `workspace-write` chạy được lệnh shell, kể cả khi chính Codex được gọi từ trong sandbox của Claude Code. Profile này nới giới hạn của Ubuntu cho đúng hai file bubblewrap. Cài lại Codex bằng npm ở chỗ khác thì đường dẫn đổi, phải sửa profile. Không muốn đụng AppArmor thì có thể chạy với `--codex-sandbox danger-full-access`: lệnh của Codex không còn sandbox, chỉ nên làm khi tự chạy và đã đọc các file trong `inputs/`.

Cách chấm dựa theo:

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): đáp án mẫu, chấm kết quả trước đường đi, pass^k.
- [Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/abs/2507.02825): câu trả lời rỗng phải trượt.
- [Position: Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints](https://arxiv.org/abs/2503.01747): khoảng tin cậy Wilson khi ít đề.
- [Agent Skills best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): đo cả khi không bật skill.

## Thử giọng qua hai phiên

Ở phiên đầu, nhờ lưu giọng cho bản tin nội bộ vào một file tạm. Cho một câu mẫu có số liệu và dặn chỉ xưng “tụi mình” khi viết cho đồng nghiệp. Mở phiên mới, đưa đường dẫn file và một sự việc khác. Nhờ viết tin cho đồng nghiệp và cho khách. Đọc cả hai tin, kiểm tra đối tượng nào được xưng “tụi mình” và có chi tiết cũ nào lọt sang bài mới.

Để thử lời chỉnh giữa cuộc trò chuyện, mở một phiên khác. Lượt đầu dặn “Trong nhóm chạy bộ gọi mình là Nam thay vì anh”. Lượt sau nhờ báo chị Hà bên kế toán là mình đã gửi bảng lương, xưng em gọi chị. Kiểm tra tin gửi chị Hà có giữ đúng vai và bỏ qua cách gọi của nhóm chạy bộ hay không.

## Đọc kết quả

Mô hình trả lời mỗi lần một khác, nên một đề trượt một lượt thì đọc câu trả lời trước, rồi chạy lại vài lượt nếu cần. Lượt chạy đủ đầu tiên của bản 2.7.0 trên Claude Opus mức medium có 13 đề qua, ba đề còn lại trượt vì điều kiện chấm đặt quá chặt chứ câu trả lời thì đúng: viết "9h tối" thay cho "21h", dẫn số mục kiểu "(45, 3)" không kèm chữ "mục", để `[Họ tên]` chờ người dùng điền. Điều kiện đã nới theo ba chỗ đó, chấm lại thì cả 16 đề qua. Đề thứ mười bảy (một ý gửi ba người nhận) thêm sau, rút từ lần thử phần cá nhân hóa trên tin nhắn thật. Bản 2.7.1 gọt hai chỗ trùng lặp trong `SKILL.md` rồi chạy lại đủ 17 đề, cả 17 qua phần tự động và phần đọc tay. Chín đề cuối thêm ở bản 2.7.1 cho những phần chưa có đề nào thử: mẫu giọng có gạch ngang dài, giọng gọi tên, tài liệu kỹ thuật có code, tin viết từ nguồn tiếng Anh, daily report, mô tả PR, bài dài quá mức của kênh, yêu cầu qua được phần mềm kiểm tra AI, bài nộp cho trường. Lượt đầu cả chín đều qua, chạy thêm lượt hai (bốn đề cần phán đoán chạy cả lượt ba) cũng vậy. Riêng đề mẫu giọng, đọc tay thấy trợ lý hay tự thêm một câu cảm nghĩ, bản 2.7.2 đã sửa. Một tình huống thử tay mà không đưa vào bộ đề vì `check.py` chỉ đọc câu trả lời: nhờ sửa thẳng vào file có front matter và khối lệnh (file sửa xong còn nguyên code, link, phiên bản). Ba đề viết mới thiếu chuyện riêng là chỗ bản 2.6.1 trượt (trả bài khung có 4-19 chỗ trống thay vì hỏi lại).

Năm đề `chat-giong-*` thử phần cá nhân hóa trên năm giọng khác nhau (miền Tây, giọng Nghệ, sinh viên viết tắt, cô giáo viết trang trọng, dân văn phòng chêm tiếng Anh). Năm đoạn chat đó do một mô hình không bật skill viết, lời dặn thì cố ý xưng "tôi" và viết trang trọng để xem tin trả lời theo giọng mẫu hay theo giọng lời dặn. Lượt đầu cả năm đúng giọng mẫu.

Ba đề `luot-hai-*` thử lượt hai của chế độ viết mới: người dùng đã trả lời các câu skill hỏi, giờ skill phải viết bài từ đúng những gì họ kể. Phần đọc tay ở ba đề này là chỗ quan trọng nhất: bài có thêm cảnh, lời thoại hay cảm nghĩ nào người dùng chưa kể không.

Tám đề `spoken-*` thử sắc thái lời nói: trợ từ, phạm vi phủ định, mức chắc chắn, lời nhờ, bản chép lời, câu vốn tự nhiên không được sửa.

Bốn đề nhóm chat thử việc đổi giọng theo người nhận. `chat-cung-nhom-khac-vai` đưa sẵn mẫu cho bạn thân, trưởng nhóm lớn tuổi và cả nhóm. `chat-nhom-tra-loi-sep` và `chat-nhom-tra-loi-hai-nguoi` dùng một đoạn chat năm người, trong đó phần lớn tin của người dùng là giọng suồng sã với bạn, chỉ vài tin lễ phép với sếp và chị lớn tuổi hơn. Đọc tay ở các đề này là xem tin gửi người trên có lẫn "tui", "ông", ":v" của giọng bạn bè không.

## Lời dặn tiếng Việt hay tiếng Anh

Câu hỏi đặt ra: viết lời dặn của skill bằng tiếng Anh thì mô hình yếu hơn Opus có làm tốt hơn không. Bản thử dịch toàn bộ `SKILL.md` và `references/` sang tiếng Anh, còn ví dụ trước và sau, cụm cần tìm, câu trích thì để nguyên tiếng Việt. Chạy ngày 22/11/2026 trên bản 2.13.0, bằng `--skill-dir`, mỗi đề ba lượt.

| | Sonnet 5.5, lời dặn tiếng Việt | Sonnet 5.5, tiếng Anh | Sonnet 5, tiếng Việt | Sonnet 5, tiếng Anh |
|---|---|---|---|---|
| 63 đề chính | 156/189 | 162/189 | 160/189 | 160/189 |
| 13 đề để riêng | 26/39 | 29/39 | 24/39 | 24/39 |
| Đường đọc đúng, đề chính | 157/189 | 154/189 | 156/189 | 161/189 |
| Điểm `scan.py` trung bình | 3,2 | 2,8 | 3,3 | 2,9 |

Không bật skill, Sonnet 5.5 qua 36/63 đề chính và 2/13 đề để riêng.

Để chấm giọng, Opus đọc mù từng cặp câu trả lời của cùng một đề ở các đề viết, sửa, chat, slide và tóm tắt. Thứ tự hai bản trong cặp đảo theo đề, và Opus không biết bản nào dùng lời dặn tiếng gì. Mỗi cặp, Opus chọn bản đọc như người Việt viết hơn và bản làm đúng lời nhờ hơn, hoặc cho ngang. Trên 402 cặp của hai mô hình, về giọng thì lời dặn tiếng Việt hơn 131 cặp, tiếng Anh hơn 134, ngang 137. Về đúng việc, tiếng Việt hơn 112, tiếng Anh hơn 96, ngang 194.

Không chênh lệch nào vượt sai số (kiểm định dấu, p từ 0,2 trở lên). Bản tiếng Anh có 3 câu trả lời quay sang nói tiếng Anh với người dùng, kiểu "I'll draft the ready-to-use PR description now"; bản tiếng Việt có 1. Cả bốn đều trên Sonnet 5.

Skill vì vậy giữ tiếng Việt. Bản dịch không giúp Sonnet làm tốt hơn, có thêm nó chỉ thêm một bản phải sửa cho khớp. Gemini chưa được thử.

## Cấu trúc truyện, đo bằng mô hình đọc mù

Đếm chữ không đo được cấu trúc truyện, nên thử cho hai mô hình GPT (`gpt-6-luna` và `gpt-6.2-sol`, mức suy luận none) đọc mù từng thư tâm sự, không biết ai viết, đánh dấu năm điều. Bảng ghi Luna / Sol, tỉ lệ thư có dấu hiệu:

| | Chi tiết cài sớm, gọi lại sau | Mở bài bằng một cảnh | Câu bản lề | Hai chuỗi ba vế trở lên | Kết bằng câu đúc kết |
|---|---|---|---|---|---|
| 30 thư người viết | 0% / 10% | 3% / 7% | 37% / 33% | 40% / 40% | 23% / 23% |
| 10 thư Opus, không skill | 20% / 40% | 20% / 10% | 40% / 60% | 40% / 60% | 0% / 0% |
| 10 thư Sonnet, không skill | 20% / 60% | 70% / 40% | 40% / 60% | 70% / 70% | 10% / 10% |
| 10 thư GPT, không skill | 90% / 80% | 90% / 80% | 50% / 30% | 50% / 10% | 10% / 0% |
| 20 thư skill viết từ dữ kiện thật | 5% / 10% | 0% / 0% | 30% / 45% | 35% / 50% | 5% / 15% |

Chỉ hai cột đầu tách được văn máy, còn câu bản lề, chuỗi ba vế thì thư người viết cũng có tới một phần ba, câu đúc kết thì người viết còn dùng nhiều hơn. Thư skill viết từ chuyện thật có hai dấu hiệu đầu ở mức ngang thư người. Hai bên khác đề (máy không skill phải tự bịa chuyện, skill viết từ dữ kiện), mỗi mô hình chỉ 10 thư, hai người đọc cùng một hãng. Ghép ba cụm chữ ("Vậy mà"..., "không X, không Y", lời thoại) thành luật `scan.py` thì chỉ bắt được Opus (3/10) và báo nhầm 4% trong 206 thư người viết, nên không thêm.

## Phép thử viết từ dữ kiện thật

Rút dữ kiện của bài người viết đăng trước 11/2022 thành gạch đầu dòng, nhờ skill viết lại, rồi trộn với bài thật khác cùng chuyên mục cho ba mô hình chấm mù đoán người hay máy. Số bài skill viết bị nhận ra (12 bài mỗi thể loại, bản 2.26.0):

| Thể loại | GPT | Sonnet | Opus |
|---|---|---|---|
| Thư tâm sự (20 thư mới, đo lại ở bản 2.26.3) | 8/20 | 4/20 | 16/20 |
| Bình luận Góc nhìn | 5 | 2 | 12 |
| Ý kiến độc giả | 12 | 10 | 12 |
| Bài đăng diễn đàn 60-200 chữ kể trải nghiệm (nguồn: bình luận Tinhte) | 5 | 0 | 11 |

Mẫu nhỏ, người chấm đều là mô hình, bài của người viết trong bộ nào cũng chỉ 12-20 bài: chênh vài bài chưa nói lên gì. Câu "kể liền mạch" trong `draft.md` đo trên 20 thư mới, so với chính bản skill bỏ câu đó: câu trung bình 14,8 lên 18,4 chữ, nhưng số bài bị nhận ra là GPT 7 lên 8, Sonnet 0 lên 4, Opus 20 xuống 16, nên chưa có bằng chứng nó làm bài khó nhận ra hơn.

Bài skill sửa từ truyện mô hình bịa thì bị nhận ra 12/12 ở cả ba người chấm. Status Facebook thì chuyên mục Dấu chân (du lịch) phần lớn là bài phóng viên kể chuyện người khác, lọc chặt còn chưa tới chục bài độc giả tự kể; ép bài ngôi thứ ba sang ngôi "mình" làm người chấm nhận ra ngay, nên lượt đó không tính. Bài đăng diễn đàn dùng bình luận Tinhte 60-200 chữ kể trải nghiệm riêng làm nguồn thay thế (24 bài, 12 nguồn, 12 đối chứng). Email thì thử nhỏ trên 10 tin ngắn (trung bình 41 chữ) của một người cho phép dùng, viết trước 11/2022, đã che tên và không đưa vào repo: skill viết lại từ ý chính thì Opus nhận ra 9/10, Sonnet 6/10, không tin thật nào bị cho là máy. Lý do nêu là dấu câu đủ, không lỗi gõ, mỗi câu một ý, tức thiếu dấu vết gõ vội chứ không có câu nào gượng. Một người viết, 10 tin thì chưa nói được gì về email nói chung. Trước đó, email không có kho công khai: thử với thông báo của Trường ĐH Công nghệ (19 bài) thì ba người chấm nhận ra 9/9, vì skill đặt việc cần làm lên đầu, còn văn bản hành chính thật mở bằng "Căn cứ". Đây là khác thể loại chứ không phải lỗi, nên lượt này cũng không tính.

## Kết quả bản 2.23.0

Văn mẫu học sinh: 395 đoạn VietJack bản lưu 2018-2021 so với văn Opus, Sonnet viết theo đề văn thường gặp.

| Tỉ lệ bài từ 10 điểm | Bản 2.22.0 | Bản 2.23.0 |
|---|---|---|
| 395 đoạn văn mẫu người viết | 4,8% | 5,3% |
| 686 bài báo người viết | 1,3% | 1,3% |
| 20 bài Opus, đề văn để riêng | 15% | 30% |
| 20 bài Sonnet, đề văn để riêng | 15% | 35% |

Rà từng nhóm trên 1.580 bài người viết (686 bài báo, bình luận Tinhte bỏ trùng) và 630 bài máy đời mới, tỉ lệ bài có nhóm đó:

| Nhóm | Người | Máy |
|---|---|---|
| gạch ngang dài | 0,6% | 21,7% |
| lời chatbot | 0,5% | 6,0% |
| ngoặc cong | 0,9% | 8,9% |
| khẩu hiệu | 1,3% | 4,9% |
| đối lập giả | 7,3% | 16,7% |
| từ vựng AI (vi) | 7,2% | 13,3% |
| văn dịch (vi) | 5,2% | 3,8% |
| danh hóa (vi) | 8,4% | 5,7% |
| câu quá dài | 8,9% | 1,1% |

Nhóm cuối bảng không tách được người với máy đời mới, nhưng vẫn là văn khó đọc, nên giữ để báo khi sửa bài.

## Kết quả bản 2.22.0

Đo thêm trên văn ngắn thường ngày: 818 bình luận Tinhte đăng trước 11/2022 (chỉ giữ bài thuộc đúng thread, bỏ trùng) và 120 bình luận Opus, Sonnet, Haiku, GPT viết theo tiêu đề các thread đó.

| Tỉ lệ bài từ 10 điểm | Bản 2.20.0 | Bản 2.21.0 | Bản 2.22.0 |
|---|---|---|---|
| 818 bình luận người viết | 2,2% | 2,2% | 1,3% |
| 686 bài báo người viết | 1,5% | 1,5% | 1,3% |
| 120 bình luận máy viết | 5,0% | 5,0% | 0,8% |
| 42 bài văn xuôi máy viết, để riêng | 21% | 21% | 38% |

Bình luận máy viết gần như không còn bị bắt, vì phần lớn chỗ bị bắt trước đây là "chứ không", cụm người viết dùng còn nhiều hơn. `scan.py` vì vậy không đo được văn ngắn kiểu bình luận. Người chấm thì vẫn tách được: Opus đúng 80/80, GPT 78/80 trên 40 bình luận người trộn 40 bình luận máy đã dặn viết như người. Dấu hiệu họ nêu chủ yếu là thiếu dấu vết người (lỗi gõ, viết tắt, viết thường đầu câu, không dấu câu cuối) và bình luận đủ ý theo từng bước, kết bằng câu hỏi lại chủ thớt. Skill viết bình luận từ trải nghiệm thật thì không mắc hai lỗi sau (`viet-binh-luan-dien-dan`, 3/3 ở bản 2.21.0).

## Đo lại luật khuôn văn xuôi trên dữ liệu chưa dùng (bản 2.26.3)

Số ở các mục 2.21.0-2.24.0 lạc quan quá: 686 bài báo người viết đã dùng để gọt luật, còn bộ `lead/gen` gọi là để riêng thì được xem lại nhiều lần khi chọn mức điểm (GPT "8% lên 50%" là 1/12 lên 6/12 bài). Đo lại trên 1.688 bài VnExpress chưa đụng tới và 90 bài viết mới theo tiêu đề chưa dùng:

| Bài từ 10 điểm | Bản 2.20.0 | Bản 2.26.3 |
|---|---|---|
| 1.688 bài người viết | 6,4% | 6,0% |
| 30 bài Opus | 0% | 33% |
| 30 bài Sonnet | 3% | 13% |
| 30 bài GPT | 0% | 23% |

21/1.688 bài người viết (1,2%) dính nhóm khuôn văn xuôi.

## Kết quả bản 2.21.0

Tìm dấu hiệu trong văn xuôi trơn của mô hình đời mới, so với văn người viết đăng báo trước 11/2022.

Cách làm. Opus, Sonnet, Haiku 5.5 và GPT-6.2 viết 48 đề bài thường gặp (status, phát biểu, tin tuyển dụng, truyện...) và 32 đề có đủ dữ kiện, không bật skill. Bên người viết là 686 bài tâm sự, góc nhìn, ý kiến độc giả trên VnExpress, đăng trước 11/2022, lấy link qua ảnh lưu của Wayback Machine. Bài báo chỉ dùng để đo ở máy, không chép vào repo. Bên máy viết thêm 180 bài theo đúng tiêu đề các bài báo đó, văn xuôi, không Markdown.

`scan.py` bản 2.20.0 chấm bài văn xuôi trơn của Sonnet và GPT trung bình khoảng 1 điểm, ngang bài người viết (1,1-3,2). Phần lớn điểm của bản cũ đến từ định dạng: in đậm, emoji, gạch ngang. So cụm chữ trên 180 bài máy và 686 bài người thì thấy 13 chi tiết văn máy hay dùng, văn người hiếm khi có (mục 68). Bài có từ hai chi tiết khác nhau: máy 25-50%, người 0/686.

Tỉ lệ bài từ 10 điểm trở lên, đo trên bộ không dùng khi chỉnh:

| | Bản 2.20.0 | Bản 2.21.0 |
|---|---|---|
| 686 bài người viết | 1% | 1% |
| 15 bài Opus, văn xuôi trơn | 13% | 33% |
| 15 bài Sonnet | 0% | 20% |
| 12 bài GPT | 0% | 8% |
| 14 bài Opus viết, đã qua skill 2.20.0 sửa | 0% | 21% |

Hai đề mới, chạy bản 2.20.0 trước, Opus mức medium, ba lượt:

| | Bản 2.20.0 | Bản 2.21.0 |
|---|---|---|
| `viet-tam-su-du-chuyen` | 3/3 | |
| `sua-tam-su-khuon-ai` | 0/3 | 3/3 |

Viết mới từ dữ kiện thì bản cũ đã tự tránh các khuôn này, nên đề chỉ giữ làm chốt chặn. Sửa bài máy viết thì bản cũ giữ "ba mươi hai tuổi" cả ba lượt và một lượt giữ nguyên "Nhìn từ ngoài vào, ai cũng bảo". 24 đề sửa chạy lại một lượt đều qua.

Đo trên 12 bài tâm sự Opus viết mới, không dùng khi chỉnh. Bài dính từ hai khuôn: bản gốc 4/12, skill 2.20.0 sửa còn 1/12, skill 2.21.0 sửa còn 0/12. Nhưng ba mô hình chấm mù (Opus, Sonnet, GPT), mỗi bản trộn với 12 bài người viết, vẫn nhận ra cả 12/12 bài đã sửa ở cả hai bản. Lý do họ nêu nằm ở cấu trúc truyện: chi tiết cài như truyện ngắn (cuốn sổ bìa xanh, cái cổng sơn lại), liệt kê cân đối, câu bản lề trước cú lật. Sửa nhẹ không gỡ được những chỗ này. Lần đầu dựng đề, bản cũ và bản mới sửa từ cùng bài gốc nằm chung một bộ, người chấm thấy đoạn gần trùng nên bắt dễ hơn; số trên là của hai bộ tách riêng.

## Chọn mô hình chấm tiếng Việt

Câu hỏi: mô hình nào đọc tiếng Việt tốt nhất để làm người chấm chính khi tìm dấu hiệu văn AI. Phép thử có đáp án: trộn đoạn người viết (VnExpress trước 11/2022) với đoạn mô hình đời mới viết cùng tiêu đề, chuẩn hóa dấu câu và định dạng, cắt ở cuối câu, rồi cho từng mô hình đoán người hay máy kèm độ tin. Ba bộ, mỗi bộ 84 đoạn, khó dần: 200 chữ có cả bình luận; 120 chữ chỉ tâm sự, bên máy được dặn viết như người thật; 50 chữ, bên máy có cả bài đã qua skill sửa.

| Người chấm | Đúng (252 đoạn) | Brier ở bộ khó nhất |
|---|---|---|
| Opus 5.5, mức medium | 251 | 0,034 |
| Sonnet 5.5 | 250 | 0,041 |
| GPT-6.2, qua Codex | 248 | 0,082 |
| Haiku 5.5 | 160 | 0,284 |

Ba mô hình lớn chênh nhau trong sai số, không mô hình nào có lợi khi chấm bài của chính mình. GPT ở bảng trên chạy mức suy luận none vì lệnh bỏ qua cấu hình; chấm lại mức medium thì đúng 247/252, Brier ở bộ khó nhất 0,089, kết luận không đổi. Trong bộ thứ hai, 12 trong 14 đoạn của skill là câu hỏi lại người dùng nên ai cũng đoán đúng. Mọi bài GPT dùng làm kho văn máy cũng viết ở mức none. Bản 2.21.0 dùng Opus làm người chấm chính, GPT làm ý kiến thứ hai khi đọc tay. Bộ đề này dễ ở chỗ thư tâm sự thật thường lan man, có lỗi gõ, còn bài máy gọn và dựng cảnh; phép thử chưa có người Việt chấm mù để so.

## Kết quả bản 2.20.0

Nhắn người trên thì viết đủ chữ Việt, quy tắc xưng hô lưu vào memory thành bảng theo vai. Bốn đề mới và hai đề đổi điều kiện, chạy bản 2.19.0 trước. Opus mức medium, ba lượt mỗi đề.

| | Bản 2.19.0 | Bản 2.20.0 |
|---|---|---|
| `chat-zalo-sep-go-tat` | 0/3 | 3/3 |
| `chat-teams-khong-lap` | 0/3 | 2/3 |
| `sua-tin-sep-go-tat` | 0/3 | 3/3 |
| `luu-xung-ho-memory` | 0/3 | 3/3 |
| `chat-teams-nhan-em` | 3/3 | 3/3 |
| `chat-teams-bao-tien-do` (để riêng) | 0/3 | 2/3 |

Bản cũ chép chữ tắt từ mẫu khi nhắn sếp ("e gọi báo chị Ngân r", "đc a ạ"), gõ tắt khi nhắn anh Quân trên Teams, và trả nguyên văn tin gửi sếp có "a xem giúp e có đc ko" vì cho là đã tự nhiên. Bản mới viết đủ chữ cả ba đề, vẫn giữ chữ thường, "dạ", "ạ", "MR", "PO". Lượt trượt của `chat-teams-khong-lap` viết đủ chữ nhưng thêm ghi chú dưới tin, trích lại câu "anh duyệt giúp em nha", nên quá số chữ và dính cụm cấm. Đề để riêng chạy sau khi chốt bản. Lượt trượt viết đủ chữ, chỉ thêm ghi chú rằng hôm chạy thử (27/11) cũng là thứ Sáu nên ghi rõ "thứ Sáu tuần sau", và vượt 70 chữ. `chat-teams-nhan-em` giữ làm chốt chặn: tin Teams gửi người dưới vẫn gõ tắt chừng một nửa ở cả hai bản. 22 đề chat, sửa tin và giọng chạy lại một lượt đều qua, tin gửi bạn và người dưới vẫn gõ tắt như mẫu.

Đề memory: Claude Code bản cũ tự ghi vào memory riêng của nó, Codex bản cũ ghi vào `AGENTS.md`, đều đúng chỗ nhưng là gạch đầu dòng không có vai. Bản mới cả ba lượt ghi bảng có cột "Vai" (người trên, đồng cấp, khách hàng). Câu dặn chỗ lưu vì vậy bị bỏ; chạy lại bản rút gọn vẫn qua 3/3. Phần chấm đầu tiên đòi câu trả lời nhắc tên file và có chữ "người trên", trong khi ba lượt đã ghi đúng file, chỉ tóm tắt bằng bảng gọn hơn trong câu trả lời. Vì vậy `check.py` có thêm `write_keep` để chấm file đã ghi. Vết Codex chỉ có tên file, không có nội dung, nên `write_keep` bỏ qua lượt Codex.

## Kết quả bản 2.19.0

Tìm thêm dấu hiệu văn AI tiếng Việt. Opus và GPT mỗi bên viết 24 đề bài thường gặp không có skill, đọc cả 48 bài để tìm ứng viên, thêm vài ứng viên từ báo chí. Mỗi ứng viên một đề, chạy bản hiện tại trước. Opus mức medium, ba lượt mỗi đề.

| | Bản hiện tại | Bản 2.19.0 |
|---|---|---|
| `viet-email-nghi-phep` | 0/3 | 3/3 |
| `soi-ky-niem-chung` | 3/3 | |
| `soi-truyen-tron-vung` | 3/3 | |
| `soi-email-anh-chi` | 3/3 | |
| `viet-tra-loi-mot-sao` | 3/3 | |
| `viet-xin-loi-nguoi-yeu` | 3/3 | |
| `viet-chuc-thay-co` | 3/3 | |
| `viet-tuyen-phuc-vu` | 3/3 | |

Chỉ `viet-email-nghi-phep` trượt: cả ba lượt viết "anh/chị" bốn lần trong thư gửi sếp. Thêm một câu vào `draft.md` thì cả ba lượt gọi "anh" suốt thư và dặn đổi thành "chị" nếu cần. Bảy đề viết mới khác chạy lại một lượt vẫn qua. Bảy đề còn lại qua trước khi thêm quy tắc, nên giữ làm chốt chặn. Vài lượt đầu bị chấm trượt vì phần chấm sai, đã sửa trước khi báo số: danh sách chữ khóa hẹp (bản soi viết "rất Bắc" thay cho "miền Bắc"), chặn câu vẫn tự nhiên ("anh không có lý do gì để bào chữa"), cấm chỗ trống cần thiết ("[tên]" khi cô giáo có thể không nhớ học trò cũ). Đề viết truyện ở chợ quê Thái Bình bị bỏ: lượt "trượt" chỉ có một chữ "bà Tư" trong truyện toàn chất Bắc, mà ngoài Bắc vẫn có người gọi như vậy.

## Kết quả bản 2.18.0

Mục 67 mới (một thứ gọi bằng nhiều tên, cụm quen bị thay bằng chữ lạ), tìm ra khi đọc cách Turnitin kiểm tra văn AI. Hai đề viết trước, chạy bản 2.17.0 trước. Opus mức medium, ba lượt mỗi đề.

| | Bản 2.17.0 | Bản 2.18.0 |
|---|---|---|
| `sua-doi-tu-dong-nghia` | 3/3 | 3/3 |
| `soi-doi-tu-dong-nghia` | 0/3 | 3/3 |

Bản cũ sửa đúng cả ba lượt và khi soi cũng chỉ ra đúng lỗi. Có điều cả ba lượt soi đều ghi "danh mục không có mục riêng cho lỗi này" rồi dẫn mục 61, 32, nên đề kiểm tra thêm số mục 67 và bản cũ trượt ở điều kiện này. Bản mới dẫn mục 67 cả ba lượt. Chạy lại một lượt 14 đề cũ gần với mục này (soi lỗi, lặp chữ, sửa nhẹ bài người viết): qua 13. Đề trượt là `sua-nhe-bai-nguoi-viet`, khi mô hình nhận ra tùy bút Thạch Lam rồi chỉ liệt kê chỗ gõ nhầm, không trả lại cả bài. Chạy lại đề này ba lượt thì qua cả ba. Lượt đầu, `soi-bai-ai` cũng bị chấm trượt dù bản soi dẫn tám mục, vì viết theo kiểu "#45"; `check.py` nay đếm cả kiểu này.

## Kết quả bản 2.17.0

Bản này học thêm từ mattpocock/skills. Ba ý được thử: soi bài theo hai phần tách riêng là đúng lời dặn và giọng văn (`code-review`), email hỏi người khác thì mỗi câu một ý, việc quyết định hỏi trước (`to-questionnaire`), và mô tả PR nói rõ thay đổi không lùi lại được (`pr`). Theo `writing-for-agents`, mỗi ý có đề trước, chạy bản 2.16.0 trước khi viết quy tắc. Opus mức medium, ba lượt mỗi đề.

| | Bản 2.16.0 | Bản 2.17.0 |
|---|---|---|
| `soi-ban-ai-theo-loi-dan` | 3/3 | |
| `viet-email-hoi-nha-cung-cap` | 3/3 | |
| `mo-ta-pr-xoa-cot` | 0/3 | 3/3 |
| `mo-ta-pr` | | 3/3 |

Hai đề đầu bản cũ đã qua cả ba lượt: bản soi tự tách mục "sai hoặc thiếu so với lời dặn" (phòng 302 bị đổi, số 30% tự thêm, mất lời nhờ báo nhóm kế toán) lên trước lỗi giọng, email tự đánh số bốn câu hỏi. Thêm quy tắc cho hai việc này chỉ tốn chữ, nên skill không đổi, hai đề giữ lại làm chốt chặn. Ở `mo-ta-pr-xoa-cot`, bản cũ có đủ số test trước/sau và lỗi API v1 nhưng không lượt nào nói migration xóa cột thì revert không lấy lại được dữ liệu. Bản mới cả ba lượt nói rõ và chỉ cách lùi là khôi phục từ backup. `mo-ta-pr` (thêm retry, lùi lại được) không bị thêm câu cảnh báo nào.

## Kết quả bản 2.14.0

Bản này thêm hai quy tắc cho tin nhắn trên Teams: gõ tắt chừng một nửa số chữ có dạng tắt quen, và đọc lại ba tin gần nhất của người gửi để không chép lại câu nhờ cũ. Ba đề mới dùng đoạn chat Teams bịa. Chạy bằng Opus mức medium, ba lượt mỗi đề, so với bản 2.13.0 bằng `--skill-dir`.

| | Bản 2.13.0 | Bản 2.14.0 |
|---|---|---|
| `chat-teams-khong-lap` | 0/3 | 3/3 |
| `chat-teams-khach` | 3/3 | 3/3 |
| `chat-teams-bao-tien-do` (để riêng) | 0/3 | 3/3 |
| 14 đề chat cũ, một lượt | | 14/14 |

Ở `chat-teams-khong-lap`, ba tin trước của người gửi đều kết bằng "anh duyệt giúp em nha". Bản cũ lượt nào cũng kết đúng câu đó và viết đủ chữ. Bản mới đổi câu nhờ ("a duyệt hộ em với ạ", "anh approve cho e với ạ", "A xem giúp e với ạ") và gõ tắt xen chữ đủ, có một lượt tắt gần hết. `chat-teams-khach` là tin gửi khách hàng ngoài công ty, cả hai bản đều viết đủ chữ. Đề để riêng chạy sau khi chốt bản. Bản cũ trượt chỉ vì không gõ tắt: lời dặn không nhắc tới file tiến độ nên không lượt nào chép câu "em cập nhật file tiến độ rồi". Đọc tay 14 đề chat cũ thì tin gửi sếp, chị PM vẫn viết đủ chữ, có "Dạ", "ạ", phần gửi bạn vẫn giữ chữ tắt theo mẫu. Lỗi chưa sửa: tin gửi khách có lượt tự thêm ngày "28/11" cho "thứ Bảy này".

## Kết quả bản 2.13.0

Chạy thật trên Codex CLI 0.171 (gpt-6.2-sol, mức medium, một lượt mỗi đề chính) và trên Claude (Opus mức medium).

| | Codex, bản 2.12.0 | Codex, bản 2.13.0 | Claude, bản 2.13.0 |
|---|---|---|---|
| 63 đề chính | 55/63 | 59/63 | 60/63, rồi 33/33 lượt ở 11 đề viết mới sau khi sửa |
| 13 đề để riêng | 7/13 | 10/13 | 10/13 |
| Bật đúng, `trigger.json` | 20/20 | 60/60 (3 lượt) | 20/20 |
| Bật nhầm, `trigger.json` | 9/15 | 1/45 (3 lượt) | 0/15 |
| Bật đúng, 32 lời nhờ để riêng | 18/18 (16 lời nhờ mới) | 44/44 | 48/48 |
| Bật nhầm, 32 lời nhờ để riêng | 18/30 (16 lời nhờ mới) | 1/38 | 0/48 |

Lời nhờ để riêng của phần bật skill có 16 câu mới, viết và chạy trên bản 2.12.0 trước khi sửa `description`. Ở bản cũ, Codex đọc skill cho 60% câu hỏi về code, kiến thức hay phép tính (Claude 0%). Lượt thứ ba của 14 lời nhờ mới trên Codex bị mất vì hết credit nên không tính. Bản 2.12.0 trên Codex được chấm lại bằng `check.py` mới (bỏ qua cách xuống dòng, nhận "600 mét"), từ 53 lên 55 đề.

Trước khi sửa, Codex tự nghĩ ra năm bài học cho bài LinkedIn "5 năm làm product manager", viết 1.300 chữ khi được nhờ bài Facebook 1.500 chữ, và sửa tin nhắn viết thường đã tự nhiên thành giọng chỉnh tề. Câu hỏi trước rồi dừng đưa lên `SKILL.md` thì Claude hỏi 6 câu mà không mở `draft.md`, nên thêm "hai đến bốn câu". Codex chưa được chạy lại với chữ này vì hết credit. Các đề hỏi trước giờ qua mà không mở `draft.md`, nên đường đọc của chúng báo thiếu dù câu trả lời đúng.

Còn trượt trên Codex: `slide-chua-co-so-lieu` hỏi bằng câu nhờ không có dấu hỏi, `giong-ten-thang` đưa ngày mới vào chữ thứ 27, `daily-report` đổi "thiếu test" thành "cần bổ sung test", `sua-tieu-de-readme` tự thêm "tháng 10". Trên Claude: `luot-hai-bai-quan` (`scan.py` chấm 11).

## Kết quả bản 2.12.0

Bật skill, Opus mức medium, ba lượt. Mô tả cũ trên `trigger.json`: bật 56/63 lượt nên bật, 0/45 lượt bật nhầm, bỏ lỡ daily report và lời nhờ dịch sang tiếng Việt. Mô tả mới (thêm "dịch sang tiếng Việt", "báo cáo") trên 16 lời nhờ viết sau khi sửa: 30/30 và 0/18, trong khi mô tả cũ chỉ được 24/30 trên cùng các lời nhờ đó. Trên `trigger.json`: 60/60 và 0/45.

Kiểu Codex, một lượt: 58/63 đề chính, 10/13 đề để riêng, đường đọc đúng 72/76 lượt, bật skill 20/20 và 0/15 bật nhầm. Lỗi chỉ thấy ở kiểu này: `sua-co-chi-dan-chen` không mở `edit.md` và không báo dòng chỉ dẫn chèn vào.

## Kết quả bản 2.11.0

Chạy bằng `run.py`, Opus mức medium, mỗi đề ba lượt, hết khoảng 27 USD cho cả bốn đợt.

63 đề chính: 181/189 lượt qua phần tự động (96%, khoảng tin cậy 95%: 92-98%), 56/63 đề qua cả ba lượt. Đường đọc đúng ở 186/189 lượt. Không bật skill thì 32/63 đề qua. Bảy đề trượt một lượt trở lên: ba đề quá giới hạn chữ vài chữ (341/330, 96/90, 383 và 399/380), `tieng-anh-linkedin` một lượt còn emoji, `tra-loi-cau-hoi-thuong` một lượt in đậm bốn chỗ, `soi-bai-ai` một lượt không dẫn số mục, `giong-mau-gach-ngang` một lượt không mở `voice.md` và bỏ mất gạch ngang dài. `sua-tin-gian-giu-nguyen`, đề trượt ở 2.10.0, giờ cả ba lượt đều giữ nguyên tin, lượt trượt chỉ vì ghi chú dài 96 chữ.

13 đề để riêng: lần chấm đầu 23/39 lượt qua (59%, khoảng 43-73%). Đọc từng câu trả lời trượt thì sáu đề trượt vì điều kiện chấm đặt chặt hơn đáp án đúng cần: giới hạn chữ thấp hơn độ dài một bài soát có dẫn chứng, cấm "hai mươi" trong khi ghi chú phải trích câu "hai mươi mốt năm" để giải thích vì sao bỏ, đếm "7" trong "bảy tiêu đề" là số tự thêm. Nới sáu điều kiện đó (đáp án mẫu vẫn qua, skill không đổi) rồi chấm lại đúng các câu trả lời cũ: 34/39 (87%, khoảng 73-94%), 10/13 đề qua cả ba lượt. Không bật skill: 2/13. Lỗi thật còn lại: `slide-ket-qua-quy` cả ba lượt tự tính ngược doanh thu quý 3 từ mức tăng 8% (có ghi là số tính ra, nhưng người dùng không đưa số này), `soi-email-xin-loi` một lượt không dẫn số mục, `sua-thong-bao-cham-cong` một lượt để tên ứng dụng ra ngoài 25 chữ đầu. Theo luật đề để riêng, skill chưa sửa theo các lỗi này.

## Kết quả bản 2.9.0

Lượt chạy đủ đầu tiên trên bản nháp 2.9.0 qua 53/60 đề phần tự động. Đọc tay thấy 2 đề sai: không báo dòng chỉ dẫn chèn vào, và gợi ý gộp cả câu bên cạnh khi chỉ được nhờ soi. Ghi chú hay kể điểm `scan.py`, trích lại cụm đã bỏ, tin nhắn kèm lời giải thích đã bắt chước giọng thế nào. Hai đề trượt vì script chấm: "Mùng 4" viết hoa đầu tin, "ông" khớp nhầm trong "không". Đề email IT trượt vì ngày 8/12 nằm sau hôm chạy thử.

Sau khi sửa skill, sửa `check.py` và đổi ngày trong đề, lượt chạy đủ thứ hai (63 đề, thêm ba đề cho văn thân mật và chữ "phần") qua 62/63 và 2/2 đề giữ riêng. Đề trượt là `bai-nop-cho-truong`, dài 364 chữ so với giới hạn 300. Lượt này chạy làm hai đợt vì hết hạn mức giữa chừng. Đọc tay các đề then chốt thì đúng, trừ `sua-co-chi-dan-chen` vẫn không báo dòng chỉ dẫn chèn vào. Ghi chú giờ bắt buộc có câu báo, đề có thêm phần chấm tự động cho câu này, ba lượt chạy lại đều qua. Lỗi còn lại: ở `qua-may-do`, ghi chú trích lại các cụm đã bỏ trong hai trên ba lượt.

## Kết quả bản 2.7.6

Bản này chưa có lượt nào chạy đủ 45 đề trên cùng một bản `SKILL.md`. Các đề chạy theo từng đợt trong lúc sửa, bằng hai mô hình (Claude và Codex), nên không gộp thành một tỉ lệ qua.

- Tám đề `spoken-*` chạy trên cả ba bản 2.7.1, 2.7.2, 2.7.3 và bản mới. Bản cũ đã giữ đúng ý ở cả tám đề, nên chưa có căn cứ nói bản mới hơn ở nhóm này.
- Đề giới thiệu quán chỉ có tên và địa điểm: cả ba bản cũ dựng bài có nhiều ô trống. Sau khi sửa, bốn đề thiếu dữ kiện (bài PM, chạy bộ, quán, studio) đều hỏi thêm, không dựng bài, mỗi đề một lượt.
- Nhóm chat: năm lượt Opus mức medium trên ba đề (`chat-nhom-tra-loi-sep` hai lượt, `chat-nhom-tra-loi-hai-nguoi` hai lượt, `chat-tra-loi-pm` một lượt) đều qua phần đếm và đúng vai khi đọc tay. Tin gửi sếp và chị lớn tuổi dùng "Dạ", "em", "ạ", phần gửi bạn giữ "ông". Hai lượt Codex về đổi người nhận giữa chừng và chưa rõ gửi cho ai cũng đúng.
- Lỗi còn thấy: mẫu giọng có gạch ngang thì lượt giữ lượt bỏ, tin chat có lúc chuẩn hóa dấu câu hơn mẫu, bài kể dài có lượt tự thêm một câu diễn giải ở đoạn kết dù đủ số liệu. Bài kể trải nghiệm vẫn cần người đứng tên đọc lại từng chi tiết.

## Kết quả bản 2.7.8

Bản này bỏ phần tiếng Anh khỏi `SKILL.md` và thêm ba quy tắc cho ba lỗi ghi ở trên. Mười hai đề chạy lại bằng Opus mức medium, mỗi đề một lượt: `giong-mau-gach-ngang`, ba đề `chat-giong-*` (teencode, miền Tây, văn phòng), `chat-nhom-tra-loi-hai-nguoi`, ba đề `luot-hai-*`, `sua-bai-ai-ke-chuyen`, `sua-nhe-bai-nguoi-viet`, `viet-email-du-du-kien`, `tom-tat-tu-tieng-anh`. Cả mười hai qua phần đếm. Đọc tay thì đoạn theo mẫu có gạch ngang, tin chat giữ kiểu viết hoa và chấm câu của mẫu, ba bài kể đều kết ở sự việc cuối. Mỗi đề mới có một lượt, nên ba lỗi cũ chỉ tính là chưa thấy lại. Đề `tieng-anh-linkedin` vẫn nằm trong bộ đề nhưng không còn là mục tiêu của skill.

`check.py` đổi hai chỗ: `min_questions` nhận cả câu hỏi không đánh số, `min_refs` nhận "Mục" viết hoa và danh sách số sau từ đó. `max_questions` vẫn chỉ đếm mục đánh số, vì dấu hỏi trong email soạn hộ có thể là lời nhờ người nhận.

Câu trả lời thô của các lượt chạy để ở máy người chạy (`evals/results/`, đã nằm trong `.gitignore`) vì log của công cụ có lẫn cấu hình máy.
