# PHÂN TÍCH & THIẾT KẾ — GARENA LIÊN QUÂN BẢNG XẾP HẠNG MÙA 30

## 1. Input / Output từng chức năng (Trường hợp thường & Bẫy dữ liệu)

Mỗi phần tử trong danh sách đăng ký `players` có dạng `[ten, diem]`, sắp xếp theo quy tắc: **điểm cao trước; bằng điểm thì chỉ số đăng ký nhỏ hơn (đăng ký trước) xếp trước**. Hạng tính theo hệ `1`-based (`1` đến `n`).

### Chức năng 1 — Xem top k
* **Input:** Số nguyên dương `k` (ví dụ `6`). Nếu `k > len(players)`, trả về toàn bộ bảng xếp hạng (`n` người). Nếu danh sách rỗng -> trả về `[]` (không in dòng lỗi/hạng).
* **Output (thường):** Liệt kê tối đa `k` người đầu bảng theo dạng `<hạng>. <tên> - <điểm> điểm`.
* **Bẫy 1 (Bằng điểm):** `ShadowFox` và `KiraVN` cùng `2350` điểm -> `ShadowFox` đứng trước (`1. ShadowFox - 2350 điểm`, `2. KiraVN - 2350 điểm`).
* **Bẫy 5 (`k` không hợp lệ):** `k` không phải số nguyên dương (`0`, `-2`, chữ...) -> In `Lỗi: Số người phải là số nguyên dương` và quay lại menu chính.

### Chức năng 2 — Cập nhật điểm sau trận
* **Input:** Tên người chơi (khớp không phân biệt hoa/thường, bỏ khoảng trắng đầu/cuối) và điểm trận là số nguyên trong `[-100, 100]` (ví dụ `+25`, `-40`).
* **Output (thường):** Cập nhật `diem = max(0, diem + delta)`, in:
  `<tên> có <điểm_mới> điểm, hạng <h>/<n>.`
* **Bẫy 4 (Điểm không âm):** Trừ vượt quá số điểm hiện có -> Điểm dừng ở `0`.
* **Bẫy 5 (Nhập sai):**
  * Không tìm thấy người chơi -> In `Lỗi: Không tìm thấy người chơi.`
  * Điểm trận ngoài `[-100, 100]` hoặc không phải số nguyên -> In `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100.`

### Chức năng 3 — Tra cứu hạng
* **Input:** Tên người chơi (không phân biệt hoa/thường).
* **Output (thường):** In `Hạng của <tên>: <h>/<n> (<điểm> điểm).`
* **Bẫy 5 (Tên không có):** In `Lỗi: Không tìm thấy người chơi.`

### Chức năng 4 — Đo so sánh bản cũ và bản mới
* **Input:** Gọi `benchmark()` với `make_big_players(n)` tại `n = 500, 1000, 2000`.
* **Output:** Bảng đo thời gian tra hạng bằng `timeit`:
  `n | bản cũ (ms) | bản mới (ms)` kèm hệ số tăng `(x...)`.

### Chức năng 5 — Thoát
* **Input:** Chọn `5` trên menu chính.
* **Output:** In `Đã khóa bảng xếp hạng. GG!` và kết thúc chương trình.

### Bẫy 5 — Menu sai
* Chọn sai ở menu chính -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

---

## 2. Luồng chương trình (Mã giả)

```text
players = make_players()
Vòng lặp chính:
  In menu chính (1..5)
  Đọc choice = input("Chọn chức năng (1-5): ").strip()
  Nếu choice == "1":
    Đọc raw_k = input("Số người: ").strip()
    Kiểm tra k là số nguyên dương (> 0):
      Nếu sai -> In "Lỗi: Số người phải là số nguyên dương", tiếp tục vòng lặp chính
    top_list = top_fast(players, k)
    Với idx, (ten, diem) từ 1..len(top_list):
      In "<idx>. <ten> - <diem> điểm"
  Ngược lại nếu choice == "2":
    Đọc ten_in = input("Tên người chơi: ").strip()
    Đọc delta_in = input("Điểm trận (+/-): ").strip()
    Tìm người chơi khớp tên (case-insensitive):
      Nếu không có -> In "Lỗi: Không tìm thấy người chơi.", tiếp tục
    Kiểm tra delta_in là số nguyên trong [-100, 100]:
      Nếu sai -> In "Lỗi: Điểm trận phải là số nguyên từ -100 đến 100.", tiếp tục
    Cập nhật diem = max(0, diem + delta)
    Tính rank_mới, total = rank_fast(players, ten_chuan)
    In "<ten_chuan> có <diem> điểm, hạng <rank_mới>/<total>."
  Ngược lại nếu choice == "3":
    Đọc ten_in = input("Tên người chơi: ").strip()
    Tìm người chơi khớp tên (case-insensitive):
      Nếu không có -> In "Lỗi: Không tìm thấy người chơi.", tiếp tục
    Tính rank, total = rank_fast(players, ten_chuan)
    In "Hạng của <ten_chuan>: <rank>/<total> (<diem> điểm)."
  Ngược lại nếu choice == "4":
    Gọi benchmark()
  Ngược lại nếu choice == "5":
    In "Đã khóa bảng xếp hạng. GG!"
    Thoát vòng lặp
  Ngược lại:
    In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

3. Phân tích top_slow, rank_slow và thiết kế top_fast, rank_fastPhân tích bản cũ (top_slow, rank_slow)Trong top_slow(players, k): Sắp xếp toàn bộ n phần tử theo điểm giảm dần (và giữ thứ tự đăng ký) rồi cắt k phần tử đầu -> tốn $O(n \log n)$ thời gian và $O(n)$ bộ nhớ cho danh sách đã sắp xếp.Trong rank_slow(players, target_name): Với mỗi lần tra cứu hạng của 1 người, bản cũ dựng lại toàn bộ bảng xếp hạng đã sắp xếp (O(n log n)) rồi duyệt tìm target_name (O(n)). Vì vậy tra cứu một người vẫn tốn chi phí như dựng cả bảng xếp hạng ($O(n \log n)$ mỗi truy vấn), dẫn đến quá tải khi hàng trăm nghìn người chơi cùng mở app xem hạng.

Thiết kế bản mới (top_fast, rank_fast)top_fast(players, k):Nếu k <= 0 hoặc not players, trả về [].Dùng sorted(players, key=lambda item: -item[1])[:k]. Vì Python sorted dùng Timsort (ổn định), các phần tử có cùng -item[1] (cùng điểm) giữ nguyên thứ tự xuất hiện ban đầu trong players (ai đăng ký trước xếp trước), mà không làm đổi danh sách players gốc.rank_fast(players, target_name):Không sắp xếp toàn bộ danh sách (O(n log n) bị loại bỏ hoàn toàn cho thao tác tra hạng).Đầu tiên tìm target_idx và target_score của target_name trong một lượt duyệt $O(n)$. Nếu không tìm thấy, báo lỗi không tồn tại.Hạng của người chơi tại target_idx với điểm target_score chính là 1 cộng với số người j trong players xếp trước người đó:Người có điểm cao hơn hẳn (players[j][1] > target_score), hoặcNgười bằng điểm (players[j][1] == target_score) nhưng đăng ký trước (j < target_idx).Chỉ cần một lượt duyệt $O(n)$ với vài phép so sánh số nguyên, không cấp phát bảng xếp hạng phụ, trả về (rank, len(players)) rất nhanh kể cả với 200.000 người chơi.

4. Nghiên cứu mở rộng: Thuật toán sắp xếp của Python (Timsort)Tính ổn định (Stability) là gì và vì sao top_fast cần nó?Tính ổn định của thuật toán sắp xếp nghĩa là: nếu hai phần tử có khóa sắp xếp bằng nhau (ở đây là cùng điểm xếp hạng), chúng giữ nguyên thứ tự tương đối ban đầu so với trước khi sắp xếp.Trong giải đấu Liên Quân, khi hai người chơi cùng điểm (ví dụ ShadowFox và KiraVN cùng 2350 điểm), luật quy định ai đăng ký trước xếp trước. Nhờ Timsort ổn định, khi sắp xếp theo -diem, người xuất hiện trước trong danh sách đăng ký luôn đứng trước người cùng điểm xuất hiện sau mà không cần viết thêm khóa phụ phức tạp.Vì sao Timsort chạy rất nhanh trên dữ liệu gần như đã xếp?Timsort chia mảng thành các đoạn đơn điệu tự nhiên gọi là run (dãy tăng dần hoặc giảm dần nghiêm ngặt; dãy giảm được đảo ngược thành tăng), sau đó mở rộng các run ngắn bằng Binary Insertion Sort (tận dụng dữ liệu đã có trật tự cục bộ) và gộp các run theo chiến lược cân bằng kích thước.Khi dữ liệu đã xếp hoặc gần như đã xếp, số lượng run rất ít (thậm chí chỉ 1 run duy nhất cho mảng đã xếp hoàn toàn), nên số phép so sánh và gộp giảm mạnh, tiến gần độ phức tạp tuyến tính $O(n)$ thay vì phải làm toàn bộ công việc của $O(n \log n)$.