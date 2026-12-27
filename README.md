# Takeout Check

**Did your Google Photos export unpack completely?** Compare the original ZIP indexes with your extracted media by relative path and byte size. Check which items have an identifiable capture date in a matching JSON file. Use either check without installing anything.

**[Download Takeout-Check.html](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)** · [Inspect the complete source](./Takeout-Check.html) · [Report a result](https://github.com/david99inlinz-ai/takeout-check/issues/new)

Free beta · English and Simplified Chinese · Independent of Google

## Start with the built-in example

1. Download the HTML file. If your browser shows source code, use **Download raw file** on the GitHub file page. Open the saved file in a recent desktop browser. You can disconnect from the internet first.
2. Click **Try sample data**. The fictional example has 7 extracted media files, 1 missing path, 1 size difference and 2 dates to review. The date count can overlap with the archive comparison.
3. For your own export, choose the original extracted **Google Photos** folder, with its album subfolders and JSON files. Check the fresh extraction before renaming or reorganizing anything.
4. Select all independent Takeout ZIP files together and click **Run check**. Leave this optional input empty for a dates-only check.
5. Filter the table to investigate a category. **Save local CSV** exports the entire list. Keep the CSV private.

## How to interpret the result

| Finding | What to check |
| --- | --- |
| Missing path | Check the folder level, spelling and extraction errors. A renamed or moved file can appear missing. |
| Size mismatch | Compare a fresh extraction in a separate folder. Keep the original archive. |
| Repeated path | Several entries map to one relative path. Inspect manually before taking any action. |
| Original’s date? | An edited copy may have a date in the original photo's JSON. Treat this as a hint. |
| No matching JSON | The image may still contain EXIF data. The tool only checks the accompanying JSON. |

The tool never changes originals. It does not repair or extract files, verify checksums, inspect EXIF, or prove a backup is safe to delete. It reads the selected filenames, file sizes, ZIP directory records and JSON files up to 2 MiB each. No telemetry, uploads, dependencies or network calls. A browser may use the word “upload” when confirming directory selection.

**Limits.** Use unpacked folders with their original structure. For comparison, choose standalone unencrypted ZIP or ZIP64 archives with ASCII or UTF-8 filenames. Each index is limited to 128 MiB and 500,000 entries, with up to 500,000 media entries across the ZIP selection. Hardware and browser memory may impose lower limits. Unsupported formats are outside the comparison. Dates are displayed in UTC. Filename matching is case-sensitive. Edited-name detection covers some common suffixes only.

## Did it help?

An optional [GitHub issue](https://github.com/david99inlinz-ai/takeout-check/issues/new) with the **counts-only summary** and whether it identified a real discrepancy would help us improve the checker. Please don't post photos, filenames, full paths, ZIPs, JSON files, screenshots of your library or the CSV. GitHub issues are public.

## 简体中文

[下载单文件试用版](https://github.com/david99inlinz-ai/takeout-check/raw/refs/heads/main/Takeout-Check.html)，保存后用桌面浏览器打开，可断网使用。先点“查看示例”，再选择保留了原始结构的 Google 相册解压目录。可多选原始 ZIP，比对文件路径和大小。如果只选择文件夹，就只检查日期记录。

工具只读，不上传照片，不修复文件。路径缺失也可能由重命名或目录层级不同造成。日期待核不等于原始照片没有时间信息。即使全部匹配也请保留原始压缩包和备份。反馈时只分享不含文件名的统计摘要，不要公开照片、路径或 CSV。
