import os

LINE = "3:11 a.m. I sat on your alarm clock, watched you snooze it, bit your left earlobe. Snooze this."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
