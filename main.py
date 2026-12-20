import os

# One funny sentence: the backup plan when the Wi-Fi dies completely.
LINE = (
    "When the Wi-Fi dies, I print one page that just says 'buffering,' "
    "tape it to the TV, and wave my phone at the ceiling like a divining "
    "rod until the sulking router feels missed enough to return."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
