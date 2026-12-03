"""Place names for every puzzle header (one per puzzle, by band): whose window in Frostwood it is."""
NAMES = {
 "Easy": ("the Great Hall|the Library|the Front Porch|the Reading Nook|the Breakfast Room|the Boot Room|the Bay Window|the Card Room|the Music Room|the Map Room|"
          "the Tea Room|the Back Stairs|the Landing|the Games Room|the Sun Porch|the Linen Room|the Dormer Room|the Attic Gable|the Corner Room|the Garden Room|"
          "the Writing Desk|the Kitchen|the Pantry|the Glasshouse|the Lamp Room|the Long Gallery|the Larder|the Front Gable|the Mud Room|the Hat Stand Hall|"
          "the Fireside Room|the Clock Room|the Turret Room|the Parlour|the Apple Loft|the Ski Room|the Puzzle Room|the Window Seat|the Moon Room|the Top Landing"),
 "Medium": ("the Bakery|the Bell Cottage|the Chapel House|the Cobbler’s|the Market Hall|the Mill House|the Schoolroom|the Post Office|the Wool Shop|the Inn Parlour|"
            "the Village Hall|the Sweet Shop|the Clock Tower|Hazel Cottage|the Laundry|Orchard Cottage|the Smithy|Ivy Cottage|the Duck Pond House|Lantern Cottage|"
            "the Toll House|the Thimble Shop|the Candle Shop|Rosehip Cottage|the Wheelwright’s|the Kettle House|Elder Cottage|the Tea Shop|Bramble Cottage|Holly Cottage|"
            "the Bookshop|the Library Steps|the Draper’s|the Cheese Shop|Well Cottage|the Fiddler’s House|the Saddler’s|the Weaver’s Loft|the Lamplighter’s|the Bridge House"),
 "Hard": ("the Dining Car|the Observation Car|Sleeper Berth 1|Sleeper Berth 2|Sleeper Berth 3|Sleeper Berth 4|the Guard’s Van|the Mail Van|the Buffet Car|the Lounge Car|"
          "Compartment A|Compartment B|Compartment C|Compartment D|Compartment E|Compartment F|the Driver’s Cab|the Tea Trolley Bay|the Corridor|the Luggage Van|"
          "the Booking Hall|the Waiting Room|the Signal Box|the Lamp Room|the Parcels Office|the Ticket Window|the Porters’ Hut|the Tea Kiosk|the Stationmaster’s Office|the Goods Office|"
          "the Snowplough Cab|the Sleeper Lounge|the Library Car|the Parlour Car|the Night Coach|the Kitchen Car|the Rear Platform|the Brake Van|the Saloon|the Royal Coach"),
 "Expert": ("the High Barn|the Shepherd’s Hut|the Cold Spring Hut|the Fell Gate Hut|the Sheepfold Hut|the Ridge Cabin|the Hay Loft|the Upper Falls Hut|the Peat Store|the Lookout|"
            "the Bothy|the Stone Barn|the Tarn Hut|the Drovers’ Rest|the Ice Cave Hut|the Heather Hut|the Summit Hut|the Pine Shelter|the Hermit’s Hut|the Moss Ledge Hut|"
            "the North Crag Hut|the Snow Gully Hut|the Larch Hut|the Ghyll Bridge Hut|the Owl Barn|the Crow Rock Hut|the Upper Meadow Hut|the Fox Hollow Hut|the Glen Hut|the Moon Ledge Hut|"
            "the Mill Race Hut|the Beacon Hut|the Wind Gap Hut|the Far Fold|the Silver Falls Hut|the Ram’s Rock Hut|the Ice Bridge Hut|the Long Ridge Hut|the Hidden Spring Hut|the Star Ledge Hut"),
}
NAMES = {k: v.split("|") for k, v in NAMES.items()}
for k, v in NAMES.items(): assert len(v) == 40 and len(set(v)) == 40, k
