# ml-from-scratch

Repo tự học AI/ML từ nền toán. Nguyên tắc xuyên suốt: mỗi khái niệm toán đi kèm một đoạn code numpy tự viết, và chỉ dùng thư viện (scikit-learn, PyTorch) sau khi đã tự cài phiên bản đơn giản.

Lộ trình không đặt hạn chót. Một giai đoạn xong khi đạt tiêu chí "Hoàn thành khi" trong README của nó.

## Lộ trình

| Giai đoạn | Thư mục | Nội dung | Trạng thái |
|---|---|---|---|
| 0 | [`00-math-foundations`](00-math-foundations/) | Ôn toán nền tảng | Đang học |
| 1 | [`01-linear-algebra-calculus`](01-linear-algebra-calculus/) | Đại số tuyến tính, giải tích, linear regression | Chưa bắt đầu |
| 2 | [`02-probability-classification`](02-probability-classification/) | Xác suất, thống kê, phân loại | Chưa bắt đầu |
| 3 | [`03-classical-ml`](03-classical-ml/) | Machine learning cổ điển | Chưa bắt đầu |
| 4 | [`04-neural-networks`](04-neural-networks/) | Neural network từ con số 0 | Chưa bắt đầu |
| 5 | [`05-deep-learning-pytorch`](05-deep-learning-pytorch/) | Deep learning với PyTorch | Chưa bắt đầu |
| 6 | [`06-transformers-llm`](06-transformers-llm/) | Transformer và LLM | Chưa bắt đầu |

## Cài đặt

Cần Python 3.12+ và [`uv`](https://docs.astral.sh/uv/).

```bash
uv sync
```

## Cách học một bài

1. Mở bài học và chạy từng ô từ trên xuống:

   ```bash
   uv run jupyter lab
   ```

2. Làm bài tập trong `exercises/` của giai đoạn đó, rồi chấm:

   ```bash
   uv run pytest 00-math-foundations
   ```

   Test đỏ cho tới khi bạn cài xong các hàm. Đó là chủ ý.

3. Viết vài dòng vào `notes/` của giai đoạn: mình hiểu gì, chỗ nào còn mơ hồ.

## Cấu trúc một giai đoạn

```
00-math-foundations/
  README.md      mục tiêu, thuật ngữ, danh sách bài, tiêu chí hoàn thành
  lessons/       bài học dạng notebook: giải thích, code, đồ thị
  exercises/     bài tập, bạn cài các hàm ở đây
  solutions/     lời giải mẫu
  tests/         test tự chấm cho bài tập
  notes/         ghi chú học tập của bạn, tự tạo khi cần
```

Các giai đoạn sau hiện chỉ có README. Thư mục con được thêm khi học tới.

## Kiểm tra repo

Hai lệnh sau phải xanh bất kể bạn đã làm bài tập hay chưa. Lệnh đầu chấm lời giải mẫu, lệnh sau chạy mọi notebook bài học từ đầu tới cuối.

```bash
uv run pytest --solutions 00-math-foundations
uv run pytest tests
```
