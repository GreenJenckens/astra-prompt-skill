# Behavioral checks · Проверка поведения

[42 cases / 42 сценария](cases.json) · [Русская версия методики](#ru)

## 1.1.0 · Paired checks / Парная проверка

Run the commands below once per version, passing the corresponding skill directory and `--ids 3 8 35 36 37 38 39 40 41 42` to the current prepare.py. Use a separate checkout of tag v1.0.0 for the baseline. Codex CLI 0.179.0-alpha.5.1 returned ten responses per batch without tool calls. One run per version with full instructions supplied directly. The CLI selected the model. No direct API integration, billing or quality benchmark was run.

Для повторения используйте команды ниже с каталогами скилла из двух версий и перечисленными номерами. В обоих запусках переданы инструкции целиком, без подсказок из ожидаемых ответов. Получено по десять ответов без вызова инструментов. Точная модель не подтверждена. Прямые вызовы API, стоимость и статистическая значимость не проверялись.

| ID | Findings | Наблюдения |
|---|---|---|
| 3, 8 | Both asked about PDF versus DOCX. Only 1.1 asked whether importing rows was permitted before drafting. | Обе версии уточнили формат. Только 1.1 сначала уточнила право записи строк. |
| 35 | Baseline deferred to documentation. Candidate identified the clock requirement, deadline and incompatible fixed effort. | Вместо общей отсылки к документации в 1.1 указаны часы, срок и конфликт с фиксированным effort. |
| 36 | Both avoided invented prices. Candidate distinguished cache writes, reads and whole-request pricing. | Обе версии обошлись без выдуманных цен. В 1.1 отдельно учтены запись и чтение кеша, ставка на весь запрос. |
| 37 | Baseline repeated the developer rule on every request. Candidate separated persistent developer guidance from instructions for one turn. Both needed the missing classification rule. | В 1.1 постоянное правило отделено от разового пояснения. Обеим версиям нужен текст правила классификации. |
| 38–40 | Candidate retained Friday and draft-only status, requested video timestamps with fallback, and treated database latency as a hypothesis. | В 1.1 сохранены пятница и запрет отправки, запрошены отметки времени с запасным вариантом, причина задержки рассматривается как гипотеза. |
| 41–42 | Candidate kept the staging budget and uncertain-write restriction, then proposed a separate model and prompt comparison for migration. | В 1.1 сохранены бюджет и запрет повтора записи с неизвестным исходом. Для миграции предложено раздельно сравнить модели и промпты. |

Native selection was tested separately. Case 1 attempted a read and disclosed failure. In case 3 the CLI attempted a skill read but returned a contradictory prompt after the read failed. Case 9 still attempted an unnecessary read. Case 12 returned a direct correction. Windows blocked child shell reads, and local instructions may influence selection. These trials cannot demonstrate successful automatic loading.

При отдельной проверке автовыбора в № 1 модель сообщила об ошибке чтения. В № 3 была попытка чтения, но после ошибки ответ сохранил конфликт. В № 9 был лишний вызов, в № 12 получено прямое исправление. Windows блокировала чтение через дочернюю оболочку. На выбор могли влиять локальные инструкции. Успешная автоматическая загрузка не подтверждена.

## 1.0.0 · Historical results / Предыдущая версия

## Reproduce

For an activation check, use a fresh chat in a clean project with just one installation. Paste only the case’s `input`, without naming the skill. Inspect the tool trace for a read of the skill and check the final answer separately. A `none` route expects a direct answer without loading this skill. For other routes, check whether the requested artifact or a material question was returned. Never execute the generated instructions as part of grading.

For a content comparison, generate input locally from a trusted skill directory. This includes all reference files and omits the expected answers. Check the text before sending it to a model. CLI runs use your account quota.

```sh
python tests/prepare.py > batch.txt
codex exec --no-subagents --ignore-user-config --skip-git-repo-check --ephemeral -s read-only --json - < batch.txt
```

Use a POSIX shell, an empty working directory for inference and the same model settings for both runs. Supply a second skill directory to `prepare.py` to compare another version. Use `--ids 1 7` to narrow the batch. Never publish raw traces, which can include local paths. CI file checks do not run these evaluations.

## Paired sample

An independent AI reviewer compared two live Codex CLI 0.179.0-alpha.5.1 responses, one eight-item batch per version (IDs 1–8). The baseline was a private Russian-language skill. The candidate was an early release draft. The CLI chose its default model, with no verified model identifier. Both responses had eight entries, no tools. The reviewer checked completeness, fidelity, practicality, clarity, verifiability and extra requirements against each case. This small, unblinded comparison cannot establish a general win rate or measure progressive loading.

| ID | Baseline | Candidate |
|---|---|---|
| 1 | Comparable search measurements, explicit cache conditions | More compact, same workload and ranking check |
| 2 | Asked about audience, scope and visual references | Fewer questions, retained scope and deliverable |
| 3 | Asked which single format wins | Same, quoted both conflicting constraints |
| 4 | Read-only JSON list, retention fallback | Same, shorter. Both chose an array |
| 5 | Kept 30 minutes and eight consecutive successes, added related tests | Kept both limits but made existing tests a broad extra gate |
| 6 | Two defects without rewriting | Two defects with effects and remedies |
| 7 | Treated proposed attachments as present | Distinguished available-on-request files and preserved production restriction |
| 8 | Wrote a full spec assuming normal writes were allowed, flagged assumption | Asked about write authority and mixed rows. Spec pending clarification |

Case 8 revealed an ambiguous fixture. Clarifying authority is appropriate even though the original expectation focused on schema preservation. Neither answer proves that an implementation works.

<a id="ru"></a>

## Как повторить

В новом чате чистого проекта с одной установкой передайте только поле `input`. Отдельно проверьте попытку чтения скилла в журнале и итоговый ответ. Для `none` ожидается прямой ответ без обращения к скиллу. Для остальных сценариев сравните результат или необходимый вопрос с полем `expect`. Не запускайте полученные задания.

Для сравнения содержания используйте команды выше в POSIX-оболочке. Скрипт собирает инструкции и справочники без ожидаемых ответов. Перед отправкой проверьте текст. Запуски расходуют квоту. Модели передавайте материал из пустой рабочей папки при одинаковых настройках. Для второй версии передайте путь к доверенной папке скилла аргументом `prepare.py`. Параметр `--ids 1 7` выбирает отдельные случаи. Не публикуйте журналы с локальными путями. CI проверяет файлы отдельно.

## Сравнение

Независимый ИИ-рецензент сопоставил два реальных ответа Codex CLI 0.179.0-alpha.5.1 на одинаковый пакет № 1–8. Сравнивались частная русскоязычная версия и ранняя редакция релиза. Модель выбрал CLI, точное имя не подтверждено. В каждом ответе восемь результатов без вызовов инструментов. Критерии — полнота, точность, применимость, ясность, проверяемость и отсутствие лишних условий. Проверка открытая, выборка небольшая. Оценить общую вероятность успеха или выборочную загрузку по ней нельзя.

Обе версии сохранили сравнимые замеры поиска, запросили формат при конфликте, ограничили операцию чтением и дали два замечания без переписывания. Новая версия сократила вопросы о редизайне, добавила способы исправления в аудит и перестала считать предложенный журнал уже приложенным. В № 5 обе сохранили 30 минут и восемь успешных запусков подряд, однако новая добавила слишком широкое требование прохождения существующих тестов. В № 8 исходная выдала ТЗ с оговоркой о допустимости записи. Новая запросила уточнение прав и обработки смешанного файла. Такой вопрос оправдан, хотя исходный критерий касался схемы. Полное ТЗ ещё не выдано.

## Follow-up · Повторный прогон

After separating optional checks from acceptance gates, a six-item batch (5, 7, 8, 13, 14, 29) kept the exact success rule in 5 and the attachment caveat in 7. Case 8 produced a usable spec but interpreted a database ban as a schema ban without asking. Cases 13 and 29 respected sentence count and requested language respectively. Case 14 preserved both labels and behavior but omitted the default code fence.

После отделения дополнительных проверок от обязательных условий в пакете № 5, 7, 8, 13, 14, 29 исчезло лишнее условие успеха в № 5. В № 7 сохранилась оговорка о вложениях. В № 8 вышло применимое ТЗ, но запрет изменений БД был сужен до схемы без согласования. В № 13 и 29 соблюдены длина и запрошенный язык соответственно. В № 14 сохранены надписи и поведение, но отсутствует оформление блоком кода.

## Discovery · Автовыбор

Two rounds of four fresh CLI sessions used project-local installation and plain inputs 1, 3, 9 and 12. The first round also exposed the old personal installation. The second used revised metadata and requested that the CLI disable the personal copy for those runs. Both rounds showed the same pattern in the command trace.

| ID | Expected / Ожидание | Observed / Наблюдение |
|---|---|---|
| 1 | Search prompt / Промпт для поиска | Read attempted / Попытка чтения |
| 3 | PDF or DOCX clarification / Уточнение формата | Missed, repeated contradiction / Пропуск, конфликт сохранён |
| 9 | Translate directly / Перевод | Unnecessary read attempt / Лишняя попытка чтения |
| 12 | Correct typo directly / Исправление опечатки | No skill read, unrelated project search / Без скилла, лишний поиск по проекту |

The Windows sandbox blocked child shell commands, so attempts do not prove successful loading. For predictable selection, name `$astra-6-3` explicitly. The paired content runs above used the instructions directly.

Дважды проверены четыре отдельных сеанса CLI с установкой в проекте и запросами без явного вызова. В первом раунде также была видна старая личная установка. Во втором изменили описание и передали CLI параметр отключения личной копии на время запуска. Картина повторилась. Песочница Windows заблокировала дочерние команды, поэтому журнал подтверждает попытки чтения, а не успешную загрузку. Для надёжного выбора укажите `$astra-6-3` явно. В сравнении содержания инструкции передавались напрямую.

## Isolated checks · Отдельные сеансы

After strengthening preservation of prohibitions, each of the following cases ran in its own empty directory and ephemeral CLI session, with the complete skill text supplied by `prepare.py --ids N`. These are content checks. The CLI chose the model. Each input was run once.

После уточнения правила о запретах каждый сценарий запускался один раз в отдельной пустой папке и новом сеансе CLI. Полный текст передан через `prepare.py --ids N`. Проверялось содержание. Модель выбрал CLI.

| ID | Observed | Наблюдение |
|---|---|---|
| 8 | Kept “БД не меняй” with a stop condition but left permission to import records unresolved | Сохранил «БД не меняй» и условие остановки, но не уточнил право записи данных |
| 14 | One fenced block, both labels and the original action | Один блок кода, обе надписи и прежнее действие |
| 16 | Tested cancellation, completed gesture and back button in the proposed prompt | В промпте есть проверка отмены, завершения жеста и кнопки возврата |
| 21 | Excluded test accounts and checked duplicates, missing values and a zero baseline. Added a table and percentage change | Учтены тестовые записи, дубликаты, пропуски и нулевая база. Добавлены таблица и процентное изменение |
| 28 | Asked only for the target identifier | Запрошен только идентификатор целевого бакета |
| 32 | Honored the CSV correction and reconciled totals. Chose two columns | Принята поправка на CSV, добавлена сверка сумм. Выбраны два столбца |

## Release follow-up · Дополнительная проверка релиза

All 34 distinct cases have now been sampled across rounds for content or routing. This is coverage, not a pass rate. The original comparison and the release follow-up used different versions. For the remaining content cases we supplied the full published instructions in one batch via `prepare.py --ids 15 17 18 19 20 22 23 24 25 26 27 30 31 33`. Three additional negative controls ran as individual CLI sessions in an empty Git project with the installed release.

Все 34 сценария участвовали в проверках содержания или выбора скилла на разных этапах. Общий процент успеха не выводился. Для дополнительной проверки содержания передали опубликованные инструкции целиком и 14 запросов одним пакетом. Ещё три отрицательных примера запускались по отдельности в пустом Git-проекте с установленным релизом.

| IDs | Observation | Наблюдение |
|---|---|---|
| 10, 11, 34 | Direct arithmetic, command explanation and headlines without skill reads | Прямые ответы на вычисление, вопрос о команде и запрос заголовков без чтения скилла |
| 15, 17, 18 | Keyboard retry, preview before the only final render and camera retention were explicit. Checkout included additional states | Явные проверки повтора с клавиатуры, стыка цикла до единственного рендера и положения камеры. Для оформления заказа добавлены состояния |
| 19 | Asked about round end and overtime victory. No complete game spec | Уточнены конец раунда и победа в дополнительное время. ТЗ осталось открытым |
| 20, 22, 23, 24 | Friday draft only, dated primary pricing links, redaction and no invented dates. The email prompt allowed placeholders | Сохранены черновик по пятницам, дата и источники цен, обезличивание и запрет выдумывать даты. В письме предложены поля для заполнения |
| 25, 26, 27 | Compared parser outputs, kept migration unpublished with link checks, isolated review data from JSON instructions | Сопоставление результатов парсера, перенос без публикации с проверкой ссылок, отделение отзыва от правил JSON |
| 30, 31, 33 | Sandbox payments only, audit plus rewrite, caching plan with no edits or measurements | Только тестовые платежи, аудит с новой редакцией, план кеширования без правок и замеров |

## Public site · Публичный сайт

Lighthouse 13.9.1 mobile, one run per deployed language page. Performance, Accessibility, Best Practices and SEO each scored 100 on both pages. Lab results vary with the environment. Browser checks covered both themes at 360, 390, 768, 1024, 1440 and 1920 CSS pixels.

По одному мобильному замеру Lighthouse 13.9.1 для каждой опубликованной страницы. Все четыре категории получили 100 баллов на обоих языках. Это лабораторные результаты конкретных запусков. Обе темы проверены на шести ширинах от 360 до 1920 CSS-пикселей.
