import os

# Chosen from five candidates by rubric: specific scene (Googling the
# battery question itself), one twist (the search costs the last percent),
# plausible dying-phone voice, funny on first read, not a generic
# "tell my charger I love him" cliche. See README.md for all five.
LINE = "I'm at 3%, so I used my last strength to Google 'how long does 3% last': congratulations, now it's 2%."

def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
