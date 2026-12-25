"""Combined puzzle catalog for Something Doesn't Add Up (Worked Example + 40 Mysteries in 4 Sections)."""
from puzzles_part1 import EXAMPLE, SECTION_1, SECTION_2
from puzzles_part2 import SECTION_3, SECTION_4

SECTIONS = [
    {"num": 1, "roman": "I", "title": "Morning Errands", "level": "Gentle", "desc": "Three suspects per mystery, with clear, sunny-day visual clues to warm up your detective eye.", "puzzles": SECTION_1},
    {"num": 2, "roman": "II", "title": "Around the Neighborhood", "level": "Steady", "desc": "Four suspects per mystery. Watch clocks, signs, thermometers, and tracks across town.", "puzzles": SECTION_2},
    {"num": 3, "roman": "III", "title": "Afternoon Gatherings", "level": "Tricky", "desc": "Four suspects with overlapping alibis. Check every corner of the scene before you circle.", "puzzles": SECTION_3},
    {"num": 4, "roman": "IV", "title": "Quiet Evenings", "level": "Sharp-Eyed", "desc": "Five suspects and richer scenes. Four people tell the verifiable truth — only one slips up.", "puzzles": SECTION_4},
]

ALL_PUZZLES = SECTION_1 + SECTION_2 + SECTION_3 + SECTION_4
