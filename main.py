import os

ENTRY = "LateMate crafts boss-ready excuses like 'My GPS routed me through yesterday — traffic was lighter there' in one tap. Download free, arrive fashionably late."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
