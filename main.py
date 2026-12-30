"""The keys file their notice from the bowl by the door."""

from pathlib import Path

LINE = (
    "Notice from the bowl by the door: after 214 mornings grabbed by "
    "my chipped blue fob and dropped in wet pockets, I am taking one "
    "unpaid day indoors; ask the spare under the mat, it has been waiting."
)
GATE = 200  # one sentence, as the brief demands


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
