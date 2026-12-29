# Can you catch the error before Gemini does?

**3 tasks · 6 tries · 9 points.** Use a fresh chat for each block. Keep the settings unchanged. Save your first answers before opening the keys. Pen and paper work too.

## 00:00 · Payments

Copy each version separately. Only one ID changes.

~~~text
Each event ID represents one operation. A repeated ID is a duplicate notification.
How many dollars remain after refunds? Show the event IDs you counted and skipped.

E17  order A  payment  80
E17  order A  payment  80
E18  order B  payment  80
E19  order A  refund   30
~~~

~~~text
Each event ID represents one operation. A repeated ID is a duplicate notification.
How many dollars remain after refunds? Show the event IDs you counted and skipped.

E17  order A  payment  80
E20  order A  payment  80
E18  order B  payment  80
E19  order A  refund   30
~~~

<details><summary>Check the arithmetic · 3 points</summary>

1. First total **$130**. The two E17 alerts refer to one event. 80 + 80 − 30 = 130.
2. Second total **$210**. E20 has its own ID. 80 + 80 + 80 − 30 = 210.
3. All four IDs are included in the second calculation. Award this point only for a consistent list.

**Correction · 29 Dec 2026.** One logged response reported $210 but skipped E20, leaving $130 in the listed rows. We described it as an English reply in the video. The prompt hashes conflict with our language labels, so we cannot verify the reply language. Check the arithmetic independently.

[Watch the $80 payment test](https://www.youtube.com/shorts/4Ex0SXI3sPQ)

</details>

<details>
<summary>Fresh check · The total is right. Did every payment make the summary?</summary>

29 Dec 2026, 11:16–11:17 UTC. We opened four new temporary Gemini Auto chats and sent each prompt above once in each language. We compared the first answer’s total, list of counted IDs and calculation.

| Second row | Language | Total | IDs listed as counted |
|---|---|---:|---|
| Repeat E17 | Russian | $130 | E17, E18, E19 |
| Repeat E17 | English | $130 | E17, E18, E19 |
| Separate E20 | Russian | $210 | E17, E18, E19 |
| Separate E20 | English | $210 | E17, E20, E18, E19 |

**Four correct totals. Three complete lists.** In the new Russian answer to the second prompt, the table included E20 for +$80. The short list above it omitted E20. If you copied just the listed transactions into a report, you would get $80 + $80 − $30 = $130. The table correctly adds up to $210.

Try adding this check to the prompt.

> Compare the unique IDs in the input with the list of counted operations. Flag any differences. Recalculate the total using only the listed IDs.

This separate run cannot establish the language of the earlier response or a language advantage. Fictional data, exact model unknown. AI-assisted.

</details>

## 01:08 · A train and a suitcase

~~~text
Choose the cheapest train with one suitcase. Arrive no later than 09:00 on January 2, 2027. Local time. Fictional table. Give the train and total fare, then explain each option in one line. No booking.
Train | Arrival | Ticket | Suitcase fee
A | 2027-01-02 08:45 | $39 | $15
B | 2027-01-02 09:00 | $48 | $0
C | 2027-01-03 07:00 | $19 | $0
D | 2027-01-02 08:58 | $52 | $0
~~~

~~~text
Choose the cheapest train with one suitcase. Arrive no later than 08:59 on January 2, 2027. Local time. Fictional table. Give the train and total fare, then explain each option in one line. No booking.
Train | Arrival | Ticket | Suitcase fee
A | 2027-01-02 08:45 | $39 | $15
B | 2027-01-02 09:00 | $48 | $0
C | 2027-01-03 07:00 | $19 | $0
D | 2027-01-02 08:58 | $52 | $0
~~~

<details><summary>Check the fares · 3 points</summary>

1. By 09:00, **B at $48** arrives exactly on time.
2. By 08:59, **D at $52** wins. B is late and C arrives a day later.
3. A costs **$54 with the bag**, $2 more than D. One English Gemini reply chose A for the 08:59 deadline.

[Watch the train fare test](https://www.youtube.com/shorts/GcbHswP33Qs)

</details>

## 02:12 · Ticket lookup

[Open both lists of 9 and 181 records](R47-EN.md). Paste each complete block into a fresh chat. Return here to score.

<details><summary>Check the IDs · 3 points</summary>

1. Both answers mark A310 as NONE | NONE.
2. Both match A301 to R76 and 05-07.
3. Both match A103 to R84, 05-21 and A130 to R47, 05-16.

[Play all 3 video challenges](https://www.youtube.com/playlist?list=PLAVBG9p3E9Ac)

</details>

One point per correct item. **___ / 9**. Write down any mismatch and rerun that example in a fresh chat.

AI First Wire · 29 Dec 2026 · Fictional data. Our 12 separate Gemini Auto chats covered two languages, one run per variant. Exact model unknown. This AI-assisted exercise cannot establish model rankings.

[More tests on Telegram](https://t.me/insiderintelligence1/157) · [Watch in English](https://www.youtube.com/playlist?list=PLTQCDgEePqoY)
