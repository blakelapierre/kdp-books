"""Worked example + Sections I (Gentle, 1-10) and II (Steady, 11-20) for Something Doesn't Add Up."""

EXAMPLE = {
    "id": 0,
    "section": 0,
    "title": "The Missing Blueberry Scone",
    "setting": "kitchen",
    "story": (
        "Aunt Marge set a warm tray of blueberry scones on the kitchen table at nine o'clock "
        "and stepped out to water the porch ferns. Five minutes later, one scone had vanished "
        "and crumbs were dusted across the cloth. Three family members had been near the kitchen."
    ),
    "facts": {
        "clock_time": "9:10",
        "window_weather": "sunny",
        "teapot_state": "steaming",
        "umbrella_state": "dry_folded",
        "pie_state": "one_missing",
    },
    "props": [
        {"type": "window", "slot": "back_center", "weather": "sunny", "fact": "window_weather"},
        {"type": "wall_clock", "slot": "wall_left", "time": "9:10", "fact": "clock_time"},
        {"type": "umbrella_stand", "slot": "floor_left", "state": "dry_folded", "fact": "umbrella_state"},
        {"type": "table_center", "slot": "table", "items": [
            {"type": "teapot", "pos": "left", "state": "steaming", "fact": "teapot_state"},
            {"type": "pastry_tray", "pos": "right", "state": "one_missing", "fact": "pie_state"},
        ]},
    ],
    "clue_fact": "umbrella_state",
    "suspects": [
        {
            "name": "Uncle Harold",
            "role": "reading the morning paper",
            "statement": "I only popped in around nine-ten to see if the tea was hot, and it was still steaming.",
            "checks": [("clock_time", "9:10"), ("teapot_state", "steaming")],
        },
        {
            "name": "Cousin Toby",
            "role": "heading out to the garden",
            "statement": "I dashed back inside to grab my umbrella because it's pouring rain out there!",
            "checks": [("window_weather", "rainy"), ("umbrella_state", "wet_puddle")],
        },
        {
            "name": "Nora",
            "role": "setting the porch chairs",
            "statement": "It's such a bright, sunny morning that I stayed out on the porch the whole time.",
            "checks": [("window_weather", "sunny")],
        },
    ],
    "culprit": "Cousin Toby",
    "explanation": "Toby claimed it was pouring rain, but the window shows bright sunshine and the umbrella is bone dry.",
}

SECTION_1 = [
    {
        "id": 1,
        "section": 1,
        "title": "The Unfinished Garden Mural",
        "setting": "town_square",
        "story": (
            "Someone accidentally leaned a fresh paint roller against the bakery's white picket fence "
            "this afternoon, leaving a wide stripe of sky blue. Three neighbors were working nearby "
            "in the village square."
        ),
        "facts": {
            "clock_tower_time": "2:15",
            "ground_surface": "dry_pavement",
            "shop_sign": "OPEN",
            "bench_item": "paint_bucket",
        },
        "props": [
            {"type": "clock_tower", "slot": "back_center", "time": "2:15", "fact": "clock_tower_time"},
            {"type": "shop_front", "slot": "back_left", "sign": "OPEN", "label": "BAKERY", "fact": "shop_sign"},
            {"type": "ground", "slot": "ground", "state": "dry_pavement", "fact": "ground_surface"},
            {"type": "park_bench", "slot": "mid_right", "item": "paint_bucket", "fact": "bench_item"},
        ],
        "clue_fact": "clock_tower_time",
        "suspects": [
            {
                "name": "Arthur",
                "role": "the sign painter",
                "statement": "Couldn't have been me — I painted until sunset, past six o'clock, and never stopped early.",
                "checks": [("clock_tower_time", "6:15")],
            },
            {
                "name": "Beatrice",
                "role": "the baker",
                "statement": "I was busy at the counter the whole time; my bakery sign is still flipped to Open.",
                "checks": [("shop_sign", "OPEN")],
            },
            {
                "name": "Sam",
                "role": "the mail carrier",
                "statement": "The pavement is completely dry, so I finished my afternoon route on foot with no trouble.",
                "checks": [("ground_surface", "dry_pavement")],
            },
        ],
        "culprit": "Arthur",
        "explanation": "Arthur claimed he worked past six o'clock, but the town clock tower reads 2:15.",
    },
    {
        "id": 2,
        "section": 1,
        "title": "The Muddy Hallway Runner",
        "setting": "porch",
        "story": (
            "Mrs. Finch found fresh shoe scuffs along her newly swept front entryway rug. "
            "Nobody owned up to walking straight across it without wiping their feet. "
            "Three visitors stopped by before lunch."
        ),
        "facts": {
            "window_weather": "sunny",
            "ground_surface": "dry_pavement",
            "mailbox_state": "flag_up",
            "umbrella_state": "dry_folded",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "sunny", "fact": "window_weather"},
            {"type": "porch_steps", "slot": "back_center", "ground": "dry_pavement", "fact": "ground_surface"},
            {"type": "mailbox", "slot": "mid_left", "state": "flag_up", "fact": "mailbox_state"},
            {"type": "umbrella_stand", "slot": "mid_right", "state": "dry_folded", "fact": "umbrella_state"},
        ],
        "clue_fact": "ground_surface",
        "suspects": [
            {
                "name": "Clara",
                "role": "the next-door neighbor",
                "statement": "I only dropped a letter in the box and flipped the red flag up so the carrier would see it.",
                "checks": [("mailbox_state", "flag_up")],
            },
            {
                "name": "Dennis",
                "role": "the delivery boy",
                "statement": "I had to hurry inside because it rained all morning and the walkway is soaked with puddles!",
                "checks": [("ground_surface", "wet_puddles"), ("window_weather", "rainy")],
            },
            {
                "name": "Evelyn",
                "role": "the book club friend",
                "statement": "My umbrella is still neatly folded and dry by the door because I never even needed it.",
                "checks": [("umbrella_state", "dry_folded")],
            },
        ],
        "culprit": "Dennis",
        "explanation": "Dennis blamed morning rain and puddles, but the sky is sunny and the walkway is bone dry.",
    },
    {
        "id": 3,
        "section": 1,
        "title": "The Late-Night Reading Lamp",
        "setting": "parlor",
        "story": (
            "Grandpa's bookmark was moved three chapters ahead in his mystery novel overnight. "
            "He suspects someone stayed up reading in the parlor after bedtime. "
            "Three houseguests gave their alibis at breakfast."
        ),
        "facts": {
            "candle_state": "stub_melted",
            "fireplace_state": "unlit_cold",
            "clock_time": "8:00",
            "book_state": "open_flat",
        },
        "props": [
            {"type": "fireplace", "slot": "back_center", "state": "unlit_cold", "fact": "fireplace_state"},
            {"type": "wall_clock", "slot": "wall_left", "time": "8:00", "fact": "clock_time"},
            {"type": "side_table", "slot": "mid_right", "items": [
                {"type": "candle", "pos": "left", "state": "stub_melted", "fact": "candle_state"},
                {"type": "book", "pos": "right", "state": "open_flat", "fact": "book_state"},
            ]},
        ],
        "clue_fact": "candle_state",
        "suspects": [
            {
                "name": "Mabel",
                "role": "the visiting aunt",
                "statement": "I barely glanced in here for one minute; I never lit the tall candle, it's still brand new.",
                "checks": [("candle_state", "tall_unlit")],
            },
            {
                "name": "Oscar",
                "role": "the nephew",
                "statement": "I didn't stay in the parlor because the fireplace was completely unlit and chilly.",
                "checks": [("fireplace_state", "unlit_cold")],
            },
            {
                "name": "Grace",
                "role": "the granddaughter",
                "statement": "When I came down at eight o'clock, the novel was already lying wide open on the side table.",
                "checks": [("clock_time", "8:00"), ("book_state", "open_flat")],
            },
        ],
        "culprit": "Mabel",
        "explanation": "Mabel said the candle was brand new and unlit, but it has burned all the way down to a melted stub.",
    },
    {
        "id": 4,
        "section": 1,
        "title": "The Open Bakery Door",
        "setting": "cafe",
        "story": (
            "A stray tabby cat wandered into Pip's Corner Bakery and licked the icing off a lemon bun. "
            "Someone left the shop unlocked before opening hours. "
            "Three early risers were on Maple Street."
        ),
        "facts": {
            "shop_sign": "CLOSED",
            "clock_time": "7:30",
            "cat_state": "by_counter",
            "chalkboard_text": "OPEN 8 AM",
        },
        "props": [
            {"type": "door_sign", "slot": "back_left", "sign": "CLOSED", "fact": "shop_sign"},
            {"type": "wall_clock", "slot": "wall_right", "time": "7:30", "fact": "clock_time"},
            {"type": "chalkboard", "slot": "back_center", "text": "OPEN 8 AM", "fact": "chalkboard_text"},
            {"type": "cat", "slot": "floor_right", "state": "by_counter", "fact": "cat_state"},
        ],
        "clue_fact": "shop_sign",
        "suspects": [
            {
                "name": "Henry",
                "role": "the early shopper",
                "statement": "I walked right in because the door sign clearly said OPEN!",
                "checks": [("shop_sign", "OPEN")],
            },
            {
                "name": "Pip",
                "role": "the baker",
                "statement": "It's only seven-thirty right now, and my board says we don't open until eight.",
                "checks": [("clock_time", "7:30"), ("chalkboard_text", "OPEN 8 AM")],
            },
            {
                "name": "Dot",
                "role": "the florist",
                "statement": "I peeked through the glass and spotted that cheeky tabby sitting right by the counter.",
                "checks": [("cat_state", "by_counter")],
            },
        ],
        "culprit": "Henry",
        "explanation": "Henry claimed the door sign said OPEN, but the sign hanging on the door clearly reads CLOSED.",
    },
    {
        "id": 5,
        "section": 1,
        "title": "The Missing Cherry Pie Slice",
        "setting": "kitchen",
        "story": (
            "Grandma baked a prize cherry pie for the church social and left it cooling on the counter. "
            "Before anyone could pack the basket, a neat triangle had disappeared from the tin. "
            "Three helpers were in the house."
        ),
        "facts": {
            "pie_state": "one_missing",
            "window_weather": "cloudy",
            "calendar_date": "MAY 14",
            "cat_state": "sleeping_rug",
        },
        "props": [
            {"type": "window", "slot": "back_center", "weather": "cloudy", "fact": "window_weather"},
            {"type": "calendar", "slot": "wall_left", "text": "MAY 14", "fact": "calendar_date"},
            {"type": "cat", "slot": "floor_left", "state": "sleeping_rug", "fact": "cat_state"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "pie", "pos": "center", "state": "one_missing", "fact": "pie_state"},
            ]},
        ],
        "clue_fact": "pie_state",
        "suspects": [
            {
                "name": "Walter",
                "role": "the pie judge",
                "statement": "Don't worry, I just checked the kitchen and the whole pie is still completely untouched!",
                "checks": [("pie_state", "whole")],
            },
            {
                "name": "Lucy",
                "role": "the niece",
                "statement": "Even the cat didn't touch it — Whiskers has been curled up asleep on the rug.",
                "checks": [("cat_state", "sleeping_rug")],
            },
            {
                "name": "Ben",
                "role": "the neighbor",
                "statement": "I came by for the May 14th social and noticed the sky outside is overcast and cloudy.",
                "checks": [("calendar_date", "MAY 14"), ("window_weather", "cloudy")],
            },
        ],
        "culprit": "Walter",
        "explanation": "Walter insisted the whole pie was untouched, but a clear slice is already missing from the tin.",
    },
    {
        "id": 6,
        "section": 1,
        "title": "The Forgotten Garden Gate",
        "setting": "garden",
        "story": (
            "Mr. Moss's prize tulip bed was nibbled by a wandering neighborhood rabbit this morning. "
            "Somebody forgot to latch the wooden garden gate after leaving the yard. "
            "Three people visited the greenhouse."
        ),
        "facts": {
            "gate_state": "open",
            "watering_can": "upright_dry",
            "window_weather": "sunny",
            "basket_state": "full_apples",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "sunny", "fact": "window_weather"},
            {"type": "garden_gate", "slot": "back_center", "state": "open", "fact": "gate_state"},
            {"type": "watering_can", "slot": "floor_left", "state": "upright_dry", "fact": "watering_can"},
            {"type": "basket", "slot": "floor_right", "state": "full_apples", "fact": "basket_state"},
        ],
        "clue_fact": "gate_state",
        "suspects": [
            {
                "name": "Fred",
                "role": "the orchard hand",
                "statement": "I set my basket of apples by the path and headed straight back to the barn.",
                "checks": [("basket_state", "full_apples")],
            },
            {
                "name": "Iris",
                "role": "the gardener",
                "statement": "It wasn't me — I pulled the wooden gate tight shut and latched it behind me!",
                "checks": [("gate_state", "closed")],
            },
            {
                "name": "June",
                "role": "the botanist",
                "statement": "I didn't even water today; the metal watering can is still sitting upright and dry.",
                "checks": [("watering_can", "upright_dry")],
            },
        ],
        "culprit": "Iris",
        "explanation": "Iris claimed she shut and latched the gate, but the garden gate is standing wide open.",
    },
    {
        "id": 7,
        "section": 1,
        "title": "The Wrong Birthday Card",
        "setting": "study",
        "story": (
            "A surprise birthday card was slipped under the librarian's office door a whole month early. "
            "Everyone at the library swore they checked the wall calendar first. "
            "Three staff members were on duty."
        ),
        "facts": {
            "calendar_date": "JUNE 5",
            "lamp_state": "on_glowing",
            "book_state": "closed_stack",
            "envelope_state": "sealed",
        },
        "props": [
            {"type": "calendar", "slot": "wall_left", "text": "JUNE 5", "fact": "calendar_date"},
            {"type": "desk_center", "slot": "table", "items": [
                {"type": "lamp", "pos": "left", "state": "on_glowing", "fact": "lamp_state"},
                {"type": "book", "pos": "center", "state": "closed_stack", "fact": "book_state"},
                {"type": "envelope", "pos": "right", "state": "sealed", "fact": "envelope_state"},
            ]},
        ],
        "clue_fact": "calendar_date",
        "suspects": [
            {
                "name": "Miriam",
                "role": "the cataloger",
                "statement": "I left the stack of reference books neatly closed right in the middle of the desk.",
                "checks": [("book_state", "closed_stack")],
            },
            {
                "name": "Norman",
                "role": "the page",
                "statement": "I looked right at the wall calendar and it definitely said July 5th!",
                "checks": [("calendar_date", "JULY 5")],
            },
            {
                "name": "Olive",
                "role": "the clerk",
                "statement": "The desk lamp was switched on and the envelope was still neatly sealed when I walked past.",
                "checks": [("lamp_state", "on_glowing"), ("envelope_state", "sealed")],
            },
        ],
        "culprit": "Norman",
        "explanation": "Norman said the wall calendar read July 5th, but it clearly says JUNE 5.",
    },
    {
        "id": 8,
        "section": 1,
        "title": "The Chilly Teapot",
        "setting": "cafe",
        "story": (
            "Miss Maple ordered chamomile tea at the Clover Leaf Tea Room, only to find the pot "
            "completely cold and half-empty on the counter. Someone had already poured themselves a mug. "
            "Three volunteers were running the counter."
        ),
        "facts": {
            "teapot_state": "cold_empty",
            "clock_time": "3:00",
            "vase_state": "intact_flowers",
            "chalkboard_text": "TEA $2",
        },
        "props": [
            {"type": "wall_clock", "slot": "wall_left", "time": "3:00", "fact": "clock_time"},
            {"type": "chalkboard", "slot": "back_center", "text": "TEA $2", "fact": "chalkboard_text"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "teapot", "pos": "left", "state": "cold_empty", "fact": "teapot_state"},
                {"type": "vase", "pos": "right", "state": "intact_flowers", "fact": "vase_state"},
            ]},
        ],
        "clue_fact": "teapot_state",
        "suspects": [
            {
                "name": "Peggy",
                "role": "the cashier",
                "statement": "I updated the chalkboard price to two dollars right before three o'clock.",
                "checks": [("chalkboard_text", "TEA $2"), ("clock_time", "3:00")],
            },
            {
                "name": "Quentin",
                "role": "the server",
                "statement": "I haven't touched it — look, the teapot is still piping hot with steam rising from the spout!",
                "checks": [("teapot_state", "steaming")],
            },
            {
                "name": "Rose",
                "role": "the florist",
                "statement": "I only set the fresh vase of daisies on the table and stepped right back out.",
                "checks": [("vase_state", "intact_flowers")],
            },
        ],
        "culprit": "Quentin",
        "explanation": "Quentin claimed steam was rising from a piping-hot pot, but the teapot has no steam at all.",
    },
    {
        "id": 9,
        "section": 1,
        "title": "The Borrowed Bicycle",
        "setting": "porch",
        "story": (
            "Leo's green touring bicycle was leaning against the wrong side of the hedge when he came "
            "back from the hardware store. Someone had tried to take it for a spin down the lane. "
            "Three cousins were hanging around the yard."
        ),
        "facts": {
            "bicycle_state": "flat_front_tire",
            "window_weather": "sunny",
            "mailbox_state": "flag_down",
            "gate_state": "closed",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "sunny", "fact": "window_weather"},
            {"type": "garden_gate", "slot": "back_left", "state": "closed", "fact": "gate_state"},
            {"type": "mailbox", "slot": "back_right", "state": "flag_down", "fact": "mailbox_state"},
            {"type": "bicycle", "slot": "mid_center", "state": "flat_front_tire", "fact": "bicycle_state"},
        ],
        "clue_fact": "bicycle_state",
        "suspects": [
            {
                "name": "Theo",
                "role": "the eldest cousin",
                "statement": "I rode it all the way to the corner store and back — both tires rolled smooth as silk!",
                "checks": [("bicycle_state", "inflated")],
            },
            {
                "name": "Uma",
                "role": "the middle cousin",
                "statement": "I checked the mailbox and the little flag was already down, so I went inside.",
                "checks": [("mailbox_state", "flag_down")],
            },
            {
                "name": "Victor",
                "role": "the youngest cousin",
                "statement": "I didn't leave the yard; the front gate stayed closed the whole afternoon.",
                "checks": [("gate_state", "closed")],
            },
        ],
        "culprit": "Theo",
        "explanation": "Theo boasted he rode it smoothly to the store, but the bicycle's front tire is completely flat.",
    },
    {
        "id": 10,
        "section": 1,
        "title": "The Cracked Flower Vase",
        "setting": "parlor",
        "story": (
            "A porcelain vase on the parlor table developed a jagged crack down its side during "
            "the afternoon bridge club. Nobody wanted to admit bumping the table. "
            "Three club members were tidying up."
        ),
        "facts": {
            "vase_state": "cracked",
            "clock_time": "4:30",
            "window_weather": "rainy",
            "cat_state": "none",
        },
        "props": [
            {"type": "window", "slot": "back_center", "weather": "rainy", "fact": "window_weather"},
            {"type": "wall_clock", "slot": "wall_left", "time": "4:30", "fact": "clock_time"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "vase", "pos": "center", "state": "cracked", "fact": "vase_state"},
            ]},
        ],
        "clue_fact": "vase_state",
        "suspects": [
            {
                "name": "Winnie",
                "role": "the club secretary",
                "statement": "It started raining outside around four-thirty, so we stayed indoors by the table.",
                "checks": [("window_weather", "rainy"), ("clock_time", "4:30")],
            },
            {
                "name": "Xavier",
                "role": "the scorekeeper",
                "statement": "I looked right at the vase before leaving and there wasn't a single crack on it!",
                "checks": [("vase_state", "intact_flowers")],
            },
            {
                "name": "Yvette",
                "role": "the hostess",
                "statement": "You can't blame my cat either — she isn't even in the parlor right now.",
                "checks": [("cat_state", "none")],
            },
        ],
        "culprit": "Xavier",
        "explanation": "Xavier claimed the vase had no crack at all, yet a clear jagged crack runs right down its side.",
    },
]

SECTION_2 = [
    {
        "id": 11,
        "section": 2,
        "title": "The Pawprints on the Porch",
        "setting": "porch",
        "story": (
            "Fresh tracks crossed Mrs. Berry's freshly painted porch steps before the gray paint "
            "had finished drying. Four neighbors stopped by to admire the new coat."
        ),
        "facts": {
            "footprints": "cat_prints",
            "mailbox_state": "empty",
            "window_weather": "sunny",
            "thermometer": "72 F",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "sunny", "fact": "window_weather"},
            {"type": "porch_steps", "slot": "back_center", "footprints": "cat_prints", "fact": "footprints"},
            {"type": "thermometer", "slot": "wall_right", "temp": "72 F", "fact": "thermometer"},
            {"type": "mailbox", "slot": "mid_left", "state": "empty", "fact": "mailbox_state"},
        ],
        "clue_fact": "footprints",
        "suspects": [
            {
                "name": "Albert",
                "role": "the postman",
                "statement": "The mailbox is empty because I haven't dropped off the afternoon bundle yet.",
                "checks": [("mailbox_state", "empty")],
            },
            {
                "name": "Bonnie",
                "role": "the neighbor",
                "statement": "It's a lovely seventy-two degrees out, so the paint should dry fast in this sunshine.",
                "checks": [("thermometer", "72 F"), ("window_weather", "sunny")],
            },
            {
                "name": "Carl",
                "role": "the handyman",
                "statement": "Must have been a workman in heavy square-heeled boots — look at those big boot prints!",
                "checks": [("footprints", "muddy_boots")],
            },
            {
                "name": "Dora",
                "role": "the baker",
                "statement": "I stayed down on the sidewalk and admired the sunny afternoon from the curb.",
                "checks": [("window_weather", "sunny")],
            },
        ],
        "culprit": "Carl",
        "explanation": "Carl blamed heavy boot prints, but the tracks across the steps are clearly tiny cat pawprints.",
    },
    {
        "id": 12,
        "section": 2,
        "title": "The Chilly Greenhouse",
        "setting": "garden",
        "story": (
            "The orchid table inside the community greenhouse was left uncovered overnight, and "
            "someone forgot to close the skylight vent. Four volunteers checked the greenhouse this morning."
        ),
        "facts": {
            "thermometer": "38 F",
            "watering_can": "tipped_puddle",
            "window_weather": "snowy",
            "potted_plant": "blooming",
        },
        "props": [
            {"type": "window", "slot": "back_center", "weather": "snowy", "fact": "window_weather"},
            {"type": "thermometer", "slot": "wall_left", "temp": "38 F", "fact": "thermometer"},
            {"type": "watering_can", "slot": "floor_left", "state": "tipped_puddle", "fact": "watering_can"},
            {"type": "potted_plant", "slot": "mid_right", "state": "blooming", "fact": "potted_plant"},
        ],
        "clue_fact": "thermometer",
        "suspects": [
            {
                "name": "Edgar",
                "role": "the treasurer",
                "statement": "I left the vent cracked on purpose because the wall thermometer read a tropical 78 degrees!",
                "checks": [("thermometer", "78 F")],
            },
            {
                "name": "Faye",
                "role": "the florist",
                "statement": "It's snowing outside the glass, so I hurried in to check on the orchids.",
                "checks": [("window_weather", "snowy")],
            },
            {
                "name": "Gordon",
                "role": "the caretaker",
                "statement": "Someone also knocked over the watering can — there's a puddle right beside it.",
                "checks": [("watering_can", "tipped_puddle")],
            },
            {
                "name": "Hannah",
                "role": "the botanist",
                "statement": "Luckily the main potted orchid is still blooming nicely despite the chill.",
                "checks": [("potted_plant", "blooming")],
            },
        ],
        "culprit": "Edgar",
        "explanation": "Edgar claimed the thermometer read 78°F, but it clearly shows a chilly 38°F.",
    },
    {
        "id": 13,
        "section": 2,
        "title": "The Disappearing Lemon Tart",
        "setting": "cafe",
        "story": (
            "At the Willow Street Bakehouse, the daily special was supposed to be strawberry shortcake, "
            "yet a customer insisted she saw a completely different dessert advertised on the board. "
            "Four regulars were sitting near the counter."
        ),
        "facts": {
            "chalkboard_text": "LEMON TART",
            "clock_time": "11:45",
            "cup_state": "two_cups",
            "shop_sign": "OPEN",
        },
        "props": [
            {"type": "chalkboard", "slot": "back_center", "text": "LEMON TART", "fact": "chalkboard_text"},
            {"type": "wall_clock", "slot": "wall_left", "time": "11:45", "fact": "clock_time"},
            {"type": "door_sign", "slot": "back_right", "sign": "OPEN", "fact": "shop_sign"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "cup", "pos": "center", "state": "two_cups", "fact": "cup_state"},
            ]},
        ],
        "clue_fact": "clock_time",
        "suspects": [
            {
                "name": "Ivan",
                "role": "the tea drinker",
                "statement": "My sister and I ordered two cups and left them right on the center table.",
                "checks": [("cup_state", "two_cups")],
            },
            {
                "name": "Julia",
                "role": "the baker's cousin",
                "statement": "The shop sign says OPEN and the board definitely says LEMON TART today.",
                "checks": [("shop_sign", "OPEN"), ("chalkboard_text", "LEMON TART")],
            },
            {
                "name": "Keith",
                "role": "the delivery driver",
                "statement": "I couldn't have changed the board — I didn't arrive until well past two o'clock!",
                "checks": [("clock_time", "2:15")],
            },
            {
                "name": "Lila",
                "role": "the regular",
                "statement": "It isn't even noon yet, and the board already lists Lemon Tart as the special.",
                "checks": [("clock_time", "11:45"), ("chalkboard_text", "LEMON TART")],
            },
        ],
        "culprit": "Keith",
        "explanation": "Keith claimed he arrived past two o'clock, but the wall clock shows it is only 11:45.",
    },
    {
        "id": 14,
        "section": 2,
        "title": "The Unmailed Postcard",
        "setting": "study",
        "story": (
            "Grandma's holiday postcard to her sister in Vermont never reached the post office "
            "and turned up back on the writing desk. Four relatives had offered to mail it."
        ),
        "facts": {
            "envelope_state": "unstamped",
            "glasses_state": "on_desk",
            "keys_state": "on_hook",
            "clock_time": "1:20",
        },
        "props": [
            {"type": "wall_clock", "slot": "wall_left", "time": "1:20", "fact": "clock_time"},
            {"type": "key_hook", "slot": "wall_right", "state": "on_hook", "fact": "keys_state"},
            {"type": "desk_center", "slot": "table", "items": [
                {"type": "envelope", "pos": "left", "state": "unstamped", "fact": "envelope_state"},
                {"type": "glasses", "pos": "right", "state": "on_desk", "fact": "glasses_state"},
            ]},
        ],
        "clue_fact": "envelope_state",
        "suspects": [
            {
                "name": "Martin",
                "role": "the son-in-law",
                "statement": "I didn't take the car out — the house keys are still hanging right on the wall hook.",
                "checks": [("keys_state", "on_hook")],
            },
            {
                "name": "Nellie",
                "role": "the granddaughter",
                "statement": "I put a brand-new stamp right in the top corner of the envelope before setting it down!",
                "checks": [("envelope_state", "stamped")],
            },
            {
                "name": "Owen",
                "role": "the neighbor",
                "statement": "Grandma's reading glasses were sitting right beside the letter at one-twenty.",
                "checks": [("glasses_state", "on_desk"), ("clock_time", "1:20")],
            },
            {
                "name": "Paula",
                "role": "the sister",
                "statement": "I just stepped in at one-twenty and saw the keys hadn't moved from the hook.",
                "checks": [("clock_time", "1:20"), ("keys_state", "on_hook")],
            },
        ],
        "culprit": "Nellie",
        "explanation": "Nellie insisted she put a stamp in the corner, but the envelope is completely unstamped.",
    },
    {
        "id": 15,
        "section": 2,
        "title": "The Tangled Yarn Basket",
        "setting": "parlor",
        "story": (
            "Aunt Ruth's half-knitted wool scarf was unraveled into a loose heap beside the armchair. "
            "Someone had been fiddling with her knitting basket while she answered the phone. "
            "Four guests were in the living room."
        ),
        "facts": {
            "knitting_state": "tangled_yarn",
            "fireplace_state": "blazing",
            "cat_state": "sleeping_rug",
            "lamp_state": "off",
        },
        "props": [
            {"type": "fireplace", "slot": "back_center", "state": "blazing", "fact": "fireplace_state"},
            {"type": "cat", "slot": "floor_left", "state": "sleeping_rug", "fact": "cat_state"},
            {"type": "side_table", "slot": "mid_right", "items": [
                {"type": "lamp", "pos": "left", "state": "off", "fact": "lamp_state"},
                {"type": "knitting", "pos": "right", "state": "tangled_yarn", "fact": "knitting_state"},
            ]},
        ],
        "clue_fact": "fireplace_state",
        "suspects": [
            {
                "name": "Ralph",
                "role": "the brother",
                "statement": "I froze in here because the fireplace was completely unlit, so I went to fetch a sweater!",
                "checks": [("fireplace_state", "unlit_cold")],
            },
            {
                "name": "Sylvia",
                "role": "the friend",
                "statement": "The table lamp was off, and the yarn was already tangled when I sat down.",
                "checks": [("lamp_state", "off"), ("knitting_state", "tangled_yarn")],
            },
            {
                "name": "Toby",
                "role": "the nephew",
                "statement": "Barnaby the cat has been fast asleep on the rug the entire time.",
                "checks": [("cat_state", "sleeping_rug")],
            },
            {
                "name": "Ursula",
                "role": "the neighbor",
                "statement": "The fire was roaring so warmly that nobody even bothered turning on the side lamp.",
                "checks": [("fireplace_state", "blazing"), ("lamp_state", "off")],
            },
        ],
        "culprit": "Ralph",
        "explanation": "Ralph claimed the fireplace was unlit and freezing, but a bright fire is blazing in the hearth.",
    },
    {
        "id": 16,
        "section": 2,
        "title": "The Empty Birdhouse",
        "setting": "garden",
        "story": (
            "The little wooden latch on the courtyard birdcage was left unhooked, and Mr. Wren's "
            "tame canary fluttered out into the apple tree. Four people were enjoying the patio."
        ),
        "facts": {
            "birdcage_state": "door_open_empty",
            "window_weather": "sunny",
            "basket_state": "empty",
            "potted_plant": "wilted_dry",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "sunny", "fact": "window_weather"},
            {"type": "birdcage", "slot": "back_center", "state": "door_open_empty", "fact": "birdcage_state"},
            {"type": "basket", "slot": "floor_left", "state": "empty", "fact": "basket_state"},
            {"type": "potted_plant", "slot": "floor_right", "state": "wilted_dry", "fact": "potted_plant"},
        ],
        "clue_fact": "birdcage_state",
        "suspects": [
            {
                "name": "Vera",
                "role": "the birdwatcher",
                "statement": "I was only checking on the potted fern — poor thing is drooping and dry.",
                "checks": [("potted_plant", "wilted_dry")],
            },
            {
                "name": "Warren",
                "role": "the cousin",
                "statement": "Don't be silly, I just looked — the cage door is shut tight and the bird is still inside!",
                "checks": [("birdcage_state", "bird_inside")],
            },
            {
                "name": "Xena",
                "role": "the artist",
                "statement": "I came out to sketch in the sunshine and noticed the picnic basket was already empty.",
                "checks": [("window_weather", "sunny"), ("basket_state", "empty")],
            },
            {
                "name": "Yusuf",
                "role": "the gardener",
                "statement": "The sun is bright today, which is why that potted plant wilted so quickly.",
                "checks": [("window_weather", "sunny"), ("potted_plant", "wilted_dry")],
            },
        ],
        "culprit": "Warren",
        "explanation": "Warren swore the cage door was shut with the bird inside, but the door is wide open and the cage is empty.",
    },
    {
        "id": 17,
        "section": 2,
        "title": "The Spilled Turpentine",
        "setting": "studio",
        "story": (
            "In the community art room, a jar of blue paint tipped over onto the drop cloth "
            "during lunch break. Four painters were sharing the studio."
        ),
        "facts": {
            "easel_state": "blank_canvas",
            "window_weather": "rainy",
            "clock_time": "12:30",
            "broom_state": "leaning_dry",
        },
        "props": [
            {"type": "window", "slot": "back_left", "weather": "rainy", "fact": "window_weather"},
            {"type": "wall_clock", "slot": "wall_right", "time": "12:30", "fact": "clock_time"},
            {"type": "easel", "slot": "mid_center", "state": "blank_canvas", "fact": "easel_state"},
            {"type": "broom", "slot": "floor_right", "state": "leaning_dry", "fact": "broom_state"},
        ],
        "clue_fact": "easel_state",
        "suspects": [
            {
                "name": "Zelda",
                "role": "the watercolorist",
                "statement": "I stood at the easel all morning and finished a whole mountain landscape on that canvas!",
                "checks": [("easel_state", "wet_landscape")],
            },
            {
                "name": "Amos",
                "role": "the sculptor",
                "statement": "It's twelve-thirty now and the rain is still tapping against the studio window.",
                "checks": [("clock_time", "12:30"), ("window_weather", "rainy")],
            },
            {
                "name": "Bess",
                "role": "the teacher",
                "statement": "Nobody swept up after lunch; the broom is still leaning dry against the wall.",
                "checks": [("broom_state", "leaning_dry")],
            },
            {
                "name": "Clyde",
                "role": "the framer",
                "statement": "I popped in at half past noon because the rain drove me indoors.",
                "checks": [("clock_time", "12:30"), ("window_weather", "rainy")],
            },
        ],
        "culprit": "Zelda",
        "explanation": "Zelda claimed she painted a whole mountain landscape, but the canvas on the easel is completely blank.",
    },
    {
        "id": 18,
        "section": 2,
        "title": "The Late Afternoon Train",
        "setting": "station",
        "story": (
            "A passenger accidentally picked up the wrong plaid suitcase from the Oakridge Station "
            "waiting bench. Four travelers were waiting on the platform."
        ),
        "facts": {
            "departure_board": "4:15 DELAYED",
            "clock_time": "4:05",
            "umbrella_state": "wet_puddle",
            "coat_rack": "scarf_hanging",
        },
        "props": [
            {"type": "departure_board", "slot": "back_center", "text": "4:15 DELAYED", "fact": "departure_board"},
            {"type": "wall_clock", "slot": "wall_left", "time": "4:05", "fact": "clock_time"},
            {"type": "umbrella_stand", "slot": "floor_left", "state": "wet_puddle", "fact": "umbrella_state"},
            {"type": "coat_rack", "slot": "floor_right", "state": "scarf_hanging", "fact": "coat_rack"},
        ],
        "clue_fact": "departure_board",
        "suspects": [
            {
                "name": "Della",
                "role": "the commuter",
                "statement": "I hung my wool scarf on the rack while I checked the platform clock at four-oh-five.",
                "checks": [("coat_rack", "scarf_hanging"), ("clock_time", "4:05")],
            },
            {
                "name": "Ernie",
                "role": "the salesman",
                "statement": "I grabbed my bag in a rush because the board said the 4:15 train was ON TIME!",
                "checks": [("departure_board", "4:15 ON TIME")],
            },
            {
                "name": "Flora",
                "role": "the violinist",
                "statement": "My umbrella is still dripping a puddle by the stand from my walk to the station.",
                "checks": [("umbrella_state", "wet_puddle")],
            },
            {
                "name": "Gus",
                "role": "the stationmaster",
                "statement": "It's four-oh-five, and someone forgot a striped scarf right on the waiting-room rack.",
                "checks": [("clock_time", "4:05"), ("coat_rack", "scarf_hanging")],
            },
        ],
        "culprit": "Ernie",
        "explanation": "Ernie said the board showed the 4:15 train ON TIME, but the board clearly reads 4:15 DELAYED.",
    },
    {
        "id": 19,
        "section": 2,
        "title": "The Short-Weight Flour Sack",
        "setting": "kitchen",
        "story": (
            "The baker's apprentice noticed two cups of sugar missing from the pantry tin before "
            "the cinnamon roll batch was mixed. Four helpers were in the kitchen."
        ),
        "facts": {
            "scale_state": "tilted_left",
            "calendar_date": "OCT 9",
            "teapot_state": "steaming",
            "pie_state": "whole",
        },
        "props": [
            {"type": "calendar", "slot": "wall_left", "text": "OCT 9", "fact": "calendar_date"},
            {"type": "table_center", "slot": "table", "items": [
                {"type": "scale", "pos": "left", "state": "tilted_left", "fact": "scale_state"},
                {"type": "teapot", "pos": "center", "state": "steaming", "fact": "teapot_state"},
                {"type": "pie", "pos": "right", "state": "whole", "fact": "pie_state"},
            ]},
        ],
        "clue_fact": "scale_state",
        "suspects": [
            {
                "name": "Hazel",
                "role": "the pastry cook",
                "statement": "The apple pie on the right is still whole, and the kettle of tea is steaming hot.",
                "checks": [("pie_state", "whole"), ("teapot_state", "steaming")],
            },
            {
                "name": "Ira",
                "role": "the apprentice",
                "statement": "I balanced the kitchen scale perfectly level before I stepped into the storeroom!",
                "checks": [("scale_state", "balanced")],
            },
            {
                "name": "Jody",
                "role": "the grocer",
                "statement": "I delivered the October 9th flour order and didn't touch the sugar tin.",
                "checks": [("calendar_date", "OCT 9")],
            },
            {
                "name": "Kira",
                "role": "the dishwasher",
                "statement": "I only boiled water for tea — you can still see the steam curling from the pot.",
                "checks": [("teapot_state", "steaming")],
            },
        ],
        "culprit": "Ira",
        "explanation": "Ira claimed the kitchen scale was balanced level, but the beam is sharply tilted down to the left.",
    },
    {
        "id": 20,
        "section": 2,
        "title": "The Unhooked Dog Leash",
        "setting": "porch",
        "story": (
            "Barnaby the beagle trotted down the street to visit the butcher shop all by himself. "
            "Someone had unclipped his leash from the porch hook. Four family members were home."
        ),
        "facts": {
            "keys_state": "missing",
            "coat_rack": "empty",
            "window_weather": "cloudy",
            "gate_state": "open",
        },
        "props": [
            {"type": "sky", "slot": "sky", "weather": "cloudy", "fact": "window_weather"},
            {"type": "garden_gate", "slot": "back_center", "state": "open", "fact": "gate_state"},
            {"type": "key_hook", "slot": "wall_left", "state": "missing", "fact": "keys_state"},
            {"type": "coat_rack", "slot": "mid_right", "state": "empty", "fact": "coat_rack"},
        ],
        "clue_fact": "keys_state",
        "suspects": [
            {
                "name": "Lester",
                "role": "the uncle",
                "statement": "The coat rack is completely empty, so I didn't even grab my jacket.",
                "checks": [("coat_rack", "empty")],
            },
            {
                "name": "Mona",
                "role": "the sister",
                "statement": "I didn't take Barnaby anywhere — look, his leash and keys are still hanging on the hook!",
                "checks": [("keys_state", "on_hook")],
            },
            {
                "name": "Ned",
                "role": "the brother",
                "statement": "It looked cloudy outside, so I stayed on the sofa reading comics.",
                "checks": [("window_weather", "cloudy")],
            },
            {
                "name": "Opal",
                "role": "the mom",
                "statement": "I noticed the garden gate standing wide open just a minute ago.",
                "checks": [("gate_state", "open")],
            },
        ],
        "culprit": "Mona",
        "explanation": "Mona claimed the keys and leash were still hanging on the hook, but the wall hook is completely bare.",
    },
]
