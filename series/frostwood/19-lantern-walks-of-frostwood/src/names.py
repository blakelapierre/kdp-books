"""Walk names for every puzzle header (one per puzzle, by band)."""
NAMES = {
 "Easy": ("Bakehouse Lane|Chapel Corner|Smithy Row|Well Lane|Schoolhouse Steps|Candle Lane|Inn Yard|Pump Street|Post Office Square|Bell Lane|"
          "Cobbler’s Turn|Green End|Weaver’s Walk|Market Cross|Toll House Lane|Hollyhock Row|Vicarage Path|Clock Street|Mill Bridge|Bandstand Circle"),
 "Medium": ("the Front Porch|the Pond Path|the Woodshed Loop|the Kitchen Garden|the Orchard Wall|the Stable Yard|the Boathouse Steps|the Skating Pond|the Birch Avenue|the Ice House Path|"
            "the Sundial Lawn|the Greenhouse Walk|the Rose Arbour|the Croquet Lawn|the Hedge Maze|the Gatehouse Drive|the Wishing Well|the Lantern Terrace|the Fir Walk|the Laundry Green|"
            "the Bee Garden|the Summerhouse|the Long Meadow|the Old Mill Race|the Dovecote Path|the Larch Copse|the Owl Wood|the Fern Dell|the Sledging Hill|the Lodge Keeper’s Round"),
 "Hard": ("Valley Halt|the Booking Hall|the Waiting Room|the Signal Box|the Water Tower|the Goods Yard|the Parcel Office|the Footbridge|the Engine Shed|the Turntable|"
          "Larch Cutting|the Lamp Room|the Coal Stage|Pine Hollow Halt|the Viaduct|the Station Garden|the Platform Café|the Mail Van|the Level Crossing|the Snow Plough Shed|"
          "Fir Tunnel|the Ticket Window|the Luggage Room|Juniper Siding|the Halt Cottage|the Observation Car|the Sleeper Coach|Summit Junction|the Night Mail|Lodge Station"),
 "Expert": ("the Shepherd’s Hut|the Summit Bothy|the High Dairy|the Cheese Loft|the Herders’ Path|the Chapel Hut|the Spring House|the Ridge Barn|the Lantern Hut|the Larch Hut|"
            "the Upper Farm|the Snowfield Cabin|the Crag Cottage|the Weather Hut|the Pass Inn|the Ice Falls|the Eyrie Barn|the Hamlet Crown|the Starwatch Ridge|the Long Way Home"),
}
NAMES = {b: v.split("|") for b, v in NAMES.items()}
assert [len(v) for v in NAMES.values()] == [20, 30, 30, 20]
assert all(len(set(v)) == len(v) for v in NAMES.values())
assert len({x for v in NAMES.values() for x in v}) == sum(len(v) for v in NAMES.values())
