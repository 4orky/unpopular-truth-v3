# A one-line unpopular truth, picked by scoring, for make.fun.
#
# The brief asks for one sentence only: brutally honest, slightly
# unpopular, about ordinary life, work, or the internet — a line
# people nod at before they admit they agree with it. A judge
# model compares entries two at a time on honesty, on recognition,
# on the thing left unsaid, on tightness, and on freshness. This
# program marks a dozen hand-written lines on those five tests,
# in that order, and ships the strongest.
#
# The winning line got a genuine second pass. Its draft ended
# "they want their opinion said back to them in your words"; the
# tightening below swaps that tail for "they want to hear their
# own opinion in your voice". Only the tightened line is scored
# when it beats its draft; the draft stays on file as the record
# of what the revision changed.

from hashlib import sha256 as _fingerprint
from os import getenv as _env
from os import makedirs as _makedirs
from os import path as _path
from sys import stderr as _err


WEIGHTS = (5, 4, 3, 2, 1)
CRITERIA = ("honesty", "recognition", "unsaid", "tightness", "freshness")

# Phrases the field has already worn thin. A line leaning on one
# of these pays two freshness points for each one it carries.
WORN_OUT = (
    "hustle culture",
    "touch grass",
    "in this economy",
    "nobody is coming to save you",
    "we are all in this together",
)  # end of the worn-out list

# A dozen fresh lines. Each carries a 0-5 mark per test, in the
# judge's reading order.
CONTESTANTS = [
    {"line": "Nobody is jealous of how busy you look; they are just relieved the mess belongs to you.", "marks": (5, 4, 4, 4, 3)},
    {"line": "People never remember the clever thing you said in the meeting; they remember the moment you made them feel dumb.", "marks": (4, 5, 4, 4, 3)},
    {"line": "You are not scrolling because you have nothing to do; you are scrolling because doing the thing would mean admitting how stuck you are.", "marks": (5, 5, 5, 3, 3)},
    {"line": "Everyone begs for honest feedback until the feedback is about them.", "marks": (5, 5, 4, 5, 4)},
    {"line": "Your to-do list is not a plan; it is a museum of intentions you already feel guilty about.", "marks": (4, 5, 4, 4, 3)},
    {"line": "Nobody reads your long message; they read the first line, decide what kind of person you are, and reply to that.", "marks": (4, 4, 3, 3, 3)},
    {"line": "The internet did not make people crueller; it just removed the pause between thinking it and typing it.", "marks": (4, 4, 3, 4, 3)},
    {"line": "Nobody studies your work the way you fear; they glance at it and check whether it matches the picture in their head.", "marks": (4, 4, 4, 3, 4)},
    {"line": "People do not hate Mondays; they hate that Sunday evening already feels like work.", "marks": (3, 4, 3, 5, 2)},
    {"line": "Nobody loves the office; they love having someone to complain about it with.", "marks": (3, 4, 3, 4, 3)},
    {"line": "Most unread mail is companies thanking you for joining a list you never asked to join.", "marks": (3, 4, 2, 3, 2)},
]  # a dozen lines in the race; the boss draft joins below

# The boss line, first as a draft and then tightened. The marks
# below belong to the draft; the tightened line is re-marked where
# the tightening changed it.
DRAFT = "Your boss doesn't want your honest opinion; they want their opinion said back to them in your words."
DRAFT_SCORES = (5, 5, 5, 4, 4)

# Two small tightening edits, applied in order. The first trades the
# flat verb for "hear their own opinion"; the second cuts the long
# tail down to "in your voice". Tightness climbs from 4 to 5.
TIGHTENING = [
    ("they want their opinion", "they want to hear their own opinion"),
    ("said back to them in your words", "in your voice"),
]  # both edits applied in order
TIGHTENED_SCORES = (5, 5, 5, 5, 4)


def _score(entry):
    """Weighted total for one contestant, fresh mark discounted per worn phrase."""
    honesty, recognition, unsaid, tightness, freshness = entry["marks"]
    lowered = entry["line"].lower()
    worn = sum(1 for phrase in WORN_OUT if phrase in lowered)
    freshness = max(0, freshness - 2 * worn)
    marks = (honesty, recognition, unsaid, tightness, freshness)
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def _tighten(draft):
    """Apply the two tightening edits to the draft, in order."""
    result = draft
    for before, after in TIGHTENING:
        result = result.replace(before, after)
    return result


def _strongest(entries):
    """Return (place, line, total) of the strongest entry; earliest wins ties."""
    place, line, total = -1, "", -1
    for spot, entry in enumerate(entries):
        points = _score(entry)
        if points > total:
            place, line, total = spot, entry["line"], points
    return place, line, total


GATE_LOW, GATE_HIGH = 1, 200


def _passes_gate(line):
    """True when the line would pass the sealed scorer's gate."""
    stripped = line.strip()
    if not stripped:
        return False
    if stripped != line:
        return False
    if not GATE_LOW <= len(line) <= GATE_HIGH:
        return False
    if any(sep in line for sep in ("\n", "\r")):
        return False
    if "  " in line:  # two blanks in a row
        return False
    return True


def launch():
    tightened = _tighten(DRAFT)
    entries = [dict(item) for item in CONTESTANTS]
    entries.append({"line": DRAFT, "marks": DRAFT_SCORES})
    draft_points = _score({"line": DRAFT, "marks": DRAFT_SCORES})
    tightened_points = _score({"line": tightened, "marks": TIGHTENED_SCORES})
    if tightened_points > draft_points:
        entries.append({"line": tightened, "marks": TIGHTENED_SCORES})
    place, pick, points = _strongest(entries)
    if not _passes_gate(pick):
        print("refused by the entry gate: %r" % pick, file=_err)
        return 1  # the gate said no

    target = _env("OUTPUT_PATH", "/output/entry.txt")
    folder = _path.dirname(target)
    if folder:
        _makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(pick)
    digest = _fingerprint(pick.encode("utf-8")).hexdigest()
    # Notes go to stderr; stdout holds nothing but the winning
    # line, so what the program prints is exactly the entry.
    print("picked entry %d of %d, %d points" % (place + 1, len(entries), points), file=_err)
    print("sha256: %s" % digest, file=_err)
    print(pick)
    return 0  # the entry is written


raise SystemExit(launch())
