# Giai đoạn 0: Ôn toán nền tảng

Mục tiêu: lấy lại các công cụ toán phổ thông mà mọi công thức ML đều dùng, để khi gặp ký hiệu không bị khựng. Mỗi khái niệm đều kiểm tra lại bằng vài dòng Python.

## Bài học

| Bài | Nội dung | Bài tập | Trạng thái |
|---|---|---|---|
| 1 | [Function, exponent và logarithm](lessons/01-function-exponent-logarithm.ipynb) | [`ex01_functions.py`](exercises/ex01_functions.py) | Sẵn sàng |
| 2 | Exponential function e^x và summation notation Σ | | Chưa viết |
| 3 | Coordinate plane, distance, mean, variance, standard deviation | | Chưa viết |

Chấm bài tập từ thư mục gốc của repo:

```bash
uv run pytest 00-math-foundations
```

## Thuật ngữ cần nắm

- **Function** (hàm số): quy tắc biến một đầu vào x thành một đầu ra f(x). Mô hình ML về bản chất là một hàm có tham số.
- **Linear function** (hàm tuyến tính): dạng y = ax + b, đồ thị là đường thẳng; a là **slope** (độ dốc), b là **intercept** (hệ số chặn).
- **Exponent** (luỹ thừa) và **logarithm** (logarit): log là phép ngược của luỹ thừa. Log biến phép nhân thành phép cộng, nên xuất hiện khắp nơi trong xác suất và hàm mất mát.
- **Exponential function** (hàm mũ) e^x: nền của sigmoid và softmax sau này.
- **Summation notation** Σ (ký hiệu tổng): cách viết gọn "cộng tất cả các phần tử", tương đương một vòng lặp `for` cộng dồn.
- **Coordinate plane** (mặt phẳng toạ độ), **distance** (khoảng cách) giữa hai điểm theo định lý Pythagoras: tiền đề cho vector và norm.
- **Mean** (trung bình), **variance** (phương sai, độ phân tán quanh trung bình), **standard deviation** (độ lệch chuẩn, căn bậc hai của phương sai).

## Tài liệu gợi ý

- [Khan Academy – Algebra 1 và Algebra 2](https://www.khanacademy.org/math): chỉ học các phần về hàm số, luỹ thừa, logarit.
- [3Blue1Brown – Essence of Calculus](https://www.3blue1brown.com/topics/calculus), video 1: để có cảm giác "đạo hàm là gì" trước khi vào giai đoạn 1.

## Project: Sổ tay toán bằng Python

1. Tạo một notebook, mỗi khái niệm trên là một ô: định nghĩa bằng lời của bạn, công thức, code numpy minh hoạ, một đồ thị matplotlib.
2. Vẽ y = ax + b với nhiều a, b; vẽ e^x và log(x) trên cùng một hình để thấy chúng đối xứng qua đường y = x.
3. Viết hàm tính mean, variance bằng vòng lặp, rồi bằng numpy, rồi so với `np.var`.

## Hoàn thành khi

Bạn đọc được công thức phương sai viết bằng Σ và dịch nó thành code mà không cần tra.
