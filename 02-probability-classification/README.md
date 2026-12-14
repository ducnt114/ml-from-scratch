# Giai đoạn 2: Xác suất, thống kê và phân loại

Mục tiêu: hiểu rằng hàm mất mát không phải chọn tuỳ ý, mà sinh ra từ một giả định xác suất (MSE đến từ nhiễu Gauss, cross-entropy đến từ phân phối Bernoulli).

## Chủ đề

Random variable, probability distribution, Bernoulli, Gaussian, expectation, covariance, conditional probability, Bayes' theorem, likelihood, MLE, MAP, sigmoid, softmax, cross-entropy, KL divergence, classification, overfitting, bias–variance tradeoff, regularization, train / validation / test set, precision, recall, F1, ROC curve.

## Tài liệu gợi ý

- [Mathematics for Machine Learning](https://mml-book.github.io/), chương 6 và 8–9
- [StatQuest](https://www.youtube.com/@statquest): các video về MLE, Bayes, bias–variance, logistic regression
- [An Introduction to Statistical Learning (ISLP)](https://www.statlearning.com/), chương 2–4

## Project 1: Logistic regression tự cài

1. Dùng bộ dữ liệu ung thư vú của scikit-learn (`load_breast_cancer`).
2. Tự viết sigmoid, binary cross-entropy và gradient của nó; huấn luyện bằng gradient descent.
3. Thêm L2 regularization, so sánh độ chính xác train và test khi đổi hệ số λ.
4. Vẽ đường ROC, tính precision, recall, F1 bằng tay rồi đối chiếu với `sklearn.metrics`.

## Project 2: Bộ lọc spam bằng Naive Bayes

1. Dùng bộ SMS Spam Collection (UCI), tự tách từ và đếm tần suất.
2. Áp dụng định lý Bayes với Laplace smoothing, tính bằng log-xác suất để tránh tràn số.
3. Đọc ra 20 từ "tố cáo" spam mạnh nhất.

## Hoàn thành khi

Bạn tự suy ra được cross-entropy từ MLE trên giấy, và giải thích được vì sao λ lớn làm giảm overfitting.
