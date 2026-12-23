def start():
    s1 = float(input("Введите площадь нижнего основания: "))
    s2 = float(input("Введите площадь верхнего основания: "))
    h = float(input("Введите высоту: "))
    resultat = (1 / 3) * h * (s1 + s2 + (s1 * s2) ** 0.5) # Считаем объем
    print("Объем усеченной пирамиды равен:", round(resultat, 2))

if __name__ == "__main__":
    start()