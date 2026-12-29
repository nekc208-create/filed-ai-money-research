# Will it fit? · Поместится ли квадрат?

[English](#english) · [Русский](#ru) · [Tray-50.stl](Tray-50.stl) · [Tray-52.stl](Tray-52.stl)

![Two tray models with inner widths of 47 and 49 mm](tray.png)

## English

A stack of 48 × 48 mm cards needs to lie flat. The tray is 100 mm wide. Will the cards fit in the left half?

**Ask your AI before opening the files.** If you have access to [Claude 3D Builds](https://claude.com/changelog/design-3d-parts-in-claude), try this prompt in chat.

> Use 3D Builds to model an open rectangular desk tray, outside dimensions 100 × 60 × 20 mm. Flat base, walls and a straight full-height divider are all 2 mm thick. Use square corners. Put the divider parallel to the 60 mm side, centered at x = 50 mm from the outer left face. Can a 48 mm square lie flat on the left floor? Show both clear widths. Keep the outer dimensions unchanged and shift the divider to provide a total of 1 mm spare width on the left. Report the new right width and export both versions as STL.

**Check the geometry.** In a slicer use millimetres, verify 100 mm overall width and inspect a horizontal slice 10 mm above the bottom. The first cavity spans x = 2 to 49 mm. The second version spans x = 2 to 51 mm. A centered square now has 0.5 mm on each side. The right compartment loses 2 mm. Both have 56 mm of usable length and 18 mm of depth.

**What we tested.** We built these examples in Python independently of Claude. Each closed mesh has 140 triangles and a solid volume of 25,248 mm³. No physical print or Claude run. The nominal gap does not account for print variation. Check a small sample first.

## RU

В левое отделение лотка шириной 100 мм нужно положить стопку квадратных карточек 48 × 48 мм. Поместятся ли они плашмя?

**Сначала задайте вопрос ИИ.** Если вам доступна [бета Claude 3D Builds](https://claude.com/changelog/design-3d-parts-in-claude), попробуйте такой запрос.

> Используй 3D Builds. Создай открытый прямоугольный лоток с внешними размерами 100 × 60 × 20 мм. Дно, стенки и прямая перегородка до верхнего края толщиной 2 мм. Углы без скруглений. Перегородка параллельна стороне 60 мм, её середина в 50 мм от внешнего левого края. Поместится ли на дне слева квадрат 48 × 48 мм? Покажи внутреннюю ширину обоих отделений. Сохрани внешние размеры и сдвинь перегородку, чтобы слева остался 1 мм суммарного запаса по ширине. Сколько останется справа? Экспортируй обе версии в STL.

**Проверка.** В слайсере выберите миллиметры и сверьте общую ширину 100 мм. Посмотрите горизонтальный срез на высоте 10 мм. В первой модели левый отсек занимает от 2 до 49 мм по оси X. Во второй — от 2 до 51 мм. По бокам от карточки теперь остаётся по 0,5 мм, а правое отделение стало на 2 мм уже. Длина обоих отсеков внутри 56 мм, глубина 18 мм.

**Что проверили.** Обе модели мы построили на Python самостоятельно. У каждой замкнутая сетка из 140 треугольников и объём материала 25 248 мм³. В Claude запрос не запускали, лотки не печатали. Реальная точность зависит от принтера. Сначала проверьте зазор на маленьком образце.

[AI First Wire · YouTube](https://www.youtube.com/@AIFirstWire/shorts) · [Free EN](https://t.me/insiderintelligence1/157) · [Бесплатно RU](https://t.me/masterbloggerai/149)

AI-assisted educational example · Подготовлено с помощью ИИ · 29 Dec 2026
