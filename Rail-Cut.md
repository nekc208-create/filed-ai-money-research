# Alpine Line · 8 + 8 − 1 = 15

[English](#english) · [По-русски](#ru)

![Day turns into night · Смена дня и ночи](frames.jpg)

[**▶ 15 s · MP4**](Rail-15s.mp4) · [**A · Day / День**](Rail-Day.mp4) · [**B · Night / Ночь**](Rail-Night.mp4)

## English

**Watch the train windows as the sun turns into the moon.** The train never jumps. We animated both shots on a shared clock, with the night scene starting at second seven of the day scene. These silent practice clips are original code animation by AI First Wire, not samples from a video model. Download the MP4s with the download button on each file page.

1. Set the project to 720 × 1280 at 25 fps. Put Day on the lower track at 00:00 and Night above it at 00:07.
2. On Night, set opacity to 0% at 00:07 and 100% at 00:08. Use a linear fade. Leave Day fully opaque and let it end at 00:08.
3. Export through 00:15, exclusive. You should have **375 frames**. If the train doubles during the fade, check that the second clip begins at frame 175 counting from zero. A second transition would shorten the edit again.

**Why this matters for AI video.** The Perplexity Orchestrator API lists 4, 6, 8, 12 and 30 seconds for Seedance 2.6. Two 8-second shots with one second of overlap can fill a 15-second brief. You still budget for 16 generated seconds. Separate generations can drift. Match the camera and subject before committing to a dissolve. If they don't line up, use a straight cut and trim a second.

[Free walkthrough on Telegram](https://t.me/insiderintelligence1/186) · [When do retakes wipe out a saving?](https://youtube.com/shorts/jTWrbyhoPZQ)

## RU

**Следите за окнами поезда, пока солнце превращается в луну.** Вагоны не перескакивают. Обе сцены построены по общему времени. Ночной отрывок начинается с седьмой секунды дневного. Это авторская анимация AI First Wire, созданная кодом для упражнения. Видеомодель для неё не запускали. Звука нет. Чтобы скачать файлы, откройте ссылки A и B вверху и нажмите кнопку загрузки на странице каждого файла.

1. Создайте проект 720 × 1280, 25 кадров в секунду. На нижнюю дорожку положите «День» с отметки 00:00, на верхнюю — «Ночь» с отметки 00:07.
2. У ночного слоя поставьте непрозрачность 0% на 00:07 и 100% на 00:08. Выберите линейное изменение. Нижний слой оставьте непрозрачным до его конца на 00:08.
3. Завершите экспорт на 00:15, не включая эту отметку. Получится **375 кадров**. Если окна двоятся, проверьте, что ночной слой начинается с кадра 175 при отсчёте от нуля. Отдельный переход поверх этого наложения не нужен.

**При чём здесь ИИ?** Для Seedance 2.6 в Perplexity Orchestrator API доступны 4, 6, 8, 12 и 30 секунд. Два дубля по восемь с секундой наложения дают ровно 15 секунд. В расходы закладывайте все 16. При раздельной генерации положение камеры и героя может измениться. Если кадры не совпадают, склейте их без перехода и отрежьте лишнюю секунду.

[Бесплатный разбор в Telegram](https://t.me/masterbloggerai/180) · [Когда пересъёмка съедает экономию?](https://youtube.com/shorts/uxcb2K-pp1M)

## FFmpeg · Optional / По желанию

Run in the folder with both clips. Creates a new silent file without overwriting an existing one.  
Запустите в папке с двумя клипами. Команда создаёт новый файл без звука и не перезаписывает существующий.

~~~sh
ffmpeg -n -filter_complex_threads 1 -threads 1 -i Rail-Day.mp4 -threads 1 -i Rail-Night.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=1:offset=7[v]" -map "[v]" -c:v libx264 -threads 2 -preset veryfast -crf 16 -pix_fmt yuv420p -an -movflags +faststart my-cut.mp4
~~~

[Perplexity · Video Generation](https://docs.perplexity.ai/docs/orchestrator/video-generation) · [Changelog · 23 Dec 2026](https://docs.perplexity.ai/docs/resources/changelog#december-2026-10)  
AI First Wire · 29 Dec 2026 · AI-assisted tutorial / Учебный материал с помощью ИИ.
