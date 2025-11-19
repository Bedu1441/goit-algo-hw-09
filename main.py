from __future__ import annotations
from typing import Dict, List

# Набір монет за умовою задачі
COINS: List[int] = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Знаходить розклад суми на монети за жадібним алгоритмом.

    Алгоритм:
    - монети попередньо сортуються за спаданням;
    - на кожному кроці беремо максимально можливу кількість монет
      поточного номіналу і віднімаємо їх від суми.

    :param amount: сума, яку потрібно видати (невід’ємне ціле число)
    :param coins: список доступних номіналів монет
    :return: словник {номінал: кількість}, який формує суму amount
    """
    if amount < 0:
        raise ValueError("Сума має бути невід’ємною.")

    result: Dict[int, int] = {}
    # Гарантуємо порядок за спаданням
    for coin in sorted(coins, reverse=True):
        if amount == 0:
            break
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount -= coin * count

    if amount != 0:
        # Цю гілку можна використати, якщо набір монет не гарантує покриття суми.
        raise ValueError("Неможливо видати задану суму з доступних монет.")

    return result


def find_min_coins(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Знаходить розклад суми на монети з мінімальною кількістю монет
    за допомогою динамічного програмування.

    Алгоритм (bottom-up):
    - dp[i] — мінімальна кількість монет для суми i;
    - last_coin[i] — номінал монети, якою завершується оптимальний розклад для i;
    - обходимо всі суми від 1 до amount, для кожної пробуємо всі монети.

    :param amount: сума, яку потрібно видати (невід’ємне ціле число)
    :param coins: список доступних номіналів монет
    :return: словник {номінал: кількість}, який формує суму amount
             з мінімальною кількістю монет
    """
    if amount < 0:
        raise ValueError("Сума має бути невід’ємною.")
    if amount == 0:
        return {}

    # dp[i] — мінімальна кількість монет для суми i
    # Ініціалізуємо "нескінченністю"
    INF = amount + 1  # гарантовано більше за будь-яку можливу кількість монет
    dp: List[int] = [0] + [INF] * amount
    last_coin: List[int | None] = [None] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last_coin[i] = coin

    if dp[amount] == INF:
        raise ValueError("Неможливо видати задану суму з доступних монет.")

    # Відновлюємо відповідь із last_coin
    result: Dict[int, int] = {}
    current = amount
    while current > 0:
        coin = last_coin[current]
        if coin is None:
            # Теоретично не повинно трапитись, бо вище ми вже перевірили INF
            raise RuntimeError("Помилка відновлення результату DP.")
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


if __name__ == "__main__":
    # Невелика демо-перевірка
    test_amount = 113

    greedy_result = find_coins_greedy(test_amount)
    dp_result = find_min_coins(test_amount)

    print(f"Сума: {test_amount}")
    print(f"Жадібний алгоритм:      {greedy_result}")
    print(f"Динамічне програмування: {dp_result}")
