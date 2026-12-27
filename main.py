import os

LINE = (
    "I'm not judging the 2 a.m. cheese. I'm judging that you ate it "
    "standing up, door open, so I had to watch."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
