import timeit
from main import find_coins_greedy, find_min_coins


def measure_time(func, amount: int, repeats: int = 1000) -> float:
    """
    Вимірює середній час виконання функції func(amount)
    за допомогою timeit.
    """
    timer = timeit.Timer(lambda: func(amount))
    total_time = timer.timeit(number=repeats)
    return total_time / repeats


if __name__ == "__main__":
    amounts = [113, 1000, 10_000]

    print("Порівняння часу виконання (секунд):")
    for amt in amounts:
        t_greedy = measure_time(find_coins_greedy, amt)
        t_dp = measure_time(find_min_coins, amt)
        print(f"\nСума: {amt}")
        print(f"  Жадібний алгоритм:      {t_greedy:.8f}")
        print(f"  Динамічне програмування: {t_dp:.8f}")
