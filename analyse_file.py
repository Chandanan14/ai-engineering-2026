
import json
import string
from collections import Counter
from pathlib import Path

supported_extensions = ('.txt', '.md')

folder_path = Path(input("Enter folder path: "))

all_reports = []

try:
    if folder_path.is_dir():
        print("Valid folder!")

        for item in folder_path.iterdir():

            if item.is_file() and item.suffix.lower() in supported_extensions:

                try:
                    with open(item, "r", encoding="utf-8") as file:
                        content = file.read()

                    words = content.split()
                    num_words = len(words)

                    clean_words = [
                        word.strip(string.punctuation).lower()
                        for word in words
                        if word.strip(string.punctuation)
                    ]

                    word_counts = Counter(clean_words)
                    top_words = word_counts.most_common(10)

                    data = {
                        "filename": item.name,
                        "word_count": num_words,
                        "top_keywords": [
                            {"word": word, "count": count}
                            for word, count in top_words
                        ]
                    }

                    all_reports.append(data)

                    print(f"Analysed: {item.name}")

                except (UnicodeDecodeError, PermissionError, OSError) as error:
                    print(f"Could not read {item.name}: {error}")

        if all_reports:
            with open("output.json", "w", encoding="utf-8") as json_file:
                json.dump(all_reports, json_file, indent=4)

            print("\nAnalysis completed!")
            print(f"Total files analysed: {len(all_reports)}")
            print("Report saved to output.json")

        else:
            print("No supported files found in this folder.")

    else:
        print("Folder not found or invalid path!")

except (PermissionError, OSError) as error:
    print(f"Could not access folder: {error}")
