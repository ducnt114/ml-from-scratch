# Giai đoạn 3: Machine learning cổ điển

Mục tiêu: biết bài toán nào dùng thuật toán nào, và đánh giá mô hình một cách trung thực. Từ đây bắt đầu dùng scikit-learn, nhưng mỗi thuật toán chính vẫn tự cài một bản đơn giản trước.

## Chủ đề

Supervised và unsupervised learning, PCA, covariance matrix, SVD, clustering, K-means, local minimum, decision tree, entropy, Gini impurity, information gain, ensemble, random forest, gradient boosting, SVM, margin, kernel trick, cross-validation, data leakage, feature engineering, imbalanced data.

## Tài liệu gợi ý

- [Hands-On Machine Learning](https://github.com/ageron/handson-ml3) (Aurélien Géron), phần 1
- [ISLP](https://www.statlearning.com/), chương 5, 6, 8, 9, 12
- [Andrew Ng – Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction)

## Project 1: PCA và K-means tự cài

1. Tự cài PCA bằng `np.linalg.svd`, áp lên MNIST, vẽ dữ liệu ở 2 chiều.
2. Tái tạo ảnh từ 10, 50, 100 thành phần chính, đo sai số tái tạo.
3. Tự cài K-means, phân cụm MNIST sau PCA, so cụm với nhãn thật.

## Project 2: Bài toán Kaggle trọn vẹn

1. Chọn một cuộc thi dạng bảng, ví dụ [Titanic](https://www.kaggle.com/competitions/titanic) hoặc House Prices.
2. Làm đủ quy trình: khám phá dữ liệu, xử lý thiếu, tạo đặc trưng, pipeline scikit-learn, cross-validation.
3. So sánh logistic regression, random forest và gradient boosting (XGBoost hoặc LightGBM).
4. Viết README giải thích lựa chọn và những lỗi leakage đã tránh.

## Hoàn thành khi

Bạn tự cài được một cây quyết định nhỏ (khoảng 100 dòng) và giải thích được vì sao gradient boosting thường thắng trên dữ liệu dạng bảng.
