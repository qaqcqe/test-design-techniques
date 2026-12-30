# Tìm test case bị bỏ sót khi review PR

[English](README.md) · [Xem skill trên skills.sh](https://skills.sh/qaqcqe/test-design-techniques/missing-test-cases)

Test vẫn xanh nếu nút Lưu hoạt động nhưng giỏ hàng mất dữ liệu sau khi tải lại. Đưa yêu cầu, đoạn code thay đổi và test hiện có cho `missing-test-cases`. Skill hướng dẫn agent rà 14 nhóm rủi ro và chỉ ra điều test chưa kiểm tra.

## Cài riêng skill

Chạy trong thư mục dự án và chọn agent đang dùng.

```bash
npx skills add qaqcqe/test-design-techniques --skill missing-test-cases
```

## Thử ngay với Playwright

Dán nội dung sau vào agent. Ví dụ này không cần website hay tài khoản thật.

> Dùng missing-test-cases để review. Giỏ hàng có một sản phẩm giá 100.000đ. Khi đổi số lượng thành 2, tạm tính phải cập nhật ngay. Sau khi bấm Lưu và tải lại trang, số lượng và tạm tính phải được giữ nguyên. Test Playwright hiện tại chỉ kiểm tra nút Lưu có thể bấm được. Nêu hai lỗi quan trọng nhất có thể lọt qua, dữ liệu đầu vào và assertion tương ứng. Chỉ phân tích, không sửa file hay chạy trình duyệt.

| Thời điểm | Kết quả cần kiểm tra | Lỗi có thể phát hiện |
|---|---|---|
| Vừa đổi số lượng | Tạm tính bằng 200.000đ | Giá chưa được tính lại |
| Sau khi lưu và tải lại | Số lượng bằng 2 và tạm tính bằng 200.000đ | Giao diện cập nhật nhưng dữ liệu lưu vẫn cũ |

## Review PR thực tế

> Dùng missing-test-cases đọc diff và các test liên quan. Chỉ liệt kê rủi ro còn thiếu, ưu tiên theo tác động. Với mỗi rủi ro, trích yêu cầu, chỉ ra test gần nhất, đề xuất input và kết quả cần kiểm tra. Ghi rõ giả định và phân biệt đề xuất với test đã chạy.

Nếu yêu cầu chưa rõ, hãy xác nhận quy tắc nghiệp vụ trước khi dùng kết quả làm tiêu chí nghiệm thu.

## Kiểm tra ví dụ bằng Python

Từ thư mục gốc của bản sao repo, chạy `python3 evals/fault-challenge/check.py` với Python 3.8 trở lên. [Ví dụ](evals/fault-challenge/check.py) minh họa cách bổ sung assertion để bắt lỗi phí vận chuyển và đơn hàng bị tạo hai lần. Bốn lỗi được chọn trước nên kết quả chỉ áp dụng cho ví dụ này.

[Góp ý test case bị bỏ sót](https://github.com/qaqcqe/test-design-techniques/issues/new) bằng dữ liệu giả lập. Vui lòng bỏ thông tin khách hàng, mã truy cập và mã nguồn nội bộ.
