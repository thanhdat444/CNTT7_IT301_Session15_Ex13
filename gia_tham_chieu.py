"""Giá tham chiếu thấp thứ k cho người bán trên Lazada."""


def kth_cheapest_v1(prices, k):
    """Tìm giá thấp thứ k bằng cách chọn lần lượt k giá nhỏ nhất (Selection-k).

    Ý tưởng: Lặp k lần, mỗi lần quét toàn bộ danh sách để tìm phần tử nhỏ
    nhất chưa được đánh dấu đã dùng, lưu lại giá trị đó ở lượt thứ k.
    Độ phức tạp thời gian: O(k * n). Độ phức tạp không gian phụ: O(n) cho mảng đánh dấu.
    """
    n = len(prices)
    used = [False] * n
    current_min = 0

    for _ in range(k):
        found = False
        for i in range(n):
            if used[i]:
                continue
            if not found or prices[i] < current_min:
                current_min = prices[i]
                best_idx = i
                found = True
        used[best_idx] = True

    return current_min


def kth_cheapest_v2(prices, k):
    """Tìm giá thấp thứ k bằng cách sao chép rồi sắp xếp nổi bọt từng phần (Bubble sort).

    Ý tưởng: Tạo bản sao của danh sách giá để không làm đổi dữ liệu gốc, sau đó
    chạy k lượt Bubble sort đẩy giá nhỏ nhất của từng lượt về đầu mảng.
    Độ phức tạp thời gian: O(k * n). Độ phức tạp không gian phụ: O(n) cho bản sao.
    """
    n = len(prices)
    work = list(prices)

    for i in range(k):
        for j in range(n - 1, i, -1):
            if work[j] < work[j - 1]:
                work[j], work[j - 1] = work[j - 1], work[j]

    return work[k - 1]


def reference_line(prices, k):
    """Trả về dòng hiển thị giá tham chiếu theo thứ tự kiểm tra bẫy."""
    n = len(prices)
    if n == 0:
        return "Không có sản phẩm"
    if k < 1 or k > n:
        return f"k phải từ 1 đến {n}"

    value = kth_cheapest_v1(prices, k)
    return f"Giá thấp thứ {k}: {value} nghìn"


if __name__ == "__main__":
    sample_prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]

    for k in (1, 2, 3, 9):
        v1_val = kth_cheapest_v1(sample_prices, k)
        v2_val = kth_cheapest_v2(sample_prices, k)
        print(f"{reference_line(sample_prices, k)} | {v1_val} {v2_val}")

    print(reference_line(sample_prices, 0))
    print(reference_line(sample_prices, 10))
    print(reference_line([], 3))
    print(f"List gốc: {sample_prices}")