"""
Задача 5 (advanced). Таблица оценок: аналитика по студентам.

Таблица — список списков: строки — студенты, столбцы — оценки.
Имена студентов — отдельный список names той же длины.

5.1. Верните плоский список всех оценок.
5.2. Верните список средних оценок по студентам.
5.3. Верните список имён студентов со средним >= 4.5.
5.4. Верните dict: {имя: средняя оценка}.
5.5. Верните список имён студентов, отсортированных
     по средней оценке по убыванию.
"""


def flat(grades):
    return [g for row in grades for g in row]

def averages(grades):
    aver = []
    for row in grades:
        aver.append(sum(row) / len(row))
    return aver


def top_students(names, grades):
    av_g = averages(grades)
    best = []
    for indx, n in enumerate(names):
        if av_g[indx] >= 4.5:
            best.append(n)
    return best


def name_to_average(names, grades):    
    av_g = averages(grades)
    result = {}
    for indx, n in enumerate(names):
        result[n] = av_g[indx]
    return result

def sorted_names(names, grades):
    avgs_dict = name_to_average(names, grades)
    return sorted(avgs_dict, key=lambda name: avgs_dict[name], reverse=True)


if __name__ == "__main__":
    names = ["Ann", "Bob", "Cara"]
    grades = [[5, 5, 4], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 5, 4, 3, 3, 4, 5, 5, 5]
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    assert top_students(names, grades) == ["Ann", "Cara"]
    assert name_to_average(names, grades) == {
        "Ann": 14 / 3,
        "Bob": 10 / 3,
        "Cara": 5.0,
    }
    assert sorted_names(names, grades) == ["Cara", "Ann", "Bob"]
    print("task5 (advanced): все тесты пройдены.")