"""One original line about deploying code on a Friday."""

import os

LINE = (
    "Deploying Friday at 4:59pm is leaving prod home alone: "
    "'Be good \u2014 the on-call babysitter has my number and the rollback key.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
