import re
D={28:("Why Colorado Isn't Actually a Rectangle","""Colorado looks like a perfect rectangle on the map. By one count, it has 697 sides.

Congress drew it with two lines across and two lines down. But lines that run north get closer together on a round Earth, so the top edge is more than 20 miles shorter than the bottom. Then surveyors marked the border on foot in the 1860s and 70s, and sometimes they missed. The Supreme Court kept the old markers in 1925.

Would you fix the border or leave the mistakes?

The 697 count comes from OpenStreetMap border data, reported by Big Think's Strange Maps. The surveyors and markers are drawings.
Maps: NASA Blue Marble, USGS The National Map, US Census Bureau (public domain).
Sources: New Mexico v. Colorado, 267 U.S. 30 (1925), Big Think, US Census Bureau.""","#colorado #maps #geography","colorado border, colorado rectangle, 697 sides, colorado shape, four corners, new mexico border, utah border, state borders, survey mistake, map facts, us geography, the zoomed map","Strange US Map Stories","Fix the border, or leave the mistakes?","20 Jan 2027"),
29:("Why the Colorado River No Longer Reaches the Sea","""The Colorado River carved the Grand Canyon, but it almost never reaches the sea anymore.

It runs about 1,450 miles from the Rocky Mountains into Mexico. Cities take some of the water, but farms use nearly three times as much as cities and industries combined, and almost half of all the water people use goes to growing cattle feed. In 2014 the United States and Mexico opened the last dam for eight weeks, and the river touched the sea for the first time in 16 years.

Should they open the gates again?

The green delta, the dam and the charts are illustrations.
Maps: Sentinel-2 cloudless 2016 by EOX IT Services GmbH, https://s2maps.eu (contains modified Copernicus Sentinel data 2016), CC BY 4.0. NASA Blue Marble. Natural Earth. Elevation: Terrain Tiles on AWS (USGS 3DEP and others).
Sources: NASA Earth Observatory, Richter et al. 2024 (Communications Earth and Environment), NRDC, NPR.""","#coloradoriver #maps #geography","colorado river, grand canyon, colorado river delta, morelos dam, pulse flow 2014, water shortage, gulf of california, mexico border, river runs dry, map facts, us geography, the zoomed map","Strange US Map Stories","Should they open the gates again?","21 Jan 2027"),
30:("Why Alaska Is Also the Easternmost State","""By longitude, the easternmost state in America isn't Maine. It's Alaska. And Alaska is the westernmost too.

Its Aleutian Islands cross the 180 degree line, where east and west meet. Amatignak Island is the farthest west, Semisopochnoi Island is the farthest east, and they are less than 70 miles apart. The date line bends around the islands so the whole state stays on one day.

If you go by direction of travel instead, the easternmost point of the 50 states is in Maine.

So which one counts: Maine or Alaska?

The two 3D islands use real heights, but their colors are drawn. The date line is simplified.
Maps: NASA Blue Marble, US Census Bureau. Elevation: Terrain Tiles on AWS (USGS 3DEP, SRTM and others).
Sources: USGS, State of Alaska.""","#alaska #maps #geography","alaska, easternmost state, westernmost state, aleutian islands, semisopochnoi, amatignak, 180th meridian, international date line, maine, map facts, us geography, the zoomed map","Strange US Map Stories","Maine or Alaska: which one counts?","22 Jan 2027"),
31:("Why America Suddenly Goes Dark at This Line","""Look at America at night. Near the 100th meridian, the lights thin out.

The reason is rain. Wet air from the Gulf bends east, and mountains take most of the water out of Pacific storms, so the land in between stays dry. In 1878 John Wesley Powell warned Congress that farmers out here could not count on rain alone. One study found that the divide between wet and dry has already moved about 140 miles east since about 1980.

Which side of the line do you live on?

The clouds, wagons, farm and poster are drawings. "Rain follows the plow" was a real slogan of the time.
Maps: NASA Black Marble 2016, NASA Blue Marble, US Census Bureau.
Sources: Seager et al. 2018 (Earth Interactions), Columbia University, Powell's 1878 report on the arid lands.""","#usa #maps #geography","100th meridian, america at night, night lights map, john wesley powell, rain follows the plow, great plains, dry line, dust bowl, climate divide, map facts, us geography, the zoomed map","Strange US Map Stories","Which side of the line do you live on?","23 Jan 2027"),
32:("Why This Strip of America Belonged to No State","""For forty years, one strip of America belonged to no state at all. Today it is the handle of Oklahoma.

Texas claimed the land, but it lay north of the line where slavery was banned. In 1850 Texas sold its northern claims to the government for 10 million dollars. New Mexico and Kansas drew their borders on each side, and a strip 166 miles long and about 34 miles wide was left over. People called it No Man's Land until Congress added it to Oklahoma Territory in 1890.

Would you have moved to a place with no law?

The 1850 claim and the 1890 territories are simplified. The wagons and houses are drawings.
Maps: Sentinel-2 cloudless 2016 by EOX IT Services GmbH, https://s2maps.eu (contains modified Copernicus Sentinel data 2016), CC BY 4.0. NASA Blue Marble, US Census Bureau.
Source: Oklahoma Historical Society.""","#oklahoma #maps #geography","oklahoma panhandle, no man's land, why oklahoma has a panhandle, cimarron county, cimarron territory, compromise of 1850, texas border, kansas border, state borders, map facts, us history, the zoomed map","Strange US Map Stories","Would you have moved to a place with no law?","24 Jan 2027"),
33:("Why Your Flight to Tokyo Goes Over Alaska","""You are flying from New York to Tokyo, so why does the plane head for Alaska?

A flat map stretches the north. On a globe, the curve is the short way, and the line that looks straight on the map is about 1,200 miles longer. Many passenger jets once stopped in Anchorage for fuel, and cargo planes still do. The very shortest path crosses Russia, which US airlines have not been able to use since 2022.

Have you ever seen this curve on your seat screen?

Real routes change every day with the wind, so the lines here are simplified. The planes and the seat screen are drawings.
Maps: NASA Blue Marble, USGS The National Map, Natural Earth (public domain).
Distances: worked out from the airport coordinates of New York JFK and Tokyo Haneda.""","#flight #maps #geography","why planes fly over alaska, new york to tokyo flight, great circle route, flight path curve, mercator map, anchorage airport, cargo planes, russia airspace, flat map vs globe, map facts, geography, the zoomed map","Strange US Map Stories","Have you ever seen this curve on your seat screen?","25 Jan 2027"),
34:("If You Dig Through America, You Won't Reach China","""If you could dig straight down through America, you would not come out in China. You would almost always come out in the Indian Ocean.

In the lower 48 states, only three spots have land on the exact opposite side: two in Colorado, opposite the tiny islands of Amsterdam and Saint Paul, and one in northern Montana, opposite Kerguelen. Start in Hawaii and you come out in Botswana, in Africa. To reach Beijing, you would have to start in Argentina.

Where would you come out if you dug down from your home?

Nobody can really dig through the Earth. The islands use real heights, but their colors are drawn.
Maps: NASA Blue Marble, US Census Bureau, Natural Earth. Elevation: Terrain Tiles on AWS (SRTM and others).
Opposite points: worked out from coordinates.""","#usa #maps #geography","dig to china, dig through the earth, antipodes, opposite side of the earth, indian ocean, kerguelen, amsterdam island, saint paul island, colorado, montana, map facts, geography, the zoomed map","Strange US Map Stories","Where would you come out if you dug down from your home?","26 Jan 2027"),
35:("Why Hawaii's Islands Keep Sinking","""Drain the ocean around Hawaii and you find a line of more than 125 volcanoes, almost 4,000 miles long.

A hot spot deep under Hawaii builds a volcano until it breaks the surface. Then the moving sea floor carries the island away from the heat. It dies, wears down and slowly sinks. A new one, Kamaehuakanaloa, is already growing about 20 miles off the Big Island. Its top is about 3,000 feet below the surface.

What should they name the next island?

The sea floor uses real heights, made taller so you can see them, and its colors are drawn. The cutaway of the Earth and the new island at the end are illustrations.
Maps: NASA Blue Marble, Natural Earth. Elevation and sea floor: Terrain Tiles on AWS (ETOPO1, USGS 3DEP and others).
Source: USGS Volcano Watch.""","#hawaii #maps #geography","hawaii, hawaiian islands, how hawaii formed, hot spot volcano, emperor seamounts, kamaehuakanaloa, loihi, new hawaiian island, kauai, big island, sinking islands, map facts, geography, the zoomed map","Strange US Map Stories","What should they name the next island?","27 Jan 2027"),
36:("Why America Planted a 1,000-Mile Wall of Trees","""Those dark lines across the middle of America are rows of trees, and the government helped plant them.

In the 1930s, drought turned plowed farmland into dust, and storms blew it as far as New York and ships in the Atlantic. From 1935 to 1942, workers planted about 220 million trees in thin rows, from near the Canadian border into northern Texas. Put end to end, those rows would run about 18,600 miles. Many were cut down later, but pieces are still standing.

Have you ever seen one of these tree rows?

The trees in the 3D scenes are drawn over real aerial photos of Oklahoma. The grass, dust, ships and solid wall are illustrations, and the tree zone is simplified.
Maps: USGS The National Map, NASA Blue Marble, US Census Bureau (public domain).
Sources: US Forest Service, University of Nebraska, Land Economics (2021).""","#dustbowl #maps #geography","great plains shelterbelt, dust bowl, wall of trees, fdr tree wall, windbreak, 1930s history, oklahoma, nebraska, kansas, texas, map facts, us history, the zoomed map","Strange US Map Stories","Have you ever seen one of these tree rows?","28 Jan 2027"),
37:("The Secret Map Hidden in Interstate Numbers","""Interstate numbers follow a code, and once you know it, a sign can tell you roughly where you are.

Even numbers run east and west and start low in the south. Odd numbers run north and south and start low in the west. In three-digit numbers, the last two digits are the parent road. There is no Interstate 50 or 60, because older US highways with those numbers already crossed the middle of the country. And Interstate 99 breaks the order, because its number was written into a law in 1995.

Which Interstate is closest to you?

These are the general rules, and there are exceptions. Road lines are simplified. The law page is a drawing.
Maps: Sentinel-2 cloudless 2016 by EOX IT Services GmbH, https://s2maps.eu (contains modified Copernicus Sentinel data 2016), CC BY 4.0. NASA Blue Marble, Natural Earth, US Census Bureau.
Source: Federal Highway Administration.""","#interstate #maps #geography","interstate numbers, how highways are numbered, interstate highway system, interstate 99, why no interstate 50, i-95, i-10, i-75, road trip, highway facts, map facts, us geography, the zoomed map","Strange US Map Stories","Which Interstate is closest to you?","29 Jan 2027"),
38:("Why New York Freezes While Rome Has Palm Trees","""New York and Rome are almost on the same line, but their winters are nothing alike.

Many people credit the Gulf Stream. It helps, but a Columbia University study found two bigger reasons. Wind blows from west to east, so Europe gets air from over the ocean, which holds summer heat. And the Rocky Mountains bend the wind, which sends cold air south over the eastern United States and milder air toward Europe.

Did you know New York and Rome were on the same line?

The wind paths, mountains, palm trees and warm and cold areas are illustrations. Mountain heights are real but made taller. Scientists still discuss how much each cause matters.
Maps: NASA Blue Marble. Elevation: Terrain Tiles on AWS (USGS 3DEP and others).
Source: Seager et al. 2002, Quarterly Journal of the Royal Meteorological Society.""","#newyork #maps #geography","new york vs rome, why is europe warmer, gulf stream, rocky mountains, jet stream, winter weather, london vs calgary, same latitude, climate, map facts, geography, the zoomed map","Strange US Map Stories","Did you know New York and Rome were on the same line?","30 Jan 2027"),
39:("Why the US Drops Flies From Planes Over Panama","""For years, planes have dropped millions of sterile flies over the jungle of eastern Panama, and the United States helps pay for it.

They fight the New World screwworm, a fly whose young feed on living animals. The females mate only once, so when they mate with sterile males, their eggs do not hatch. That pushed the fly out of the United States, Mexico and Central America, and the line was held in Panama. It broke down from 2023, and the first case in Texas was confirmed on June 3, 2026. A factory being built in Texas is planned to make up to 300 million sterile flies a week.

Had you ever heard of this fly before?

The planes, flies, factory and front line are drawings, and the spread is simplified.
Maps: Sentinel-2 cloudless 2016 by EOX IT Services GmbH, https://s2maps.eu (contains modified Copernicus Sentinel data 2016), CC BY 4.0. NASA Blue Marble, Natural Earth, US Census Bureau.
Sources: US Department of Agriculture, Congressional Research Service (August 2026).""","#panama #maps #geography","screwworm, new world screwworm, darien gap, sterile flies, panama flies, texas cattle, usda, panama colombia border, fly factory, map facts, geography, the zoomed map","Strange US Map Stories","Had you ever heard of this fly before?","31 Jan 2027")}
exec(open('/home/claude/s40/txt.py').read())
exec(open('/home/claude/s44/txt.py').read())
exec(open('/home/claude/s48/txt.py').read())
exec(open('/home/claude/s52/txt.py').read())
exec(open('/home/claude/s56b/txt.py').read())
A=''
for n,(t,d,h,g,p,c,dt) in D.items():
    b=f"TITLE\n{t}\n\nDESCRIPTION\n{d}\n\n{h}\n\nTAGS\n{g}\n\nSETTINGS\nThumbnail: Short {n} thumbnail.jpg\nAudience: not made for kids\nAltered or synthetic content: Yes\nPlaylist: {p}\n\nPINNED COMMENT\n{c}\n"
    open(f'/home/claude/ready/Short {n} upload text.txt','w').write(b);A+=f"\n===== SHORT {n}   |   {dt}, 10:30 PM IST =====\n{b}"
for f in('/mnt/user-data/outputs/zm','/home/claude/ready'):
    s=open('/home/claude/drv/Titles descriptions and dates.txt').read().split('\n===== SHORT 28')[0].rstrip()+'\n';open(f+'/Titles descriptions and dates.txt','w').write(s+A)
