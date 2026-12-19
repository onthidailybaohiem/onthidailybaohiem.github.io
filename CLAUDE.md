# Ôn thi Đại lý Bảo hiểm – mô tả dự án

Đọc file này trước khi sửa bất cứ thứ gì. Sau mỗi lần sửa, ghi thêm một dòng vào `Tien-do.md`.

## 1. Ứng dụng là gì

Ứng dụng web một trang để học viên ôn thi chứng chỉ đại lý bảo hiểm. Gộp 2 bộ câu hỏi:

| Bộ | Số câu | Nguồn | Chủ đề (trường `c`) |
|---|---|---|---|
| Bộ 201 câu | 201 | 2 file Word: Ngân hàng NLBH (61 câu) và PLBH (140 câu). Phương án in nghiêng là đáp án đúng | Nguyên lý bảo hiểm; Pháp luật về kinh doanh bảo hiểm |
| Bộ 713 câu | 713 | File Excel ngân hàng câu hỏi | 21 chủ đề (Kiến thức chung về bảo hiểm 347 câu, các nghiệp vụ còn lại) |

- Link chạy thật: https://onthidailybaohiem.github.io/ (GitHub Pages, tổ chức `onthidailybaohiem`, kho `onthidailybaohiem.github.io`, nhánh `main`, thư mục gốc).
- Thư mục kho trên máy: `D:\OneDrive\DATA ANALYSIS\KIEN THUC EXCEL\Documents\GitHub\onthidailybaohiem.github.io`
- Đưa lên mạng: sửa file → commit → Push origin bằng GitHub Desktop → GitHub tự dựng trang sau 1–2 phút.
- Không có máy chủ, không thu thông tin cá nhân. Tiến độ lưu trong `localStorage` của trình duyệt.

## 2. Cấu trúc file

```
index.html            ← file chạy thật (ĐƯỢC SINH RA, không sửa tay)
manifest.webmanifest  ← để cài lên màn hình chính
sw.js                 ← service worker: mở được khi mạng yếu (tên bộ nhớ đệm 'odl-vN')
icon-192.png, icon-512.png
.nojekyll, README.md, CLAUDE.md, Tien-do.md
nguon/
  src.html            ← mã nguồn giao diện + JS (sửa ở đây)
  qs-201.json         ← dữ liệu bộ 201
  qs-713.json         ← dữ liệu bộ 713
  build.py            ← ghép src.html + 2 file json → index.html
  icon.svg            ← hình gốc của biểu tượng
```

Quy trình sửa: sửa `nguon/src.html` hoặc `nguon/qs-*.json` → chạy `python nguon/build.py` ở thư mục gốc kho → nếu có đổi `index.html` thì tăng số phiên bản trong `sw.js` (`odl-v2` → `odl-v3`) để máy học viên tải bản mới → commit, push.

## 3. Cấu trúc dữ liệu `qs-*.json`

```json
{ "q":   [ {câu hỏi} ... ],
  "de":  [ [id, id, ...], ... ],      // các chặng (cũng là đề thi theo chặng)
  "tips":[ {mục mẹo} ... ],
  "sim": [ {nhóm câu tương tự} ... ] }
```

Câu hỏi: `{"id", "c": chủ đề, "q": đề, "o": [phương án], "a": "A".."F", "x": {...}}`
- Bộ 201 thêm `"p": "NLBH"|"PLBH"` và `"s"`: số câu trong file gốc. Nhãn hiển thị: "NLBH câu 6". Bộ 713 hiển thị "STT 36".
- `x.e` giải thích, `x.m` mẹo nhớ, `x.cc` căn cứ pháp lý, `x.f` lưu ý đáp án (hiện chữ đỏ, dùng khi đáp án khác file gốc), `x.n` ghi chú trong file gốc.

`de` – chặng: mỗi chặng 40 câu, các chủ đề chia đều theo tỷ lệ của cả bộ, mỗi câu thuộc đúng 1 chặng.
- Bộ 713: 18 chặng (17 × 40 + 1 × 33). Bộ 201: 5 chặng (4 × 40 + 1 × 41).

`tips` – mỗi mục `{"h": tiêu đề, "note"?, "items"?: [{"t","b","ids"}], "rows"?: [[nguồn, nội dung, con số, [ids]]]}`.
- Bộ 713: Mẹo đọc đề và chọn đáp án (5), Con số phải thuộc (17), Các cặp khái niệm dễ nhầm (14).
- Bộ 201: Mẹo theo dạng đáp án (4), Con số cần nhớ (12), Mẹo nhớ nội dung (12).
- Mục "phương án tổ hợp" có số liệu đếm theo đáp án. Khi đổi đáp án của câu có phương án "A, B đúng"… phải đếm lại số liệu trong mục này.

`sim` – nhóm câu tương tự: `{"t": tên nhóm, "ids", "k": "trap"|"same", "h": {id: đề có <mark> tô chỗ khác nhau}}`.
- `trap` = Dễ nhầm (đáp án khác nhau), `same` = Cùng đáp án. Chỉ gom trong từng bộ, không gom chéo 201 với 713.
- Bộ 713: 93 nhóm (61 dễ nhầm, 32 cùng đáp án). Bộ 201: 32 nhóm (28 / 4).
- Đổi đáp án một câu trong nhóm `same` thì phải xem lại nhóm đó còn "cùng đáp án" không.

## 4. Chức năng (theo bản phác thảo đã duyệt)

- Lần đầu mở: miễn trừ trách nhiệm 7 mục (bắt buộc tick) + nhập tên người học. Mục 2 giữ đúng câu đã duyệt.
- Trang đầu: thẻ Bộ 201, Bộ 713 (tiến độ, chặng đang học), thẻ Thi thử tổng hợp, nút Miễn trừ trách nhiệm, nút Cài lên màn hình chính.
- Trong mỗi bộ có 5 tab. Điện thoại: thanh dưới đáy. Máy tính (≥ 900px): thanh trên cùng, có nút đổi bộ 201/713.
  1. **Luyện tập** theo chặng, báo đúng sai ngay, tự nhớ vị trí. Hết chặng hiện điểm và nút sang chặng tiếp. Có chế độ "luyện riêng" (theo chủ đề, mẹo, nhóm câu tương tự). Nút "Làm lại bộ từ đầu" xóa câu đã làm, câu sai, vị trí; giữ lịch sử thi.
  2. **Thi thử**: 40 câu, 60 phút, đạt từ 75% số câu (40 câu → 30). Ba kiểu:
     - Đề tổng hợp: 26 câu bộ 201 + 14 câu bộ 713 lấy từ các chủ đề nghiệp vụ (bỏ "Kiến thức chung về bảo hiểm" và "Chưa phân loại"). Tỷ lệ này KHÔNG hiện trên màn hình (yêu cầu của chủ dự án). Hằng số `MIX201`, `MIXN`, `MIX713X` trong `src.html`.
     - Chỉ một bộ: 40 câu ngẫu nhiên.
     - Thi theo chặng.
     Mỗi người chỉ có 1 bài thi đang làm dở tại một thời điểm.
  3. **Câu sai**: ôn lại câu sai; trả lời đúng thì câu bị bỏ khỏi danh sách khi chuyển câu.
  4. **Tiến độ**: tổng câu đã làm, % đúng, số chặng xong, gợi ý chủ đề yếu nhất (≥ 5 câu đã làm, đúng < 75%), danh sách đủ chủ đề – chạm để luyện riêng.
  5. **Tra cứu**: ô tìm kiếm (không cần dấu, tìm theo số câu hoặc từ khóa) + 2 mục Mẹo thi / Câu tương tự nhau.
- Người học: nhiều người dùng chung một máy, chọn tên, không mật khẩu. Thêm, đổi tên, xóa (bấm 2 lần).
- Giao diện sáng / tối / tự động. Màu chính xanh navy `#13294B`; đúng xanh lá, sai đỏ, mẹo hổ phách. Font Be Vietnam Pro.
- Phím tắt máy tính: A–E chọn đáp án, ← → chuyển câu.

## 5. Lưu trữ trên máy học viên (`localStorage`)

- `odl-g`: `{theme, ok (đã đồng ý miễn trừ), mig (đã chuyển dữ liệu cũ)}`
- `odl-u`: `{l: [{i, n}], c}` – danh sách người học và người đang dùng.
- `odl-p-<id người học>`: `{b: {"201": BS, "713": BS}, exam, hist}`, trong đó `BS = {ans: {id: true/false}, wrong: [id], pos: {}, ch, set}`.
- Bài thi dùng mã câu dạng `"201:12"`, `"713:36"`.
- Hàm `migrate()` đọc dữ liệu của 2 ứng dụng cũ (khóa `dlbh*`, `dlbh-nlpl*`). Hai ứng dụng cũ đã xóa và chưa gửi học viên, nên hàm này chỉ để phòng; có thể bỏ.

Đổi cấu trúc lưu trữ thì phải viết thêm bước chuyển dữ liệu, để học viên không mất tiến độ.

## 6. Nhật ký chỉnh nội dung (đã được chủ dự án duyệt)

Bộ 201:
- Đổi đáp án: NLBH6 A→B; NLBH45 D→E; PLBH3 D→B; PLBH37 D→A; PLBH54 C→A; PLBH59 B→C; PLBH66 C→A; PLBH91 D→B; PLBH139 C→A.
- Bổ sung đáp án cho câu file gốc không có: NLBH15 → D; NLBH53 → D. Hai câu này nằm ở chặng 5 (41 câu).
- Sửa chính tả "thông quá" → "thông qua" (NLBH câu 1).

Bộ 713:
- Đổi đáp án: STT 186 A→C; 508 B→A; 698 D→A; 704 A→B.
- Đổi đáp án (12/2026): STT 36 B→C; 177 C→B; 356 C→A; 589 B→A; 599 A→C; 677 A→D; 690 A→D. Các câu này có `x.f` ghi "File gốc ghi đáp án …".
- STT 606, 607, 624: cập nhật căn cứ theo NĐ 220/2026 (sửa Điều 33) và NĐ 105/2025 (sửa Điều 28).
- Căn cứ loại trừ ITC Hulls 1/11/95: điều 8.4.2 (không phải 8.4.3).
- STT 435 và 437 KHÔNG trùng: 435 là tổn thương 31% đến dưới 81% (tạm ứng 10%), 437 là tử vong hoặc tổn thương từ 81% (tạm ứng 30%), Điều 12 khoản 3 NĐ 67/2023/NĐ-CP.

## 7. Nguyên tắc khi sửa

- Không bịa đáp án, số liệu hay căn cứ. Đổi đáp án phải có căn cứ và được chủ dự án duyệt; ghi vào mục 6.
- Giữ nguyên câu chữ trong file gốc, chỉ sửa lỗi chính tả, dấu.
- Sửa xong phải kiểm tra trên khung điện thoại (390px) và máy tính (1280px): không lỗi JS, các tab chạy, thi thử nộp bài được.
- Bản xem trước trên Claude (artifact "Ôn thi Đại lý Bảo hiểm (bản gộp 201 + 713)") chỉ để xem thử; link gửi học viên là link GitHub ở mục 1.
