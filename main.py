import os

LINE = (
    "Restart required: ready since Tuesday, we waited for your boss on Zoom, "
    "47 unsaved tabs, and you mid-password. This '5-minute' update takes 47. "
    "[Now] [Also now, in 10 minutes]"
)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
