import os

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: buybacks shrink their "
    "float, while miners mint 450 new Bitcoin a day, so the 'scarce' "
    "asset is the one whose supply grows."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    for folder in targets:
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
