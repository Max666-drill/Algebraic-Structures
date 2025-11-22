from typing import Union, List


class RingElement:
    """Базовый класс для элементов колец: целых чисел и полиномов."""

    def __init__(self, data: Union[int, List[float]]):
        """
        Инициализация элемента кольца.

        Args:
            data: Если целое число - элемент кольца Z.
                  Если список коэффициентов [a0, a1, ..., an] - полином a0 + a1*x + ... + an*x^n.
        """
        self.data = data
        self.is_polynomial = isinstance(data, list)

    def __repr__(self) -> str:
        """Строковое представление элемента."""
        terms = []
        if self.is_polynomial:
            terms = [f"{c}*x^{i}" if i > 0 else str(c) for i, c in enumerate(self.data) if
                     c != 0]
        if self.is_polynomial:
            return " + ".join(terms) if terms else "0"
        else:
            return str(self.data)


def gcd_ring_elements(elements: List[RingElement]) -> Union[RingElement, None]:
    """
    Вычисляет НОД для списка элементов кольца.
    """
    if not elements:
        return None
    if elements[0].is_polynomial:
        polynoms = []
        for i in elements:
            temp = i.data.copy()
            temp.reverse()
            polynoms.append(temp)
        base_elem = polynoms[0]
        for i in polynoms:
            base_elem = gcd_for_polynoms(base_elem, i)
        base_elem.reverse()
        return RingElement(base_elem)
    else:
        base_elem = elements[0].data
        for i in elements:
            base_elem = z_gcd(base_elem, i.data)
        return RingElement(base_elem)


def z_gcd(x: int, y: int) -> int:
    """
    Вычисляет НОД двух целых чисел алгоритмом Евклида.
    """
    x, y = abs(x), abs(y)
    if x < y:
        x, y = y, x
    while y:
        remainder = x % y
        x = y
        y = remainder
    return x


def remainder_of_div(x: List[float], y: List[float]) -> List[float]:
    """
    Вычисляет остаток от деления полинома x на полином y.
    """
    for i in range(len(x) + 1 - len(y)):
        for j in range(len(y)):
            if j != 0:
                x[i + j] -= x[i] / y[0] * y[j]
        x[i] = 0.0
    remainder = []
    for i in x:
        if abs(i) > 1e-6 or remainder:
            remainder.append(i)
    return remainder


def gcd_for_polynoms(x: List[float], y: List[float]) -> List[float]:
    """
    Вычисляет НОД двух полиномов алгоритмом Евклида.
    """
    if len(y) > len(x):
        x, y = y, x
    while y:
        remainder = remainder_of_div(x, y)
        x = y
        y = remainder
    return x


datas = [2, 4, 6, 8, 10]
ideal = []
for i_d in datas:
    ideal.append(RingElement(i_d))
print(f"Образующий элемент идеала, порожденного элементами {datas} -", gcd_ring_elements(ideal))
# Образующий элемент - 2

datas = [2, 3, 6, 8, 15]
ideal = []
for i_d in datas:
    ideal.append(RingElement(i_d))
print(f"Образующий элемент идеала, порожденного элементами {datas} -", gcd_ring_elements(ideal))
# Образующий элемент - 1

datas = [[24, 26, 9, 1], [-10, 3, 6, 1], [-8, -4, 2, 1]]
ideal = []
for i_d in datas:
    ideal.append(RingElement(i_d))
print(f"Образующий элемент идеала, порожденного элементами {datas} -", gcd_ring_elements(ideal))
# Образующий элемент - x + 2 c любыми коэфицентами

datas = [[-10, 3, 6, 1], [-8, 2, 5, 1], [-6, 1, 4, 1]]
ideal = []
for i_d in datas:
    ideal.append(RingElement(i_d))
print(f"Образующий элемент идеала, порожденного элементами {datas} -", gcd_ring_elements(ideal))
# Образующий элемент - x^2 + x - 2 c любыми коэфицентами
