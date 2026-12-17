import os

ENTRY = (
    "Five minutes after buying the exact top, I'm a long-term investor "
    "now, so naturally I'll spend three years checking the chart every "
    "nine seconds."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
