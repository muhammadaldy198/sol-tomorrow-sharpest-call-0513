"""SOL Tomorrow: The Sharpest Call Wins - one short price call."""

import os

CALL = (
    "Tomorrow SOL sweeps $59.40 then closes at $63.10, a final liquidation "
    "grab under the $60.30 low before short-covering takes over. "
    "A four-hour close below $59.40 invalidates the sweep-and-reclaim."
)


# Gate: the call stays within 1-300 characters and two sentences.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    main()
