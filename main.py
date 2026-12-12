"""Write the Wi-Fi excuse one-liner to /output/entry.txt (make.fun entry)."""

import os

LINE = (
    "I didn't drop you for fun: those lights aren't blinking 'connected'"
    "—they're blinking 'send help,' and you keep calling it a signal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
