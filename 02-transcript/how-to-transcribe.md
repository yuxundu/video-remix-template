# 字幕生成与清洗（Whisper / Opal / CapCut / Descript）
1）获取字幕：
   - 桌面工具：Opal AI、CapCut、Descript、ElevenLabs（转写）均可一键提取。
   - 命令行（Whisper小白可跳过）：
     ```bash
     # 安装（一次）
     pip install -U openai-whisper ffmpeg-python

     # 转写示例
     whisper input.mp4 --model small --language en --task transcribe --output_format srt
     ```
2）清洗：修正专有名词、合并短句、删除口头语。
3）另存：放到 05-edit/captions.srt，并确保起止时间对齐。
