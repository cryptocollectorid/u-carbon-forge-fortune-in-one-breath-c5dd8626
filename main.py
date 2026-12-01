"""Fortune in One Breath.

Writes one line of fortune-cookie wisdom for a human living in
2026 to /output/entry.txt. Gate: UTF-8 text, 1-80 characters, not
only whitespace, a single line, no title, no explanation.

The fortune speaks to a life of screens, speed and uncertainty:
the feed can wait, but life cannot — look up, and mean it.
Revised: "feed" names the 2026 habit precisely, where "screen"
only named the device.
"""

import os

LINE = "The feed will wait; your life won't — look up once today, and mean it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
