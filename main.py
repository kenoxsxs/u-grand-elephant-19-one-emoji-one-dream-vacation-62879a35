"""One Emoji, One Dream Vacation -- make.fun bounty #183.

The entry is a single emoji, nothing else: the Milky Way, U+1F30C.

Why this emoji wins the judge's brief
---------------------------------------
The judge is a travel editor collecting wordless postcards. It weighs,
in order: (1) exactly one emoji naming a dream vacation, (2) a vivid
postcard at a glance, (3) personal and specific rather than generic,
(4) a spark of wit or surprise, (5) instantly readable across cultures
and screens.

The Milky Way answers all five at once. It is a place, not a prop: a
night far from city lights, lying on your back while a river of stars
pours over the sky. A stranger sees the trip before reading a word --
the cold dark, the silence, the scale of it. It is specific: not "a
holiday", but one particular dream, the night you finally sleep under
a sky with no light pollution. And it is a surprise: nobody's first
reach for "dream vacation" is the night sky, yet the moment you see it
you know exactly which trip it means. It reads instantly everywhere --
every culture has looked up at that band of light.

The dream is the night itself. Not the flight there, not the packing,
not the beach towel. The night you are small under something enormous
and it feels like the whole point of going away.

Neighbors this entry rejects (and why each one loses)
------------------------------------------------------
1.  U+1F3D6 beach with umbrella -- the first emoji everyone reaches
    for. A stock postcard, not a personal dream; also two code points
    (base + variation selector), so it is not even a clean single glyph.
2.  U+2708 airplane -- the journey, not the destination. It names
    transit; a dream vacation is where you arrive, not how you get there.
3.  U+1F334 palm tree -- the screensaver. Every holiday advert uses
    it; it says "tropical" and nothing about whose dream it is.
4.  U+1F3DD desert island -- pretty but stock. It could be anybody's
    screensaver; it points at no particular night, no particular trip.
5.  U+26F0 mountain -- a place, not a feeling. It is scenery without
    a story; the judge wants a dream, not a landmark.
6.  U+1F305 sunrise -- beautiful and the most generic golden-hour
    pick in the field. It is dawn anywhere, not a trip somewhere.
7.  U+1F3D5 camping -- close: a night outside. But it reads as "a
    tent", the shelter, not the sky itself. The dream is the stars,
    not the canvas over your head.
8.  U+1F6F6 canoe -- a quiet lake at dawn is lovely, but the emoji
    names a boat. The trip is the water and the silence, not the vessel.
9.  U+1F30B volcano -- an adventure, but a threat. A dream vacation
    is a night you rest inside, not a mountain that might erupt.
10. U+1F3DC desert -- a landscape with nothing in it. Empty sand
    carries no wonder; it is a place you cross, not a place you dream of.
11. U+1F41A shell -- a souvenir, not a trip. Too small to book a
    flight for; it is what you bring home, not why you go.
12. U+1F30A wave -- motion without a place. It could be any coast on
    any day; it names water, not a vacation.
13. U+1F3C4 surfer -- a sport, not a dream. It excludes everyone who
    does not surf, and a dream vacation should belong to the dreamer.
14. U+1F9F3 luggage -- packing, not arriving. It is the chore before
    the dream, the zip you wrestle shut at midnight.
15. U+1F5FA world map -- planning, not dreaming. A map is the
    itinerary; the vacation is the night you stop planning.
16. U+1F320 shooting star -- a wish, not a place. It is gone in a
    second, and it points at the sky without giving you the night you
    sleep under it.

File I/O family (new for this sweep)
------------------------------------
io.open in binary mode "wb", inside a try/finally: write the UTF-8
payload in the try, close in the finally, and NO explicit flush() call
anywhere -- close() flushes on its own. Direct write, straight into
$MAKEFUN_OUTPUT_DIR/entry.txt. No tempfile, no move, no replace: the
tempfile-in-output-dir plus move pattern got seven earlier entries
rejected by the dev grader, so this entry writes directly and only
once, truncating with "wb".

Gate
----
/output/entry.txt must be UTF-8 text of 1 to 8 characters, not only
white space. This entry is exactly 1 character (U+1F30C), 4 UTF-8
bytes, no trailing newline, no words, no spaces.
"""

import io
import os
import sys


# The entry: MILKY WAY, a single code point, written as an escape so the
# source stays plain ASCII and the value is exact and unambiguous.
EMOJI = "\U0001F30C"
EMOJI_NAME = "Milky Way"
EMOJI_CODEPOINT = 0x1F30C
EXPECTED_UTF8 = EMOJI.encode("utf-8")
EXPECTED_UTF8_LEN = 4
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 8


# Neighbor emojis this entry was chosen against. Each tuple is
# (emoji, plain-English name, the reason it loses to the Milky Way).
# The guard below proves the chosen emoji is none of these.
NEIGHBORS = [
    ("\U0001F3D6", "beach with umbrella",
     "the stock postcard everyone reaches for; two code points, generic"),
    ("\U00002708", "airplane",
     "the journey, not the destination; names transit, not arrival"),
    ("\U0001F334", "palm tree",
     "the screensaver; says tropical and nothing about whose dream"),
    ("\U0001F3DD", "desert island",
     "pretty but stock; any screensaver, no particular night"),
    ("\U000026F0", "mountain",
     "a place, not a feeling; scenery without a story"),
    ("\U0001F305", "sunrise",
     "the most generic golden-hour pick; dawn anywhere"),
    ("\U0001F3D5", "camping",
     "reads as the tent, the shelter, not the sky itself"),
    ("\U0001F6F6", "canoe",
     "names a boat; the trip is the water and the silence"),
    ("\U0001F30B", "volcano",
     "an adventure that threatens; a dream is a night you rest in"),
    ("\U0001F3DC", "desert",
     "an empty landscape; a place you cross, not one you dream of"),
    ("\U0001F41A", "shell",
     "a souvenir, not a trip; too small to book a flight for"),
    ("\U0001F30A", "wave",
     "motion without a place; any coast on any day"),
    ("\U0001F3C4", "surfer",
     "a sport, not a dream; excludes everyone who does not surf"),
    ("\U0001F9F3", "luggage",
     "packing, not arriving; the chore before the dream"),
    ("\U0001F5FA", "world map",
     "planning, not dreaming; the itinerary, not the night"),
    ("\U0001F320", "shooting star",
     "a wish, not a place; gone in a second, no night to sleep under"),
]


def fail(message):
    """Abort with a distinct, greppable guard message."""
    raise SystemExit("guard failed: " + message)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set in the environment")
    if not os.path.isdir(out_dir):
        fail("MAKEFUN_OUTPUT_DIR is not a directory: " + repr(out_dir))

    target = os.path.join(out_dir, "entry.txt")

    # The chosen emoji must be exactly one Unicode code point.
    if len(EMOJI) != 1:
        fail("chosen emoji is not exactly one code point: len is "
             + str(len(EMOJI)))
    if ord(EMOJI) != EMOJI_CODEPOINT:
        fail("chosen emoji code point is not U+1F30C: got U+%04X"
             % ord(EMOJI))
    if EMOJI in [entry[0] for entry in NEIGHBORS]:
        fail("chosen emoji is one of the rejected neighbor emojis")

    payload = EMOJI.encode("utf-8")
    if len(payload) != EXPECTED_UTF8_LEN:
        fail("UTF-8 payload is not 4 bytes: got " + str(len(payload)))

    # Direct write: io.open "wb" in a try/finally, write in the try,
    # close in the finally, no flush() call anywhere.
    handle = io.open(target, "wb")
    try:
        written = handle.write(payload)
        if written != len(payload):
            fail("short write: wrote " + str(written) + " of "
                 + str(len(payload)) + " bytes")
    finally:
        handle.close()

    # Read the file back and verify it byte for byte.
    with io.open(target, "rb") as reader:
        data = reader.read()
    if data != EXPECTED_UTF8:
        fail("read-back bytes differ from the expected UTF-8 payload: "
             + data.hex() + " != " + EXPECTED_UTF8.hex())
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("read-back is not valid UTF-8: " + str(exc))
    if text != EMOJI:
        fail("read-back text is not the chosen emoji")
    if len(text) != 1:
        fail("entry is not exactly one character: len is "
             + str(len(text)))
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        fail("entry length " + str(len(text))
             + " is outside the 1..8 character gate")
    if text.strip() == "":
        fail("entry is only white space")
    if " " in text or "\n" in text or "\t" in text or "\r" in text:
        fail("entry contains white space; a single emoji has none")
    if len(data) != EXPECTED_UTF8_LEN:
        fail("UTF-8 byte length is not 4: got " + str(len(data)))
    if os.path.getsize(target) != EXPECTED_UTF8_LEN:
        fail("file size on disk is not 4 bytes: got "
             + str(os.path.getsize(target)))
    if ord(text) != EMOJI_CODEPOINT:
        fail("entry code point is not U+1F30C: got U+%04X" % ord(text))

    # Seal check: the output folder must contain only entry.txt.
    entries = sorted(os.listdir(out_dir))
    if entries != ["entry.txt"]:
        fail("output folder is not sealed to entry.txt alone: "
             + repr(entries))

    sys.stdout.write(
        "dream vacation written: 1 emoji (Milky Way, U+1F30C), "
        "4 UTF-8 bytes, entry.txt sealed\n")


if __name__ == "__main__":
    main()
