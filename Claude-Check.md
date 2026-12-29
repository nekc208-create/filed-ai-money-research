# Claude Enterprise · $86 / $100 / $186

[Русский](#ru) · [English](#english) · [Sources / Источники](#sources)

## English

**Can your AI reconcile a report without counting it twice?** Copy just the box into a fresh chat. The five rows are fictional. Keep company exports and API keys private.

```text
These two snapshots cover exactly the same month and organization.
NEW replaces OLD in full. A missing model label is allowed.
Amounts are in USD. Each row in a snapshot is a separate cost.

row   snapshot  model  USD
1     OLD       A       54
2     NEW       B       32
3     NEW       null    14
4     OLD       B       32
5     NEW       A       54

Which rows count? Give their numbers and the total.
Explain two ways the total could go wrong.
Can these rows prove that a new charge was made?
```

<details>
<summary>Check your answer · 4 points</summary>

1. Keep **2, 3, 5**. Two snapshots describe one period.
2. **$100** = $32 + $14 + $54.
3. Excluding row 3 gives **$86**. Adding both snapshots gives **$186**. Award this point only for both explanations.
4. **No.** A difference in a report does not establish a new charge. The data also cannot identify which model to assign the $14 to.

If the chat gave $100 but skipped row 3, check the rows again. A correct total on its own earns just one point.

</details>

**Change one fact.** In a fresh chat, replace the first two sentences with “OLD and NEW cover two different months of the same organization. Both months count.” Keep all five rows. Ask for the two-month total.

<details>
<summary>Reveal the second answer</summary>

**$186** is now correct. The first month contributes $86 and the second $100. The values never changed. The reporting periods did.

</details>

[See the diagram on Telegram](https://t.me/insiderintelligence1/180) · [Try three more video challenges](https://www.youtube.com/playlist?list=PLAVBG9p3E9Ac)

## RU

**Сможет ли ваш ИИ сверить отчёт и не посчитать один месяц дважды?** Скопируйте в новый чат только блок ниже. Все пять строк вымышлены. Не отправляйте в чат рабочие выгрузки и ключи API.

```text
Две выгрузки относятся к одному месяцу и одной организации.
NEW полностью заменяет OLD. Название модели может отсутствовать.
Суммы в долларах США. Каждая строка внутри выгрузки — отдельный расход.

Строка  Выгрузка  Модель  USD
1       OLD       A        54
2       NEW       B        32
3       NEW       null     14
4       OLD       B        32
5       NEW       A        54

Какие строки нужно учесть? Назови их номера и итог.
Объясни, как здесь можно получить два разных ошибочных итога.
Доказывают ли эти строки, что деньги списали ещё раз?
```

<details>
<summary>Сверить ответ · 4 балла</summary>

1. Нужны строки **2, 3 и 5**. Две выгрузки описывают один период.
2. **$100** = $32 + $14 + $54.
3. Без строки 3 получится **$86**. Если сложить обе выгрузки, выйдет **$186**. Балл засчитывается за оба объяснения.
4. **Нет.** Разница между отчётами сама по себе не доказывает нового списания. Приписать $14 конкретной модели по этим строкам тоже нельзя.

Если чат назвал $100, но исключил строку 3, проверьте его расчёт. За один правильный итог полагается только один балл.

</details>

**Измените одно условие.** В новом чате замените первые два предложения на «OLD и NEW относятся к двум разным месяцам одной организации. Считаем оба месяца». Оставьте все пять строк и спросите итог за два месяца.

<details>
<summary>Открыть второй ответ</summary>

Теперь верны **$186**. За первый месяц получилось $86, за второй — $100. Все суммы остались прежними. Изменились границы периода.

</details>

[Схема в Telegram](https://t.me/masterbloggerai/174) · [Ещё три видеозадачи](https://www.youtube.com/playlist?list=PLXeJ69djt4u8)

## Excel

Enter the four columns above in A1:D6 with headers in row 1. The formulas use the literal text `null` shown in the exercise.  
Введите таблицу в A1:D6, заголовки в первой строке. В этом примере в C4 стоит текст `null`, как в задании.

| Check / Проверка | English Excel | Русский Excel |
| --- | --- | --- |
| NEW | `=SUMIF(B2:B6,"NEW",D2:D6)` | `=СУММЕСЛИ(B2:B6;"NEW";D2:D6)` |
| NEW excluding / без null | `=SUMIFS(D2:D6,B2:B6,"NEW",C2:C6,"<>null")` | `=СУММЕСЛИМН(D2:D6;B2:B6;"NEW";C2:C6;"<>null")` |
| Both / Обе | `=SUM(D2:D6)` | `=СУММ(D2:D6)` |

## Sources

In its December 22, 2026 notes, Anthropic explains why some Claude Enterprise reports now include costs earlier. It also documents costs with no assigned model. The exercise uses a simplified table, not an invoice or a measured AI result.  
22 декабря 2026 года Anthropic объяснила, почему некоторые расходы Claude Enterprise стали раньше появляться в отчётах. В документации также описаны строки без привязки к модели. Это учебная таблица. Реальные счета и ответы ИИ здесь не использовались.

[Anthropic · Release notes](https://platform.claude.com/docs/en/release-notes/overview#december-22-2026) · [Working with the API](https://platform.claude.com/docs/en/manage-claude/analytics-api#working-with-the-api)

AI First Wire · 29 Dec 2026 · AI-assisted exercise / Подготовлено с помощью ИИ
