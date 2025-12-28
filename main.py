import re
from collections import Counter
from pathlib import Path

def clean_text(text: str) -> list[str]:
    text = text.lower()
    # Extract words (letters + apostrophes like "don't")
    words = re.findall(r"[a-z']+", text)
    return [w for w in words if w != "'"]

def analyze_text(text: str) -> dict:
    words = clean_text(text)
    total_words = len(words)
    unique_words = len(set(words))
    counts = Counter(words)
    top10 = counts.most_common(10)

    return {
        "total_words": total_words,
        "unique_words": unique_words,
        "top10": top10,
    }

def read_file(path_str: str) -> str:
    path = Path(path_str).expanduser()
    if not path.exists():
        raise FileNotFoundError("File does not exist.")
    if path.suffix.lower() != ".txt":
        raise ValueError("Only .txt files are allowed.")
    return path.read_text(encoding="utf-8", errors="ignore")

def main():
    print("📝 Word Counter\n")
    print("1) Analyze a .txt file")
    print("2) Paste text and analyze it\n")

    choice = input("Choose 1 or 2: ").strip()

    try:
        if choice == "1":
            file_path = input("Path to the .txt file: ").strip()
            text = read_file(file_path)
        elif choice == "2":
            print("\nPaste your text (finish with an empty line):")
            lines = []
            while True:
                line = input()
                if line == "":
                    break
                lines.append(line)
            text = "\n".join(lines)
        else:
            print("❌ Invalid choice.")
            return

        result = analyze_text(text)

        print("\n✅ Results")
        print(f"Total words:  {result['total_words']}")
        print(f"Unique words: {result['unique_words']}")
        print("\nTop 10 most common words:")
        for word, count in result["top10"]:
            print(f"- {word}: {count}")

    except Exception as e:
        print(f"\n⚠️ Error: {e}")

if __name__ == "__main__":
    main()
