# Диаграммы 4+1

Исходники схем — редактируемые файлы `.drawio`. Markdown показывает экспорт `.drawio.svg`, в который draw.io встраивает саму схему. Изображения экспортированы из этих исходников, без программного описания фигур и связей.

| Роль | Редактировать | Просмотреть |
|---|---|---|
| C4 Level 1: системный контекст | [c4-context.drawio](c4-context.drawio) | [c4-context.drawio.svg](c4-context.drawio.svg) |
| C4 Level 2: контейнеры | [c4-containers.drawio](c4-containers.drawio) | [c4-containers.drawio.svg](c4-containers.drawio.svg) |
| «+1» Сценарии | [scenarios.drawio](scenarios.drawio) | [scenarios.drawio.svg](scenarios.drawio.svg) |
| Логическое представление | [logical.drawio](logical.drawio) | [logical.drawio.svg](logical.drawio.svg) |
| ER: игроки и матчи | [er-match.drawio](er-match.drawio) | [er-match.drawio.svg](er-match.drawio.svg) |
| ER: покупки и права | [er-commerce.drawio](er-commerce.drawio) | [er-commerce.drawio.svg](er-commerce.drawio.svg) |
| Процессное представление | [process.drawio](process.drawio) | [process.drawio.svg](process.drawio.svg) |
| Представление разработки | [development.drawio](development.drawio) | [development.drawio.svg](development.drawio.svg) |
| Физическое представление | [physical.drawio](physical.drawio) | [physical.drawio.svg](physical.drawio.svg) |

Файлы можно открыть в установленном draw.io или на [diagrams.net](https://app.diagrams.net/). После редактирования `.drawio` обновите SVG через **File → Export as → SVG**, включив **Include a copy of my diagram**, либо командой:

```sh
/Applications/draw.io.app/Contents/MacOS/draw.io --export --format svg --embed-diagram --theme light --scale 2 --output diagrams/logical.drawio.svg diagrams/logical.drawio
```

Для других схем замените имя `logical`. Изменять содержимое SVG вручную не нужно.
