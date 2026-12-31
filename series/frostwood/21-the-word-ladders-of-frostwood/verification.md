# Verification: The Word Ladders of Frostwood

Independent verifier src/verify.py (does not import the generator). Seed 20261231, PYTHONHASHSEED=0.

The verifier expands complete paths layer by layer. It finds the shortest ladder and every ladder of that length, using only the start word, the end word and the puzzle's printed word list. Each change replaces exactly one letter and keeps all letters in their positions. It also checks the worked example, vocabulary, answer walk-throughs, hints, difficulty bands, branching, duplicate puzzles, and a no-Christmas / no-violence word scan.

**Result: 120 of 120 puzzles pass. Failures: 0. Duplicates: 0. Total reported errors: 0.**

Final EPUB: re-solved 120 puzzles from their printed word lists, checked printed answers, hint and answer links and return links, and checked 665 internal links and resources.

| Band | Puzzles | Letters | Shortest ladder (changes) | Words in list | Minimum branching | Pass |
|---|---|---|---|---|---|---|
| Easy | 30 | 4 | 3 | 5 | 2 | 30/30 |
| Medium | 30 | 4 | 4 | 8 | 3 | 30/30 |
| Hard | 30 | 4 | 5 | 11 | 4 | 30/30 |
| Expert | 30 | 5 | 5 or 6 | 13 or 14 | 5 | 30/30 |

Branching counts the extra connections of words along the answer ladder, beyond the connections needed by the answer itself.

| No. | Band | Start → end | Letters | Shortest changes | List size | Branching | Shortest solutions | Result |
|---|---|---|---|---|---|---|---|---|
| 1 | Easy | TIME → HERE | 4 | 3 | 5 | 5 | 1 | PASS |
| 2 | Easy | CALL → FILM | 4 | 3 | 5 | 4 | 1 | PASS |
| 3 | Easy | DISH → WIPE | 4 | 3 | 5 | 3 | 1 | PASS |
| 4 | Easy | LAKE → CARS | 4 | 3 | 5 | 4 | 1 | PASS |
| 5 | Easy | CAKE → CUPS | 4 | 3 | 5 | 4 | 1 | PASS |
| 6 | Easy | WIND → SONG | 4 | 3 | 5 | 5 | 1 | PASS |
| 7 | Easy | LAMP → CAKE | 4 | 3 | 5 | 4 | 1 | PASS |
| 8 | Easy | WIND → WALL | 4 | 3 | 5 | 3 | 1 | PASS |
| 9 | Easy | LEAF → HELD | 4 | 3 | 5 | 4 | 1 | PASS |
| 10 | Easy | ROLL → HOME | 4 | 3 | 5 | 4 | 1 | PASS |
| 11 | Easy | ROLL → TALK | 4 | 3 | 5 | 4 | 1 | PASS |
| 12 | Easy | HULL → MAIL | 4 | 3 | 5 | 4 | 1 | PASS |
| 13 | Easy | SENT → WAIT | 4 | 3 | 5 | 4 | 1 | PASS |
| 14 | Easy | THAN → COAT | 4 | 3 | 5 | 4 | 1 | PASS |
| 15 | Easy | SOME → HOLD | 4 | 3 | 5 | 5 | 1 | PASS |
| 16 | Easy | SING → MILK | 4 | 3 | 5 | 3 | 1 | PASS |
| 17 | Easy | WALK → TAPE | 4 | 3 | 5 | 3 | 1 | PASS |
| 18 | Easy | HAND → BACK | 4 | 3 | 5 | 5 | 1 | PASS |
| 19 | Easy | PINE → LAKE | 4 | 3 | 5 | 3 | 1 | PASS |
| 20 | Easy | PATH → MAKE | 4 | 3 | 5 | 3 | 1 | PASS |
| 21 | Easy | ROAD → SEAL | 4 | 3 | 5 | 4 | 1 | PASS |
| 22 | Easy | CODE → CAMP | 4 | 3 | 5 | 3 | 1 | PASS |
| 23 | Easy | SITS → LEGS | 4 | 3 | 5 | 4 | 1 | PASS |
| 24 | Easy | CARD → SAME | 4 | 3 | 5 | 4 | 1 | PASS |
| 25 | Easy | FACE → EAST | 4 | 3 | 5 | 4 | 1 | PASS |
| 26 | Easy | BEND → SEEN | 4 | 3 | 5 | 5 | 1 | PASS |
| 27 | Easy | SING → HAND | 4 | 3 | 5 | 5 | 1 | PASS |
| 28 | Easy | RING → WILD | 4 | 3 | 5 | 4 | 1 | PASS |
| 29 | Easy | TEST → BELL | 4 | 3 | 5 | 3 | 1 | PASS |
| 30 | Easy | MAIN → BALL | 4 | 3 | 5 | 4 | 1 | PASS |
| 31 | Medium | LOAD → NEAR | 4 | 4 | 8 | 7 | 1 | PASS |
| 32 | Medium | HOME → POST | 4 | 4 | 8 | 8 | 1 | PASS |
| 33 | Medium | MAIL → HAND | 4 | 4 | 8 | 7 | 1 | PASS |
| 34 | Medium | GOLD → SALT | 4 | 4 | 8 | 7 | 1 | PASS |
| 35 | Medium | BOOK → TILL | 4 | 4 | 8 | 7 | 1 | PASS |
| 36 | Medium | CARD → LAMP | 4 | 4 | 8 | 7 | 1 | PASS |
| 37 | Medium | PATH → GAVE | 4 | 4 | 8 | 8 | 1 | PASS |
| 38 | Medium | BEAR → ROAD | 4 | 4 | 8 | 9 | 1 | PASS |
| 39 | Medium | GOLD → CALL | 4 | 4 | 8 | 8 | 1 | PASS |
| 40 | Medium | RICE → WORE | 4 | 4 | 8 | 6 | 1 | PASS |
| 41 | Medium | MILK → PAGE | 4 | 4 | 8 | 7 | 1 | PASS |
| 42 | Medium | LAKE → PATH | 4 | 4 | 8 | 7 | 1 | PASS |
| 43 | Medium | COLD → READ | 4 | 4 | 8 | 8 | 1 | PASS |
| 44 | Medium | RICE → HILL | 4 | 4 | 8 | 6 | 1 | PASS |
| 45 | Medium | MOON → FOLK | 4 | 4 | 8 | 6 | 1 | PASS |
| 46 | Medium | ROAD → MEAN | 4 | 4 | 8 | 7 | 1 | PASS |
| 47 | Medium | POST → FILE | 4 | 4 | 8 | 5 | 1 | PASS |
| 48 | Medium | KIND → HILL | 4 | 4 | 8 | 7 | 1 | PASS |
| 49 | Medium | DAYS → BOSS | 4 | 4 | 8 | 7 | 1 | PASS |
| 50 | Medium | DISH → SIDE | 4 | 4 | 8 | 7 | 1 | PASS |
| 51 | Medium | MEAL → WALL | 4 | 4 | 8 | 8 | 1 | PASS |
| 52 | Medium | GOAT → BOND | 4 | 4 | 8 | 7 | 1 | PASS |
| 53 | Medium | NEST → BOOT | 4 | 4 | 8 | 5 | 1 | PASS |
| 54 | Medium | DAYS → POST | 4 | 4 | 8 | 6 | 1 | PASS |
| 55 | Medium | THEN → CORN | 4 | 4 | 8 | 6 | 1 | PASS |
| 56 | Medium | SHOP → FLIP | 4 | 4 | 8 | 5 | 1 | PASS |
| 57 | Medium | DISH → RICE | 4 | 4 | 8 | 6 | 1 | PASS |
| 58 | Medium | WENT → MEAL | 4 | 4 | 8 | 7 | 1 | PASS |
| 59 | Medium | MOON → SOLD | 4 | 4 | 8 | 7 | 1 | PASS |
| 60 | Medium | SHOE → CHIN | 4 | 4 | 8 | 6 | 1 | PASS |
| 61 | Hard | BELL → PINE | 4 | 5 | 11 | 10 | 1 | PASS |
| 62 | Hard | HIDE → POST | 4 | 5 | 11 | 8 | 1 | PASS |
| 63 | Hard | COAT → PULL | 4 | 5 | 11 | 8 | 1 | PASS |
| 64 | Hard | TIME → WOOD | 4 | 5 | 11 | 8 | 1 | PASS |
| 65 | Hard | LUCK → WOOD | 4 | 5 | 11 | 11 | 1 | PASS |
| 66 | Hard | HAND → LIFT | 4 | 5 | 11 | 9 | 1 | PASS |
| 67 | Hard | WALK → FIVE | 4 | 5 | 11 | 11 | 1 | PASS |
| 68 | Hard | SNOW → STEM | 4 | 5 | 11 | 8 | 1 | PASS |
| 69 | Hard | CARD → PAGE | 4 | 5 | 11 | 13 | 1 | PASS |
| 70 | Hard | MARK → POEM | 4 | 5 | 11 | 9 | 1 | PASS |
| 71 | Hard | SAFE → DATA | 4 | 5 | 11 | 12 | 1 | PASS |
| 72 | Hard | BOOT → WARM | 4 | 5 | 11 | 9 | 1 | PASS |
| 73 | Hard | NEST → TILL | 4 | 5 | 11 | 11 | 1 | PASS |
| 74 | Hard | TIER → TONE | 4 | 5 | 11 | 9 | 1 | PASS |
| 75 | Hard | SING → PACE | 4 | 5 | 11 | 7 | 1 | PASS |
| 76 | Hard | NEST → BOND | 4 | 5 | 11 | 10 | 1 | PASS |
| 77 | Hard | KIND → RICE | 4 | 5 | 11 | 11 | 1 | PASS |
| 78 | Hard | COAT → PAYS | 4 | 5 | 11 | 7 | 1 | PASS |
| 79 | Hard | SEED → RAIL | 4 | 5 | 11 | 8 | 1 | PASS |
| 80 | Hard | BITS → SHED | 4 | 5 | 11 | 10 | 1 | PASS |
| 81 | Hard | MORE → DISH | 4 | 5 | 11 | 8 | 1 | PASS |
| 82 | Hard | PATH → MOVE | 4 | 5 | 11 | 9 | 1 | PASS |
| 83 | Hard | THEM → SHIP | 4 | 5 | 11 | 9 | 1 | PASS |
| 84 | Hard | TONS → LIKE | 4 | 5 | 11 | 10 | 1 | PASS |
| 85 | Hard | SOON → GOLF | 4 | 5 | 11 | 11 | 1 | PASS |
| 86 | Hard | GETS → STEP | 4 | 5 | 11 | 13 | 1 | PASS |
| 87 | Hard | DUCK → BOOT | 4 | 5 | 11 | 8 | 1 | PASS |
| 88 | Hard | HIDE → LETS | 4 | 5 | 11 | 10 | 1 | PASS |
| 89 | Hard | BEAR → KEEN | 4 | 5 | 11 | 11 | 1 | PASS |
| 90 | Hard | RAYS → TASK | 4 | 5 | 11 | 11 | 1 | PASS |
| 91 | Expert | SOCKS → GOATS | 5 | 6 | 14 | 7 | 1 | PASS |
| 92 | Expert | BELLS → FIRMS | 5 | 5 | 13 | 12 | 1 | PASS |
| 93 | Expert | RIVER → ROLLS | 5 | 6 | 14 | 9 | 1 | PASS |
| 94 | Expert | MEALS → HILLS | 5 | 6 | 14 | 12 | 1 | PASS |
| 95 | Expert | HEARD → MEALS | 5 | 5 | 13 | 11 | 1 | PASS |
| 96 | Expert | HOMES → PARTS | 5 | 6 | 14 | 12 | 1 | PASS |
| 97 | Expert | STUCK → CHEEK | 5 | 6 | 14 | 10 | 1 | PASS |
| 98 | Expert | NODES → HOLDS | 5 | 5 | 13 | 7 | 1 | PASS |
| 99 | Expert | DROPS → GROWN | 5 | 5 | 13 | 5 | 1 | PASS |
| 100 | Expert | GIVES → TAKEN | 5 | 5 | 13 | 12 | 1 | PASS |
| 101 | Expert | SLEEP → CHICK | 5 | 6 | 14 | 10 | 1 | PASS |
| 102 | Expert | BOOTS → PARTS | 5 | 6 | 14 | 12 | 1 | PASS |
| 103 | Expert | SHOPS → SEEKS | 5 | 5 | 13 | 6 | 1 | PASS |
| 104 | Expert | SPICE → SHADY | 5 | 5 | 13 | 11 | 1 | PASS |
| 105 | Expert | HANDS → MAKER | 5 | 5 | 13 | 13 | 1 | PASS |
| 106 | Expert | LAKES → FIXED | 5 | 6 | 14 | 12 | 1 | PASS |
| 107 | Expert | FILMS → TASKS | 5 | 5 | 13 | 10 | 1 | PASS |
| 108 | Expert | STARS → PEACE | 5 | 6 | 14 | 13 | 1 | PASS |
| 109 | Expert | RINGS → LIVES | 5 | 6 | 14 | 13 | 1 | PASS |
| 110 | Expert | SPICE → THICK | 5 | 5 | 13 | 9 | 1 | PASS |
| 111 | Expert | DEEDS → LAKES | 5 | 6 | 14 | 13 | 1 | PASS |
| 112 | Expert | STORE → SPICY | 5 | 5 | 13 | 10 | 1 | PASS |
| 113 | Expert | HEADS → MEANT | 5 | 5 | 13 | 12 | 1 | PASS |
| 114 | Expert | STONE → SLICE | 5 | 5 | 13 | 8 | 1 | PASS |
| 115 | Expert | HOMES → RISEN | 5 | 5 | 13 | 10 | 1 | PASS |
| 116 | Expert | HILLS → MIXED | 5 | 5 | 13 | 6 | 1 | PASS |
| 117 | Expert | RIVER → AIDED | 5 | 5 | 13 | 9 | 1 | PASS |
| 118 | Expert | NEEDS → HANDY | 5 | 5 | 13 | 13 | 1 | PASS |
| 119 | Expert | ROADS → TEAMS | 5 | 6 | 14 | 13 | 1 | PASS |
| 120 | Expert | CLOCK → TRACE | 5 | 6 | 14 | 11 | 1 | PASS |
