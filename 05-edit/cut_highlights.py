
# 简易高亮裁切脚本：读取 03-highlights/highlights.csv 并导出片段
# 需要: pip install moviepy pandas
# 用法:
#   python cut_highlights.py input.mp4 out_dir
import sys, os, pandas as pd
from moviepy.editor import VideoFileClip

def main():
    if len(sys.argv) < 3:
        print("Usage: python cut_highlights.py input.mp4 out_dir")
        return
    src = sys.argv[1]
    out_dir = sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    df = pd.read_csv(os.path.join(os.path.dirname(__file__), "../03-highlights/highlights.csv"))
    clip = VideoFileClip(src)
    for i, row in df.iterrows():
        start = float(row['start_sec'])
        end   = float(row['end_sec'])
        sub = clip.subclip(start, end)
        fn = os.path.join(out_dir, f"cut_{i+1:02d}_{int(start)}-{int(end)}.mp4")
        sub.write_videofile(fn, codec="libx264", audio_codec="aac")
    clip.close()

if __name__ == "__main__":
    main()
