import matplotlib
matplotlib.use("Agg")          # без GUI, чтобы savefig работал на любом сервере/в CI

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent
charts = BASE / "charts"
charts.mkdir(exist_ok=True)

def save(fig, filename, rect=None):
    if rect is None:
        fig.tight_layout()
    else:
        fig.tight_layout(rect=rect)
    out = charts / filename
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print("saved:", out.resolve())


def task1():
    days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    visitors = [42, 55, 61, 58, 76, 33, 18]

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(days, visitors, marker="o", linewidth=2)
    ax.set_title("Посещения библиотеки за неделю")
    ax.set_xlabel("День недели")
    ax.set_ylabel("Посетители, чел.")
    ax.grid(True, linestyle="--", alpha=0.6)
    save(fig, "01_library.png")


def task2():
    courses = ["Python", "Английский", "Дизайн", "Робототехника"]
    students = [34, 21, 17, 28]

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(courses, students)
    ax.bar_label(bars, padding=3)
    ax.set_title("Запись на факультативы")
    ax.set_xlabel("Факультатив")
    ax.set_ylabel("Студенты, чел.")
    ax.set_ylim(0, 40)
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    save(fig, "02_courses.png")


def task3():
    travel_minutes = np.array([
        8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
        18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
        28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
    ])

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(travel_minutes, bins=6, edgecolor="black")
    ax.set_title("Время на дорогу до университета")
    ax.set_xlabel("Время, мин")
    ax.set_ylabel("Число студентов")
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    save(fig, "03_travel_time.png")


def task4():
    study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
    test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.scatter(study_hours, test_score, s=70, alpha=0.7)
    ax.set_title("Подготовка и результат теста")
    ax.set_xlabel("Подготовка, часы")
    ax.set_ylabel("Баллы")
    ax.grid(True, linestyle="--", alpha=0.6)
    save(fig, "04_study_score.png")


def task5():
    days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    visitors = [42, 55, 61, 58, 76, 33, 18]

    courses = ["Python", "Английский", "Дизайн", "Робототехника"]
    students = [34, 21, 17, 28]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))

    axes[0].plot(days, visitors, marker="o", linewidth=2)
    axes[0].set_title("Посещения библиотеки")
    axes[0].set_xlabel("День недели")
    axes[0].set_ylabel("Посетители, чел.")
    axes[0].grid(True, linestyle="--", alpha=0.6)

    bars = axes[1].bar(courses, students)
    axes[1].bar_label(bars, padding=3)
    axes[1].set_title("Запись на факультативы")
    axes[1].set_xlabel("Факультатив")
    axes[1].set_ylabel("Студенты, чел.")
    axes[1].set_ylim(0, 40)
    axes[1].grid(axis="y", linestyle="--", alpha=0.6)

    fig.suptitle("Данные студенческого кампуса")
    save(fig, "05_two_panels.png", rect=[0, 0, 1, 0.95])


task1()
task2()
task3()
task4()
task5()
print("Готово: графики сохранены в папку charts/")