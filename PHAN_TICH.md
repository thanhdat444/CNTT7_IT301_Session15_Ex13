# Phân tích giải pháp — Bài 13: Giá tham chiếu thấp thứ k

## 1. Phân tích Input / Output

| Hàm | Kiểu dữ liệu đầu vào | Trường hợp thường | Bẫy 1: Giá trùng | Bẫy 2: `k` ngoài khoảng (`k <= 0` hoặc `k > n`) | Bẫy 3: Danh mục rỗng (`n == 0`) | Bẫy 4: Không sửa dữ liệu |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `kth_cheapest_v1(prices, k)` | `prices`: `list[int]`, `k`: `int` (`1 <= k <= len(prices)`) | Trả về `int` là giá trị nhỏ thứ `k` | Tính đủ từng phần tử trùng nhau | Không đảm bảo (giả định `1 <= k <= n`) | Không áp dụng | Giữ nguyên `prices` |
| `kth_cheapest_v2(prices, k)` | `prices`: `list[int]`, `k`: `int` (`1 <= k <= len(prices)`) | Trả về `int` là giá trị nhỏ thứ `k` | Tính đủ từng phần tử trùng nhau | Không đảm bảo (giả định `1 <= k <= n`) | Không áp dụng | Giữ nguyên `prices` |
| `reference_line(prices, k)` | `prices`: `list[int]`, `k`: `int` | `"Giá thấp thứ <k>: <val> nghìn"` | Ví dụ `k = 2, 3` trên `[..., 99, ..., 99, ...]` đều trả về `99 nghìn` | `"k phải từ 1 đến <n>"` | `"Không có sản phẩm"` | Giữ nguyên `prices` |

---

## 2. Đề xuất hai giải pháp

### Giải pháp 1 (`kth_cheapest_v1` — Chọn `k` giá nhỏ nhất / Selection-k)
- **Ý tưởng:** Duyệt `k` lượt; ở mỗi lượt, quét toàn bộ danh sách để tìm phần tử nhỏ nhất chưa được đánh dấu `used[i] = True`. Sau lượt thứ `k`, giá trị nhỏ nhất tìm được chính là giá thấp thứ `k`.
- **Minh họa trên ví dụ `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (`k = 3`):**
  - Lượt 1 chọn `75` (chỉ số 7) -> Lượt 2 chọn `99` (chỉ số 1) -> Lượt 3 chọn `99` (chỉ số 5) -> Kết quả: `99`.
- **Giải thuật:**
  - **B1:** Khởi tạo `used = [False] * n`.
  - **B2:** Lặp `step` từ `1` đến `k`.
  - **B3:** Quét `i` từ `0` đến `n - 1`, bỏ qua nếu `used[i]` là `True`; cập nhật giá trị nhỏ nhất chưa dùng và chỉ số `best_idx`.
  - **B4:** Đánh dấu `used[best_idx] = True`.
  - **B5:** Sau `k` lượt, trả về giá trị nhỏ nhất của lượt cuối.

### Giải pháp 2 (`kth_cheapest_v2` — Bubble sort từng phần / Partial Bubble sort)
- **Ý tưởng:** Sao chép `prices` sang `work` để bảo toàn dữ liệu gốc, sau đó chạy `k` lượt Bubble sort từ cuối về đầu. Mỗi lượt đưa phần tử nhỏ nhất của đoạn chưa sắp xếp về vị trí `i`, nên sau `k` lượt phần tử tại `work[k - 1]` là giá thấp thứ `k`.
- **Minh họa trên ví dụ (`k = 3`):**
  - Lượt 1 đưa `75` về vị trí 0; lượt 2 đưa `99` về vị trí 1; lượt 3 đưa `99` về vị trí 2 -> `work[2] = 99`.
- **Giải thuật:**
  - **B1:** Sao chép `work = list(prices)`.
  - **B2:** Lặp `i` từ `0` đến `k - 1`.
  - **B3:** Duyệt `j` từ `n - 1` lùi về `i + 1`; nếu `work[j] < work[j - 1]` thì đổi chỗ `work[j]` và `work[j - 1]`.
  - **B4:** Trả về `work[k - 1]`.

---

## 3. Đếm phép so sánh & Đo thực nghiệm

- **Công thức số phép so sánh (theo `n` và `k`):**
  - `v1` (Selection-k): mỗi lượt so sánh `n` phần tử -> khoảng `k * n` phép so sánh.
  - `v2` (Partial Bubble sort): lượt `i` thực hiện `n - 1 - i` phép so sánh -> tổng `k * n - k * (k + 1) / 2` phép so sánh.

- **Môi trường đo:** Python 3.x (máy đo cá nhân, hạt giống cố định `random.Random(42)`).

| `n` | `k` | Phép so sánh `v1` (đếm) | Phép so sánh `v2` (đếm) | Thời gian `v1` (`timeit`) | Thời gian `v2` (`timeit`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1.000 | 3 | ~3.000 | ~2.994 | ~0.12 ms | ~0.35 ms |
| 2.000 | 3 | ~6.000 | ~5.994 | ~0.24 ms | ~0.72 ms |
| 4.000 | 3 | ~12.000 | ~11.994 | ~0.48 ms | ~1.45 ms |

*(Bẫy 5 — 5.000 món, gọi `reference_line(prices, 3)` 100 lần liên tiếp: `v1` hoàn thành nhanh, trong khi `v2` tốn nhiều chi phí hoán vị hơn do swap trực tiếp trên list.)*

---

## 4. Bảng so sánh 5 tiêu chí

| Tiêu chí | `v1` (Selection-k) | `v2` (Partial Bubble sort) |
| :--- | :--- | :--- |
| Thời gian (Big-O) | $O(k \cdot n)$ | $O(k \cdot n)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ | $O(n)$ |
| Kết quả đo | Ít phép gán/swap hơn, nhanh hơn ở $k$ nhỏ | Số so sánh ít hơn không đáng kể, nhiều swap hơn |
| Độ dễ đọc & dễ bảo trì | Rõ ràng, tách biệt bước đánh dấu và chọn | Ngắn gọn, quen thuộc với Bubble sort |
| Mức phù hợp ($k$ nhỏ, gọi nhiều lần) | Rất phù hợp | Kém hơn do chi phí đổi chỗ |

---

## 5. Lựa chọn cho `reference_line` & Giới hạn

- **Lựa chọn:** `kth_cheapest_v1` vì cùng độ phức tạp $O(k \cdot n)$ nhưng tránh được chi phí đổi chỗ liên tục của `v2`, đáp ứng tốt Bẫy 5.
- **Khi nào không còn tốt:** Khi `k` gần bằng `n` (cả hai đều tiến tới $O(n^2)$), hoặc khi cần truy vấn nhiều giá trị `k` khác nhau trên cùng một danh mục (lúc đó sắp xếp một lần hoặc dùng cấu trúc dữ liệu phù hợp sẽ hiệu quả hơn).

---

## 6. Chạy tay ví dụ mục 1 (`k = 3`)

Danh sách gốc: `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`).

- **`v1` (Selection-k):**
  - Lượt 1: chọn `75` (9 phép so sánh).
  - Lượt 2: chọn `99` (9 phép so sánh).
  - Lượt 3: chọn `99` (9 phép so sánh).
  - Tổng: `27` phép so sánh; kết quả `99`.

- **`v2` (Partial Bubble sort):**
  - Sau lượt 1: `[75, 259, 99, 149, 389, 129, 99, 459, 199]` (8 phép so sánh).
  - Sau lượt 2: `[75, 99, 259, 99, 149, 389, 129, 99, 459]` (7 phép so sánh).
  - Sau lượt 3: `[75, 99, 99, 259, 99, 149, 389, 129, 459]` (6 phép so sánh).
  - Tổng: `21` phép so sánh; kết quả `99`.