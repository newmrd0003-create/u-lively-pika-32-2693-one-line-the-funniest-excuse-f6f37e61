import os

ENTRY = "Sorry I'm late — my alarm clock unionized overnight, demanded weekends off, and negotiations only just ended."

def main():
    line = ENTRY.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)

if __name__ == "__main__":
    main()
