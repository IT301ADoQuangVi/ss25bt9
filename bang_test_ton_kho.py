"""Bảng test cho hàm lọc hàng sắp hết trên KiotViet, và công cụ đánh giá một bảng test."""

GROUPS = ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def low_stock(stock, threshold):
    """Có sẵn. Bản đúng: list mã hàng có tồn nhỏ hơn threshold, theo mã tăng dần; stock là list (mã, tồn)."""
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v1(stock, threshold):
    """Có sẵn. Bản lỗi 1."""
    return sorted(code for code, quantity in stock if quantity <= threshold)


def low_stock_v2(stock, threshold):
    """Có sẵn. Bản lỗi 2."""
    return [code for code, quantity in stock if quantity < threshold]


def low_stock_v3(stock, threshold):
    """Có sẵn. Bản lỗi 3."""
    if min(quantity for code, quantity in stock) >= threshold:
        return []
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v4(stock, threshold):
    """Có sẵn. Bản lỗi 4."""
    return sorted(code for code, quantity in stock if 0 < quantity < threshold)


BUGGY = [low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4]
WEAK = [(([('SP01', 2), ('SP02', 9)], 5), ['SP01']), (([('SP01', 1), ('SP02', 3), ('SP03', 8)], 4), ['SP01', 'SP02'])]

CASES = [
    (([], 5), []),  # Nhóm rỗng; bắt bản lỗi 3 vì min() trên stock rỗng báo ValueError.
    (([("A", 9)], 5), []),  # Nhóm một phần tử và không tồn tại; kiểm tra hàng tồn lớn hơn ngưỡng.
    (([("A", 5), ("B", 1), ("C", 1)], 5), ["B", "C"]),  # Nhóm có trùng và đã xếp; bắt bản lỗi 1 do tồn đúng bằng threshold.
    (([("B", 0), ("A", 2)], 5), ["A", "B"]),  # Nhóm đảo ngược; bắt bản lỗi 2 do sai thứ tự và bản lỗi 4 do bỏ hàng tồn 0.
    (([("A", 1)], 5), ["A"]),  # Nhóm một phần tử; kiểm tra trường hợp có hàng cần lọc.
]


def groups_of(case):
    """Các nhóm biên mà một dòng ((stock, threshold), expected) thuộc về, theo thứ tự của GROUPS."""
    (stock, threshold), expected = case
    groups = []

    if len(stock) == 0:
        groups.append("rỗng")
    if len(stock) == 1:
        groups.append("một phần tử")
    if len(stock) >= 2:
        quantities = [quantity for code, quantity in stock]
        if len(quantities) != len(set(quantities)):
            groups.append("có trùng")
        codes = [code for code, quantity in stock]
        if codes == sorted(codes) or codes == sorted(codes, reverse=True):
            groups.append("đã xếp hoặc đảo ngược")
    if stock and not expected:
        groups.append("không tồn tại")

    return [group for group in GROUPS if group in groups]


def missing_groups(cases):
    """Các nhóm biên chưa có dòng nào trong bảng, theo thứ tự của GROUPS."""
    covered = set()
    for case in cases:
        covered.update(groups_of(case))
    return [group for group in GROUPS if group not in covered]


def first_kill(cases, func):
    """Số thứ tự (từ 1) của dòng đầu tiên làm func trả khác kết quả mong đợi hoặc báo lỗi; không có thì None."""
    for index, ((stock, threshold), expected) in enumerate(cases, start=1):
        try:
            actual = func(stock.copy(), threshold)
        except Exception:
            return index
        if actual != expected:
            return index
    return None


def table_report(cases, reference, buggy):
    """Các dòng đánh giá bảng test: bản đúng, nhóm còn thiếu, từng bản lỗi bị bắt ở dòng nào."""
    reference_kill = first_kill(cases, reference)
    if reference_kill is None:
        report = [f"{len(cases)} dòng, bản đúng: đạt cả"]
    else:
        report = [f"{len(cases)} dòng, bản đúng: sai ở dòng {reference_kill}"]

    missing = missing_groups(cases)
    report.append("nhóm còn thiếu: " + (", ".join(missing) if missing else "không"))

    for number, func in enumerate(buggy, start=1):
        killed_at = first_kill(cases, func)
        result = f"bị bắt ở dòng {killed_at}" if killed_at is not None else "LỌT"
        report.append(f"bản lỗi {number}: {result}")

    return report


if __name__ == "__main__":
    print("Bảng của đồng nghiệp:")
    for line in table_report(WEAK, low_stock, BUGGY):
        print(" ", line)
    print("Bảng của bạn:")
    for line in table_report(CASES, low_stock, BUGGY):
        print(" ", line)
