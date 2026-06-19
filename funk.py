 #Вариант 6

def funk(a: float, b: float) -> float:

    if a == b:

        raise ZeroDivisionError("Ошибка: нельзя делить на 0")

    if a > b:

        raise ValueError("a не должно быть больше b, так как в ответе будет комплексное число")

    return (((a * b) / (a - b)) + (b - a) ** 0.5)