from pathlib import Path

ENTRY = "Next trip, pack less: I carried your souvenirs and your secrets."

def main():
    out = Path("output")
    out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
