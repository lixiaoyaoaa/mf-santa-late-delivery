import os

LINE = (
    "Sorry I'm late: Blitzen ate the map, and Dasher swore your roof was "
    "'the one with the inflatable Santa' \u2014 which is all of them."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
