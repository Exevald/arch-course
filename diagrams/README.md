# Диаграммы 4+1

Каждая схема доступна как редактируемый файл draw.io и как изображение для просмотра в Markdown. Исходники — `.drawio`; PNG и SVG являются экспортом.

| Роль | Редактировать | Просмотреть |
|---|---|---|
| Системный контекст | [context.drawio](context.drawio) | [context.png](context.png) |
| «+1» Сценарии | [scenarios.drawio](scenarios.drawio) | [scenarios.png](scenarios.png) |
| Логическое представление | [logical.drawio](logical.drawio) | [logical.png](logical.png) |
| Процессное представление | [process.drawio](process.drawio) | [process.png](process.png) |
| Представление разработки | [development.drawio](development.drawio) | [development.png](development.png) |
| Физическое представление | [physical.drawio](physical.drawio) | [physical.png](physical.png) |

Файлы можно открыть в установленном draw.io или на [diagrams.net](https://app.diagrams.net/). При изменении исходников экспортируйте их заново, чтобы изображения в документации соответствовали редактируемой версии. Скрипт `render_drawio.py` воспроизводит исходную раскладку; запуск из корня репозитория: `python3 architecture/diagrams/render_drawio.py`.
