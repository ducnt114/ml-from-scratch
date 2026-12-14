# Giai đoạn 6: Transformer và LLM

Mục tiêu: hiểu transformer từ bên trong, rồi biết cách dùng LLM có sẵn một cách có hiểu biết (fine-tune, RAG, đánh giá).

## Chủ đề

Transformer, LLM, attention, self-attention, query / key / value, multi-head attention, positional encoding, causal mask, decoder-only, tokenization, BPE, perplexity, sampling, temperature, top-k, top-p, LoRA, semantic search, RAG, vector database.

## Tài liệu gợi ý

- [Karpathy – Zero to Hero](https://karpathy.ai/zero-to-hero.html), video "Let's build GPT" và "Let's build the GPT Tokenizer"
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) (Jay Alammar)
- [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) (Sebastian Raschka)
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course)

## Project 1: nanoGPT của riêng bạn

1. Tự viết BPE tokenizer đơn giản, huấn luyện trên một tập văn bản tiếng Việt nhỏ (ví dụ truyện Kiều hoặc tin tức).
2. Viết transformer decoder-only khoảng 10 triệu tham số, huấn luyện trên Colab.
3. Vẽ attention map để xem mô hình "nhìn" vào đâu khi sinh token.

## Project 2: Ứng dụng RAG nhỏ

1. Hỏi đáp trên tài liệu kỹ thuật của chính bạn (ví dụ runbook DevOps).
2. Tự cài phần chia đoạn, tạo embedding, tìm kiếm bằng cosine bằng numpy trước, rồi mới thay bằng vector DB.
3. Lập bộ 20–30 câu hỏi có đáp án để đo chất lượng truy xuất và câu trả lời.

## Project 3 (tuỳ chọn): Fine-tune LoRA

Fine-tune một mô hình nhỏ mã nguồn mở cho một tác vụ cụ thể, so sánh với chỉ dùng prompt.

## Hoàn thành khi

Bạn giải thích được trọn vẹn một lượt forward của GPT, từ chuỗi ký tự tới phân phối xác suất của token tiếp theo, kèm shape của tensor ở mỗi bước.
