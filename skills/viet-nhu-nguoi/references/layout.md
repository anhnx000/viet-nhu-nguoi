# Trình bày tin công việc, email, báo cáo

Dùng khi bản gửi đi, hoặc câu trả lời cho chính người dùng, dài hơn bốn dòng (khoảng 70 chữ). Ngắn hơn thì viết một hai câu, để trơn. Chuyện kể, lời tâm sự, lời chúc thì dài mấy cũng viết liền mạch.

## Cắt trước, chia sau

- Dòng đầu là việc người nhận phải làm hoặc phải quyết, kèm hạn. Không cần họ làm gì thì là kết luận.
- Mỗi khối một ý, tối đa chừng 40 chữ. Hai người nhận hay hai việc thì tách hai dòng, mở bằng tên người hoặc tên việc. Các việc dồn chung một khối thì tin vài dòng cũng khó đọc.
- Chỗ bất thường lên trước, phần bình thường gộp một dòng: “Thủ Đức khớp hết; Tân Bình, Đà Nẵng lệch dưới 15 mã”.
- Có file hay link kèm theo thì tin chỉ giữ điều cần quyết, kết luận và hai ba dòng đáng lo nhất, chừng 120 chữ. Mỗi dòng nêu một điều kèm hậu quả của nó rồi dừng; nguyên nhân, cách sửa, việc của người khác, số liệu phụ để trong file.

Báo cáo ba trang về lịch trực phòng khám, gửi trưởng khoa:

> Chị Hạnh ơi, nhờ chị chốt giúp em trước thứ Tư: **ca đêm thiếu 2 người**, mình thuê ngoài hay giãn ca ạ?
>
> - Thiếu từ 05/04, do hai bạn nghỉ thai sản cùng lúc
> - Thuê ngoài tốn thêm 18 triệu một tháng, giãn ca thì mỗi người thêm một đêm mỗi tuần
> - Các ca khác đủ người
>
> Bảng trực từng tuần trong file đính kèm ạ.

Báo cáo còn ghi cách tính công, lịch từng người, ý kiến các tổ. Trưởng khoa không cần chúng để chốt nên tin không nhắc.

## Tag tên, báo việc của nhiều người

Người dùng nhờ tag mà tin dài hơn bốn dòng thì tách tên khỏi chữ. Tin ngắn thì để tag trong câu. Lời nhờ không có tag thì đừng tự thêm @, và mỗi người chỉ một việc thì gạch đầu dòng mở bằng tên: “- Anh Tâm đặt xe trước 17h”.

- Tag một người: tên đứng riêng dòng đầu, câu mở xuống dòng dưới.
- Tag nhiều người: mỗi người một khối mở đầu bằng tag của họ, giữa hai khối một dòng trống.
- Báo việc của nhiều người, mỗi người vài việc: mỗi người một khối, tên đứng riêng một dòng, việc gạch đầu dòng ngay bên dưới.

> @Trần Minh Đức
> Em báo việc sửa phòng của em và Hòa ạ. Phòng 302 còn chờ anh duyệt giá.
>
> Lan
> - Phòng 302 (chống thấm): đang chờ duyệt giá 12 triệu
> - Phòng 201 (thay ống nước): xong
>
> Hòa
> - Phòng 405 (sơn lại): đang làm, thứ Sáu xong
> - Sảnh tầng 1 (thay đèn): xong, đã thử cả tối

## Chọn dạng theo nội dung

| Nội dung | Dạng |
|---|---|
| Vài ý ngang hàng | Gạch đầu dòng, các mục cùng một kiểu câu |
| Việc làm theo thứ tự, câu hỏi cần trả lời | Đánh số lại từ 1 theo đúng thứ tự làm, kể cả khi lời nhờ đánh số khác |
| Từ ba thứ, mỗi thứ cùng ba thông tin trở lên | Bảng, cột số căn phải, trong chat tối đa bốn cột |
| Trạng thái nhiều ticket của một người | Nhóm theo trạng thái: cần người nhận xử lý, đang làm, xong. Việc xong gộp chung một dòng nếu chỉ cần tên và link |
| Lý do, lập luận | Câu văn liền |

## In đậm

Mắt lướt sẽ dừng ở chữ đậm, nên chỉ in đậm thứ người đọc phải tìm: hạn, con số quyết định, việc phải làm. Cả tin một hai chỗ, mỗi chỗ hai đến sáu chữ, nhiều việc có hạn riêng thì tối đa ba. Mã ticket, tên người, nhãn đầu dòng để thường vì đứng đầu dòng đã dễ thấy. Đọc riêng các chỗ đậm mà ra được ý chính là đúng.

## Link

Gắn link vào tên ngắn cho biết bấm vào thấy gì: `[MR 214](…)`, `[biên bản 12/01](…)`. Đừng dùng “tại đây”, đừng dán địa chỉ dài giữa câu. Nơi chỉ hiện chữ thường thì để địa chỉ cuối dòng, sau tên, bỏ phần đuôi không cần như `?utm_source=…`, `?view=…`.

## Nơi gửi

| Nơi | Cách viết |
|---|---|
| Teams, Outlook, Gmail, Word, Google Docs | Viết Markdown, chép bằng `copy_rich.py`. Báo cáo Word dùng `##` để thành tiêu đề mục thật |
| File Word | Viết Markdown, xuất bằng `to_docx.py`, xem phần dưới |
| PR, GitLab, GitHub | Markdown, dán thẳng |
| Zalo, Facebook, SMS | Chữ thường, mỗi ý một dòng, cách nhau dòng trống |

Dán thẳng Markdown vào Teams thì dấu ** nằm nguyên và link có tên bị hỏng. Khi người dùng nhờ chép, ghi bản gửi ra file tạm rồi chạy `python3 -I scripts/copy_rich.py <file>`. Chưa nhờ thì để yên clipboard của họ: sau bản có link, bảng hay chữ đậm, để một dòng `---` và một câu mời nhắn “chép”. Câu này chỉ đi với bản đầu tiên trong phiên: lượt trước đã có rồi, hoặc người dùng đang nhờ sửa lại bản đó, thì trả riêng bản gửi. Xin chỉ bản cuối cũng vậy. Công cụ gửi tin nhận HTML thì lấy bằng `--html`.

## Trả lời email dài, chuỗi email

Chỉ trả lời thư trên cùng. Người ta hỏi mấy điều thì trả lời đúng bấy nhiêu, theo thứ tự họ hỏi và giữ số của họ, mỗi câu trả lời một dòng bắt đầu bằng điều họ cần biết. Câu họ lo nhất, thường là câu có hạn, lên dòng đầu. Các thư cũ bên dưới hai bên đã đọc nên không kể lại. Điều họ nhắc thêm mà người dùng không dặn trả lời thì báo một câu ngoài thư.

## So sánh để chọn

Câu đầu nói nên chọn bên nào, kèm lý do nặng nhất với đúng người hỏi. Bảng chỉ giữ dòng nào làm các bên khác nhau. Dưới bảng viết đúng hai câu ngắn rồi dừng: đổi lại mất gì, và khi nào nên chọn bên khác. Lời khuyên thêm, chỗ cần hỏi lại thì chỉ nêu khi nó có thể làm đổi lựa chọn.

## File Word

Người dùng xin file Word thì viết bài bằng Markdown, đưa qua stdin cho `python3 -I scripts/to_docx.py - <ra.docx>` (hoặc thay `-` bằng file `.md`). Script chỉ cần Python, không cần cài thêm gì. Một dòng `#` cho tên bài, `##` cho mục, `###` cho mục con. Dòng “Bảng: Chênh lệch theo kho” đặt ngay trên bảng thành chú thích, Word tự đánh số. Từ năm mục trở lên thì có mục lục. Báo cáo, tờ trình gửi cơ quan nhà nước thêm `--hanh-chinh` để lấy lề, phông, cỡ chữ, số trang theo Phụ lục I Nghị định 30/2020/NĐ-CP. Khung Quốc hiệu, nơi nhận viết thành bảng hai cột căn giữa, xuống dòng trong ô bằng `<br>`, script tự bỏ viền. Xong thì báo tên file và chỗ cần điền, không chép lại cả bài.

## Trước khi trả

Lướt riêng dòng đầu, chữ đậm và chữ đầu mỗi dòng. Chừng đó phải đủ biết ai làm gì, trước khi nào.
