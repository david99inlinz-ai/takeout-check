# Takeout Check for Google Photos

**[Open the checker](https://takeout-check.oaken-thyme-8003.chatgpt.site/Takeout-Check.html)** · [Getting started](https://takeout-check.oaken-thyme-8003.chatgpt.site/) · [中文使用指南](https://takeout-check.oaken-thyme-8003.chatgpt.site/zh) · [Deutsch](https://takeout-check.oaken-thyme-8003.chatgpt.site/de)

**Did your Google Photos export unpack completely?** Compare the original ZIP indexes with your extracted media by relative path and byte size. Check which items have an identifiable capture date in a matching JSON file. For same-size changes, opt in to a local CRC-32 comparison. No installation needed.

**[Download Takeout-Check.html](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)** · [Inspect the complete source](./Takeout-Check.html) · [Report a result](https://github.com/david99inlinz-ai/takeout-check/issues/new)

Free beta 0.3 · English, Deutsch, 简体中文 · Independent of Google

## Start with the built-in example

1. Download the HTML file. If your browser shows source code, use **Download raw file** on the GitHub file page. Open the saved file in a recent desktop browser. You can disconnect from the internet first.
2. Click **Try sample data**. The fictional example has 7 extracted media files, 1 missing path, 1 size difference and 2 dates to review. The date count can overlap with the archive comparison.
3. For your own export, choose the original extracted **Google Photos** folder, with its album subfolders and JSON files. Check the fresh extraction before renaming or reorganizing anything.
4. Select all independent Takeout ZIP files together and click **Run check**. To compare extracted media against the checksums in the ZIP directory, tick **Check file contents (CRC-32)** first. Large libraries can take longer. Leave this optional input empty for a dates-only check.
5. Filter the table to investigate a category. **Save local CSV** exports the entire list. Keep the CSV private.

## How to interpret the result

| Finding | What to check |
| --- | --- |
| Missing path | Check the folder level, spelling and extraction errors. A renamed or moved file can appear missing. |
| Size mismatch | Compare a fresh extraction in a separate folder. Keep the original archive. |
| Checksum differs | The extracted bytes disagree with the ZIP record despite a size match. Extract a new copy separately, then compare. |
| Repeated path | Several entries map to one relative path. Inspect manually before taking any action. |
| Original’s date? | An edited copy may have a date in the original photo's JSON. Treat this as a hint. |
| No matching JSON | The image may still contain EXIF data. The tool only checks the accompanying JSON. |

The tool never changes originals. It does not repair or extract files, check the contents of the archive itself, inspect EXIF, or prove a backup is safe to delete. It reads the selected filenames, file sizes, ZIP directory records and JSON files up to 2 MiB each. Only with CRC-32 selected does it also read extracted media bytes for unique path and size matches. A matching CRC cannot certify file integrity or playback. The CSV column `crc32` is blank for unchecked items. No telemetry, uploads, dependencies or automatic network requests during checks. The optional feedback button opens a GitHub draft only after you choose it. A browser may use the word “upload” when confirming directory selection.

**Limits.** Use unpacked folders with their original structure. For comparison, choose standalone unencrypted ZIP or ZIP64 archives with ASCII or UTF-8 filenames. Each index is limited to 128 MiB and 500,000 entries, with up to 500,000 media entries across the ZIP selection. Hardware and browser memory may impose lower limits. Unsupported formats are outside the comparison. Dates are displayed in UTC. Filename matching is case-sensitive. Edited-name detection covers some common suffixes only.

## Migration guides

- [Are photos missing after unpacking Google Takeout?](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-missing-photos.html) · [Google 相册解压后少了照片，怎么查？](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-missing-photos-zh.html)
- [Why do Google Photos dates look wrong after export?](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-wrong-dates-json.html) · [Google 相册导出后日期乱了，怎么核对 JSON？](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-wrong-dates-json-zh.html)
- [Moving Google Photos to a NAS or Apple Photos](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-to-nas-checklist.html) · [迁入群晖 NAS 或 Apple 照片前，先做一次小样本迁移](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-to-nas-checklist-zh.html)

## Did it help?

After checking your own files, select **Did the check help?** above the file list. Choose a result and preview the draft locally. Counts are off by default. Opening a draft passes the preview to GitHub in a URL that can appear in browser history. Signing in and submitting will make your username and feedback public. The price question is a voluntary survey. Nothing is for sale.

Alternatively, [report a problem](https://github.com/david99inlinz-ai/takeout-check/issues/new) with just the observed outcome. Please keep personal photos, paths, CSVs, JSON, screenshots and ZIPs private.

## 简体中文

[下载单文件试用版](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)，保存后用桌面浏览器打开，可断网使用。先点“查看示例”，再选择保留了原始结构的 Google 相册解压目录。可多选原始 ZIP，比对文件路径和大小。默认不读取解压后的媒体内容。勾选内容校验后，会在本机读取路径唯一且大小相符的媒体，和 ZIP 目录里的 CRC-32 比对。它不能证明文件可播放或原始压缩包完好。如果只选择文件夹，就只检查日期记录。

工具只读，不上传照片，不修复文件。路径缺失也可能由重命名或目录层级不同造成。日期待核不等于原始照片没有时间信息。即使全部匹配也请保留原始压缩包和备份。在结果页或读取失败时，可自愿填写反馈，默认不携带统计数字。打开草稿会通过链接把预览文字传给 GitHub，提交后账号与反馈公开。请勿发送照片、文件名、路径、截图或 CSV。价格问题只作调研，不收费。


## Deutsch

[Prüftool öffnen](https://takeout-check.oaken-thyme-8003.chatgpt.site/Takeout-Check#de) · [Anleitungen auf Deutsch](https://takeout-check.oaken-thyme-8003.chatgpt.site/de#guides) · [HTML-Datei herunterladen](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)

Öffne die heruntergeladene Datei in einem Desktop-Browser. Oben rechts kannst du **Deutsch** wählen. Probiere zuerst „Beispiel ansehen“ aus. Für deine eigenen Dateien wählst du den entpackten Ordner „Google Fotos“ mit allen Alben und JSON-Dateien. Ohne ZIPs prüfst du nur die Aufnahmedaten aus den JSON-Dateien. Die Zeiten werden in UTC angezeigt. Fehlt ein Eintrag, kann das Foto selbst trotzdem ein Datum enthalten.

Wähle alle ZIP-Dateien desselben Exports zusammen aus und klicke auf „Prüfung starten“. Das Tool vergleicht Pfade und Dateigrößen. Um auch Abweichungen bei gleich großen Dateien zu finden, aktiviere „Dateiinhalte prüfen (CRC-32)“. Dabei liest der Browser passende entpackte Dateien lokal und vergleicht ihre Prüfsummen mit dem ZIP-Verzeichnis. Prüfe auffällige Pfade auf Umbenennungen und teste die Wiedergabe. Behalte deine Original-ZIPs und eine separate Sicherung.

Deine Dateien bleiben auf deinem Gerät und werden nicht verändert. Die CSV-Datei enthält private Pfade und verwendet sprachunabhängig dieselben englischen Spaltennamen und Statuscodes. Teile sie nicht. Feedback ist freiwillig. Erst beim Öffnen des Entwurfs auf GitHub wird der Vorschautext übermittelt. Wenn du ihn absendest, werden dein GitHub-Name und dein Feedback öffentlich. Bitte keine Dateien, Pfade oder Screenshots beifügen. Die Preisfrage ist eine unverbindliche Umfrage.
