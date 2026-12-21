[English](README.md) · [Русский](README.ru.md) · [Сайт](https://greenjenckens.github.io/astra-prompt-skill/ru.html)

![Astra Prompt](docs/cover.svg)

[![CI](https://github.com/GreenJenckens/astra-prompt-skill/actions/workflows/check.yml/badge.svg)](https://github.com/GreenJenckens/astra-prompt-skill/actions/workflows/check.yml)
[![Release](https://img.shields.io/github/v/release/GreenJenckens/astra-prompt-skill)](https://github.com/GreenJenckens/astra-prompt-skill/releases/latest)
[![MIT](https://img.shields.io/badge/license-MIT-203dc6)](LICENSE)

# Astra Prompt

Превратите идею или расшифровку голосовой заметки в готовый промпт, ТЗ или цель Codex для GPT-6.3 Astra. Скилл помогает определить, что изменить, что сохранить и как проверить результат.

## Быстрый старт

При наличии Node.js, npm и Git выполните команду стороннего установщика skills. Она подтверждает установку для всех проектов Codex текущего пользователя. Сначала сохраните прежнюю копию.

```sh
npx --yes skills@1.12.1 add GreenJenckens/astra-prompt-skill --skill astra-6-3 -a codex -g -y
```

Откройте новый чат Codex. Надёжнее всего указать имя скилла явно.

```text
$astra-6-3 Напиши короткий промпт. Каталог забывает диапазон цен при возврате назад.
```

Пример результата

> Исправь фильтр цены в каталоге. Задай диапазон, открой товар и вернись назад. Проверь, что диапазон и соответствующие товары восстановились. Убедись, что сброс показывает весь каталог. Опиши изменения и результаты проверок.

<a id="manual"></a>
## Установка вручную

Распакуйте [ZIP](https://github.com/GreenJenckens/astra-prompt-skill/releases/latest/download/astra-6-3.zip) и поместите всю папку [astra-6-3](skills/astra-6-3) в `~/.agents/skills/` для своего аккаунта или в `.agents/skills/` в репозитории. Проверьте путь `astra-6-3/SKILL.md`. Оставьте одну копию. Если клиент уже видит прежнюю папку, обновите её на месте. При необходимости перезапустите Codex.

## До → после

Иллюстративные примеры. Можно запросить краткий промпт, подробное ТЗ или автономную задачу.

| Запрос | Результат |
|---|---|
| Только аудит «ускорь». | Нет сценария и исходного замера. Выберите повторяемый сценарий и сравните время в одинаковых условиях. |
| Новый чат. Парсер исправлен, пустой ввод не проверен. Без записи. | Исправление парсера уже внесено. Проверь пустой ввод без записи файлов. Опиши поведение и пробелы в проверке. |

Для запроса «составь цель Codex для нестабильных тестов импорта, 45 минут, 8 успешных запусков подряд»

```text
/goal Устрани нестабильность тестов импорта за 45 минут. Воспроизведи сбой и сравнивай правки в тех же условиях. Сохрани проверки. Остановись после 8 успешных запусков подряд, при непреодолимом препятствии или исчерпании времени. Укажи длину серии, изменения и оставшиеся сбои.
```

## Руководство

- [ТЗ и передача контекста](skills/astra-6-3/references/briefs.md) · Сохранение решений, вложений, ограничений и результатов проверок.
- [Автономные задачи](skills/astra-6-3/references/execution.md) · Цели, бюджеты, препятствия.
- [Разработка](skills/astra-6-3/references/build.md) · frontend, backend, UI/UX, mobile, WebGL, Blender, анимация, игры, автоматизация и регрессионные проверки.
- [Доказательства](skills/astra-6-3/references/evidence.md) · Анализ данных, исследования, документы, бизнес и маркетинг.

- [Astra и API](skills/astra-6-3/references/astra.md) · Постоянные правила и разовые инструкции, Persistent, оценка расходов и сравнение версий.

**Пример аудита**

> $astra-6-3 Только аудит запроса для Responses API «Включи Persistent текстом на 45 минут и оставь effort=max».

Проверьте, что ответ разделяет бюджет задачи и параметры клиента, объясняет конфликт настроек и сохраняет формат аудита.

## FAQ

**Скилл выполнит черновик?** При запросе промпта вы получите текст. Проверьте его перед использованием. Не вставляйте секреты.

**Какие клиенты подходят?** Используйте Codex с поддержкой скиллов. Обычные промпты можно перенести в ChatGPT или API. Для Goals нужна поддержка клиента. Persistent reasoning настраивается отдельно.

**Какие есть ограничения?** Автовыбор может пропустить запрос или сработать по ошибке. Ответы различаются. Перепроверьте числа и полномочия. [42 сценария и результаты](tests/REPORT.md).

**Как обновить или удалить?** Сохраните свои изменения и удалите только установленную папку astra-6-3. Для обновления установите свежий релиз и снова откройте Codex.

## Источники и лицензия

[GPT-6.3 Astra](https://developers.openai.com/api/docs/guides/latest-model) · [Model & pricing](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) · [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) · [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) · [Skills](https://developers.openai.com/codex/skills/) · [Prompting](https://learn.chatgpt.com/docs/prompting) · [Agent Skills](https://agentskills.io/specification) · [Evals](https://agentskills.io/skill-creation/evaluating-skills)

Независимый проект без связи с OpenAI. Приёмы проверки визуала и работы с бюджетом основаны в том числе на гайде Futura AI по Astra 6.3. Авторские материалы распространяются по лицензии [MIT](LICENSE).
