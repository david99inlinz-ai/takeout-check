# Takeout Check · Google Photos ZIP and JSON checker

**Did everything unpack from Google Takeout?** Compare the extracted folder with the original ZIPs before importing into a NAS, Immich or Apple Photos. Check the capture dates in matching JSON files. Runs locally in your browser, with no uploads, installation or sign-up.

[Open Takeout Check](https://takeout-check.oaken-thyme-8003.chatgpt.site/) · [Deutsch](https://takeout-check.oaken-thyme-8003.chatgpt.site/de) · [简体中文](https://takeout-check.oaken-thyme-8003.chatgpt.site/zh)

## What can you check?

| What you have | Where to start |
| --- | --- |
| Original Google Takeout ZIPs and their extracted Google Photos folder | [Look for files missed during extraction](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-missing-photos). Compare album paths and uncompressed sizes. Optional CRC-32 can flag changes even when sizes match. |
| An extracted folder with photos and JSON sidecars | [Check a numbered filename or an edited copy](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-json-sidecar-matching). See six tested examples, including two competing dates. |
| All photos present, but dates look wrong | [Swap two JSON dates in the interactive example](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-photo-date-mismatch). See why a matching media checksum can miss both mistakes. |
| Fewer photos in Immich after a Google Photos import | [Trace one missing photo through the ZIP and folder](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-immich-import-missing-files). Check the import log separately. This tool never connects to Immich. |

If you only have ZIPs, unpack a copy first. Keep the originals. Takeout Check cannot recover deleted cloud photos, remove duplicates, write EXIF or import files.

**Try the built-in example without selecting any personal files.**

| Open the checker | Choose | Look for |
| --- | --- | --- |
| [English](https://takeout-check.oaken-thyme-8003.chatgpt.site/Takeout-Check#en) | **Try sample data** | 1 missing file, 1 size difference, 2 dates to review |
| [Deutsch](https://takeout-check.oaken-thyme-8003.chatgpt.site/Takeout-Check#de) | **Beispiel ansehen** | 1 fehlende Datei, 1 Größenabweichung, 2 Aufnahmedaten zum Prüfen |
| [简体中文](https://takeout-check.oaken-thyme-8003.chatgpt.site/Takeout-Check#zh) | **查看示例** | 1 个文件缺失，1 个大小不符，2 个日期待核 |

**[Download the offline HTML](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)** · [Inspect the source](./Takeout-Check.html) · [English guide](https://takeout-check.oaken-thyme-8003.chatgpt.site/) · [Deutsche Anleitung](https://takeout-check.oaken-thyme-8003.chatgpt.site/de) · [中文指南](https://takeout-check.oaken-thyme-8003.chatgpt.site/zh)

Free beta 0.3 · Independent of Google

## What a mismatch looks like

These four rows come from the **fictional example**. The checker found seven extracted media files and eight media entries in the ZIP.

| Example file | Finding | What you can do on a real export |
| --- | --- | --- |
| `Canoe.mov` | In the ZIP, missing from the folder | Check the album path. Extract just that item into a separate empty folder. |
| `Kayak.mp4` | Size differs | Compare the file against its **uncompressed** size in the ZIP. Keep both copies until you know why. |
| `April-edited.jpg` | Possible date from the original | Check that the edit really belongs to `April.jpg` before relying on that date. |
| `Clouds.png` | No matching JSON | Check the date in your photo viewer. An image can still have embedded metadata. |

## Check your own export

1. Open the checker in a recent desktop browser, or open the downloaded HTML offline. If GitHub shows source code, use **Download raw file** on the file page.
2. Choose the untouched **Google Photos** folder with its album subfolders and JSON files. Leave out the ZIPs for a dates-only check.
3. To check for missing files, select **all independent ZIPs from the same export** and click **Run check**. To catch some changes that leave the file size unchanged, enable **Check file contents (CRC-32)** first.
4. Filter the results and verify one flagged file by hand. **Save local CSV** exports the entire list. Keep it private.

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

### Can both photos pass CRC-32 and still have the wrong dates?

Yes. Two exports can contain different photos at the same path. In our synthetic example both JPEGs are 430 bytes. We swapped only their JSON files and checked each extracted photo against its own original ZIP. Both media checks passed. Both dates were readable. **Neither date belonged to the right photo.**

[Swap the two dates in your browser](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-photo-date-mismatch) or [download the sample ZIP](https://takeout-check.oaken-thyme-8003.chatgpt.site/takeout-date-pairs.zip). No personal photos needed.

| Source check, in either ZIP order | Original pairs | JSON files swapped |
| --- | --- | --- |
| Original JPEGs present | 2/2 | 2/2 |
| Media CRC-32 matches, checked separately | 2/2 | 2/2 |
| Photo and UTC time match the known reference | 2/2 | 0/2 |

**On your own export**, keep each series in a separate folder. Check one against its own ZIP. Compare a photo you can date independently with the UTC time the checker displays. Selecting both sample ZIPs together flags a repeated path and skips CRC-32 for that path. Takeout Check 0.3 cannot tell whether a readable JSON date belongs to the photo.

**To reproduce the comparison**, run `python examples/date_pairs.py new-test-folder` from this repository with Python 3.9+ and a destination that does not exist. The [standalone example](examples/date_pairs.py) creates four small ZIPs and an `expected.json` file. It checks each JPEG’s SHA-256 and UTC capture time in both orders. That independent reference is what lets the example detect a swap.

Thanks to [fengmang06-boop](https://github.com/simulot/immich-go/issues/1473#issuecomment-8210464934) for making this test reproducible. We used our own synthetic images and tested the source files only. We did not run the importer.

### Why does CRC-32 match when I see “No matching JSON”?

A photo and its JSON can be in different Google Takeout ZIPs. Takeout Check compares the photo with the ZIP record but looks for dates in the **extracted folder**. In our test, extracting the two files to separate folders gave “CRC-32 matches” and “No matching JSON” for the same photo.

Check the same album path in the other ZIPs from that export. Copy just the photo and its matching JSON into one empty folder, keep both names unchanged and check that folder without ZIPs. In our test the date appeared.

### Why does a numbered photo show “No matching JSON”?

The two `(1)` suffixes can be misleading. In a test album with `Lake.jpg`, `Lake(1).jpg` and one `Lake.jpg.supplemental-metadata(1).json`, we kept the filenames and timestamp fixed. Changing only the JSON `title` changed which photo got the date in Takeout Check 0.3.

| JSON `title` | Photo with a date | Photo with no matching JSON |
| --- | --- | --- |
| `Lake.jpg` | `Lake.jpg` | `Lake(1).jpg` |
| `Lake(1).jpg` | `Lake(1).jpg` | `Lake.jpg` |

Before importing into Immich or a NAS, open the JSON locally and compare `title` with both names. Convert `photoTakenTime.timestamp` from Unix seconds to UTC and compare it with a known capture time in the same time zone. If you can’t tell which photo it belongs to, keep the files together and leave their names unchanged. Importers may pair them differently.

## Google Takeout troubleshooting guides

- [Missing files after an Immich import](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-immich-import-missing-files) · [Immich 导入后照片变少](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-immich-import-missing-files-zh) · [Fehlende Bilder nach dem Immich-Import](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-immich-import-missing-files-de)
- [Match Google Takeout JSON sidecars and numbered copies](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-json-sidecar-matching) · [照片与 JSON 文件名配对实测](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-json-sidecar-matching-zh) · [JSON-Dateien und nummerierte Kopien zuordnen](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-json-sidecar-matching-de)
- [Resolve filename conflicts across multiple ZIPs](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-multiple-zip-files) · [多个 ZIP 解压提示重名](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-multiple-zip-files-zh) · [Gleiche Dateinamen in mehreren ZIPs](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-multiple-zip-files-de)
- [Are photos missing after unpacking Google Takeout?](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-missing-photos) · [Google 相册解压后少了照片，怎么查？](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-missing-photos-zh) · [Fehlende Fotos finden](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-missing-photos-de)
- [Why do Google Photos dates look wrong after export?](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-wrong-dates-json) · [Google 相册导出后日期乱了，怎么核对 JSON？](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-wrong-dates-json-zh) · [Aufnahmedatum prüfen](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-wrong-dates-json-de)
- [Moving Google Photos to a NAS or Apple Photos](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-to-nas-checklist) · [迁入群晖 NAS 或 Apple 照片前，先做一次小样本迁移](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-to-nas-checklist-zh) · [Umzug auf NAS oder zu Apple Fotos](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-to-nas-checklist-de)

## Did it help?

Did a manual spot check agree with the result? Knowing whether you tried your own export or just the sample helps us interpret your feedback. You can write in English, German or Chinese. Please keep identifying details private.

After checking your own files, select **Did the check help?** above the file list. Choose a result and preview the draft locally. Counts are off by default. Opening a draft passes the preview to GitHub in a URL that can appear in browser history. Signing in and submitting will make your username and feedback public. The price question is a voluntary survey. Nothing is for sale.

Alternatively, [report a problem](https://github.com/david99inlinz-ai/takeout-check/issues/new) with just the observed outcome. Please keep personal photos, paths, CSVs, JSON, screenshots and ZIPs private.

## 简体中文

[照片都在，为什么日期错了？](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-photo-date-mismatch-zh) 交换两份示例 JSON，看看为什么两张照片都能通过 CRC-32，拍摄时间却都配错了。无需上传自己的照片。

[Google 相册导出检查](https://takeout-check.oaken-thyme-8003.chatgpt.site/zh) · [排查 Immich 导入遗漏](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-immich-import-missing-files-zh) · [照片和 JSON 配对示例](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-json-sidecar-matching-zh)

[下载单文件试用版](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)，保存后用桌面浏览器打开，可断网使用。先点“查看示例”，再选择保留了原始结构的 Google 相册解压目录。可多选原始 ZIP，比对文件路径和大小。默认不读取解压后的媒体内容。勾选内容校验后，会在本机读取路径唯一且大小相符的媒体，和 ZIP 目录里的 CRC-32 比对。它不能证明文件可播放或原始压缩包完好。如果只选择文件夹，就只检查日期记录。

**为什么显示“内容校验一致”，却“未匹配到 JSON”？**

同一次 Google Takeout 导出的照片和 JSON 可能分在两个 ZIP 里。CRC-32 校验的是照片，工具只在解压目录里找配套的 JSON。实测把两份文件分开解压，就会同时看到这两个结果。

在同批其他 ZIP 的相同相册路径下找找。把这张照片和对应的 JSON 各复制一份到同一个空文件夹，保留原名，只选该文件夹复查。测试样本这时就显示了拍摄日期。

**明明有同编号的 JSON，为什么还显示“未匹配到 JSON”？**

我们在同一测试相册放了两张照片 `Lake.jpg`、`Lake(1).jpg` 和一份 `Lake.jpg.supplemental-metadata(1).json`。文件名和时间戳都不变。JSON 里的 `title` 是 `Lake.jpg` 时，Takeout Check 0.3 只给第一张显示日期。测试中仅把 `title` 换成 `Lake(1).jpg`，日期就只出现在第二张。

导入 Immich 或 NAS 前，先在本机查看 `title`，再把 `photoTakenTime.timestamp`（Unix 秒数）和相机记录的拍摄时间都换算成 UTC 后对照。仅凭编号无法确认归属。拿不准时保留原目录和文件名，导入程序的配对规则可能不同。

工具只读，不上传照片，不修复文件。路径缺失也可能由重命名或目录层级不同造成。日期待核不等于原始照片没有时间信息。即使全部匹配也请保留原始压缩包和备份。在结果页或读取失败时，可自愿填写反馈，默认不携带统计数字。打开草稿会通过链接把预览文字传给 GitHub，提交后账号与反馈公开。请勿发送照片、文件名、路径、截图或 CSV。价格问题只作调研，不收费。


## Deutsch

[Beide Fotos sind da. Warum stimmt das Datum nicht?](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-photo-date-mismatch-de) Tausche zwei JSON-Dateien im Beispiel und prüfe, warum beide Fotos trotz passender CRC-32 das falsche Datum haben können. Eigene Fotos brauchst du dafür nicht.

[Google Takeout vor dem Immich-Import prüfen](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-photos-immich-import-missing-files-de) · [Fotos und JSON-Dateien zuordnen](https://takeout-check.oaken-thyme-8003.chatgpt.site/google-takeout-json-sidecar-matching-de)

[Prüftool öffnen](https://takeout-check.oaken-thyme-8003.chatgpt.site/Takeout-Check#de) · [Anleitungen auf Deutsch](https://takeout-check.oaken-thyme-8003.chatgpt.site/de#guides) · [HTML-Datei herunterladen](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)

Öffne die heruntergeladene Datei in einem Desktop-Browser. Oben rechts kannst du **Deutsch** wählen. Probiere zuerst „Beispiel ansehen“ aus. Für deine eigenen Dateien wählst du den entpackten Ordner „Google Fotos“ mit allen Alben und JSON-Dateien. Ohne ZIPs prüfst du nur die Aufnahmedaten aus den JSON-Dateien. Die Zeiten werden in UTC angezeigt. Fehlt ein Eintrag, kann das Foto selbst trotzdem ein Datum enthalten.

Wähle alle ZIP-Dateien desselben Exports zusammen aus und klicke auf „Prüfung starten“. Das Tool vergleicht Pfade und Dateigrößen. Um auch Abweichungen bei gleich großen Dateien zu finden, aktiviere „Dateiinhalte prüfen (CRC-32)“. Dabei liest der Browser passende entpackte Dateien lokal und vergleicht ihre Prüfsummen mit dem ZIP-Verzeichnis. Prüfe auffällige Pfade auf Umbenennungen und teste die Wiedergabe. Behalte deine Original-ZIPs und eine separate Sicherung.

**Warum stimmt die Prüfsumme, obwohl „Keine passende JSON-Datei“ erscheint?**

Foto und JSON-Datei können in verschiedenen ZIPs desselben Google-Takeout-Exports liegen. Die CRC-32-Prüfung gilt für das Foto. Das Aufnahmedatum sucht das Tool im entpackten Ordner. In unserem Test lagen die beiden Dateien nach dem Entpacken in getrennten Ordnern. Die Prüfsumme stimmte, aber das Datum fehlte.

Suche in den übrigen ZIPs unter demselben Albumpfad. Kopiere das Foto und die passende JSON-Datei mit ihren ursprünglichen Namen zusammen in einen leeren Ordner. Prüfe nur diesen Ordner ohne ZIPs. In unserem Test erschien dann das Aufnahmedatum.

**Warum erscheint trotz gleicher Nummer „Keine passende JSON-Datei“?**

In unserem Testalbum lagen `Lake.jpg`, `Lake(1).jpg` und eine einzige Datei namens `Lake.jpg.supplemental-metadata(1).json`. Bei `title` = `Lake.jpg` zeigte Takeout Check 0.3 nur für das erste Foto ein Datum an. Mit `title` = `Lake(1).jpg` erhielt nur das zweite Foto ein Datum. Dateinamen und Zeitstempel blieben gleich.

Prüfe vor dem Import in Immich oder auf ein NAS das Feld `title` und vergleiche `photoTakenTime.timestamp` (Unixzeit in Sekunden) mit einer bekannten Aufnahmezeit. Rechne beide Zeiten in UTC um. Berücksichtige dabei die Zeitzone der Kamera. Bleibt die Zuordnung unklar, lass Namen und Ordner unverändert. Das Importprogramm kann andere Regeln verwenden.

Deine Dateien bleiben auf deinem Gerät und werden nicht verändert. Die CSV-Datei enthält private Pfade und verwendet sprachunabhängig dieselben englischen Spaltennamen und Statuscodes. Teile sie nicht. Feedback ist freiwillig. Erst beim Öffnen des Entwurfs auf GitHub wird der Vorschautext übermittelt. Wenn du ihn absendest, werden dein GitHub-Name und dein Feedback öffentlich. Bitte keine Dateien, Pfade oder Screenshots beifügen. Die Preisfrage ist eine unverbindliche Umfrage.
