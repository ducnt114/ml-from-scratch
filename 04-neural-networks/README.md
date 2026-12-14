# Giai đoạn 4: Neural network từ con số 0

Mục tiêu: hiểu backpropagation đến mức tự viết được một thư viện autograd nhỏ. Đây là giai đoạn quan trọng nhất: sau nó, PyTorch không còn là hộp đen.

## Chủ đề

Neuron, weights, bias, layer, MLP, activation function, ReLU, tanh, forward pass, backpropagation, computational graph, autograd, Jacobian, shape, vanishing và exploding gradient, weight initialization, optimizer, SGD, mini-batch, momentum, Adam, epoch, gradient check.

## Tài liệu gợi ý

- [Andrej Karpathy – Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html), video 1 (micrograd) và 4 (backprop thủ công). Đây là tài liệu chính của giai đoạn.
- [3Blue1Brown – Neural Networks](https://www.3blue1brown.com/topics/neural-networks)
- [Neural Networks and Deep Learning](http://neuralnetworksanddeeplearning.com/) (Michael Nielsen), chương 1–3

## Project 1: micrograd của riêng bạn

1. Viết lớp `Value` hỗ trợ +, ×, pow, tanh, ReLU và `backward()` theo thứ tự topo.
2. Xây MLP nhỏ trên `Value`, huấn luyện phân loại dữ liệu `make_moons`.
3. Viết test so gradient với PyTorch.

## Project 2: MLP vector hoá bằng numpy cho MNIST

1. Forward và backward viết tay cho toàn bộ batch, không dùng vòng lặp qua từng mẫu.
2. Cài SGD, momentum và Adam; vẽ đường loss của ba bộ tối ưu trên cùng một hình.
3. Đạt trên 97% độ chính xác trên tập test.

## Hoàn thành khi

Bạn viết được backward của một lớp linear + softmax mà không tra tài liệu, và gradient check đạt sai số tương đối dưới 1e-6.
