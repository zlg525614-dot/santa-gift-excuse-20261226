"""Santa gift-tag excuse, final wording: one judged line to disk."""

import os

GIFT_TAG_EXCUSE = "Look, I checked the list twice, not the gift tags."
SANTA_OUTPUT_FILE = "/output/entry.txt"


def deliver_santa_excuse() -> None:
    os.makedirs(os.path.dirname(SANTA_OUTPUT_FILE), exist_ok=True)
    with open(SANTA_OUTPUT_FILE, "w", encoding="utf-8") as santa_handle:
        santa_handle.write(GIFT_TAG_EXCUSE)


if __name__ == "__main__":
    deliver_santa_excuse()
