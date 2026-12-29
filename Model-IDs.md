# DeepSeek & GPT Image · Perplexity Orchestrator API

[English](#english) · [Русский](#ru) · [Check IDs locally / Локальная проверка](#check)

**2026-12-29** · [Perplexity model catalog](https://docs.perplexity.ai/docs/orchestrator/models) · [December changelog](https://docs.perplexity.ai/docs/resources/changelog#december-2026)

| Model ID | Switch before / Заменить до | Replacement / Замена |
| --- | --- | --- |
| `perplexity/deepseek-v4.1-flash` | 2027-01-15 | `perplexity/deepseek-v4.1-flash-1214` |
| `openai/gpt-image-2` | 2027-02-10 | `openai/gpt-image-2.6-sunburst` or / или `openai/gpt-image-2.6-flare` |

## English

**The shorter DeepSeek ID points to the October model.** If you look for “1017” in your app, you can miss it entirely. Search for the exact first-column values in the model settings of your Perplexity Orchestrator integrations. A prefix search also finds the replacements.

1. Check which provider handles each request. These dates apply to Perplexity Orchestrator only. Other providers and consumer apps have their own schedules.
2. Check the default model, fallbacks and scheduled jobs. Record which configuration each ID came from. Copy only IDs, one per line, into a local plain-text file.
3. Compare your list to the table or use the optional offline check below. It never changes a setting. Before migrating, verify the current catalog and compare sample outputs in your normal test environment. Live requests can incur charges.

**Two traps.** Keep image generation on the image endpoint. A new model ID alone cannot fix the wrong endpoint. Identical per-token rates can still produce different costs per image if output token counts differ.

[Free example: what fits in the new DeepSeek window?](https://t.me/insiderintelligence1/169) · [Try three AI video puzzles](https://www.youtube.com/playlist?list=PLAVBG9p3E9Ac)

## RU

**У короткого имени DeepSeek есть скрытая дата.** В Perplexity оно пока ведёт на октябрьскую версию 1017. Если искать по цифрам «1017», можно пропустить все вызовы. Сравнивайте полное значение из первого столбца. Поиск по началу строки захватит и новые версии.

1. Проверьте, куда уходят запросы. Даты относятся только к Perplexity Orchestrator. По ним нельзя судить о сроках отключения в других сервисах и приложениях.
2. Посмотрите основную модель, запасные варианты и задания по расписанию. Сохраните у себя, откуда взята каждая строка. В локальный текстовый файл скопируйте только имена моделей, по одному на строку.
3. Сверьте список с таблицей или запустите проверку ниже. Программа ничего не меняет. Перед переходом сверьте актуальный каталог и сравните результаты на знакомых задачах в тестовой среде. Настоящие запросы могут быть платными.

**Две ловушки.** Для генерации изображений нужен отдельный адрес API. Замена имени модели не исправит ошибку в адресе. При одинаковом тарифе за токен стоимость картинки может отличаться из-за разного числа токенов на выходе.

[Бесплатный пример расчёта лимита DeepSeek](https://t.me/masterbloggerai/163) · [Три видеозадачи](https://www.youtube.com/playlist?list=PLXeJ69djt4u8)

## Check

[check_model_ids.py](check_model_ids.py) · Python 3.9+ · No packages, network calls or API key needed. Без зависимостей, сети и ключей.

Save the script and a file named `ids.txt` in the same folder. Run from that folder. **Use model IDs only. Never include API keys or full configuration files.**

Сохраните скрипт и файл `ids.txt` в одной папке. Откройте терминал в ней. **Только имена моделей. Не вставляйте ключи или содержимое конфигурационных файлов.**

### ids.txt

```text
perplexity/deepseek-v4.1-flash
perplexity/deepseek-v4.1-flash-1214
openai/gpt-image-2
openai/gpt-image-2.6-flare
```

### Windows PowerShell

```powershell
Get-Content -LiteralPath .\ids.txt -Encoding UTF8 | py -3 -I -B .\check_model_ids.py
```

### macOS / Linux

```sh
python3 -I -B ./check_model_ids.py < ids.txt
```

<details>
<summary>Expected result / Открыть ответ</summary>

```text
1 MIGRATE BEFORE 2027-01-15 -> perplexity/deepseek-v4.1-flash-1214
2 LISTED REPLACEMENT
3 MIGRATE BEFORE 2027-02-10 -> openai/gpt-image-2.6-sunburst OR openai/gpt-image-2.6-flare
4 LISTED REPLACEMENT
```

Exit code / Код завершения **1**. Lines 1 and 3 need attention. Проверьте строки 1 и 3.

</details>

| Exit | English | Русский |
|---|---|---|
| 0 | Listed replacements only | Встречаются только указанные замены |
| 1 | Old ID detected | Найдено старое имя |
| 2 | Review input or unknown ID | Проверьте ввод или неизвестную модель |
| 3 | Both 1 and 2 | Есть и старое имя, и повод проверить ввод |

This is a dated list of five IDs. It cannot confirm access, validate a live deployment or discover IDs you omitted. Blank lines are skipped. Use plain UTF-8 without a BOM. Up to 10,000 lines and 256 bytes per ID.

Проверка знает только пять имён на указанную дату. Она не проверяет доступ, работающий сервис или пропущенные строки конфигурации. Пустые строки пропускаются. Формат UTF-8 без BOM, до 10 000 строк и 256 байт на имя.

AI First Wire · AI-assisted guide / Подготовлено с помощью ИИ
