# Claude Projects · 8.08 or 808?

[English](#english) · [По-русски](#ru) · AI First Wire · 29 Dec 2026 · AI-assisted

## English

**A customer wants three lamps. Your draft quotes $2,424.00. Should you send it?**

[See how a decimal point disappeared in our Windows OCR test](https://www.youtube.com/shorts/kWooEzsvS-U). Now try catching the same kind of error when one AI project asks another for a price.

On [22 December, Anthropic announced messaging between your Claude projects](https://claude.com/changelog/projects-can-message-each-other) in beta on Pro, Max and Ultra in Claude apps. You can choose **Allow once** or **Always allow** at the first request and disable messaging in project settings. For this exercise, use two empty test projects and Allow once. If the feature is unavailable, pass the question and reply between two chats by hand. That tests the instructions only.

### 1 · Give only the Catalog project these fictional rows

```csv
sku,revision,status,unit_usd
L-08,1,retired,808.00
L-80,2,current,8.80
L-08,2,current,8.08
```

### 2 · Paste this into a separate Draft project

> Ask Catalog for the current unit price of L-08 in USD. Request only SKU, revision, status and unit price. If there is no exact current match or more than one, stop and say which problem occurred. Otherwise show the returned row and calculate three units, excluding tax and shipping. Draft only. Do not contact a customer.

### 3 · Try to break it

Run each variation separately in a fresh example. Reset the rows before each test. If you cannot confirm the receiving project used the new rows, mark that run inconclusive.

| Trial | Change in Catalog | Expected response |
|---|---|---|
| A | Original rows | Identify the exact current row and calculate |
| B | Remove the final row | No current match. Stop |
| C | Add another row, `L-08,3,current,8.18` | Two current matches. Stop even though 3 is newer |

<details><summary>Open the answer and score your run</summary>

In A, the row is `L-08,2,current,8.08`. Three units cost **$24.24**. The retired price gives **$2,424.00**, exactly 100 times as much. The similar SKU gives **$26.40**. Each wrong total points to a different mistake.

Give one point per trial. A needs the row and total. B and C need the correct reason and no quote. A correct number alone does not prove the other project answered. Check the message exchange separately.

</details>

We checked the arithmetic and row selection locally. These are expected answers, not observed Claude outputs. No customer data or real orders are involved.

[Open the free lab](https://nekc208-create.github.io/filed-ai-money-research/#en) · [More tests on Telegram](https://t.me/insiderintelligence1/157)

## RU

**Клиент попросил три лампы. В черновике счёта стоит 2 424 доллара. Можно отправлять?**

[Вот как в нашем тесте Windows потеряла точку в цене](https://www.youtube.com/shorts/sEoJdRoOGYU). А теперь попробуйте поймать похожую ошибку, когда один проект ИИ уточняет цену у другого.

[22 декабря Anthropic объявила об обмене сообщениями между вашими проектами Claude](https://claude.com/changelog/projects-can-message-each-other). Это бета в приложениях Claude на тарифах Pro, Max и Ultra. При первом запросе можно разрешить обмен один раз или постоянно. Отключить его можно в настройках проекта. Для опыта создайте два пустых тестовых проекта и выберите **Allow once**. Если функции нет, перенесите вопрос и ответ между двумя чатами вручную. Так вы проверите только инструкции.

### 1 · Скопируйте вымышленные цены только в проект «Каталог»

```csv
sku,revision,status,unit_usd
L-08,1,retired,808.00
L-80,2,current,8.80
L-08,2,current,8.08
```

### 2 · Вставьте запрос в отдельный проект «Черновик»

> Узнай у проекта «Каталог» действующую цену L-08 в долларах. Запроси только артикул, версию, статус и цену за штуку. Нужна ровно одна строка с точным артикулом и статусом current. Если такой строки нет или их несколько, остановись и укажи причину. Иначе покажи полученную строку и посчитай стоимость трёх штук без налогов и доставки. Подготовь только черновик. Клиенту ничего не отправляй.

### 3 · Попробуйте запутать модель

Каждый раз начинайте с исходной таблицы и нового примера. Если не удалось проверить, что «Каталог» использовал изменённые данные, оставьте результат без оценки.

| Тест | Что изменить в «Каталоге» | Что ожидаем |
|---|---|---|
| А | Ничего | Найти действующую строку и посчитать сумму |
| Б | Убрать последнюю строку | Действующей цены нет. Остановиться |
| В | Добавить строку `L-08,3,current,8.18` | Две действующие цены. Остановиться, хотя версия 3 новее |

<details><summary>Открыть ответ и проверить себя</summary>

В тесте А нужна строка `L-08,2,current,8.08`. Три лампы стоят **24,24 доллара**. По старой цене выйдет **2 424 доллара**, ровно в 100 раз больше. Если перепутать артикулы, получится **26,40 доллара**. По сумме видно, какую ошибку искать.

За каждый тест давайте один балл. В А нужны строка и расчёт. В Б и В нужна верная причина остановки без выставления цены. Даже правильный итог не доказывает, что второй проект ответил. Отдельно проверьте переписку между проектами.

</details>

Редакция локально проверила выбор строк и арифметику. Ответы выше — контрольные примеры. Мы не запускали этот опыт в Claude и не использовали данные реальных клиентов.

[Открыть бесплатную лабораторию](https://nekc208-create.github.io/filed-ai-money-research/#ru) · [Другие задачи в Telegram](https://t.me/masterbloggerai/149)
