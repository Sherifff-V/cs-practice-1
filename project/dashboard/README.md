# DataLens dashboard

Файл `../data/source.csv` подготовлен для загрузки в DataLens. Спецификация панели:

- столбчатая диаграмма: `continent` и средняя `lifeExp`;
- линейный график: `year` и средняя `lifeExp`;
- круговая диаграмма: доли наблюдений по `continent`;
- таблица: `country`, `year`, `continent`, `lifeExp`, `gdpPercap`;
- фильтры по `continent` и `year`;
- вычисляемое поле `estimated_gdp = pop * gdpPercap`.

После загрузки CSV, сборки панели и включения публичного доступа поместите ссылку в `LINK.txt`, а реальный снимок дашборда сохраните как `dashboard.png`. Эти два результата появятся только после создания панели в авторизованной сессии DataLens.
