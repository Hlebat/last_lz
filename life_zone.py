l_sun = 3.86 * (10 ** 33) # Светимость Солнца
r = lambda l_star: (l_star / l_sun) ** 0.5 # Ищем радиус
def start():
    star = float(input("Введите светимость звезды (например, 3.86e33): "))
    resultat = r(star)
    print("Средний радиус обитаемой зоны:", round(resultat, 2), "а.е.")

if __name__ == "__main__": 
    start()