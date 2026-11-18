# p8_task3.py — Домашняя работа 8, продвинутый уровень.
# Задача 3. Ротация и слияние лог-файлов на диске.
#
# Есть директория с несколькими лог-файлами *.log.
# Нужно их прочитать, объединить, отфильтровать и записать сводку.
#
# Подзадачи:
#   8.1. Вернуть список путей к *.log в директории (отсортированный).
#   8.2. Вернуть список всех непустых строк из всех файлов
#        (в порядке файлов, затем строк).
#   8.3. Вернуть множество пользователей (первое слово строки)
#        по всем файлам.
#   8.4. Записать в out_path объединённые строки, содержащие
#        подстроку needle, и вернуть число записанных строк.
#   8.5. Вернуть словарь {file_name: число непустых строк}
#        для всех *.log в директории.

import os  # Подключаем модуль для работы с файлами и папками

def list_logs(dir_path: str) -> list[str]:
    """Отсортированный список путей к *.log."""
    paths = [ #создается список
        os.path.join(dir_path, name) #что нужно выдать - склеенный путь к папке и имя файла
        for name in os.listdir(dir_path) # os.listdir(dir_path) выдаёт имена всех файлов, 
        if name.endswith(".log") #если оканчивается на .log
    ]
    return sorted(paths)


def read_all_lines(dir_path: str) -> list[str]:
    """Все непустые строки из всех *.log (порядок файлов сохраняется)."""

    lines = []
    # Берём отсортированный список путей к .log файлам из первой функции
    for path in list_logs(dir_path):
        # Открываем каждый файл на чтение
        with open(path, "r", encoding="utf-8") as f:
            # Читаем файл строка за строкой
            for line in f:
                clean = line.rstrip("\n")
                # Проверяем, что строка не пустая
                if clean.strip():
                    lines.append(clean)
    return lines

def users_in_logs(dir_path: str) -> set[str]:
    """Множество первых слов строк по всем файлам."""
    f_words = set()
    for line in read_all_lines(dir_path):
        words = line.split()
        f_words.add(words[0])
    return f_words
            

def filter_to_file(dir_path: str, out_path: str, needle: str) -> int:
    """Записать строки с needle в out_path, вернуть их число."""
    matched = []  # Список для строк, в которых нашлось искомое слово needle
    
    # Снова берём готовые строки из второй функции
    for line in read_all_lines(dir_path):
        # Оператор "in" проверяет, есть ли подстрока needle внутри строки line
        if needle in line:
            matched.append(line)
    with open(out_path, "w", encoding="utf-8") as f:
        for line in matched:
            # Метод .write() сам не переносит строку, поэтому добавляем "\n" вручную
            f.write(line + "\n")
    # Возвращаем количество записанных строк
    return len(matched)

def line_counts_by_file(dir_path: str) -> dict[str, int]:
    """{имя файла: число непустых строк}."""
    not_empty = {}
    # Берём отсортированный список путей к .log файлам из первой функции
    for path in list_logs(dir_path):
        # Отрезаем путь к папке, оставляя только имя файла (например, "a.log")
        file_name = os.path.basename(path)
        count = 0  # Счётчик непустых строк для текущего файла

        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                # Если строка не пустая (содержит символы помимо пробелов и переносов)
                if line.strip():
                    count += 1        
        not_empty[file_name] = count

    return not_empty

# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "a.log")
        b = os.path.join(tmp, "b.log")
        c = os.path.join(tmp, "c.txt")  # не .log, не должен попасть

        with open(a, "w", encoding="utf-8") as f:
            f.write("alice login\n")
            f.write("bob upload\n")
            f.write("\n")

        with open(b, "w", encoding="utf-8") as f:
            f.write("alice logout\n")
            f.write("carol login\n")

        with open(c, "w", encoding="utf-8") as f:
            f.write("ignored line\n")

        assert list_logs(tmp) == [a, b]

        assert read_all_lines(tmp) == [
            "alice login", "bob upload",
            "alice logout", "carol login",
        ]

        assert users_in_logs(tmp) == {"alice", "bob", "carol"}

        out = os.path.join(tmp, "out.log")
        n = filter_to_file(tmp, out, "login")
        print("n =", repr(n))  # <-- Добавьте эту строку
        assert n == 2
        with open(out, encoding="utf-8") as f:
            assert [ln.rstrip("\n") for ln in f] == [
                "alice login", "carol login",
            ]


        assert line_counts_by_file(tmp) == {
            os.path.basename(a): 2,
            os.path.basename(b): 2,
            os.path.basename(out): 2,
        }

    # пустая директория
    with tempfile.TemporaryDirectory() as tmp:
        assert list_logs(tmp) == []
        assert read_all_lines(tmp) == []
        assert users_in_logs(tmp) == set()
        assert line_counts_by_file(tmp) == {}

    print("p8_task8 (advanced): все assert-тесты пройдены.")