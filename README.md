# 视频二创（AI剪辑）一键上手包
这是一个可直接复制的项目骨架：从“找源→转写→挑点→写旁白→剪辑→发布”。
**用法**：
1. 在 01-source/URLS.txt 粘贴原视频链接并下载原视频（y2mate/savefrom/yt-dlp）。
2. 在 02-transcript 用 Opal/CapCut/Whisper 提取字幕，清洗后存到 05-edit/captions.srt。
3. 在 03-highlights 标注精彩片段（start_sec/end_sec/要点）。
4. 在 04-script 用 voiceover_prompt.md 生成旁白，存入 voiceover_zh.md。
5. 在 05-edit 按 edit_plan.md 执行（可用 cut_highlights.py 批量切片）。
6. 在 06-assets 设计封面，按 07-publish/metadata.md 发布。

高级：
- Descript/Opal 一键替换口误；ElevenLabs 合成旁白；CapCut 模板化字幕样式。
- FFmpeg 批量转码：`ffmpeg -i in.mp4 -c:v libx264 -crf 18 -preset medium -c:a aac out.mp4`


---

# 🇨🇳 中文使用说明

本项目为「视频二创（AI剪辑）」实操模板，包含完整流程与脚本：  
从「找素材」→「生成字幕」→「提取精华」→「AI 写旁白」→「自动剪辑」→「封面设计」→「发布」，一步到位。

## 文件夹说明
- `01-source/`：素材来源与版权提示（粘贴视频链接、下载、记录灵感）  
- `02-transcript/`：AI 转写字幕与清洗指南（Whisper、Opal、CapCut 均可）  
- `03-highlights/`：片段筛选表格（高光片段、文案金句、B-roll 提示）  
- `04-script/`：旁白写作提示词与输出文件（中文口语化脚本）  
- `05-edit/`：剪辑计划说明、字幕文件、自动切片脚本（cut_highlights.py）  
- `06-assets/`：封面设计与视觉规范（公众号横图 / 视频号竖图）  
- `07-publish/`：发布前检查清单（标题、简介、话题、版权说明）

## 使用方式（中文分步）
1️⃣ 下载视频：在 `01-source/URLS.txt` 粘贴原视频地址，使用 y2mate/savefrom 下载  
2️⃣ 提取字幕：用 Opal 或 CapCut 自动生成，清洗后保存为 `05-edit/captions.srt`  
3️⃣ 选片段：编辑 `03-highlights/highlights.csv`，记录精华时间与要点  
4️⃣ 写旁白：用 `04-script/voiceover_prompt.md` 的提示词生成旁白文案  
5️⃣ 剪视频：根据 `05-edit/edit_plan.md` 指引完成剪辑，可用脚本批量裁剪  
6️⃣ 封面与发布：设计封面，参考 `07-publish/metadata.md` 填写发布信息

## 小贴士
- 自动化增强：可结合 FFmpeg、MoviePy、Opal 批处理素材  
- 商业使用：务必标注原作者、引用出处，并保留再创作说明  
- 视频号标题建议：主标题 ≤14 字，副标题 ≤20 字  
- 封面比例：公众号横图 900×383，视频号竖图 1080×1920

## 项目理念
用 AI 提升个人表达力，让每个人都能做出有价值的“再创作”视频。  
一机在手，AI 加持，你就是内容团队。💪

---

# 🇺🇸 English Summary

This “AI Video Remix Template” gives you a ready-to-use workflow for creating short-form **remixed educational/commentary videos** using AI tools.

**Pipeline:** Find Source → Transcribe → Pick Highlights → Write Script → Edit → Export → Publish

Key Folders:
- `01-source`: Paste video URLs, note rights of use, capture ideas.
- `02-transcript`: Auto-transcribe via Opal, Whisper, or CapCut.
- `03-highlights`: Mark highlight clips and b-roll ideas.
- `04-script`: Generate short spoken scripts using AI prompts.
- `05-edit`: Step-by-step editing guide & automation script.
- `06-assets`: Cover image guidelines (WeChat / Shorts formats).
- `07-publish`: Metadata & checklist before publishing.

**Goal:** Empower individuals to use AI to express ideas visually, ethically, and efficiently.
