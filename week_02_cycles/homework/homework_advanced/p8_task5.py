# p8_task5.py — Домашняя работа 8, продвинутый уровень.
# Задача 5. Скользящее окно по логу сессий с кортежами.
#
# Сессии — список кортежей (user, start, end), start/end — int.
# Гарантируется, что start <= end, но интервалы могут пересекаться.
#
# Подзадачи:
#   10.1. Вернуть кортеж (min_start, max_end) — общий диапазон времени.
#   10.2. Вернуть список кортежей (user, start, end) в порядке start,
#         при равенстве — по user (сортировка стабильна).
#   10.3. Вернуть максимальное число одновременно активных сессий
#         (через события +1/-1 и while по отсортированным событиям).
#   10.4. Вернуть множество пользователей, у которых был хотя бы
#         один интервал, полностью содержащийся в другом
#         (через двойной while).
#   10.5. Вернуть словарь {user: суммарное время, покрытое
#         объединением его сессий} (учёт пересечений, через while).


def time_span(sessions: list[tuple[str, int, int]]) -> tuple[int | None, int | None]:
    """Общий диапазон времени."""
    if not sessions:
        return (None, None)
    
    starts = []
    ends = []
    for user, start, end in sessions:
       starts.append(start)
       ends.append(end)
    return (min(starts), max(ends))



def sorted_sessions(sessions: list[tuple[str, int, int]]) -> list[tuple[str, int, int]]:
    """Сортировка по (start, user)."""
    return sorted(sessions, key=lambda s: (s[1], s[0]))


def max_concurrent(sessions: list[tuple[str, int, int]]) -> int:
    """Максимальное число одновременно активных сессий."""
        
    events = []
    for user, start, end in sessions:
        events.append((start, 1))
        events.append((end, -1))
    
    # Сортируем все события по времени от ранних к поздним.
    # Важно: если в одну и ту же минуту кто-то вышел (-1) и кто-то зашёл (+1),
    # сортировка поставит (-1) раньше (+1), так как -1 < 1.
    events.sort()
    
    curr = 0  # Сколько сессий активно прямо сейчас
    best = 0  # Максимальный рекорд за всё время
    i = 0     # Индекс для цикла while
    
    #Идём по хронологии событий
    while i < len(events):
        time, delta = events[i]  # Достаём время события и изменение (+1 или -1)
        curr += delta            # Обновляем текущее число активных сессий

        if curr > best:          # Если побили прошлый рекорд — обновляем максимум
            best = curr

        print(f"Время {time:2}: событие {delta:+d} -> сейчас в сети: {curr}, рекорд: {best}")
        i += 1

    return best


def contained_users(sessions: list[tuple[str, int, int]]) -> set[str]:
    """Пользователи с интервалом, вложенным в другой интервал."""
    result = set()
    i = 0
    while i < len(sessions):
        user_i, start_i, end_i = sessions[i]
        j = 0
        while j < len(sessions):
            if i != j:
                _, start_j, end_j = sessions[j]
                if (
                    start_j <= start_i
                    and end_i <= end_j
                    and (start_i, end_i) != (start_j, end_j)
                ):
                    result.add(user_i)
                    break
            j += 1
        i += 1
    return result
         
#   10.5. Вернуть словарь {user: суммарное время, покрытое
#   объединением его сессий} (учёт пересечений, через while).         


from collections import defaultdict

def merged_duration_by_user(
    sessions: list[tuple[str, int, int]],) -> dict[str, int]:
    """{user: длина объединения его интервалов}."""
    # 1. Группируем интервалы по пользователям
    user_intervals = defaultdict(list) #при обращении к новому ключу создаёт пустой список []
    for user, start, end in sessions:
        user_intervals[user].append((start, end)) #каждому юзеру приписывается временной слот

    result = {}
    for user, intervals in user_intervals.items():
        # 2. Сортируем по началу интервала
        intervals.sort()

        # 3. Склеиваем пересекающиеся интервалы через while
        total_duration = 0
        curr_start, curr_end = intervals[0]
        i = 1

        while i < len(intervals):
            next_start, next_end = intervals[i]
            if next_start <= curr_end:
                curr_end = max(curr_end, next_end)
            else:
                total_duration += curr_end - curr_start
                curr_start, curr_end = next_start, next_end
            i += 1

        total_duration += curr_end - curr_start
        result[user] = total_duration


    return result

# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    S = [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("alice", 20, 30),
        ("carol", 8, 9),
    ]

    assert time_span(S) == (0, 30)
    assert time_span([]) == (None, None)

    assert sorted_sessions(S) == [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("carol", 8, 9),
        ("alice", 20, 30),
    ]
    assert sorted_sessions([]) == []

    assert max_concurrent(S) == 3
    assert max_concurrent([]) == 0

    assert contained_users(S) == {"carol"}
    assert contained_users([("a", 0, 5), ("b", 0, 5)]) == set()

    assert merged_duration_by_user(S) == {"alice": 20, "bob": 10, "carol": 1}
    assert merged_duration_by_user([("a", 0, 10), ("a", 5, 15)]) == {"a": 15}
    assert merged_duration_by_user([]) == {}

    print("p8_task10 (advanced): все assert-тесты пройдены.")