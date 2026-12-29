# Can your AI read a receipt without losing a cent?
**AI First Wire Lab 04 · 29 December 2026 · English / [Русский](#тест-на-русском)**

A spreadsheet can make a bad scan look convincing. If OCR reads 8.08 as 8, currency formatting turns it into 8.00. Nothing looks missing.

### Try it in one minute
1. [Get our 12-line test image on Telegram](https://t.me/insiderintelligence1/140) or [download the offline lab](https://github.com/nekc208-create/filed-ai-money-research/raw/refs/heads/main/AI-First-Wire-OCR.html). Save the HTML, open it in a browser, choose English and select **Save PNG**.
2. Give the sample to an image-capable assistant. Use this prompt.

> Transcribe all 12 amounts in order. Keep decimal points and both trailing digits. One amount per line, no labels, numbering or total. Use ? if unreadable.

3. Paste the result into the lab. Switch between 10, 16 and 28 px to try different source images. Check individual lines even if the total matches. Two errors can cancel out.

<details><summary>Show the answer and our result</summary>

The total is **5,231.59**. On the English 28 px image Windows OCR got all 12 amounts right. In the Russian 28 px sample it dropped the fractional parts of 8.08 and 901.07, leaving **5,231.44**. We changed both language and punctuation, so this test cannot isolate which caused the difference.

</details>

[More experiments on YouTube](https://www.youtube.com/@AIFirstWire) · [English discussion and answer](https://t.me/insiderintelligence1/139)

## Тест на русском

В чеке написано 8,08. Распознавание вернуло 8. После форматирования таблица показывает 8,00, и ошибка выглядит как обычная сумма.

1. [Возьмите изображение из Telegram](https://t.me/masterbloggerai/132) или [скачайте лабораторию](https://github.com/nekc208-create/filed-ai-money-research/raw/refs/heads/main/AI-First-Wire-OCR.html). Откройте сохранённый HTML в браузере и нажмите **Скачать PNG**.
2. Отправьте учебную картинку модели, которая умеет читать изображения, вместе с запросом.

> Перепиши 12 сумм по порядку. Сохрани запятые и обе цифры после них. Одна сумма на строку, без пояснений, нумерации и итога. Если не видно, поставь ?.

3. Вставьте ответ в лабораторию. Повторите с другим размером шрифта. Проверьте каждую строку, даже если итог сошёлся. Две ошибки могут компенсировать друг друга.

<details><summary>Показать правильный ответ и результат Windows</summary>

Итог **5 231,59**. На русском образце 28 px Windows OCR прочитала 8,08 как 8 и 901,07 как 901. Осталось **5 231,44**. На английском образце 28 px совпали все 12 сумм. Одновременно менялись язык и разделитель, поэтому причину разницы по этому опыту определить нельзя.

</details>

[Новые эксперименты на YouTube](https://www.youtube.com/@AIFirstWire) · [Русский разбор и обсуждение](https://t.me/masterbloggerai/131)

## Method / Методика

| Arial · exact amounts / точные суммы | 10 px | 16 px | 28 px |
|---|---:|---:|---:|
| English | 0/12 | 3/12 | 12/12 |
| Русский | 2/12 | 6/12 | 10/12 |

[Windows.Media.Ocr](https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine) · Windows 10.0.26300.0. We compared the same 12 synthetic amounts on six images, ignoring leading labels. Two runs matched. These are recorded examples, not live model calls. The offline checker sends nothing. Use the sample images only.

Сравнили одни и те же 12 учебных сумм на шести изображениях без учёта подписи перед числом. Два прогона совпали. Встроенные примеры сохранены заранее. Проверка работает локально. Для эксперимента достаточно учебных картинок.

AI-assisted · Подготовлено с помощью ИИ.
