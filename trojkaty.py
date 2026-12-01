from random import randint

def x1() -> list:
    x = []
    for _ in range(3):
        x.append(randint(1, 10))
    return x


def x2(n: int) -> list[list]:
    x = []
    for _ in range(n):
        x.append(x1())
    return x


x = x2(100000)
print(x)


def czy_to_jest_tr(a: float, b: float, c: float) -> bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a + b > c:
        return True
    return False


def ile_tr(lst: list[list]) -> int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr(a, b, c):
            ile += 1
    return ile


def czy_to_jest_tr_prostokatny(a: float, b: float, c: float) -> bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a**2 + b**2 == c**2:
        return True
    return False


def ile_tr_prostokatnych(lst: list[list]) -> int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_prostokatny(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile


def czy_to_jest_tr_rownoboczny(a: float, b: float, c: float) -> bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a == b and b == c:
        return True
    return False


def ile_tr_rownobocznych(lst: list[list]) -> int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_rownoboczny(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile


def czy_to_jest_tr_rownoramienny(a: float, b: float, c: float) -> bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a == b or b == c:
        return True
    return False


def ile_tr_rownoramiennych(lst: list[list]) -> int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_rownoramienny(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile


def czy_to_jest_tr_roznoboczny(a: float, b: float, c: float) -> bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a != b and b != c:
        return True
    return False


def ile_tr_roznobocznych(lst: list[list]) -> int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_roznoboczny(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile


print(x)
print("ile_tr[x]: ", ile_tr(x))
print("ile_tr_rownobocznych[x]: ", ile_tr_rownobocznych(x))
print("ile_tr_rownoramiennych[x]: ", ile_tr_rownoramiennych(x))
print("ile_tr_roznobocznych[x]: ", ile_tr_roznobocznych(x))
print("ile_tr_prostokatnych[x]: ", ile_tr_prostokatnych(x))