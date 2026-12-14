# Giai đoạn 1: Đại số tuyến tính, giải tích và linear regression

Mục tiêu: hiểu vì sao "học" chính là tối thiểu hoá một hàm mất mát bằng gradient, và mô tả dữ liệu bằng vector, ma trận.

## Chủ đề

Vector, dot product, norm, cosine similarity, matrix, transpose, inverse, rank, projection, least squares, eigenvalue và eigenvector, derivative, partial derivative, gradient, chain rule, loss function, MSE, gradient descent, learning rate, feature scaling.

## Tài liệu gợi ý

- [3Blue1Brown – Essence of Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra) và [Essence of Calculus](https://www.3blue1brown.com/topics/calculus)
- [Machine Learning cơ bản](https://machinelearningcoban.com/) (Vũ Hữu Tiệp): các bài "Ôn tập Đại số tuyến tính", "Linear Regression", "Gradient Descent"
- [Mathematics for Machine Learning](https://mml-book.github.io/), chương 2–5

## Project: Linear regression tự cài bằng numpy

1. Sinh dữ liệu giả y = 3x + 2 + nhiễu, vẽ bằng matplotlib.
2. Giải nghiệm đóng bằng normal equation, so với `np.linalg.lstsq`.
3. Cài gradient descent bằng tay: tự tính đạo hàm của MSE, vẽ đường loss theo số vòng lặp, thử 3 learning rate khác nhau.
4. Mở rộng lên nhiều biến với một bộ dữ liệu thật (ví dụ California Housing), có chuẩn hoá đặc trưng.
5. Kiểm tra gradient bằng sai phân hữu hạn (gradient check).

## Hoàn thành khi

Kết quả khớp `sklearn.linear_model.LinearRegression` tới 4 chữ số thập phân, và bạn giải thích được bằng lời vì sao nghiệm bình phương tối thiểu là một phép chiếu.
