# p8_task4.py — Домашняя работа 4, продвинутый уровень.
# Задача 4. Валидатор пакетов зависимостей.
#
# Пакеты описаны словарём {пакет: множество зависимостей}.
# Зависимости — имена других пакетов.
#
# Подзадачи:
#   9.1. Вернуть множество пакетов, от которых никто не зависит
#        (листья: нет входящих рёбер).
#   9.2. Вернуть множество пакетов, у которых нет зависимостей
#        (корни: пустое множество зависимостей).
#   9.3. Вернуть True, если есть цикл зависимостей
#        (простой DFS с while и множеством visited/stack).
#   9.4. Вернуть список пакетов в порядке топологической сортировки
#        (Kahn: while + словарь входящих степеней + множество готовых).
#        Если есть цикл — вернуть пустой список.
#   9.5. Вернуть словарь {пакет: число транзитивных зависимостей}
#        (все достижимые пакеты, без самого пакета).


def leaf_packages(graph: dict[str, set[str]]) -> set[str]:
    """Пакеты, от которых никто не зависит."""
    # Шаг 1. Собираем все пакеты, которые указаны как чьи-то зависимости
    used_packages = set()
    for deps in graph.values():
        for dep in deps:
            used_packages.add(dep)

    # Шаг 2. Оставляем только те ключи словаря, которых нет в used_packages
    leaves = set()
    for pkg in graph:
        if pkg not in used_packages:
            leaves.add(pkg)

    return leaves


def root_packages(graph: dict[str, set[str]]) -> set[str]:
    """Пакеты без зависимостей."""
    roots = set()
    for pkg, deps in graph.items():
        if len(deps) == 0:
            roots.add(pkg)
    return roots


def has_cycle(graph: dict[str, set[str]]) -> bool:
    """True, если есть цикл зависимостей."""
    # Состояния вершин: 0 (нет в словаре) - не посещена, 1 - сейчас в пути (в стеке), 2 - полностью проверена
    state = {} # Словарь для хранения статусов (0, 1 или 2) каждого пакета
    for start in graph: # Берём по очереди каждый пакет из графа как точку старта
        if state.get(start, 0) != 0: # Если статус пакета не 0
            continue # ...пропускаем его и идём к следующему
        
        # В стек кладём пару: (вершина, итератор по её зависимостям)
        # 1) сам пакет start
        # 2) iter(...) — «указатель» (итератор), который будет выдавать его зависимости по одной за раз
        stack = [(start, iter(graph.get(start, set())))]
        state[start] = 1
        while stack: # Пока в нашем текущем маршруте (стеке) ещё есть непроверенные пакеты:
        # Подсматриваем (не удаляя!) последний пакет на вершине стека и его список зависимостей:
            node, children = stack[-1] 
            nxt = next(children, None) # Просим у итератора следующую зависимость.
            if nxt is None:
                state[node] = 2
                stack.pop()
            else:
                if state.get(nxt, 0) == 1:
                    return True  # Нашли ребро в вершину, которая ещё в текущем пути — это цикл!
                if state.get(nxt, 0) == 0:
                    state[nxt] = 1
                    stack.append((nxt, iter(graph.get(nxt, set()))))
    return False



def topo_order(graph: dict[str, set[str]]) -> list[str]:
    """Топологический порядок или [] при цикле."""
    # Шаг 1. Собираем вообще все названия пакетов в одно множество
    all_items = set(graph.keys())
    for deps in graph.values():
        all_items.update(deps) # + избавляемся от дубликатов

    # Шаг 2. Заводим два словаря:
    blockers_count = {item: 0 for item in all_items} # счётчик препятствий
    unlocked_by = {item: set() for item in all_items} #список дел, которые ждут, пока мы сделаем Y

    for item, deps in graph.items():
        blockers_count[item] = len(deps)  # Столько условий нужно выполнить до item
        for dep in deps:
            unlocked_by[dep].add(item)    # Когда сделаем dep, приблизим запуск item

    # Шаг 3. Собираем в множество ready всё, у чего 0 препятствий
    ready = set()
    for item, count in blockers_count.items():
        if count == 0:
            ready.add(item)

    # Шаг 4. Выполняем дела по очереди
    order = []
    while ready:
        current = ready.pop()   # Берём любое готовое дело
        order.append(current)   # Записываем его в итоговый порядок

        # Сообщаем всем делам, которые ждали current, что одно препятствие снято
        for next_item in unlocked_by[current]:
            blockers_count[next_item] -= 1
            # Если препятствий больше не осталось — дело готово к выполнению!
            if blockers_count[next_item] == 0:
                ready.add(next_item)

    # Шаг 5. Если выполнили не все дела — значит, где-то был цикл
    if len(order) != len(all_items):
        return []

    return order

def transitive_counts(graph: dict[str, set[str]]) -> dict[str, int]:
    """{пакет: число всех достижимых зависимостей}."""
    result = {}  # Итоговый словарь ответов: сначала пустой {}

    for pkg in graph:  # 1-й проход: pkg = "app" | 2-й: pkg = "lib" | 3-й: pkg = "utils"
        visited = set()  # Множество уже учтённых зависимостей для текущего pkg (начинаем с set())
        to_check = list(graph[pkg])  # Для "app" -> ["lib", "utils"] | для "lib" -> ["utils"] | для "utils" -> []

        while to_check:  # Крутимся, пока список to_check не опустеет
            curr = to_check.pop()  # Вытаскиваем последний элемент (например, "utils", потом "lib")
            
            # Проверяем: мы ещё не добавляли curr в visited И это не сам исходный пакет pkg?
            if curr not in visited and curr != pkg:
                visited.add(curr)  # Добавляем в учтённые: для "app" visited станет {"utils"}, затем {"utils", "lib"}
                to_check.extend(graph.get(curr, set()))  # Для "utils" добавит [], для "lib" добавит ["utils"] в to_check

        # Когда to_check опустел, считаем, сколько уникальных зависимостей накопилось в visited:
        result[pkg] = len(visited)  # result["app"] = 2 | result["lib"] = 1 | result["utils"] = 0

    return result  # Итоговый результат: {"app": 2, "lib": 1, "utils": 0}


    

# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    G = {
        "app": {"lib", "utils"},
        "lib": {"utils"},
        "utils": set(),
    }

    assert leaf_packages(G) == {"app"}
    assert leaf_packages({}) == set()

    assert root_packages(G) == {"utils"}
    assert root_packages({}) == set()

    assert has_cycle(G) is False
    assert has_cycle({"a": {"b"}, "b": {"a"}}) is True
    assert has_cycle({"a": {"b"}, "b": {"c"}, "c": set()}) is False
    assert has_cycle({}) is False

    order = topo_order(G)
    assert order.index("utils") < order.index("lib") < order.index("app")
    assert topo_order({"a": {"b"}, "b": {"a"}}) == []
    assert topo_order({}) == []

    assert transitive_counts(G) == {"app": 2, "lib": 1, "utils": 0}
    assert transitive_counts({"a": {"b"}, "b": {"a"}}) == {"a": 1, "b": 1}
    assert transitive_counts({}) == {}

    print("p8_task9 (advanced): все assert-тесты пройдены.")