"""Place names for every puzzle header (one per puzzle, by band): whose patch of cobblestones in Frostwood it is."""
NAMES = {
 "Easy": ("the Village Square|the Bakery Door|the Bell Cottage Gate|the Chapel Lane|the Cobbler’s Step|the Market Corner|the Mill Lane|the School Gate|the Post Office Step|the Wool Shop Door|"
          "the Inn Yard|the Village Hall|the Sweet Shop Door|the Clock Tower|Hazel Cottage|the Laundry Lane|Orchard Cottage|the Smithy Yard|Ivy Cottage|the Duck Pond Path|"
          "the Toll House|the Thimble Shop|the Candle Shop|Rosehip Cottage|the Wheelwright’s Yard|the Kettle House|Elder Cottage|the Tea Shop Door|Bramble Cottage|Holly Cottage|"
          "the Bookshop Step|the Library Steps|the Draper’s Door|the Cheese Shop|Well Cottage|the Fiddler’s Lane|the Saddler’s Yard|the Weaver’s Lane|the Lamplighter’s Corner|the Bridge House"),
 "Medium": ("the Lodge Courtyard|the Lodge Gate|the Front Steps|the Carriage Porch|the Stable Yard|the Kitchen Door|the Garden Gate|the Boot Room Door|the Woodshed Path|the Lantern Walk|"
            "the Terrace|the Fountain Court|the Coach House|the Side Gate|the Orchard Path|the Glasshouse Door|the Lodge Steps|the Snowy Courtyard|the North Wing Door|the East Wing Door|"
            "the West Wing Door|the Porch Lanterns|the Sleigh Shed|the Kennel Path|the Herb Garden|the Stone Bench|the Sundial Court|the Lodge Wall|the Back Gate|the Servants’ Door|"
            "the Pantry Door|the Laundry Yard|the Well Court|the Pine Walk|the Lodge Drive|the Gatehouse|the Courtyard Lamp|the Snowdrop Bed|the Ivy Wall|the Lodge Arch"),
 "Hard": ("the Station Yard|the Platform End|the Booking Hall Door|the Waiting Room Step|the Signal Box Path|the Parcels Office|the Ticket Office|the Porters’ Hut|the Tea Kiosk|the Stationmaster’s Door|"
          "the Goods Yard|the Lamp Room Door|the Water Tower|the Coal Store|the Engine Shed|the Turntable Path|the Luggage Office|the Platform Bench|the Station Clock|the Footbridge Steps|"
          "the Siding|the Buffer Stop|the Mail Van Bay|the Cab Road|the Station Gate|the Timetable Board|the Left Luggage|the Platform Lamp|the Station Garden|the Crossing Keeper’s Hut|"
          "the Milk Dock|the Parcel Shed|the Station Steps|the Snowplough Siding|the Telegraph Office|the Platform Roof|the Station Arch|the Whistle Post|the Far Platform|the Last Carriage Bay"),
 "Expert": ("the Mountain Path|the High Barn|the Shepherd’s Hut|the Cold Spring|the Fell Gate|the Sheepfold|the Ridge Cabin|the Hay Loft|the Upper Falls|the Peat Store|"
            "the Lookout|the Bothy|the Stone Barn|the Tarn Path|the Drovers’ Rest|the Ice Cave Path|the Heather Slope|the Summit Path|the Pine Shelter|the Moss Ledge|"
            "the North Crag|the Snow Gully|the Larch Path|the Ghyll Bridge|the Owl Barn|the Crow Rock|the Upper Meadow|the Fox Hollow|the Glen Path|the Moon Ledge|"
            "the Mill Race|the Beacon|the Wind Gap|the Far Fold|the Silver Falls|the Ram’s Rock|the Ice Bridge|the Long Ridge|the Hidden Spring|the Star Ledge"),
}
NAMES = {k: v.split("|") for k, v in NAMES.items()}
for k, v in NAMES.items(): assert len(v) == 40 and len(set(v)) == 40, k
