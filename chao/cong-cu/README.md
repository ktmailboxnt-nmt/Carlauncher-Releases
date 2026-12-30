# Kho câu chào (lời chào khi mở máy và khi mở Showroom)

App tải `chao/bank.json` từ repo **Carlauncher-Releases** mỗi ngày 1 lần. Không cần ra bản mới. Trong app có sẵn `app/src/main/assets/greet/bank.json` để dùng khi chưa có mạng.
Bộ công cụ này cũng được chép sang `chao/cong-cu/` bên repo Releases để lịch viết câu hằng tuần dùng.

## Thêm câu mỗi tuần
1. Viết khoảng 30 câu vào một file chữ, mỗi dòng `nhóm|điều kiện|tiêu đề|dòng phụ`.
2. `python3 make.py bank.json cau-moi.txt` (bỏ câu trùng, bỏ câu hết hạn, giữ tối đa 400 câu, tăng `ver`).
3. `python3 check.py bank.json` phải ra **ĐẠT** rồi mới đưa lên. Có lỗi thì sửa, không đưa lên.

## Giọng
Chiếc xe xưng **mình** (bỏ được thì bỏ cho gọn; nói về đồ của xe thì dùng "xe": "đèn xe", "rửa xe"; KHÔNG xưng "em"), gọi người lái là `{ten}` (app tự điền tên đã nhập, chưa nhập thì là "bạn"; KHÔNG viết "bác tài", "anh", "sếp"… thẳng vào câu, người lái có thể là nữ hoặc người nhà; câu phải đọc xuôi khi `{ten}` là "bạn", đừng để "bạn" lặp 2 lần).
Nói chuyện thân, ngộ, ấm áp, tiếng Việt đời thường, ngắn. Tiêu đề ≤ 44 ký tự, dòng phụ ≤ 52 ký tự (tính cả tên). Không emoji.
Không: chê ngoại hình, tục, chính trị, tôn giáo gây tranh cãi, hù doạ, tai nạn, quảng cáo, link, xúi chạy nhanh, xúi bấm điện thoại khi lái, đoán giới tính / tuổi / chuyện nhà của người lái.
Không bịa tin (giá xăng, luật mới, sự kiện). Không chép câu của người khác.

## Nhóm
`ngo` ngộ ngộ · `tinh` tình cảm · `hoi` hỏi thăm · `troi` thời tiết (bắt buộc `w=`) · `luc` theo lúc · `le` ngày lễ (bắt buộc `le=`)
`bye` câu **tạm biệt lúc tắt máy** (lưu riêng ở mục `bye` của bank.json): thật ngắn, tiêu đề ≤ 38, dòng phụ ≤ 46 ký tự; dặn dò nhẹ (khoá cửa, mang đồ, ô, nghỉ ngơi). Mỗi tuần thêm được vài câu càng tốt.

## Điều kiện (nối bằng `;`, để trống = lúc nào cũng được)
- `p=sang,trua,chieu,toi,khuya` buổi
- `dow=2` thứ Hai … `7` thứ Bảy, `8` Chủ Nhật
- `w=mua|giong|sapmua|suong|nong|lanh|uv|dep|may`; được dùng `{t}` (nhiệt độ); `{gio}` chỉ dùng với `sapmua`
- `gap=3` lâu hơn 3 ngày không mở xe · `first` chỉ lần mở đầu trong ngày
- `le=tet:3-7` còn 3 đến 7 ngày (0-0 = đúng ngày, `-2--1` = đã qua 1–2 ngày); `{n}` = số ngày còn lại (khi ≥ 1).
  Lễ: tettay valentine pnqt gpmn laodong thieunhi quockhanh pnvn nhagiao noel tet ramgieng gioto vulan trungthu ongtao
- `from=2027-01-01`, `to=2027-01-31` chỉ dùng trong khoảng ngày này

Ngày nhà có giỗ (người dùng nhập trong máy) app tự bỏ nhóm `ngo` và `le`.
