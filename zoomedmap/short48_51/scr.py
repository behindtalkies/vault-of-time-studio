S={
48:("Why Hurricanes Almost Never Hit California","hurricanes-california",[
"Florida gets hit by hurricanes again and again. But California has a long, sunny coast too. So why do hurricanes almost never hit it?",
"It's not because the Pacific has none. In a normal year, about eight hurricanes form in this part of the ocean, off the coast of Mexico. That's about as many as in the Atlantic.",
"But first, the wind sends them the wrong way. Here, it usually pushes storms to the west. In the Atlantic, that's toward America. But in the Pacific, it's out to sea.",
"And if one does turn north, there's a second problem. A hurricane needs warm water, about eighty degrees. But a cold current runs down the coast of California. So the storm usually loses its power before it gets there.",
"Still, it has happened. In 1858, a hurricane passed right by San Diego, with winds strong enough to do damage. Then people forgot about it. Until scientists found it again in old newspapers, almost a hundred and fifty years later.",
"And in 1939, a tropical storm came ashore near Los Angeles, and killed dozens of people.",
"But most years, nothing comes. The same cold water that makes you jump at the beach is the shield that keeps the hurricanes away."],
["Eastern Pacific averages about 15 named storms and 8 hurricanes a year, the Atlantic 14 and 7 (NOAA 1991 to 2020).","Trade winds steer storms west; California Current keeps coastal water cool; hurricanes need about 80 F.","San Diego hurricane, 2 October 1858: Chenoweth and Landsea, Bulletin of the American Meteorological Society, 2004.","Long Beach tropical storm, September 1939: 45 deaths on land."]),
49:("Why France Sold America This Giant Piece of Land","louisiana-purchase",[
"In 1803, France sold all of this to America, for about three cents an acre. It doubled the size of the country. So why did France sell it so cheap?",
"Look at this city. New Orleans. Farmers out here sent their crops down this river, to the sea. So whoever held the city could close the door.",
"President Jefferson sent a man to Paris with an offer. Up to ten million dollars, for the city and some land beside it.",
"But Napoleon had a bigger problem. His plan was to use Louisiana to feed his sugar colony, here, where Haiti is today. The enslaved people there had fought their way to freedom. He sent an army to take it back. The fighting, and yellow fever, destroyed most of it.",
"And with his army losing, Louisiana was worth much less to him. And a new war with Britain was coming. He needed money.",
"So France gave a surprise answer. Why not buy all of it, for fifteen million? The Americans had no permission to say yes. They said yes anyway.",
"But most of this was the home of Native nations. And nobody asked them.",
"Today, all or part of fifteen states are inside it. And it began with a plan to buy one city."],
["US State Department, Office of the Historian: 828,000 square miles, 530 million acres, 15 million dollars, all or part of 15 present states.","Offer of up to 10 million dollars for New Orleans and the Floridas (Monticello, CFR).","NPS: the French army in Saint-Domingue was destroyed by revolutionaries and yellow fever; General Leclerc died in November 1802."]),
50:("Why America and Scotland Share the Same Mountains","appalachians-scotland",[
"These mountains are in America. And these are in Scotland, on the other side of the ocean. But they were once part of the same mountain range. How?",
"Go back more than four hundred million years. Scotland and North America were connected. And an old ocean next to them was slowly closing, as other land pushed in.",
"And where they hit, the ground folded up into mountains. Some scientists think they were once as tall as the Himalayas.",
"Later, all the land joined into one giant continent. Pangaea. But then it broke apart, and a new ocean opened right through the mountains. The Atlantic. One part stayed here. Other parts ended up in Scotland, in Norway, and even in Morocco.",
"Since then, rain and ice have worn them down. That's why many of them look so soft and round today.",
"Today, there's even a hiking trail that follows them. It starts in Maine, goes up through Canada, and then it continues in Scotland.",
"And in the 1700s, many families left Scotland, and some of them built new homes in these hills. They crossed a whole ocean. And ended up in the same old mountains."],
["Appalachians, Scottish Highlands, Scandinavian mountains and the Anti-Atlas are remains of the mountains built as Pangaea formed (NPS, USGS, World Atlas).","The Atlantic began to open about 200 million years ago.","International Appalachian Trail: from Maine through Canada, with chapters in Scotland, Ireland, Norway and Morocco since 2010."]),
51:("Why the Top of Delaware Is Round","delaware-circle",[
"Look at the top of Delaware. It's not straight, and it's not a river. It's part of a circle. Why?",
"In the middle of that circle, there's a town. New Castle. And in the town, there's an old courthouse.",
"In 1682, William Penn already had Pennsylvania. But he wanted a safe way to the sea. So the Duke of York gave him this town, and the land within twelve miles of it.",
"Later, the people down here got their own government. And the edge of the circle became the border.",
"But here's the strange part. The gift included the river too. So inside the circle, Delaware doesn't stop in the middle of the water. It goes all the way to New Jersey's shore.",
"Then workers piled up mud from the river along that shore, and made new land. And some of that new land belongs to Delaware. So there are small pieces of Delaware that you can only walk to from New Jersey.",
"New Jersey took the fight to the Supreme Court. In 1934, Delaware won. And in 2008, it won again, and stopped a gas terminal planned from the other side.",
"And the old courthouse is still standing. More than three hundred years later, a state still ends about twelve miles from its door."],
["Deed of 24 August 1682 from the Duke of York to William Penn: New Castle and the land within a twelve mile circle; centre fixed at the courthouse in 1750 (NPS, Cornell Law School).","New Jersey v. Delaware 1934, 1935 and 2008: boundary is the low water mark on the New Jersey side.","Killcohook and Artificial Island: dredged land joined to New Jersey, partly in Delaware."]),
}
if __name__=='__main__':
    o=[]
    for n,(t,g,L,F) in S.items():print(n,sum(len(x.split()) for x in L));o.append(f"## SHORT {n}: {t}\n"+"\n".join(f"{i+1}. {x}" for i,x in enumerate(L))+"\nFacts: "+" ".join(F)+"\n")
    open('scripts48_51.md','w').write("\n".join(o))
