# Phân tích và thiết kế: bảng test cho hàm lọc hàng sắp hết

## 1. Phân tích Input / Output

### 1.1. `groups_of(case)`
- **Input:** một dòng `((stock, threshold), expected)`; stock là list các cặp (mã hàng, số tồn).
- **Output:** list tên các nhóm biên, theo thứ tự `GROUPS`.
- **Trường hợp thường:** một dòng có thể thuộc không nhóm nào hoặc nhiều nhóm. `có trùng` xét hai số tồn bằng nhau; `đã xếp hoặc đảo ngược` xét danh sách mã tăng dần hoặc giảm dần, chỉ khi có ít nhất hai dòng.
- **Bẫy 1:** phải trả về tất cả nhóm phù hợp, không dừng ở nhóm đầu tiên. Ví dụ C, B, A đều tồn 6, threshold 5 thuộc ba nhóm: có trùng, đã xếp hoặc đảo ngược, không tồn tại.
- **Bẫy 4:** nhóm không tồn tại được xác định khi stock khác rỗng và expected rỗng.

### 1.2. `missing_groups(cases)`
- **Input:** list các dòng test.
- **Output:** list nhóm chưa xuất hiện, theo thứ tự `GROUPS`.
- **Trường hợp thường:** gom hợp các nhóm của mọi dòng rồi lấy phần còn thiếu.
- **Bẫy 1:** mỗi dòng có thể đóng góp nhiều nhóm.
- **Bảng rỗng:** không có nhóm nào được bao phủ nên trả về toàn bộ `GROUPS`.

### 1.3. `first_kill(cases, func)`
- **Input:** list test và hàm cần thử, được gọi với stock và threshold.
- **Output:** số thứ tự từ 1 của dòng đầu tiên mà kết quả khác expected hoặc phát sinh exception; nếu không có thì None.
- **Trường hợp thường:** duyệt lần lượt và dừng tại dòng lỗi đầu tiên.
- **Bẫy 2:** bắt exception trong từng lần gọi; exception cũng được tính là bắt lỗi.
- **Bẫy 3:** truyền `stock.copy()` để hàm thử có sửa list cũng không làm thay đổi bảng gốc.
- **Bảng rỗng:** không có dòng nào để thử nên trả None.

### 1.4. `table_report(cases, reference, buggy)`
- **Input:** bảng test, hàm chuẩn và danh sách hàm lỗi.
- **Output:** list chuỗi gồm số dòng/kết quả bản chuẩn, nhóm còn thiếu và kết quả từng bản lỗi.
- **Trường hợp thường:** bản chuẩn đạt khi first_kill trả None; mỗi bản lỗi được thử độc lập.
- **Bẫy 4:** nếu reference không khớp expected, dòng báo cáo đầu tiên phải ghi `sai ở dòng k`.
- **Bảng thiếu nhóm / bản lỗi lọt:** ghi chính xác nhóm thiếu hoặc LỌT, không làm dừng báo cáo.

## 2. Phân tích bốn bản lỗi

| Bản lỗi | Dòng lệnh sai | Nhóm biên / điều kiện | Dữ liệu nhỏ nhất làm lộ lỗi | Kết quả đúng / sai |
|---|---|---|---|---|
| 1 | `quantity <= threshold` | Số tồn đúng bằng ngưỡng | `[("A", 5)]`, threshold 5 | Đúng `[]`; sai `["A"]`. Nhầm < thành <=. |
| 2 | Trả list theo thứ tự duyệt, không sorted | Mã hàng đảo ngược | `[("B", 1), ("A", 1)]`, threshold 2 | Đúng `["A", "B"]`; sai `["B", "A"]`. |
| 3 | `min(...)` trên stock rỗng | Nhóm rỗng | `[]`, threshold 1 | Đúng `[]`; sai phát sinh ValueError. |
| 4 | `0 < quantity < threshold` | Hàng tồn 0 | `[("A", 0)]`, threshold 1 | Đúng `["A"]`; sai `[]`. |

Mỗi ví dụ là tối thiểu theo số bản ghi: bản 1 và 4 cần một hàng; bản 3 cần stock rỗng; bản 2 cần ít nhất hai mã để thấy sai thứ tự.

## 3. Thiết kế bảng CASES

| Dòng | stock, threshold | Expected tính tay | Nhóm biên | Bắt bản lỗi |
|---|---|---|---|---|
| 1 | `([], 5)` | `[]` | rỗng | Bản 3: min() trên stock rỗng báo ValueError. |
| 2 | `([(A, 9)], 5)` | `[]` | một phần tử, không tồn tại | Kiểm tra hàng tồn lớn hơn ngưỡng không bị lấy. |
| 3 | `([(A, 5), (B, 1), (C, 1)], 5)` | `[B, C]` | có trùng, đã xếp | Bản 1: A có tồn đúng bằng ngưỡng nhưng không được lấy. |
| 4 | `([(B, 0), (A, 2)], 5)` | `[A, B]` | đã xếp hoặc đảo ngược | Bản 2: sai thứ tự; bản 4: bỏ sót hàng tồn 0. |
| 5 | `([(A, 1)], 5)` | `[A]` | một phần tử | Kiểm tra trường hợp một hàng cần lọc. |

Tính tay:
- Dòng 1: stock rỗng nên kết quả rỗng.
- Dòng 2: 9 < 5 sai, không chọn A.
- Dòng 3: A có 5 < 5 sai; B và C có 1 < 5 đúng, kết quả [B, C].
- Dòng 4: B có 0 < 5 và A có 2 < 5; sắp mã tăng dần được [A, B].
- Dòng 5: A có 1 < 5 nên kết quả [A].

Bảng gồm 5 dòng, đủ cả năm nhóm. Dòng 3 vừa có số tồn trùng vừa có số tồn đúng ngưỡng để bắt bản 1. Dòng 4 có mã đầu vào đảo ngược và hàng tồn 0 để bắt bản 2 và 4.

## 4. Giải thuật first_kill và lưu đồ

### 4.1. Các bước
- **B1:** Nhận cases và func.
- **B2:** Duyệt từng dòng theo thứ tự, đánh số từ 1.
- **B3:** Tách stock, threshold và expected.
- **B4:** Tạo bản sao stock bằng `stock.copy()`, gọi func với bản sao và threshold.
- **B5:** Nếu lời gọi phát sinh exception, trả số thứ tự hiện tại.
- **B6:** Nếu kết quả khác expected, trả số thứ tự hiện tại.
- **B7:** Nếu khớp, chuyển sang dòng kế tiếp.
- **B8:** Duyệt hết mà không có lỗi thì trả None.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Duyệt dòng test theo thứ tự]
    B --> C{Còn dòng test?}
    C -- Không --> H[Trả về None]
    C -- Có --> D[Tạo stock.copy và gọi func]
    D --> E{Có exception?}
    E -- Có --> I[Trả số thứ tự dòng hiện tại]
    E -- Không --> F{Kết quả khác expected?}
    F -- Có --> I
    F -- Không --> G[Chuyển sang dòng tiếp theo]
    G --> C
    H --> J([Kết thúc])
    I --> J
```

Bản sao bảo vệ dữ liệu bảng gốc; bắt exception ở từng lượt giúp công cụ tiếp tục đánh giá các dòng còn lại.
