def gcd_euclidean(a, b):
    """
    Алгоритм Евклида для нахождения НОД двух целых чисел.
    Возвращает наибольший общий делитель чисел a и b.
    """
    a, b = abs(a), abs(b)


    while b != 0:
        a, b = b, a % b
    return a

""
def main():
    print("Алгоритм Евклида - нахождение НОД двух чисел")
    print("=" * 40)

    try:
        num1 = int(input("Введите первое число: "))
        num2 = int(input("Введите второе число: "))

        result = gcd_euclidean(num1, num2)

        print(f"\nНОД({num1}, {num2}) = {result}")

        if result == 1:
            print("Числа являются взаимно простыми.")

    except ValueError:
        print("Ошибка: пожалуйста, введите целые числа.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()