import math


def linear(x, a, b):
    return a * x + b


def slope_intercept(point_1, point_2):
    x1, y1 = point_1
    x2, y2 = point_2
    if x1 == x2:
        raise ValueError("Hai điểm cùng hoành độ tạo thành đường thẳng đứng, không có slope")
    a = (y2 - y1) / (x2 - x1)
    b = y1 - a * x1
    return a, b


def power(base, n):
    result = 1.0
    for _ in range(abs(n)):
        result *= base
    return 1.0 / result if n < 0 else result


def log_base(x, base):
    return math.log(x) / math.log(base)


def doubling_time(rate):
    return math.log(2) / math.log(1 + rate)


def log_of_product(values):
    return sum(math.log(value) for value in values)
