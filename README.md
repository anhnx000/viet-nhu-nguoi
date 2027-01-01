# Viết như người · Vietnamese Humanizer

Skill cho Claude Code, Codex, Cursor: nhờ AI viết tiếng Việt mà đọc lên vẫn ra giọng mình. Bỏ câu sáo, xưng hô đúng vai, số liệu đưa sao để vậy. Bộ Vietnamese Humanizer Benchmark đi kèm nay có 257 đề. Xem [kết quả các đợt thử trước với Opus, Sonnet và Haiku 5.5](#vietnamese-humanizer-benchmark). Miễn phí, mã nguồn mở theo MIT, bản chép lại giữ nguyên dòng ghi nguồn, [xem mục Giấy phép](#giấy-phép).

[![test](https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/actions/workflows/test.yml/badge.svg)](https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**Tiếng Việt** · [English](README.en.md)

![Trước: email AI viết được 84/100, bộ kiểm tra bắt 17 chỗ trong 110 chữ. Sau: bản viết lại giọng người được 0/100, có thêm chi tiết bạn đưa thì viết cụ thể hơn.](assets/banner.png)

## Cài đặt

Mở Claude Code, Codex, Cursor, Gemini CLI hay OpenCode trên máy tính (bản web của Claude, ChatGPT không cài được), rồi dán câu này vào ô chat.

> Cài giúp tôi skill viet-nhu-nguoi từ https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer

Trợ lý xin phép thì bấm đồng ý, chưa tới một phút là xong. Mở cuộc trò chuyện mới rồi thử.

> Viết như người: soạn email xin sếp lùi hạn nộp báo cáo 3 ngày, xưng em

Cập nhật hay gỡ cũng nhờ trợ lý y như vậy. Cài lỗi thì chụp màn hình rồi [mở issue](https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/issues).

<details>
<summary>Cài bằng plugin, git hoặc npx</summary>

Trong Claude Code:

```text
/plugin marketplace add anhnx000/viet-nhu-nguoi-vietnamese-humanizer
/plugin install viet-nhu-nguoi@viet-nhu-nguoi
```

Hoặc clone về. Script mặc định tạo symlink vào `~/.claude/skills/`, sau này `git pull` là có bản mới:

```bash
git clone https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer.git && cd viet-nhu-nguoi-vietnamese-humanizer
bash install.sh                   # symlink
bash install.sh --copy            # chép file
bash install.sh --copy --update   # thay bản đã chép
```

Ai clone trước ngày 16/11/2026 thì `git pull` sẽ báo lỗi, vì lịch sử repo đã gộp lại. Chạy một lần `git fetch origin && git reset --hard origin/main`, lệnh này bỏ các chỗ đã sửa tay trong thư mục đó.

Cursor, Codex, Gemini CLI, OpenCode thì dùng [skills](https://github.com/vercel-labs/skills): `npx skills add anhnx000/viet-nhu-nguoi-vietnamese-humanizer -g` (thêm `-a '*' -y` để khỏi bị hỏi).

</details>

<details>
<summary>Hướng dẫn cho trợ lý AI cài hộ</summary>

Người nhờ không rành kỹ thuật, tự làm hết, chỉ xin phép khi chạy lệnh. Thử lần lượt, được thì dừng:

1. Có `npx`: `npx skills add anhnx000/viet-nhu-nguoi-vietnamese-humanizer -g -y`.
2. Có `git` và `bash`: `git clone https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer.git ~/viet-nhu-nguoi && bash ~/viet-nhu-nguoi/install.sh --copy`.
3. Không có: tải `https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/archive/refs/heads/main.zip`, chép `skills/viet-nhu-nguoi` vào thư mục skill của agent (Claude Code: `~/.claude/skills/`, Windows: `%USERPROFILE%\.claude\skills\`).

Xong thì kiểm tra có `SKILL.md` trong thư mục đích, báo đường dẫn, nhắc mở cuộc trò chuyện mới. Cập nhật: cài lại đúng cách cũ (cách 2 thì `git pull` rồi `install.sh --copy --update`). Gỡ: xóa thư mục `viet-nhu-nguoi`.

</details>

## Cách dùng

Cứ nói như nhờ đồng nghiệp. Cùng một đoạn, “sửa để mình gửi” sẽ trả bản dùng ngay, còn “chỉ soi giúp” sẽ chỉ ra câu gượng và dẫn số mục. Skill tự chọn hướng dẫn theo lời nhờ.

| Gõ thế này | Skill làm gì |
| --- | --- |
| "Làm slide báo cáo tiến độ tuần này để sếp duyệt" | Hỏi ai xem, cần họ quyết gì, rồi mới dựng slide. Tiêu đề nào cũng là một câu kết luận |
| "Sửa file bao-cao-q3.pptx cho bớt giọng AI" | Sửa tiêu đề, gạch đầu dòng, ghi chú thuyết trình ngay trong file |
| "Viết email xin sếp lùi deadline 3 ngày, xưng em" | Email ngắn, nói việc trước, giữ "em"/"anh" từ đầu tới cuối |
| "Viết tin Teams báo sếp tình trạng 6 ticket" kèm link | Việc cần sếp làm nằm dòng đầu, mỗi ticket một dòng, link có tên ngắn, in đậm vài chữ |
| "Viết bài Facebook về dự án của mình" | Hỏi một hai chuyện có thật rồi mới viết, không bịa |
| "Rep giúp tin anh Khải trong nhóm này" kèm đoạn chat | Nhắn đúng giọng bạn vẫn dùng với anh Khải, khác giọng bạn đùa với người khác |
| "Soi giúp đoạn này chỗ nào giọng AI" | Chỉ ra từng chỗ kèm lý do, không tự sửa |

Nhờ soạn thứ gì đứng tên bạn thì skill tự bật. Gõ `/viet-nhu-nguoi` để bật cho cả cuộc trò chuyện.

<details>
<summary>Mẹo dùng</summary>

- Nói rõ ai đọc và vai vế: "gửi chị trưởng phòng, xưng em" ra email khác hẳn "gửi khách hàng, xưng chúng tôi".
- Dán kèm một đoạn bạn tự viết cùng loại. Muốn dùng lại ở phiên sau, nhờ lưu giọng vào một file Markdown. Lần sau đưa đường dẫn đó cùng dữ kiện của bài mới.
- Muốn khỏi dặn lại cách xưng hô, nhờ "lưu quy tắc xưng hô vào memory của project". Skill ghi thành bảng vào memory của trợ lý, hoặc `CLAUDE.md`, `AGENTS.md`, mỗi người một hàng kèm vai (người trên, đồng cấp, cấp dưới, khách hàng), cặp xưng hô và có gõ tắt hay không.
- Tin có link, bảng hay chữ đậm thì nhắn "chép". Skill đưa tin vào clipboard kèm định dạng để dán vào Teams (đã thử bản web), Outlook, Word (chưa thử). Bôi đen rồi chép chữ Markdown thì dấu `**` nằm nguyên, link hỏng.
- Muốn mọi câu trả lời của trợ lý đều dễ đọc, kể cả khi hỏi về code, thì dán dòng này vào `CLAUDE.md` hoặc `AGENTS.md`: "Câu trả lời dài hơn bốn dòng thì câu đầu là kết luận, mỗi ý một dòng, in đậm tối đa hai chỗ, link gắn vào tên ngắn."
- Số liệu, tên, ngày tháng đưa bản thật, thiếu thì skill hỏi lại.
- Câu nào không giống mình thì bảo "mình không nói thế", skill nhớ tới hết cuộc trò chuyện.
- Bài bạn tự viết thì skill chỉ sửa nhẹ.
- Tin nhắn, bình luận, bài chê do bạn tự viết thì giữ nguyên chữ viết thường, viết tắt và độ gắt. Riêng tin gửi sếp, anh chị, thầy cô thì chữ tắt kiểu chat ("ko", "đc", "a", "e") được viết đủ. Skill chỉ bỏ lời chatbot còn sót, như "Chắc chắn rồi! Đây là bài review...".

</details>

## Ví dụ trước và sau

Điểm do bộ kiểm tra đi kèm skill chấm theo thang điểm 0-100, văn càng theo khuôn thì điểm càng cao. Văn bản và file `.pptx` gốc nằm trong [`examples/`](examples).

### Slide

![Tiêu đề slide. Bộ AI làm, 48/100, bảy tiêu đề đều là nhãn. Bộ làm theo skill, 0/100, mỗi tiêu đề là một câu kết luận.](assets/vi-du-slide.png)

<details>
<summary>Tiêu đề nào cũng là một câu kết luận, sếp lướt bốn tiêu đề là biết phải duyệt gì.</summary>

Bộ AI làm (48/100) có bảy tiêu đề, cái nào cũng chỉ là nhãn: "Chuyển đổi số: Hành trình kiến tạo giá trị", "Tổng quan", "Thách thức", "3 trụ cột giải pháp", "Lợi ích", "Kết luận", "Cảm ơn".

Bộ làm theo skill (0/100) còn bốn tiêu đề, đọc liền là ra cả đề xuất:

1. Đề xuất thuê thêm 1 QA cho quý 1/2027
2. Hai bản phát hành quý 3 đều trễ vì thiếu người test
3. Thuê 1 QA tốn ít hơn tiền phạt mỗi lần trễ hạn
4. Cần anh duyệt trước 30/11 để kịp tuyển người

Skill sửa thẳng trong file `.pptx`, cả tiêu đề, gạch đầu dòng lẫn ghi chú thuyết trình. Hai file ở [`slide-truoc.pptx`](examples/slide-truoc.pptx) và [`slide-sau.pptx`](examples/slide-sau.pptx).

</details>

### Email

![Email AI viết, 84/100. Qua skill, 0/100. Có thêm chi tiết bạn đưa thì bản thứ ba cụ thể hơn, vẫn 0/100.](assets/vi-du-email.png)

<details>
<summary>Bỏ câu sáo mà vẫn giữ đúng ý, từ 84 xuống 0 điểm.</summary>

Bản AI viết ([`truoc.md`](examples/truoc.md)) có 110 chữ mà bộ kiểm tra bắt 17 chỗ, là những chỗ tô đỏ trong ảnh. Mở bài bằng "Trong bối cảnh hiện nay", kết bài bằng "Hy vọng những thông tin trên sẽ hữu ích cho bạn!".

Qua skill ([`sau.md`](examples/sau.md)):

> Đội mình đã chuyển sang hệ thống quản lý dự án mới, nên giờ theo dõi dự án nhanh và đỡ vất vả hơn, khách hàng làm việc với đội cũng thuận tiện hơn trước.

Bản gốc không có số liệu nào nên bản này cũng không có. Bạn đưa thêm chi tiết thì được bản thứ ba ([`sau-co-chi-tiet.md`](examples/sau-co-chi-tiet.md)):

> Từ tháng 3, đội mình chuyển việc theo dõi dự án sang hệ thống mới. Giờ khách hàng tự vào xem được tiến độ, không phải nhắn hỏi như trước, và mỗi tuần đội đỡ được khoảng nửa ngày làm báo cáo.

</details>

### Tin công việc

Tin vài dòng vẫn khó đọc khi hai việc nhờ hai người dồn chung một khối, kèm link dài cả dòng.

<details>
<summary>Mỗi người một dòng, hạn in đậm, link gắn vào tên ngắn.</summary>

Tin gốc ([`teams-khoi-dac.md`](evals/inputs/teams-khoi-dac.md)):

> Chị Ngà ơi, nhờ chị xem giúp em phần in phiếu này ạ https://git.kho-an-phu.example/van-hanh/may-chu-kho/-/merge_requests/214/diffs?commit_id=8f31c2 Em đổi khổ giấy sang A5 và thêm mã vạch ở góc phải. Ngoài ra theo yêu cầu của kho Biên Hòa thì màn hình phiếu cũng phải hiện mã vạch nên em có sửa thêm ở (link thứ hai) nhờ anh Phát xem giúp em phần đó, hai bên phải lên cùng lúc trước 17h thứ Năm vì tối đó kho in thử ạ.

Qua skill:

> Nhờ chị Ngà, anh Phát xem giúp em hai MR, phải lên cùng lúc **trước 17h thứ Năm** vì tối đó kho in thử ạ.
>
> - Chị Ngà: [MR 214](https://git.kho-an-phu.example/), in phiếu. Em đổi khổ giấy sang A5, thêm mã vạch góc phải.
> - Anh Phát: [MR 97](https://git.kho-an-phu.example/), màn hình phiếu. Kho Biên Hòa cần hiện cả mã vạch ở đây nên em sửa thêm.

Tin một hai câu, tin nhắn bạn bè, tin Zalo thì vẫn để trơn.

</details>

### Bài đăng dài

![Bài đăng dài. Bài gốc, 59/100, 1.740 chữ. Bản viết lại, 0/100, 373 chữ.](assets/vi-du-bai-dang.png)

<details>
<summary>Từng câu đều ổn mà đọc vẫn ra giọng AI, vì vài kiểu câu lặp từ đầu tới cuối.</summary>

[Bài gốc](examples/bai-dang-truoc.md) dài 1.740 chữ, gần như không có từ AI quen mặt. Bộ kiểm tra đếm ra mười câu kiểu "không phải X mà là Y", sáu câu mở bằng nhãn như "nói gọn", "nói cho thật", và 19 trên 88 câu có dấu hai chấm, chấm 59/100.

[Bản viết lại](examples/bai-dang-sau.md) còn 373 chữ, chỉ giữ việc rủ người vào làm cùng, không thêm dữ kiện nào. Phần giải thích hệ điều hành là gì và các con số thống kê thì để dành cho bài khác.

</details>

### Kết quả bộ kiểm tra

![Chạy scan.py trên email AI viết: 84/100, 17 dấu hiệu trong 110 chữ, liệt kê theo nhóm và theo dòng.](assets/vi-du-bo-kiem-tra.png)

<details>
<summary>Chỉ ra từng chỗ dính kèm số dòng, chấm được file .md, .txt và .pptx.</summary>

Ảnh trên là kết quả của lệnh này:

```bash
python3 -I skills/viet-nhu-nguoi/scripts/scan.py examples/truoc.md
```

Dấu hiệu xếp theo nhóm, nhóm nào cũng kèm số dòng và cụm bị bắt. Điểm cao nghĩa là văn viết theo khuôn, chưa chắc bài do AI viết. Một dấu hiệu lẻ chưa nói lên gì, nhiều nhóm cùng lúc mới đáng sửa. Tùy chọn của bộ kiểm tra và script so dữ kiện xem ở mục bên dưới.

</details>

## Vietnamese Humanizer Benchmark

Repo kèm một bộ đề để đo trợ lý AI viết tiếng Việt theo hai ý: bài viết ra có đọc như người Việt viết không, và tên, số, ngày, lời phủ định của người nhờ có còn nguyên không. Skill đổi chỗ nào thì chạy lại cả bộ. Bộ đề cũng chạy được khi không bật skill, để biết mô hình tự viết được tới đâu.

- 257 đề thường gặp: 79 đề sửa bài, 78 đề viết mới, 42 đề trả lời tin nhắn và bình luận theo giọng người gửi, 35 đề trình bày tin công việc, email, báo cáo, 13 đề soi lỗi, ba đề về lúc người dùng chê skill, một đề về chuyện tố nhau dùng AI, thêm ba đề tóm tắt, một đề slide, một câu hỏi thường và một đề phải chép nguyên văn.
- 35 đề để riêng, không dùng khi chỉnh skill, để biết skill có học thuộc bộ đề hay không.
- 73 lời nhờ thử xem skill có tự bật đúng lúc không, trong đó có câu hỏi về code, kiến thức, phép tính mà skill phải đứng ngoài.
- File đầu vào viết riêng cho bộ đề, tên người và số liệu đều bịa. Đề nào cũng có đáp án mẫu, và đáp án mẫu phải qua mọi điều kiện chấm của đề đó.

Mỗi đề chạy qua `claude -p` hoặc `codex exec` trong một thư mục tạm chỉ có skill và file đầu vào. Script chấm `evals/check.py` chỉ dùng thư viện chuẩn của Python và đếm những gì đếm được: cụm phải giữ, số tự thêm, câu sáo còn sót, số chữ, số câu hỏi lại, chỗ để trống, phần giữ nguyên bản gốc, file hướng dẫn trợ lý đã mở, điểm của bộ kiểm tra. Còn giọng có tự nhiên không thì đọc tay, hoặc nhờ một mô hình khác chấm mù từng cặp bài.

Kết quả gần nhất, có bật skill (các bản 2.26-2.27, tháng 11/2026). Đề thường gặp cũng là đề dùng khi chỉnh skill, nên đọc như mức sàn chất lượng, chưa phải điểm trên đề lạ:

| Mô hình | Lượt mỗi đề | Kết quả |
| --- | --- | --- |
| Claude Opus 5.5, đề thường gặp | 1 | 86/86 |
| Claude Opus 5.5, đề để riêng | 3 | 38/42 lượt (35/42 trước khi thôi tính số trong ghi chú gửi người dùng) |
| Claude Sonnet 5.5, đề thường gặp | 1 | 77/86 |
| Claude Haiku 5.5, đề thường gặp | 3 | 196/261 lượt (75%) |

Haiku đọc hướng dẫn nhưng hay không làm theo, nên việc quan trọng thì dùng Sonnet trở lên. Bản 2.13.0 chạy cả Codex và cả khi không bật skill:

| Bản 2.13.0, mức effort medium | Lượt mỗi đề | 63 đề thường gặp | 13 đề để riêng |
| --- | --- | --- | --- |
| Claude Opus 5.5, có skill | 1 | 60/63 | 10/13 |
| GPT-6.2-sol qua Codex, có skill | 1 | 59/63 | 10/13 |
| Claude Sonnet 5, có skill | 3 | 160/189 (85%) | 24/39 (62%) |
| Claude Sonnet 5.5, có skill | 3 | 156/189 (83%) | 26/39 (67%) |
| Claude Sonnet 5.5, không skill | 1 | 36/63 | 2/13 |
| Claude Opus 5.5, không skill | 1 | 33/63 | 2/13 |

Bật đúng lúc: Claude bật 68/68 lượt nên bật và không bật nhầm lượt nào trong 63 lượt, Codex bật 104/104 lượt và bật nhầm 2/83 lượt. Dòng Opus không skill là câu trả lời chạy ở bản 2.11.0, chấm lại bằng script hiện tại, vì lời nhờ và file đầu vào không đổi từ đó. Bảng chạy trên bộ đề của bản 2.13.0; ba đề tin nhắn trên Teams thêm ở bản 2.14.0 có kết quả riêng trong [evals/README.md](evals/README.md).

Chạy lại trên máy mình (cần Claude Code hoặc Codex CLI):

```bash
python3 -I evals/run.py evals/results/thu --runs 3              # 257 đề, mỗi đề 3 lượt
python3 -I evals/run.py evals/results/thu-goc --khong-skill     # cùng đề, không bật skill
python3 -I evals/check.py evals/results/thu                     # chấm
```

`--model sonnet` đổi mô hình, `--codex` chạy trên Codex, `--skill-dir` thử một bản skill khác. Đề trượt, câu trả lời từng đề và cách đọc kết quả ghi ở [evals/README.md](evals/README.md).

Skill viết bằng tiếng Việt. Bản dịch lời dặn sang tiếng Anh đã chạy thử trên Sonnet 5 và Sonnet 5.5, không làm tốt hơn. Bộ kiểm tra chỉ đếm dấu hiệu bề mặt. Mô hình đời mới khi viết văn xuôi không Markdown thì phần lớn vẫn lọt. Đo trên bài báo chưa dùng khi chỉnh luật, tỉ lệ bài từ 10 điểm:

| | Bản 2.20.0 | Bản 2.26.3 |
| --- | --- | --- |
| 1.688 bài người viết (VnExpress, trước 11/2022) | 6,4% | 6,0% |
| 30 bài Opus 5.5 | 0% | 33% |
| 30 bài Sonnet 5.5 | 3% | 13% |
| 30 bài GPT-6.2 (mức suy luận none) | 0% | 23% |

Bài blog kỹ thuật dịch từ tiếng Anh hay bị điểm cao vì là văn dịch. Muốn đo lại trên kho văn của mình thì dùng `evals/corpus.py`, cách làm ở [evals/README.md](evals/README.md).

## Dấu hiệu văn AI

Danh mục dấu hiệu vẫn đang thêm dần, cái nào cũng kèm ví dụ trước và sau ([xem đủ](skills/viet-nhu-nguoi/references/patterns.md)). Mấy cái hay gặp trong tiếng Việt:

| Dấu hiệu | Ví dụ | Sửa thành |
| --- | --- | --- |
| Bị động kiểu dịch | được phát triển bởi Google | Google phát triển |
| Danh hóa | Việc áp dụng AI giúp việc quản lý trở nên dễ dàng | Dùng AI thì quản lý dễ hơn |
| Động từ rỗng | tiến hành thực hiện việc rà soát | rà soát |
| Cụm marketing dịch sát | mở khóa tiềm năng, trải nghiệm liền mạch | nói cụ thể làm được gì |
| Xưng hô | cả bài "bạn" gửi sếp | một cặp xưng hô đúng vai |
| Chêm tiếng Anh | hiệu suất (performance) | hiệu suất |

Skill để yên giọng vùng miền, khẩu ngữ, từ Hán Việt dùng đúng chỗ, bị động trong tài liệu kỹ thuật, và mấy chữ bỏ đi là đổi nghĩa như "vẫn", "chưa", "chỉ", "có thể".

<details>
<summary>Văn dịch và kiểu câu lặp khắp bài</summary>

Khó thấy hơn là văn dịch từng chữ. Chữ nào cũng tiếng Việt mà câu vẫn theo khuôn tiếng Anh, mở bằng "Với...", "Để..., bạn cần...", rải "của bạn", "một", "các", "sẽ" khắp bài. Gặp kiểu này skill viết lại từ ý.

Có tật phải đọc cả bài mới thấy. Từng câu ổn, nhưng "không phải X mà là Y" lặp năm lần, đoạn nào cũng kết bằng một câu nghe như châm ngôn, hai chấm dày đặc, chia mục bằng emoji, cuối bài mời bình luận.

</details>

<details>
<summary>Slide và tin nhắn</summary>

Slide thì hay có tiêu đề chỉ là nhãn hoặc đếm số ("3 trụ cột"), slide nào cũng đúng ba ý, ghi chú thuyết trình như công văn ([slides.md](skills/viet-nhu-nguoi/references/slides.md)).

Tin nhắn thì icon, kiểu cười, viết tắt học từ 30 lượt chat gần nhất, giọng đổi theo người nhận, "à", "nhé", "ạ" giữ đúng ý hỏi, nhờ hay hứa. Nhắn đồng cấp, cấp dưới trên Teams thì gõ tắt chừng một nửa số chữ có dạng tắt quen ("ko", "đc", "r", "a", "e"). Nhắn sếp, anh chị, thầy cô hay khách hàng thì chữ Việt viết đủ, kể cả khi tin cũ của bạn có gõ tắt. Chữ tắt công việc như MR, API vẫn giữ. Trước khi viết, skill đọc lại ba tin gần nhất của bạn để tin mới không chép lại câu nhờ cũ, kiểu tin nào cũng kết bằng "anh duyệt giúp em nha" ([chat.md](skills/viet-nhu-nguoi/references/chat.md), [spoken.md](skills/viet-nhu-nguoi/references/spoken.md)).

</details>

<details>
<summary>Tra dấu hiệu, quét file và so dữ kiện</summary>

Từ thư mục repo, chạy `python3 -I skills/viet-nhu-nguoi/scripts/patterns.py 46` để lấy ví dụ ở mục 46. Thay số bằng chữ `H` để tra nhóm slide, bỏ đối số để xem các tiêu đề. Các script chỉ dùng thư viện chuẩn của Python. `scan.py` chấm file `.md`, `.txt`, `.pptx`:

```bash
python3 -I skills/viet-nhu-nguoi/scripts/scan.py file.md
```

| Tùy chọn | Tác dụng |
| --- | --- |
| `--max 30` | điểm quá 30 thì thoát mã 1, dùng cho CI, pre-commit |
| `--meta` | bỏ qua phần trích dẫn, cho văn bản bàn về chính các dấu hiệu |
| `--chat` | chấm tin nhắn: báo thêm gạch đầu dòng, in đậm, câu khách sáo |
| `--titles`, `--text` | in tiêu đề, hoặc toàn bộ chữ và ghi chú của file `.pptx` |
| `--json` | in cho máy đọc |

Bài xưng "mình", "tôi" thì bộ kiểm tra liệt kê thêm các chi tiết riêng có con số để bạn hỏi lại người đứng tên, vì AI viết hộ hay bịa đúng loại này. Dòng đó không tính điểm.

`check_facts.py` so bản gốc với bản sửa, báo số liệu, ngày giờ, link, code bị mất hoặc tự thêm. Có `--brief loi-dan.txt` thì so bài AI viết với lời dặn bạn đưa, liệt kê thứ bạn chưa hề nói:

```bash
python3 -I skills/viet-nhu-nguoi/scripts/check_facts.py goc.md moi.md
python3 -I skills/viet-nhu-nguoi/scripts/check_facts.py --brief loi-dan.txt bai.md
```

Thay một tên file bằng `-` để đọc văn bản từ stdin. Ví dụ, `python3 -I skills/viet-nhu-nguoi/scripts/check_facts.py goc.md -` nhận bản sửa qua stdin.

Script coi `8h05` và `08:05` là cùng giờ. Đổi `5 triệu` thành `5 tỷ` hay bỏ chữ “đừng” thì script nhắc đọc lại. Bạn vẫn cần so xem số nào đi với ai. Nếu đổi tiền công của Lan và Mai cho nhau, hai con số vẫn còn đủ.

</details>

<details>
<summary>Quyền riêng tư và giới hạn</summary>

Văn bản chỉ đi tới mô hình AI mà trợ lý vốn đang dùng. Script không kết nối mạng, không thu thập gì. Điểm cao nghĩa là viết theo khuôn nhiều, không có nghĩa là AI viết, vì có người vốn viết câu đều nhịp.

Skill không hứa qua được phần mềm kiểm tra AI, không chơi mẹo như cố ý sai chính tả hay chèn ký tự ẩn. Đừng dùng để làm bài hộ, giả danh người khác, hay cầm danh sách dấu hiệu đi kết luận ai đó dùng AI.

</details>

<details>
<summary>Báo lỗi và đóng góp</summary>

Gặp câu AI tiếng Việt skill chưa bắt, hay skill sửa hỏng một câu vốn tự nhiên, thì [mở issue](https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/issues) kèm câu đó và bản bạn thấy đúng. Pull request thêm dấu hiệu cần ví dụ trước/sau và test trong `tests/test_scan.py`, có cả câu không được báo nhầm.

</details>

<details>
<summary>Cấu trúc thư mục</summary>

```text
skills/viet-nhu-nguoi/
├── SKILL.md                 quy tắc chung và bảng chọn theo lời nhờ
├── references/
│   ├── draft.md, edit*.md, review.md       viết mới, sửa, soi lỗi
│   ├── patterns.md                        tra dấu hiệu theo số mục
│   ├── layout.md                          trình bày tin Teams, email, báo cáo Word
│   ├── gop-y.md                           gửi góp ý khi kết quả chưa ổn
│   ├── kiem.md                            chọn đúng từ: kiểm tra, kiểm soát, kiểm kê...
│   ├── voice.md, spoken.md                mẫu giọng, lời thoại và lời họp
│   ├── vietnamese.md, long-form.md        văn dịch, bài dài
│   ├── chat*.md                           nhắn tin, đổi người nhận, giọng miền
│   ├── slides*.md                         soạn slide, soát file, đọc thử
│   └── sources.md                         nguồn và bảng đối chiếu 20 repo
├── scripts/patterns.py      tra ví dụ theo số mục hoặc nhóm
├── scripts/scan.py          bộ kiểm tra, thang điểm 0-100
├── scripts/check_facts.py   so dữ kiện giữa hai bản
├── scripts/slides.py        đọc chữ và ghi chú trong .pptx
├── scripts/copy_rich.py     chép tin kèm định dạng vào clipboard
├── scripts/to_docx.py       xuất file Word, có kiểu văn bản hành chính
├── LICENSE                  giấy phép MIT kèm link bản gốc, chép từ thư mục gốc
└── LICENSE-humanizer        giấy phép MIT của blader/humanizer
assets/                      ảnh README, script vẽ lại (make_images.py)
examples/                    văn mẫu và deck .pptx trước/sau
evals/                       bộ đề thử hành vi của skill
tests/                       python3 -m unittest discover -s tests
```

</details>

<details>
<summary>Nguồn tham khảo</summary>

- Wikipedia: [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).
- [blader/humanizer](https://github.com/blader/humanizer), MIT, Copyright (c) 2025 Siqi Chen. Khung danh mục dấu hiệu dựa theo skill này.
- Các skill humanize tiếng Việt (MIT) dùng để đối chiếu, nội dung ở đây viết lại: [longhang2004/vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer), [andyluu98/vn-humanize](https://github.com/andyluu98/vn-humanize), [cuongducle/viet-humanize](https://github.com/cuongducle/viet-humanize), [pdh372/humanize-vietnamese](https://github.com/pdh372/humanize-vietnamese).
- Phần slide học ý từ [carnot-tech/jinba-consulting-pptx-skill](https://github.com/carnot-tech/jinba-consulting-pptx-skill) (MIT), [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) (MIT) và `doc-coauthoring` trong [anthropics/skills](https://github.com/anthropics/skills) (Apache 2.0).
- Đủ nguồn ở [sources.md](skills/viet-nhu-nguoi/references/sources.md).

</details>

## Giấy phép

[MIT](LICENSE). Dùng, sửa, chia sẻ lại, đưa vào sản phẩm thương mại đều được. Bản chép lại hay bản sửa chỉ cần giữ file LICENSE, trong đó dòng bản quyền có link bản gốc https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer. Bài và tin nhắn soạn ra khi dùng skill không cần ghi nguồn.
