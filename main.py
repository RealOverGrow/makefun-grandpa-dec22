# Grandpa counted 23 days of silence, then changed the Wi-Fi password
# and hid the router where only a man with a sock drawer would look.
import os

LINE = (
    "Mia, this is Grandpa. You have not called in 23 days, so I changed "
    "the Wi-Fi password to CALLYOURGRANDPA and hid the router in my "
    "sock drawer."
)


def main():
    # Gate: one short line, at most 200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
