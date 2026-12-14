# Giai đoạn 5: Deep learning với PyTorch

Mục tiêu: chuyển sang PyTorch, hiểu các kiến trúc cho ảnh và chuỗi, và các kỹ thuật giúp mạng sâu huấn luyện được.

Từ giai đoạn này cần GPU. Có thể dùng Google Colab hoặc Kaggle.

## Chủ đề

Tensor, convolution, kernel, weight sharing, CNN, receptive field, pooling, batch normalization, layer normalization, dropout, residual connection, data augmentation, fine-tuning, transfer learning, RNN, hidden state, LSTM, GRU, embedding, token, language model, bigram, learning rate schedule, checkpoint.

## Tài liệu gợi ý

- [Dive into Deep Learning](https://d2l.ai/), chương 5–10. Có bản dịch tiếng Việt [Đắm mình vào Học Sâu](https://d2l.aivivn.com/), dịch từ bản cũ hơn.
- [Karpathy – Zero to Hero](https://karpathy.ai/zero-to-hero.html), video 2–5 (makemore)
- [fast.ai – Practical Deep Learning](https://course.fast.ai/)

## Project 1: CNN phân loại ảnh

1. Viết lại MLP ở giai đoạn 4 bằng PyTorch, so sánh số dòng code và tốc độ.
2. Xây CNN nhỏ cho CIFAR-10, sau đó thêm BatchNorm, residual block, data augmentation; ghi lại tác động của từng thứ.
3. Fine-tune một ResNet có sẵn trên bộ ảnh tự thu thập (ví dụ 3–5 loại món ăn Việt).

## Project 2: Mô hình ngôn ngữ mức ký tự

1. Theo makemore, huấn luyện mô hình sinh tên người Việt từ một danh sách tên.
2. Đi từ bigram đếm tần suất, đến MLP, đến RNN; so sánh loss của từng bước.

## Hoàn thành khi

Bạn tự viết được vòng lặp huấn luyện PyTorch đầy đủ (Dataset, DataLoader, train/eval, lưu checkpoint) mà không cần copy mẫu.
