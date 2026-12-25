"""Sections III (Tricky, 21-30) and IV (Sharp-Eyed, 31-40) for Something Doesn't Add Up."""

SECTION_3 = [
    {
        "id": 21,
        "section": 3,
        "title": "The Missing Library Atlas",
        "setting": "study",
        "story": (
            "The town library's oversized brass-bound atlas vanished from the top reference shelf "
            "during the Thursday history club. Four members lingered near the reading desk."
        ),
        "facts": {
            "bookshelf_state": "missing_gap",
            "clock_time": "5:10",
            "lamp_state": "off",
            "glasses_state": "on_desk",
            "calendar_date": "NOV 12",
        },
        "props": [
            {"type": "bookshelf", "slot": "back_center", "state": "missing_gap", "fact": "bookshelf_state"},
            {"type": "wall_clock", "slot": "wall_left", "time": "5:10", "fact": "clock_time"},
            {"type": "calendar", "slot": "wall_right", "text": "NOV 12", "fact": "calendar_date"},
            {"type": "desk_center", "slot": "table", "items": [
                {"type": "lamp", "pos": "left", "state": "off", "fact": "lamp_state"},
                {"type": "glasses", "pos": "right", "state": "on_desk", "fact": "glasses_state"},
            ]},
        ],
        "clue_fact": "lamp_state",
        "suspects": [
            {
                "name": "Percy",
                "role": "the archivist",
                "statement": "I noticed the empty gap on the bookshelf when I checked the November 12th ledger.",
                "checks": [("bookshelf_state", "missing_gap"), ("calendar_date", "NOV 12")],
            },
            {
                "name": "Queenie",
                "role": "the genealogist",
                "statement": "I sat at the desk reading tiny map print under the bright glowing desk lamp!",
                "checks": [("lamp_state", "on_glowing")],
            },
            {
                "name": "Roger",
                "role": "the teacher",
                "statement": "Someone left a pair of reading glasses right on the desk before five-ten.",
                "checks": [("glasses_state", "on_desk"), ("clock_time", "5:10")],
            },
            {
                "name": "Stella",
                "role": "the secretary",
                "statement": "It was already five-ten on the wall clock when I locked up the history cabinet.",
                "checks": [("clock_time", "5:10")],
            },
        ],
        "culprit": "Queenie",
        "explanation": "Queenie said she was reading under the glowing desk lamp, but the desk lamp is switched off.",
    },
    {
        "id": 22,
        "section": 3,
        "title": "The Half-Eaten Birthday Cake",
        "setting": "kitchen",
        "story": (
            "Mrs. Clover set out a frosted birthday cake for the afternoon tea party, "
            "only to discover half of it already gone before the guests arrived. "
            "Four relatives had been in and out of the kitchen."
        ),
        "facts": {
            "pie_state": "half_eaten",
            "candle_state": "tall_unlit",
            "clock_time": "2:45",
            "window_weather": "sunny",
            "cat_state": "on_windowsill",
        },
        "props": [
            {"type": "window", "slot": "back_center", "weather": "sunny", "fact": "window_weather"},
            {"type": "wall_clock", "slot": "wall_left", "time": "2:45", "fact": "clock_time"},
            {"type": "cat", "slot": "wall_right", "state": "on_windowsill", "fact": "cat_state"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "pie", "pos": "left", "state": "half_eaten", "fact": "pie_state"},
                {"type": "candle", "pos": "right", "state": "tall_unlit", "fact": "candle_state"},
            ]},
        ],
        "clue_fact": "candle_state",
        "suspects": [
            {
                "name": "Trudy",
                "role": "the aunt",
                "statement": "I came in at two-forty-five and spotted the cat perched peacefully up by the window.",
                "checks": [("clock_time", "2:45"), ("cat_state", "on_windowsill")],
            },
            {
                "name": "Ulysses",
                "role": "the uncle",
                "statement": "I only popped in to blow out the tall table candle — it was burning with a huge flame!",
                "checks": [("candle_state", "tall_lit")],
            },
            {
                "name": "Viola",
                "role": "the cousin",
                "statement": "It's such a sunny afternoon that I spent the whole time arranging lawn chairs.",
                "checks": [("window_weather", "sunny")],
            },
            {
                "name": "Wesley",
                "role": "the nephew",
                "statement": "When I walked through at quarter to three, half the cake was already missing.",
                "checks": [("clock_time", "2:45"), ("pie_state", "half_eaten")],
            },
        ],
        "culprit": "Ulysses",
        "explanation": "Ulysses claimed he blew out a tall burning flame, but the table candle is tall, crisp, and never lit.",
    },
    {
        "id": 23,
        "section": 3,
        "title": "The Switched Umbrella",
        "setting": "cafe",
        "story": (
            "At the Rosebud Tea House, someone walked off with Miss Sterling's wooden-handled umbrella "
            "and left a striped folding one behind. Four patrons were finishing their scones."
        ),
        "facts": {
            "umbrella_state": "dry_folded",
            "window_weather": "rainy",
            "cup_state": "empty",
            "chalkboard_text": "SCONES $3",
            "clock_time": "3:30",
        },
        "props": [
            {"type": "window", "slot": "back_left", "weather": "rainy", "fact": "window_weather"},
            {"type": "chalkboard", "slot": "back_center", "text": "SCONES $3", "fact": "chalkboard_text"},
            {"type": "wall_clock", "slot": "wall_right", "time": "3:30", "fact": "clock_time"},
            {"type": "umbrella_stand", "slot": "floor_left", "state": "dry_folded", "fact": "umbrella_state"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "cup", "pos": "center", "state": "empty", "fact": "cup_state"},
            ]},
        ],
        "clue_fact": "umbrella_state",
        "suspects": [
            {
                "name": "Xander",
                "role": "the violinist",
                "statement": "I finished my tea — my cup is empty — and watched the rain tap the window at three-thirty.",
                "checks": [("cup_state", "empty"), ("window_weather", "rainy"), ("clock_time", "3:30")],
            },
            {
                "name": "Yolanda",
                "role": "the bookbinder",
                "statement": "I just ran in from the downpour and shoved my dripping wet umbrella into the stand!",
                "checks": [("umbrella_state", "wet_puddle")],
            },
            {
                "name": "Zeke",
                "role": "the clockmaker",
                "statement": "I ordered two three-dollar scones from the board right at half past three.",
                "checks": [("chalkboard_text", "SCONES $3"), ("clock_time", "3:30")],
            },
            {
                "name": "Agnes",
                "role": "the poet",
                "statement": "With rain pouring outside, I lingered at the counter reading the scone menu.",
                "checks": [("window_weather", "rainy"), ("chalkboard_text", "SCONES $3")],
            },
        ],
        "culprit": "Yolanda",
        "explanation": "Yolanda said she just put a dripping umbrella in the stand, but the umbrella is dry with no puddle.",
    },
    {
        "id": 24,
        "section": 3,
        "title": "The Overnight Frost",
        "setting": "town_square",
        "story": (
            "The brass fountain in the village square froze over because nobody turned off the valve "
            "before sundown. Four town committee members passed through the square."
        ),
        "facts": {
            "thermometer": "28 F",
            "ground_surface": "snow_covered",
            "clock_tower_time": "8:45",
            "shop_sign": "CLOSED",
        },
        "props": [
            {"type": "clock_tower", "slot": "back_center", "time": "8:45", "fact": "clock_tower_time"},
            {"type": "shop_front", "slot": "back_left", "sign": "CLOSED", "label": "HARDWARE", "fact": "shop_sign"},
            {"type": "thermometer", "slot": "wall_right", "temp": "28 F", "fact": "thermometer"},
            {"type": "ground", "slot": "ground", "state": "snow_covered", "fact": "ground_surface"},
        ],
        "clue_fact": "shop_sign",
        "suspects": [
            {
                "name": "Bernard",
                "role": "the councilman",
                "statement": "I walked across the snow-covered square at eight-forty-five and saw the temperature was 28 degrees.",
                "checks": [("ground_surface", "snow_covered"), ("clock_tower_time", "8:45"), ("thermometer", "28 F")],
            },
            {
                "name": "Celia",
                "role": "the treasurer",
                "statement": "I stepped straight into the hardware store because the sign in the window said OPEN!",
                "checks": [("shop_sign", "OPEN")],
            },
            {
                "name": "Donald",
                "role": "the baker",
                "statement": "It's below freezing at twenty-eight degrees, and fresh snow blankets the cobblestones.",
                "checks": [("thermometer", "28 F"), ("ground_surface", "snow_covered")],
            },
            {
                "name": "Edith",
                "role": "the librarian",
                "statement": "At quarter to nine the hardware shop was still flipped to Closed.",
                "checks": [("clock_tower_time", "8:45"), ("shop_sign", "CLOSED")],
            },
        ],
        "culprit": "Celia",
        "explanation": "Celia claimed she walked into the hardware store because its sign said OPEN, but the sign clearly reads CLOSED.",
    },
    {
        "id": 25,
        "section": 3,
        "title": "The Unfinished Chess Match",
        "setting": "parlor",
        "story": (
            "Colonel Plum's weekly chess game was mysteriously swept back into its wooden box "
            "before he could finish his winning move. Four club guests were in the parlor."
        ),
        "facts": {
            "chess_state": "packed_away",
            "fireplace_state": "embers",
            "clock_time": "6:20",
            "radio_state": "off_closed",
        },
        "props": [
            {"type": "fireplace", "slot": "back_center", "state": "embers", "fact": "fireplace_state"},
            {"type": "wall_clock", "slot": "wall_left", "time": "6:20", "fact": "clock_time"},
            {"type": "radio", "slot": "wall_right", "state": "off_closed", "fact": "radio_state"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "chess", "pos": "center", "state": "packed_away", "fact": "chess_state"},
            ]},
        ],
        "clue_fact": "radio_state",
        "suspects": [
            {
                "name": "Felix",
                "role": "the challenger",
                "statement": "By six-twenty, the chess set was already packed away and the fire was down to embers.",
                "checks": [("clock_time", "6:20"), ("chess_state", "packed_away"), ("fireplace_state", "embers")],
            },
            {
                "name": "Greta",
                "role": "the pianist",
                "statement": "I was only humming along because the parlor radio was playing loud jazz music!",
                "checks": [("radio_state", "playing_notes")],
            },
            {
                "name": "Hugh",
                "role": "the host",
                "statement": "Only low glowing embers were left in the hearth when I checked the clock at six-twenty.",
                "checks": [("fireplace_state", "embers"), ("clock_time", "6:20")],
            },
            {
                "name": "Irene",
                "role": "the neighbor",
                "statement": "The parlor was completely quiet with the radio switched off and the board tucked away.",
                "checks": [("radio_state", "off_closed"), ("chess_state", "packed_away")],
            },
        ],
        "culprit": "Greta",
        "explanation": "Greta said she was humming to loud jazz from the radio, but the radio is switched off and silent.",
    },
    {
        "id": 26,
        "section": 3,
        "title": "The Missing Seed Packets",
        "setting": "garden",
        "story": (
            "Three packets of heirloom sunflower seeds disappeared from the potting bench "
            "before the Saturday planting bee. Four garden club members stopped by."
        ),
        "facts": {
            "calendar_date": "APR 18",
            "potted_plant": "tipped_soil",
            "watering_can": "upright_dry",
            "gate_state": "closed",
            "broom_state": "leaning_dry",
        },
        "props": [
            {"type": "calendar", "slot": "wall_left", "text": "APR 18", "fact": "calendar_date"},
            {"type": "garden_gate", "slot": "back_center", "state": "closed", "fact": "gate_state"},
            {"type": "broom", "slot": "wall_right", "state": "leaning_dry", "fact": "broom_state"},
            {"type": "potted_plant", "slot": "floor_left", "state": "tipped_soil", "fact": "potted_plant"},
            {"type": "watering_can", "slot": "floor_right", "state": "upright_dry", "fact": "watering_can"},
        ],
        "clue_fact": "potted_plant",
        "suspects": [
            {
                "name": "Jasper",
                "role": "the treasurer",
                "statement": "I double-checked the April 18th schedule and made sure the garden gate was shut.",
                "checks": [("calendar_date", "APR 18"), ("gate_state", "closed")],
            },
            {
                "name": "Kendra",
                "role": "the landscaper",
                "statement": "I tidied the whole potting area — every flowerpot is standing upright and spotless!",
                "checks": [("potted_plant", "blooming")],
            },
            {
                "name": "Lionel",
                "role": "the tool keeper",
                "statement": "Nobody has used the broom or the watering can yet; both are dry and untouched.",
                "checks": [("broom_state", "leaning_dry"), ("watering_can", "upright_dry")],
            },
            {
                "name": "Margo",
                "role": "the secretary",
                "statement": "When I arrived on April 18th, the gate was latched and the broom was leaning against the wall.",
                "checks": [("calendar_date", "APR 18"), ("gate_state", "closed"), ("broom_state", "leaning_dry")],
            },
        ],
        "culprit": "Kendra",
        "explanation": "Kendra claimed every flowerpot was upright and spotless, but a pot is tipped over with spilled soil.",
    },
    {
        "id": 27,
        "section": 3,
        "title": "The Opened Contest Letter",
        "setting": "study",
        "story": (
            "The sealed envelope holding the winners of the village baking contest was found "
            "slit open on the mayor's desk before the ceremony. Four committee members had keys."
        ),
        "facts": {
            "envelope_state": "torn_open",
            "keys_state": "on_hook",
            "clock_time": "10:15",
            "book_state": "open_flat",
        },
        "props": [
            {"type": "wall_clock", "slot": "wall_left", "time": "10:15", "fact": "clock_time"},
            {"type": "key_hook", "slot": "wall_right", "state": "on_hook", "fact": "keys_state"},
            {"type": "desk_center", "slot": "table", "items": [
                {"type": "envelope", "pos": "left", "state": "torn_open", "fact": "envelope_state"},
                {"type": "book", "pos": "right", "state": "open_flat", "fact": "book_state"},
            ]},
        ],
        "clue_fact": "envelope_state",
        "suspects": [
            {
                "name": "Nigel",
                "role": "the deputy",
                "statement": "At ten-fifteen, the spare keys were still hanging neatly on the wall hook.",
                "checks": [("clock_time", "10:15"), ("keys_state", "on_hook")],
            },
            {
                "name": "Odetta",
                "role": "the judge",
                "statement": "I laid the rulebook open on the desk right at quarter past ten.",
                "checks": [("book_state", "open_flat"), ("clock_time", "10:15")],
            },
            {
                "name": "Peter",
                "role": "the announcer",
                "statement": "Calm down everyone — I just glanced at the desk and the envelope is still completely sealed!",
                "checks": [("envelope_state", "sealed")],
            },
            {
                "name": "Quinn",
                "role": "the clerk",
                "statement": "The office keys haven't left the hook, and the contest binder is still lying open.",
                "checks": [("keys_state", "on_hook"), ("book_state", "open_flat")],
            },
        ],
        "culprit": "Peter",
        "explanation": "Peter claimed the envelope was still sealed, but its flap is clearly torn wide open on the desk.",
    },
    {
        "id": 28,
        "section": 3,
        "title": "The Missing Train Ticket",
        "setting": "station",
        "story": (
            "Miss Daisy misplaced her brass luggage tag near the Pinehurst Station ticket counter. "
            "Four passengers were waiting for the morning express."
        ),
        "facts": {
            "departure_board": "9:30 ON TIME",
            "clock_time": "9:20",
            "window_weather": "snowy",
            "coat_rack": "raincoat_wet",
            "basket_state": "bread_loaves",
        },
        "props": [
            {"type": "departure_board", "slot": "back_center", "text": "9:30 ON TIME", "fact": "departure_board"},
            {"type": "window", "slot": "back_left", "weather": "snowy", "fact": "window_weather"},
            {"type": "wall_clock", "slot": "wall_right", "time": "9:20", "fact": "clock_time"},
            {"type": "coat_rack", "slot": "floor_left", "state": "raincoat_wet", "fact": "coat_rack"},
            {"type": "basket", "slot": "floor_right", "state": "bread_loaves", "fact": "basket_state"},
        ],
        "clue_fact": "window_weather",
        "suspects": [
            {
                "name": "Rupert",
                "role": "the conductor",
                "statement": "It's nine-twenty and the board confirms the 9:30 express is running right on time.",
                "checks": [("clock_time", "9:20"), ("departure_board", "9:30 ON TIME")],
            },
            {
                "name": "Simone",
                "role": "the baker",
                "statement": "I set my basket of fresh loaves by the bench while waiting for the 9:30 train.",
                "checks": [("basket_state", "bread_loaves"), ("departure_board", "9:30 ON TIME")],
            },
            {
                "name": "Trevor",
                "role": "the tourist",
                "statement": "I stood by the window admiring the bright sunny sky — not a flake of snow in sight!",
                "checks": [("window_weather", "sunny")],
            },
            {
                "name": "Una",
                "role": "the commuter",
                "statement": "I hung my damp coat on the rack at nine-twenty because it's snowing steadily outside.",
                "checks": [("coat_rack", "raincoat_wet"), ("clock_time", "9:20"), ("window_weather", "snowy")],
            },
        ],
        "culprit": "Trevor",
        "explanation": "Trevor claimed he saw a bright sunny sky with no snow, but snowflakes are falling outside the window.",
    },
    {
        "id": 29,
        "section": 3,
        "title": "The Smudged Watercolor",
        "setting": "studio",
        "story": (
            "A thumbprint appeared right in the corner of the winning village fair painting "
            "while the ribbon committee was out at tea. Four artists stayed behind."
        ),
        "facts": {
            "easel_state": "wet_landscape",
            "calendar_date": "AUG 22",
            "cup_state": "broken",
            "window_weather": "cloudy",
        },
        "props": [
            {"type": "window", "slot": "back_left", "weather": "cloudy", "fact": "window_weather"},
            {"type": "calendar", "slot": "wall_right", "text": "AUG 22", "fact": "calendar_date"},
            {"type": "easel", "slot": "mid_center", "state": "wet_landscape", "fact": "easel_state"},
            {"type": "side_table", "slot": "floor_left", "items": [
                {"type": "cup", "pos": "center", "state": "broken", "fact": "cup_state"},
            ]},
        ],
        "clue_fact": "cup_state",
        "suspects": [
            {
                "name": "Vance",
                "role": "the landscaper",
                "statement": "The mountain landscape on the easel was finished for the August 22nd judging.",
                "checks": [("easel_state", "wet_landscape"), ("calendar_date", "AUG 22")],
            },
            {
                "name": "Wendy",
                "role": "the potter",
                "statement": "I never knocked anything over — my ceramic mug on the side table is still in one piece!",
                "checks": [("cup_state", "full_steaming")],
            },
            {
                "name": "Ximena",
                "role": "the curator",
                "statement": "With cloudy light coming through the window, I stepped back to view the landscape.",
                "checks": [("window_weather", "cloudy"), ("easel_state", "wet_landscape")],
            },
            {
                "name": "Yates",
                "role": "the framer",
                "statement": "I checked the August 22nd calendar date before measuring the frame.",
                "checks": [("calendar_date", "AUG 22")],
            },
        ],
        "culprit": "Wendy",
        "explanation": "Wendy insisted her ceramic mug was still in one piece, but the mug on the side table is broken.",
    },
    {
        "id": 30,
        "section": 3,
        "title": "The Extra Apple Basket",
        "setting": "porch",
        "story": (
            "Somebody swapped Mr. Cider's basket of Honeycrisp apples for an empty wicker one "
            "before the harvest wagon rolled in. Four orchard helpers were on the porch."
        ),
        "facts": {
            "basket_state": "empty",
            "bicycle_state": "inflated",
            "thermometer": "58 F",
            "ground_surface": "fallen_leaves",
        },
        "props": [
            {"type": "thermometer", "slot": "wall_right", "temp": "58 F", "fact": "thermometer"},
            {"type": "porch_steps", "slot": "back_center", "ground": "fallen_leaves", "fact": "ground_surface"},
            {"type": "bicycle", "slot": "mid_right", "state": "inflated", "fact": "bicycle_state"},
            {"type": "basket", "slot": "floor_left", "state": "empty", "fact": "basket_state"},
        ],
        "clue_fact": "basket_state",
        "suspects": [
            {
                "name": "Zora",
                "role": "the picker",
                "statement": "Autumn leaves are all over the steps and the thermometer reads a crisp fifty-eight degrees.",
                "checks": [("ground_surface", "fallen_leaves"), ("thermometer", "58 F")],
            },
            {
                "name": "Archie",
                "role": "the rider",
                "statement": "Both tires on my bicycle are fully inflated, ready for the afternoon ride.",
                "checks": [("bicycle_state", "inflated")],
            },
            {
                "name": "Beryl",
                "role": "the packer",
                "statement": "Nothing was swapped — look at the wicker basket, it's still brimming full of apples!",
                "checks": [("basket_state", "full_apples")],
            },
            {
                "name": "Cecil",
                "role": "the driver",
                "statement": "At fifty-eight degrees with leaves blowing across the steps, I kept my jacket zipped.",
                "checks": [("thermometer", "58 F"), ("ground_surface", "fallen_leaves")],
            },
        ],
        "culprit": "Beryl",
        "explanation": "Beryl claimed the wicker basket was brimming with apples, but the basket is completely empty.",
    },
]

SECTION_4 = [
    {
        "id": 31,
        "section": 4,
        "title": "The Midnight Kitchen Snack",
        "setting": "kitchen",
        "story": (
            "The tin of ginger snaps on the kitchen counter was left open with only crumbs inside "
            "after everyone went upstairs. Five guests stayed at Maple Cottage."
        ),
        "facts": {
            "window_weather": "night_moon",
            "clock_time": "11:50",
            "teapot_state": "cold_empty",
            "pie_state": "crumbs_only",
            "cat_state": "by_bowl",
        },
        "props": [
            {"type": "window", "slot": "back_center", "weather": "night_moon", "fact": "window_weather"},
            {"type": "wall_clock", "slot": "wall_left", "time": "11:50", "fact": "clock_time"},
            {"type": "cat", "slot": "floor_left", "state": "by_bowl", "fact": "cat_state"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "teapot", "pos": "left", "state": "cold_empty", "fact": "teapot_state"},
                {"type": "pastry_tray", "pos": "right", "state": "crumbs_only", "fact": "pie_state"},
            ]},
        ],
        "clue_fact": "clock_time",
        "suspects": [
            {
                "name": "Daphne",
                "role": "the novelist",
                "statement": "The crescent moon was shining through the window when I came down for water.",
                "checks": [("window_weather", "night_moon")],
            },
            {
                "name": "Edwin",
                "role": "the professor",
                "statement": "I didn't make tea — the teapot was already stone cold and empty.",
                "checks": [("teapot_state", "cold_empty")],
            },
            {
                "name": "Frances",
                "role": "the pianist",
                "statement": "I was only in here at nine o'clock sharp — it's nowhere near midnight yet!",
                "checks": [("clock_time", "9:00")],
            },
            {
                "name": "Gilbert",
                "role": "the cousin",
                "statement": "Mittens the cat was sitting quietly by her food bowl in the corner.",
                "checks": [("cat_state", "by_bowl")],
            },
            {
                "name": "Helen",
                "role": "the hostess",
                "statement": "By ten to midnight, there was nothing left on the tray except a scatter of crumbs.",
                "checks": [("clock_time", "11:50"), ("pie_state", "crumbs_only")],
            },
        ],
        "culprit": "Frances",
        "explanation": "Frances insisted it was nine o'clock and nowhere near midnight, but the wall clock reads 11:50.",
    },
    {
        "id": 32,
        "section": 4,
        "title": "The Vanished Scarf",
        "setting": "parlor",
        "story": (
            "Grandmother's knitted paisley scarf disappeared from the hallway rack during "
            "the evening choir rehearsal. Five singers warmed up in the parlor."
        ),
        "facts": {
            "coat_rack": "empty",
            "fireplace_state": "blazing",
            "candle_state": "tall_lit",
            "clock_time": "7:40",
            "knitting_state": "yarn_ball_untouched",
        },
        "props": [
            {"type": "fireplace", "slot": "back_center", "state": "blazing", "fact": "fireplace_state"},
            {"type": "wall_clock", "slot": "wall_left", "time": "7:40", "fact": "clock_time"},
            {"type": "coat_rack", "slot": "floor_left", "state": "empty", "fact": "coat_rack"},
            {"type": "side_table", "slot": "mid_right", "items": [
                {"type": "candle", "pos": "left", "state": "tall_lit", "fact": "candle_state"},
                {"type": "knitting", "pos": "right", "state": "yarn_ball_untouched", "fact": "knitting_state"},
            ]},
        ],
        "clue_fact": "coat_rack",
        "suspects": [
            {
                "name": "Isaac",
                "role": "the tenor",
                "statement": "The hearth fire was blazing warmly while we practiced at seven-forty.",
                "checks": [("fireplace_state", "blazing"), ("clock_time", "7:40")],
            },
            {
                "name": "Jillian",
                "role": "the soprano",
                "statement": "The tall table candle was already lit and flickering before I walked in.",
                "checks": [("candle_state", "tall_lit")],
            },
            {
                "name": "Kenneth",
                "role": "the baritone",
                "statement": "Nobody touched Grandmother's yarn ball; it's still wound neat and tight.",
                "checks": [("knitting_state", "yarn_ball_untouched")],
            },
            {
                "name": "Lydia",
                "role": "the alto",
                "statement": "Don't fuss — I just glanced over and the scarf is still hanging right on the coat rack!",
                "checks": [("coat_rack", "scarf_hanging")],
            },
            {
                "name": "Marcus",
                "role": "the accompanist",
                "statement": "It's twenty to eight, and the fire plus the lit candle make the room plenty bright.",
                "checks": [("clock_time", "7:40"), ("fireplace_state", "blazing"), ("candle_state", "tall_lit")],
            },
        ],
        "culprit": "Lydia",
        "explanation": "Lydia claimed the scarf was still hanging on the coat rack, but the coat rack is completely bare.",
    },
    {
        "id": 33,
        "section": 4,
        "title": "The Evening Study Mystery",
        "setting": "study",
        "story": (
            "A page of sheet music went missing from the study desk between supper and dessert. "
            "Five dinner guests visited the study to admire the bookshelves."
        ),
        "facts": {
            "window_weather": "night_stars",
            "bookshelf_state": "neat_full",
            "lamp_state": "on_glowing",
            "calendar_date": "DEC 3",
            "glasses_state": "on_desk",
        },
        "props": [
            {"type": "window", "slot": "back_center", "weather": "night_stars", "fact": "window_weather"},
            {"type": "bookshelf", "slot": "back_right", "state": "neat_full", "fact": "bookshelf_state"},
            {"type": "calendar", "slot": "wall_left", "text": "DEC 3", "fact": "calendar_date"},
            {"type": "desk_center", "slot": "table", "items": [
                {"type": "lamp", "pos": "left", "state": "on_glowing", "fact": "lamp_state"},
                {"type": "glasses", "pos": "right", "state": "on_desk", "fact": "glasses_state"},
            ]},
        ],
        "clue_fact": "bookshelf_state",
        "suspects": [
            {
                "name": "Nadine",
                "role": "the cellist",
                "statement": "The stars are crystal clear through the window tonight on December 3rd.",
                "checks": [("window_weather", "night_stars"), ("calendar_date", "DEC 3")],
            },
            {
                "name": "Oliver",
                "role": "the conductor",
                "statement": "I left my reading glasses right beside the glowing desk lamp.",
                "checks": [("glasses_state", "on_desk"), ("lamp_state", "on_glowing")],
            },
            {
                "name": "Prudence",
                "role": "the librarian",
                "statement": "Someone must have pulled a huge book out — there's a big empty gap right in the bookshelf!",
                "checks": [("bookshelf_state", "missing_gap")],
            },
            {
                "name": "Quincy",
                "role": "the flautist",
                "statement": "The desk lamp was switched on so we didn't stumble in the dark.",
                "checks": [("lamp_state", "on_glowing")],
            },
            {
                "name": "Rosalind",
                "role": "the hostess",
                "statement": "I flipped the wall calendar to December 3rd right before supper.",
                "checks": [("calendar_date", "DEC 3")],
            },
        ],
        "culprit": "Prudence",
        "explanation": "Prudence claimed there was a big empty gap in the bookshelf, but every row on the shelf is completely full.",
    },
    {
        "id": 34,
        "section": 4,
        "title": "The Last Bus Home",
        "setting": "station",
        "story": (
            "A knit mitten was dropped beside the departure board at Willow Creek Station "
            "just before the late evening shuttle arrived. Five travelers were in the depot."
        ),
        "facts": {
            "departure_board": "8:00 ON TIME",
            "clock_time": "7:55",
            "umbrella_state": "dry_folded",
            "thermometer": "44 F",
            "window_weather": "night_moon",
        },
        "props": [
            {"type": "departure_board", "slot": "back_center", "text": "8:00 ON TIME", "fact": "departure_board"},
            {"type": "window", "slot": "back_left", "weather": "night_moon", "fact": "window_weather"},
            {"type": "wall_clock", "slot": "wall_right", "time": "7:55", "fact": "clock_time"},
            {"type": "thermometer", "slot": "mid_right", "temp": "44 F", "fact": "thermometer"},
            {"type": "umbrella_stand", "slot": "floor_left", "state": "dry_folded", "fact": "umbrella_state"},
        ],
        "clue_fact": "thermometer",
        "suspects": [
            {
                "name": "Stanley",
                "role": "the ticket clerk",
                "statement": "It's seven-fifty-five, and the eight o'clock coach is posted right on time.",
                "checks": [("clock_time", "7:55"), ("departure_board", "8:00 ON TIME")],
            },
            {
                "name": "Tabitha",
                "role": "the nurse",
                "statement": "The moon is out and dry tonight — my folded umbrella didn't catch a single drop.",
                "checks": [("window_weather", "night_moon"), ("umbrella_state", "dry_folded")],
            },
            {
                "name": "Upton",
                "role": "the jeweler",
                "statement": "I didn't even bring gloves because the station thermometer says a balmy 75 degrees!",
                "checks": [("thermometer", "75 F")],
            },
            {
                "name": "Valerie",
                "role": "the florist",
                "statement": "Only five minutes until the eight o'clock departure, and the board says On Time.",
                "checks": [("clock_time", "7:55"), ("departure_board", "8:00 ON TIME")],
            },
            {
                "name": "Wilbur",
                "role": "the driver",
                "statement": "At forty-four degrees under a clear moon, everybody's glad for a warm coat.",
                "checks": [("thermometer", "44 F"), ("window_weather", "night_moon")],
            },
        ],
        "culprit": "Upton",
        "explanation": "Upton claimed the thermometer read a balmy 75°F, but it clearly shows a brisk 44°F.",
    },
    {
        "id": 35,
        "section": 4,
        "title": "The Late-Night Tea Party",
        "setting": "cafe",
        "story": (
            "The owner of Lantern Tea House returned after closing to find the sugar bowl moved "
            "and a teacup out on the front table. Five staff members had stayed to sweep up."
        ),
        "facts": {
            "shop_sign": "CLOSED",
            "clock_time": "9:15",
            "cup_state": "full_steaming",
            "chalkboard_text": "CLOSED 9 PM",
            "broom_state": "leaning_dry",
        },
        "props": [
            {"type": "door_sign", "slot": "back_left", "sign": "CLOSED", "fact": "shop_sign"},
            {"type": "chalkboard", "slot": "back_center", "text": "CLOSED 9 PM", "fact": "chalkboard_text"},
            {"type": "wall_clock", "slot": "wall_right", "time": "9:15", "fact": "clock_time"},
            {"type": "broom", "slot": "floor_right", "state": "leaning_dry", "fact": "broom_state"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "cup", "pos": "center", "state": "full_steaming", "fact": "cup_state"},
            ]},
        ],
        "clue_fact": "cup_state",
        "suspects": [
            {
                "name": "Xenia",
                "role": "the manager",
                "statement": "I flipped the door sign to Closed right after nine, as the chalkboard says.",
                "checks": [("shop_sign", "CLOSED"), ("chalkboard_text", "CLOSED 9 PM")],
            },
            {
                "name": "Yorick",
                "role": "the dishwasher",
                "statement": "It's nine-fifteen already, and I leaned the broom neatly by the back wall.",
                "checks": [("clock_time", "9:15"), ("broom_state", "leaning_dry")],
            },
            {
                "name": "Zinnia",
                "role": "the baker",
                "statement": "Nobody brewed anything fresh — that teacup on the table is completely empty and cold!",
                "checks": [("cup_state", "empty")],
            },
            {
                "name": "Alden",
                "role": "the waiter",
                "statement": "The door sign reads Closed and we finished locking the register at nine-fifteen.",
                "checks": [("shop_sign", "CLOSED"), ("clock_time", "9:15")],
            },
            {
                "name": "Betsy",
                "role": "the cashier",
                "statement": "Our chalkboard clearly says Closed 9 PM, and the broom is already put away.",
                "checks": [("chalkboard_text", "CLOSED 9 PM"), ("broom_state", "leaning_dry")],
            },
        ],
        "culprit": "Zinnia",
        "explanation": "Zinnia claimed the teacup was empty and cold, but steam is rising from a freshly poured cup.",
    },
    {
        "id": 36,
        "section": 4,
        "title": "The Twilight Garden Concert",
        "setting": "garden",
        "story": (
            "A brass music stand was bumped over in the botanical courtyard before the evening quartet "
            "began tuning. Five musicians arrived early to set up."
        ),
        "facts": {
            "window_weather": "night_stars",
            "birdcage_state": "bird_inside",
            "watering_can": "tipped_puddle",
            "gate_state": "open",
            "potted_plant": "blooming",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "night_stars", "fact": "window_weather"},
            {"type": "garden_gate", "slot": "back_left", "state": "open", "fact": "gate_state"},
            {"type": "birdcage", "slot": "back_right", "state": "bird_inside", "fact": "birdcage_state"},
            {"type": "watering_can", "slot": "floor_left", "state": "tipped_puddle", "fact": "watering_can"},
            {"type": "potted_plant", "slot": "floor_right", "state": "blooming", "fact": "potted_plant"},
        ],
        "clue_fact": "watering_can",
        "suspects": [
            {
                "name": "Calvin",
                "role": "the violinist",
                "statement": "The courtyard gate was left open for the audience under a starry evening sky.",
                "checks": [("gate_state", "open"), ("window_weather", "night_stars")],
            },
            {
                "name": "Delia",
                "role": "the violist",
                "statement": "Even the courtyard canary stayed snug inside its shut cage while we tuned.",
                "checks": [("birdcage_state", "bird_inside")],
            },
            {
                "name": "Emmett",
                "role": "the cellist",
                "statement": "The hydrangeas in the big pot are blooming beautifully tonight.",
                "checks": [("potted_plant", "blooming")],
            },
            {
                "name": "Frieda",
                "role": "the oboist",
                "statement": "I didn't spill a drop — the watering can is sitting upright and bone dry!",
                "checks": [("watering_can", "upright_dry")],
            },
            {
                "name": "Gideon",
                "role": "the flutist",
                "statement": "Under these stars, the open gate makes it easy for guests to find the blooming patio.",
                "checks": [("window_weather", "night_stars"), ("gate_state", "open"), ("potted_plant", "blooming")],
            },
        ],
        "culprit": "Frieda",
        "explanation": "Frieda claimed the watering can was upright and bone dry, but it is tipped over in a puddle.",
    },
    {
        "id": 37,
        "section": 4,
        "title": "The Missing Studio Keys",
        "setting": "studio",
        "story": (
            "The spare brass key to the pottery kiln vanished from the art barn right before "
            "the evening firing. Five studio members were glazing mugs."
        ),
        "facts": {
            "keys_state": "missing",
            "easel_state": "paint_spilled",
            "clock_time": "8:10",
            "window_weather": "night_moon",
            "radio_state": "playing_notes",
        },
        "props": [
            {"type": "window", "slot": "back_center", "weather": "night_moon", "fact": "window_weather"},
            {"type": "wall_clock", "slot": "wall_right", "time": "8:10", "fact": "clock_time"},
            {"type": "key_hook", "slot": "wall_left", "state": "missing", "fact": "keys_state"},
            {"type": "easel", "slot": "mid_center", "state": "paint_spilled", "fact": "easel_state"},
            {"type": "radio", "slot": "floor_right", "state": "playing_notes", "fact": "radio_state"},
        ],
        "clue_fact": "easel_state",
        "suspects": [
            {
                "name": "Harriet",
                "role": "the potter",
                "statement": "I came in at eight-ten under a bright moon and noticed the key hook was empty.",
                "checks": [("clock_time", "8:10"), ("window_weather", "night_moon"), ("keys_state", "missing")],
            },
            {
                "name": "Irving",
                "role": "the painter",
                "statement": "I kept the easel area spotless — not a single drop of paint spilled anywhere!",
                "checks": [("easel_state", "blank_canvas")],
            },
            {
                "name": "Joanne",
                "role": "the weaver",
                "statement": "The studio radio has been playing cheerful music all evening.",
                "checks": [("radio_state", "playing_notes")],
            },
            {
                "name": "Karl",
                "role": "the sculptor",
                "statement": "By ten past eight, the kiln key was already gone from the wall hook.",
                "checks": [("clock_time", "8:10"), ("keys_state", "missing")],
            },
            {
                "name": "Lorna",
                "role": "the teacher",
                "statement": "With the moon up and the radio playing softly, everyone was busy glazing.",
                "checks": [("window_weather", "night_moon"), ("radio_state", "playing_notes")],
            },
        ],
        "culprit": "Irving",
        "explanation": "Irving claimed no paint was spilled near the easel, but a paint jar has tipped and puddled right below it.",
    },
    {
        "id": 38,
        "section": 4,
        "title": "The Town Square Lantern",
        "setting": "town_square",
        "story": (
            "One of the glass globes on the village square lamppost was swapped for a frosted one "
            "during the evening stroll. Five townsfolk were out walking."
        ),
        "facts": {
            "clock_tower_time": "7:30",
            "ground_surface": "wet_puddles",
            "shop_sign": "CLOSED",
            "bench_item": "umbrella_open",
            "window_weather": "rainy",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "rainy", "fact": "window_weather"},
            {"type": "clock_tower", "slot": "back_center", "time": "7:30", "fact": "clock_tower_time"},
            {"type": "shop_front", "slot": "back_left", "sign": "CLOSED", "label": "BOOKS", "fact": "shop_sign"},
            {"type": "ground", "slot": "ground", "state": "wet_puddles", "fact": "ground_surface"},
            {"type": "park_bench", "slot": "mid_right", "item": "umbrella_open", "fact": "bench_item"},
        ],
        "clue_fact": "clock_tower_time",
        "suspects": [
            {
                "name": "Milton",
                "role": "the bookseller",
                "statement": "I flipped my bookshop sign to Closed as soon as the rain began puddling the pavement.",
                "checks": [("shop_sign", "CLOSED"), ("window_weather", "rainy"), ("ground_surface", "wet_puddles")],
            },
            {
                "name": "Nora",
                "role": "the pharmacist",
                "statement": "Somebody left an open umbrella drying right on the park bench in the rain.",
                "checks": [("bench_item", "umbrella_open"), ("window_weather", "rainy")],
            },
            {
                "name": "Orson",
                "role": "the clockkeeper",
                "statement": "I checked the clock tower right at five o'clock sharp before heading home!",
                "checks": [("clock_tower_time", "5:00")],
            },
            {
                "name": "Penelope",
                "role": "the florist",
                "statement": "Puddles were already forming across the square by seven-thirty.",
                "checks": [("ground_surface", "wet_puddles"), ("clock_tower_time", "7:30")],
            },
            {
                "name": "Quentin",
                "role": "the baker",
                "statement": "At half past seven, the bookshop was closed and rain was still falling.",
                "checks": [("clock_tower_time", "7:30"), ("shop_sign", "CLOSED"), ("window_weather", "rainy")],
            },
        ],
        "culprit": "Orson",
        "explanation": "Orson claimed he checked the clock tower at five o'clock sharp, but the tower clock clearly reads 7:30.",
    },
    {
        "id": 39,
        "section": 4,
        "title": "The Late-Evening Delivery",
        "setting": "porch",
        "story": (
            "A box of mystery novels left on the front porch had its twine untied and one paperback "
            "borrowed before Mr. Oak came home. Five neighbors live on the block."
        ),
        "facts": {
            "window_weather": "night_moon",
            "mailbox_state": "overflowing",
            "bicycle_state": "flat_front_tire",
            "footprints": "muddy_boots",
            "thermometer": "48 F",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "night_moon", "fact": "window_weather"},
            {"type": "porch_steps", "slot": "back_center", "footprints": "muddy_boots", "fact": "footprints"},
            {"type": "mailbox", "slot": "mid_left", "state": "overflowing", "fact": "mailbox_state"},
            {"type": "bicycle", "slot": "mid_right", "state": "flat_front_tire", "fact": "bicycle_state"},
            {"type": "thermometer", "slot": "wall_right", "temp": "48 F", "fact": "thermometer"},
        ],
        "clue_fact": "mailbox_state",
        "suspects": [
            {
                "name": "Raymond",
                "role": "the carpenter",
                "statement": "Heavy muddy boot prints tracked straight up the porch steps under the moonlight.",
                "checks": [("footprints", "muddy_boots"), ("window_weather", "night_moon")],
            },
            {
                "name": "Sharon",
                "role": "the cyclist",
                "statement": "I couldn't have ridden over — my bicycle's front tire is completely flat.",
                "checks": [("bicycle_state", "flat_front_tire")],
            },
            {
                "name": "Thomas",
                "role": "the courier",
                "statement": "I cleared out the whole mailbox ten minutes ago — it's completely empty now!",
                "checks": [("mailbox_state", "empty")],
            },
            {
                "name": "Ursa",
                "role": "the neighbor",
                "statement": "It's a cool forty-eight degrees tonight, and the moon is high over the porch.",
                "checks": [("thermometer", "48 F"), ("window_weather", "night_moon")],
            },
            {
                "name": "Vernon",
                "role": "the retired teacher",
                "statement": "Those muddy boot prints and the flat bicycle tire were already there at forty-eight degrees.",
                "checks": [("footprints", "muddy_boots"), ("bicycle_state", "flat_front_tire"), ("thermometer", "48 F")],
            },
        ],
        "culprit": "Thomas",
        "explanation": "Thomas claimed he cleared out the mailbox and left it empty, but envelopes are overflowing out of it.",
    },
    {
        "id": 40,
        "section": 4,
        "title": "The Final Clue in the Parlor",
        "setting": "parlor",
        "story": (
            "During the neighborhood Mystery Club's annual finale, the brass trophy cup vanished "
            "from the mantel while everyone was voting on the best detective. Five finalists stayed in the room."
        ),
        "facts": {
            "clock_time": "10:30",
            "fireplace_state": "unlit_cold",
            "chess_state": "mid_game",
            "scale_state": "balanced",
            "candle_state": "stub_melted",
            "calendar_date": "NOV 30",
        },
        "props": [
            {"type": "fireplace", "slot": "back_center", "state": "unlit_cold", "fact": "fireplace_state"},
            {"type": "wall_clock", "slot": "wall_left", "time": "10:30", "fact": "clock_time"},
            {"type": "calendar", "slot": "wall_right", "text": "NOV 30", "fact": "calendar_date"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "chess", "pos": "left", "state": "mid_game", "fact": "chess_state"},
                {"type": "scale", "pos": "center", "state": "balanced", "fact": "scale_state"},
                {"type": "candle", "pos": "right", "state": "stub_melted", "fact": "candle_state"},
            ]},
        ],
        "clue_fact": "chess_state",
        "suspects": [
            {
                "name": "Wanda",
                "role": "the club president",
                "statement": "We tallied the November 30th votes at ten-thirty while the fireplace stayed cold and unlit.",
                "checks": [("calendar_date", "NOV 30"), ("clock_time", "10:30"), ("fireplace_state", "unlit_cold")],
            },
            {
                "name": "Xander",
                "role": "the treasurer",
                "statement": "The brass balance scale in the center of the table is sitting perfectly level.",
                "checks": [("scale_state", "balanced")],
            },
            {
                "name": "Yvonne",
                "role": "the archivist",
                "statement": "The parlor candle burned all the way down to a melted stub during our long debate.",
                "checks": [("candle_state", "stub_melted")],
            },
            {
                "name": "Zachary",
                "role": "the defending champion",
                "statement": "Nobody played any games tonight — the chess set is still packed away inside its closed box!",
                "checks": [("chess_state", "packed_away")],
            },
            {
                "name": "Amelia",
                "role": "the newcomer",
                "statement": "At half past ten on November 30th, the hearth was unlit and the balance scale was even.",
                "checks": [("clock_time", "10:30"), ("calendar_date", "NOV 30"), ("fireplace_state", "unlit_cold"), ("scale_state", "balanced")],
            },
        ],
        "culprit": "Zachary",
        "explanation": "Zachary insisted the chess set was packed away in its closed box, but pieces are set up mid-game on the board.",
    },
]
