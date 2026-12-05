"""One Line, No Mercy: Roast Your Wi-Fi — writes a single constant roast line."""

import os

ENTRY = "My Wi-Fi says 'Connected, no internet' like it's a relationship status: technically together, emotionally unavailable."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
