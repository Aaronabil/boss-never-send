"""One line to your boss you'd never send: pick the sharpest unsent draft."""

import os

# Scoring notes (wit / voice / twist, each out of 5):
# 0: wit 3, voice 3, twist 2 - calendar complaint, a bit familiar.
# 1: wit 4, voice 4, twist 3 - reply-all jab lands, ending is flat.
# 2: wit 5, voice 5, twist 5 - winner: stolen credit flips into a 2 a.m. page, so the theft comes with the on-call cost attached.
# 3: wit 3, voice 4, twist 3 - meeting joke, no real sting.
# 4: wit 4, voice 3, twist 4 - promotion line, voice less personal.
CANDIDATES = [
    "Thanks for the 6 p.m. 'quick sync' that could have been the email you ignored at noon.",
    "I loved your reply-all correction; bold move from someone who still calls the cloud 'the internet box'.",
    "Congrats on presenting my fix in the all-hands; next time steal the bug too, it was also mine and it pages at 2 a.m.",
    "Your open-door policy is great, shame the door is only open when you need someone to blame in the meeting.",
    "Congrats on the promotion you earned by forwarding my work upward and my mistakes downward.",
]

BEST_INDEX = 2


def main():
    line = CANDIDATES[BEST_INDEX]
    assert "\n" not in line
    assert len(line) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
