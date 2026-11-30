def calculate_sum(n: int) -> int:
    if n < 0:
        raise ValueError("n має бути невід'ємним цілим числом")
    return n * (n + 1)


def main():
    print("Студент: Щитов Артем Юрійович]")
    try:
        n = int(input("Введіть кількість членів прогресії n: "))
        result = calculate_sum(n)
        print(f"Сума перших {n} членів прогресії (2, 4, 6...): {result}")
    except ValueError as e:
        print(f"Помилка вводу: {e}")


if __name__ == "__main__":
    main()