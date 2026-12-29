# 400 vs 200 · AI First Wire

**Who finishes first? / Кто закончит первым?**

| Setup / Вариант | Before generation / Подготовка | Tokens per second / Токенов в секунду |
|:--|--:|--:|
| A | 5 s | 400 |
| B | 1 s | 200 |

Both write the same answer. Pick A, B or a tie before opening each round.  
Оба пишут один и тот же ответ. Выберите A, B или ничью, затем раскройте ответ.

*Illustrative numbers only. Constant rates, same tokenizer, no network or display delays.*  
*Учебные числа. Скорость постоянна, токенизатор одинаковый, задержки сети и экрана не учитываем.*

<details>
<summary>400 tokens / токенов · A, B, = ?</summary>

**B**  
A → 5 + 400 ÷ 400 = **6 s**  
B → 1 + 400 ÷ 200 = **3 s**

B starts four seconds earlier. A saves only one second while writing. / B начинает на четыре секунды раньше. На самом ответе A отыгрывает лишь одну.

</details>

<details>
<summary>1600 tokens / токенов · A, B, = ?</summary>

**Tie / Ничья**  
A → 5 + 1600 ÷ 400 = **9 s**  
B → 1 + 1600 ÷ 200 = **9 s**

A saves exactly four seconds on generation. / На генерации A выигрывает ровно четыре секунды.

</details>

<details>
<summary>4000 tokens / токенов · A, B, = ?</summary>

**A**  
A → 5 + 4000 ÷ 400 = **15 s**  
B → 1 + 4000 ÷ 200 = **21 s**

A now saves ten seconds while writing. That covers the late start with six seconds to spare. / A экономит десять секунд на генерации и финиширует на шесть секунд раньше.

</details>

## Try your own numbers / Подставьте свои числа

Put the answer length in A2, preparation time in seconds in B2 and generation rate in tokens per second in C2. In D2 enter `=B2+A2/C2`. Copy down for the other setup. A lower result wins.  
В A2 укажите длину ответа в токенах, в B2 время подготовки в секундах, в C2 скорость в токенах в секунду. В D2 введите `=B2+A2/C2`. Скопируйте формулу на вторую строку данных. Выигрывает меньшее время.

If you measure time to the **first token**, it already includes one token. For at least one output token, use `=B2+(A2-1)/C2` instead.  
Если в B2 вы измерили время **до первого токена**, один токен уже получен. Для непустого ответа используйте `=B2+(A2-1)/C2`.

## Why we tried this / Откуда вопрос

On 29 Dec 2026 Unsloth added a 400+ tokens/s claim for Qwen4-35B-A3B on an RTX 5090 in Unsloth Desktop. We compared two repository listings. Only README.md changed among 71 files. All 57 GGUF files retained their published SHA-256 and size. We did not test the GPU.  
29 декабря 2026 года Unsloth указала скорость свыше 400 токенов/с для Qwen4-35B-A3B на RTX 5090 в Unsloth Desktop. Мы сверили две версии каталога. Из 71 файла изменился только README.md. У всех 57 файлов GGUF совпали опубликованные SHA-256 и размеры. Видеокарту мы не тестировали.

[Original edit / Правка](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/commit/ad07ac473442e7769e80af5400dfff2587f89900) · [28 Dec](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/b068eeccbecff93347583944ec4d42bca763b8ce) · [29 Dec](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda)

| English | Русский |
| --- | --- |
| [Do I need to download it again? · Free](https://t.me/insiderintelligence1/178) | [Скачивать заново? · Бесплатно](https://t.me/masterbloggerai/172) |
| [Watch the previous Qwen4 update](https://www.youtube.com/shorts/QXob7W53qBI) | [Видео о предыдущем обновлении Qwen4](https://www.youtube.com/shorts/3lFAquLCiMA) |

AI-assisted · С помощью ИИ · 29 Dec 2026
