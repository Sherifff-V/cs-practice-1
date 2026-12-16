# Gapminder: развитие продолжительности жизни по регионам

**Автор:** Fedor

## Исследовательский вопрос
Как менялась средняя ожидаемая продолжительность жизни в разных частях света с 1952 по 2007 год, и как она связана с ВВП на душу населения?

## Данные
Открытый CSV [Gapminder Five-Year Data](https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv) из репозитория Plotly datasets сохранён как `data/source.csv`. В нём 1 704 наблюдения по странам, годам и континентам; есть население, ожидаемая продолжительность жизни и ВВП на душу населения.

## Запуск
Требуется Python 3.10+ и пакеты из `requirements.txt`. Из каталога `project/` выполните:

```bash
python -m pip install -r requirements.txt
python src/analysis.py
python src/make_charts.py
```

Анализ печатает результаты и обновляет `results/answers.txt`; графики сохраняются в `charts/`. Все значения рассчитываются из исходного CSV.

## Результаты и дашборд
Ключевые числа: `results/answers.txt`; выводы: `report.md`; графики: `charts/`. Ссылка на DataLens: [`dashboard/LINK.txt`](dashboard/LINK.txt).
