# Can you skip 11.52 GB? · Как сэкономить 11,52 ГБ

**Qwen4-35B-A3B · Unsloth · UD-IQ2_XXS · 28 Dec 2026 · Windows**

Two identical filenames across two releases. One replacement. We compared the published file sizes and SHA256 values on 29 December. If you have the December 9 files, verify your copies before downloading the update.

В двух версиях имена одинаковые. Содержимое изменилось только у первой части. 29 декабря мы сравнили размеры и SHA256 в каталоге Unsloth. Если у вас есть файлы от 9 декабря, проверьте их перед обновлением.

| Part / Часть | 9 Dec · bytes | 28 Dec · bytes | SHA256 |
| --- | ---: | ---: | --- |
| 1 | 11 876 524 128 | 12 396 617 824 | Changed / Изменился |
| 2 | 11 520 258 240 | 11 520 258 240 | Same / Совпадает |

**EN** · Open the local folder with the two files in File Explorer. Type PowerShell in the address bar and press Enter. Read the block, then paste it and press Enter. Use a local disk with fully downloaded files. Reading 24 GB can take a few minutes. The check reads only these two filenames and makes no network requests or changes to the files.

**RU** · Откройте папку с файлами в Проводнике. В адресной строке наберите PowerShell и нажмите Enter. Прочитайте блок, вставьте его целиком и нажмите Enter. Используйте локальный диск с полностью скачанными файлами. Чтение 24 ГБ может занять несколько минут. Проверка читает только два указанных файла, ничего в них не меняет и не обращается к сети.

~~~powershell
& {
  $parts = @(
    @('Qwen4-35B-A3B-UD-IQ2_XXS-00001-of-00002.gguf', 12396617824L, 'ec9685f94d5e0340e5a13c1064d6aaaf0b595fc7720ac4c2bc808fc5a5d5fa80'),
    @('Qwen4-35B-A3B-UD-IQ2_XXS-00002-of-00002.gguf', 11520258240L, '419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4')
  )
  $saved = 0L
  foreach ($part in $parts) {
    $name, $bytes, $expected = $part
    $state = 'UNVERIFIED'
    $stream = $null
    $hasher = $null
    try {
      $file = Get-Item -LiteralPath $name -Force -ErrorAction Stop
      if ($file -isnot [System.IO.FileInfo] -or ([int]$file.Attributes -band 0x441400)) {
        $state = 'SKIPPED'
      } else {
        $hasher = [System.Security.Cryptography.SHA256]::Create()
        $stream = [System.IO.File]::OpenRead($file.FullName)
        if ($stream.Length -ne $bytes) {
          $state = 'SIZE DIFFERENT'
        } elseif ([BitConverter]::ToString($hasher.ComputeHash($stream)).Replace('-', '') -eq $expected) {
          $state = 'MATCH'
          $saved += $bytes
        } else {
          $state = 'HASH DIFFERENT'
        }
      }
    } catch [System.Management.Automation.ItemNotFoundException] {
      $state = 'MISSING'
    } catch {
      $state = 'READ ERROR'
    } finally {
      if ($null -ne $hasher) { $hasher.Dispose() }
      if ($null -ne $stream) { $stream.Dispose() }
    }
    "$name  $state"
  }
  'Verified reusable bytes = ' + $saved
  'Decimal GB = ' + ($saved / 1000000000.0).ToString('F2', [cultureinfo]::InvariantCulture)
}
~~~

| Output | English | Русский |
| --- | --- | --- |
| MATCH | Keep this part for the exact revision below. | Эта часть подходит для указанной ниже версии. |
| MISSING | Check the folder and filename first. | Сначала проверьте папку и имя. |
| SIZE DIFFERENT / HASH DIFFERENT | Different version or incomplete file. Keep your working copy. | Другая версия или неполная загрузка. Сохраните рабочую копию. |
| SKIPPED / READ ERROR | No verdict. Check for a cloud placeholder, link or locked file. | Вывода нет. Проверьте, не ссылка ли это, не облачный ли файл, не занят ли он. |

**If only part 2 matches** you can reuse 11.52 GB and fetch part 1 (12.40 GB) from the pinned folder. Recheck both before loading. This saves up to 48.2% of a fresh manual transfer. A cache may already do this. Both parts still take 23.92 GB on disk.

**Если совпала только часть 2**, оставьте её и скачайте часть 1 (12,40 ГБ) из указанной версии. Проверьте обе ещё раз перед запуском. При ручной загрузке с нуля экономия составит до 48,2% трафика. Загрузчик с кешем может сделать это сам. На диске по-прежнему потребуется 23,92 ГБ.

[28 Dec · Target / Нужная версия](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/b068eeccbecff93347583944ec4d42bca763b8ce/UD-IQ2_XXS) · [9 Dec · Comparison / Для сравнения](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad/UD-IQ2_XXS)

This checks file identity only. We tested the checker on small fixtures. We did not run Qwen4 or measure its speed.  
Проверяется только совпадение файлов. Проверку испытали на небольших примерах. Модель не запускали, скорость не измеряли.

[AI First Wire · English](https://t.me/insiderintelligence1/155) · [На русском](https://t.me/masterbloggerai/147) · [YouTube](https://www.youtube.com/@AIFirstWire)

AI-assisted · Подготовлено с помощью ИИ
