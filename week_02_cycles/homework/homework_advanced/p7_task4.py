"""
Задача 4 (advanced). Корзина с категориями.

Корзина — список кортежей (название, цена, количество).

4.1. Верните список названий товаров.
4.2. Верните общую стоимость корзины (цена * количество).
4.3. Верните список товаров дороже 100 (по цене за штуку).
4.4. Верните список кортежей (название, стоимость позиции),
     отсортированных по стоимости по убыванию.
4.5. Верните dict: {название: стоимость позиции}.
"""


def names(cart):
    return [name for name, price, qty in cart]

def total(cart):
    return sum(price * qty for name, price, qty in cart)

def expensive(cart):
    return [(name, price, qty) for name, price, qty in cart if price > 100]


def sorted_by_position_cost(cart):
    pairs = [(name, price * qty) for name, price, qty in cart]
    return sorted(pairs, key=lambda x: x[1], reverse=True)


def position_costs(cart):
    positions = {}
    return {name: price * qty for name, price, qty in cart}


def level_counts(logs):
    counts = {}
    for log in logs:
        level, _ = log.split(":", 1)
        counts[level] = counts.get(level, 0) + 1
    return counts

if __name__ == "__main__":
    cart = [("apple", 50, 2), ("laptop", 1000, 1), ("pen", 10, 5)]
    assert names(cart) == ["apple", "laptop", "pen"]
    assert total(cart) == 50 * 2 + 1000 * 1 + 10 * 5
    assert expensive(cart) == [("laptop", 1000, 1)]
    assert sorted_by_position_cost(cart) == [
        ("laptop", 1000),
        ("apple", 100),
        ("pen", 50),
    ]
    assert position_costs(cart) == {
        "apple": 100,
        "laptop": 1000,
        "pen": 50,
    }
    print("task4 (advanced): все тесты пройдены.")