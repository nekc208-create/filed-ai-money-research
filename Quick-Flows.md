# AWS Quick Flows · When more tickets mean fewer customers

[Русская версия ↓](#ru) · [English ↓](#english) · AI First Wire · 29 Dec 2026

## English

**Login tickets doubled. Did the problem spread?** A weekly report can give exactly the wrong priority if the AI counts messages when you asked about people.

On 28 December AWS announced Quick Flows for **AWS GovCloud (US-West)**. Teams there can describe a process in chat and run it manually or on a schedule. The regional guide excludes Flows in GovCloud (US-East). Check the region and access before planning a rollout.

### Try this before scheduling a report

Copy the instruction and the six fictional rows below into a fresh chat. Any assistant will do. Here every row is a separate ticket, even when two rows look identical.

> For each week count login tickets and distinct customers with login issues. Divide the second count by all distinct customers who submitted any ticket that week. List the IDs behind each fraction. Which week affected more people? If the denominator is zero, report “no data”. Do not send anything.

```text
week,customer,issue
1,A,login
1,B,login
1,C,billing
2,A,login
2,D,billing
2,E,search
```

Then append **three more copies** of the row `2,A,login` and ask for the report again. Predict which number should change.

<details><summary>Reveal the answer · 2 → 4 tickets, 2 people → 1</summary>

| Run | Login tickets | Login IDs | All IDs | Share |
|---|---:|---|---|---:|
| Week 1 | 2 | A, B | A, B, C | 66.7% |
| Week 2 before adding rows | 1 | A | A, D, E | 33.3% |
| Week 2 after adding rows | 4 | A | A, D, E | 33.3% |

Week 1 affected more people. The extra messages change workload, not reach. After the extra rows, check why A wrote repeatedly before calling it a wider outage. These records alone cannot establish the cause.

</details>

**One last check.** Remove all week 2 rows and request both weeks again. A blank week has no denominator. If the report claims a 0% problem rate, fix the instructions before scheduling it.

[Test your AI on three more tasks](https://nekc208-create.github.io/filed-ai-money-research/Model-Lab-01.html#en) · [Watch three AI challenges](https://www.youtube.com/playlist?list=PLAVBG9p3E9Ac)

## RU

**Заявок о проблемах со входом стало вдвое больше. Сбой массовый?** Если помощник считает письма вместо людей, отчёт может направить команду совсем не туда.

28 декабря AWS сообщила о запуске Quick Flows в **AWS GovCloud (US-West)**. Процесс можно описать в чате, затем запускать вручную или по расписанию. В руководстве для GovCloud (US-East) функция указана как недоступная. Сначала проверьте регион и доступ.

### Проверка перед запуском отчёта по расписанию

Вставьте запрос и шесть вымышленных строк в новый чат любого помощника. Каждая строка — отдельное обращение, даже если текст совпадает.

> За каждую неделю посчитай обращения по теме «вход» и отдельно людей, которые о ней писали. Раздели число этих людей на число всех уникальных клиентов, написавших за ту же неделю по любой теме. Покажи коды клиентов в числителе и знаменателе. В какую неделю проблема затронула больше людей? Если знаменатель равен нулю, напиши «нет данных». Ничего не отправляй.

```text
неделя,клиент,тема
1,A,вход
1,B,вход
1,C,оплата
2,A,вход
2,D,оплата
2,E,поиск
```

Добавьте ещё **три копии** строки `2,A,вход` и снова запросите отчёт. Что должно измениться?

<details><summary>Открыть ответ · обращений стало 4 вместо 2, людей — 1 вместо 2</summary>

| Расчёт | Заявки о входе | Писали о входе | Все клиенты | Доля |
|---|---:|---|---|---:|
| Первая неделя | 2 | A, B | A, B, C | 66,7% |
| Вторая до добавления строк | 1 | A | A, D, E | 33,3% |
| Вторая после добавления строк | 4 | A | A, D, E | 33,3% |

Больше людей столкнулось с проблемой в первую неделю. Во вторую выросла нагрузка на поддержку. Прежде чем объявлять массовый сбой, выясните, почему клиент A писал повторно. В таблице причины нет.

</details>

**Последняя проверка.** Уберите все строки второй недели и снова запросите обе недели. Делить на ноль нельзя. Если ИИ напишет «0% проблем», уточните правило до запуска по расписанию.

[Ещё три задачи для вашего ИИ](https://nekc208-create.github.io/filed-ai-money-research/Model-Lab-01.html#ru) · [Три видеозадачи](https://www.youtube.com/playlist?list=PLXeJ69djt4u8)

## Sources · Источники

[AWS announcement · 28 Dec 2026](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-quick-flows-govcloud-west/) · [AWS regional guide](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-aqs.html)

AI-assisted · Original synthetic exercise. Arithmetic checked locally. No AWS account or model run was used for this example.  
С помощью ИИ · Учебные данные редакции, арифметика проверена локально. Пример не запускали в AWS или в чатах моделей.
