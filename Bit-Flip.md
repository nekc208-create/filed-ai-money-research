# 16 → 144 · AI First Wire

[По-русски](#ru) · [English](#english)

## English

**The code never changed. The output jumped from 16 to 144. Can you find the fault?**

Start each round with the same eight switches. Flip exactly one. A 1 adds the number above it. A 0 adds nothing.

```text
-128   64   32   16    8    4    2    1
   0    0    0    0    0    1    0    0
```

Their sum is the weight **w = 4**. The output is **8 + 2 × w = 16**. Give yourself one point per correct prediction.

<details>
<summary>1 · Which switch makes 144? Pick 64, 32 or 8. Tap to check.</summary>

**64.** Work backwards. (144 − 8) ÷ 2 = 68. The original 4 is still there. Switch on 64 to get `01000100`.

</details>

<details>
<summary>2 · Can the output go below zero? Guess the lowest value.</summary>

**−240.** The leftmost switch contributes −128 in this signed format. That leaves 4 − 128 = −124. Double it and add 8.

</details>

<details>
<summary>3 · A log shows 24. Could one switch explain it?</summary>

**No.** You would need a weight of 8. Change `00000100` to `00001000` and you have flipped **two** switches. If the input and formula stayed fixed, investigate beyond a single flipped bit in this weight.

</details>

[Check all eight outcomes](#results) · [See the chart on Telegram](https://t.me/insiderintelligence1/182) · [Try a different AI puzzle](https://www.youtube.com/playlist?list=PLAVBG9p3E9Ac)

## RU

**Код тот же. Вместо 16 получилось 144. Сможете найти сбой?**

Перед каждым раундом возвращайте переключатели в исходное положение. Изменить можно ровно один. Единица прибавляет число над ней, ноль ничего не прибавляет.

```text
-128   64   32   16    8    4    2    1
   0    0    0    0    0    1    0    0
```

Сумма чисел даёт вес **w = 4**. Результат равен **8 + 2 × w = 16**. За каждый верный ответ начислите себе балл.

<details>
<summary>1 · Как получить 144? Выберите 64, 32 или 8 и нажмите сюда.</summary>

**64.** Посчитайте с конца. (144 − 8) ÷ 2 = 68. Четвёрка уже есть. Включите 64 и получите `01000100`.

</details>

<details>
<summary>2 · Можно уйти в минус? Угадайте самый низкий результат.</summary>

**−240.** У крайнего левого бита в этой записи вес −128. Остаётся 4 − 128 = −124. Удвойте и прибавьте 8.

</details>

<details>
<summary>3 · В журнале записано 24. Это мог сделать один переключатель?</summary>

**Нет.** Для этого нужен вес 8. Чтобы перейти от `00000100` к `00001000`, придётся выключить 4 и включить 8. Если входные данные и формула прежние, одного изменившегося бита в этом весе недостаточно для объяснения сбоя.

</details>

[Проверить восемь вариантов](#results) · [Диаграмма в Telegram](https://t.me/masterbloggerai/176) · [Ещё три видеозадачи](https://www.youtube.com/playlist?list=PLXeJ69djt4u8)

## Results

| Position from right / Справа | INT8 | w | 8 + 2 × w |
| ---: | :---: | ---: | ---: |
| 1 | `00000101` | 5 | 18 |
| 2 | `00000110` | 6 | 20 |
| 3 | `00000000` | 0 | 8 |
| 4 | `00001100` | 12 | 32 |
| 5 | `00010100` | 20 | 48 |
| 6 | `00100100` | 36 | 80 |
| 7 | `01000100` | 68 | 144 |
| 8 | `10000100` | -124 | -240 |

The exercise isolates one signed byte. It does not test the repair method or predict failure rates in space.  
Здесь мы меняем один байт. Опыт не проверяет метод восстановления и не предсказывает частоту сбоев в космосе.

[Berkeley AI Research · 22 Dec 2026](https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence/) · [Preprint · 20 Oct 2026](https://arxiv.org/abs/2610.27621)

AI First Wire · 29 Dec 2026 · AI-assisted exercise / Учебный пример с помощью ИИ
