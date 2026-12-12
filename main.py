import os

LINE = (
    "By Dec 2027, AI agents will probably hold bitcoin more than spend it: "
    "under 1 in 20 agent-to-agent payments will settle in BTC rather than "
    "stablecoins — volatile money makes a bad petty-cash drawer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
