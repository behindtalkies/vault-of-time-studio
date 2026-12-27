S={
44:("Why Florida Has a Panhandle and Alabama Doesn't","florida-panhandle",[
"Look at the bottom of Alabama. Florida cuts it off from most of the Gulf. And Alabama once had a deal to buy this whole strip.",
"So how did Florida get this long handle? It goes back to Spain. For most of three hundred years, Spain held Florida, and its land ran far along the coast, like this.",
"Then America started taking it, one piece at a time. First the west. Then the middle. But it stopped at this river, the Perdido. So Alabama got only a small piece of coast, around Mobile.",
"When Spain finally gave up the rest, it all became one Florida.",
"But many families here had come from Alabama. And it was easier to trade with Alabama than with the rest of Florida.",
"So in 1869, the two states signed a deal. Alabama would pay one million dollars, and take everything west of this river. The people here even voted on it. And they said yes.",
"But Florida's governor said the price was far too low. The lawmakers never approved it, and the deal died.",
"Alabama tried again later. Florida still wouldn't sell.",
"And today, those beaches are some of the most famous in America. And one million dollars might buy you one house."],
["Encyclopedia of Alabama: the coast between the Pearl and Perdido rivers was claimed under the Louisiana Purchase and taken in 1810 to 1813; Florida east of the Perdido stayed Spanish until the 1819 treaty.","Tallahassee Magazine: agreement signed May 19, 1869; 1 million dollars in 8 percent bonds over 30 years; vote 1,162 to 681 in favor; land west of the Apalachicola River; at least seven petitions between 1811 and 1901, another idea in the 1960s."]),
45:("Why America Has Two Washingtons","two-washingtons",[
"America has two Washingtons. One is here. The other is all the way over here. And the reason makes no sense.",
"In 1852, a small group of settlers lived up here, in the north of Oregon. The government was far away, on the other side of this river. So they asked Congress for a territory of their own.",
"And they already had a name. The river is called the Columbia. So they wanted to be Columbia.",
"But in Congress, a man from Kentucky had another idea. Name it after George Washington.",
"And others liked that, for a funny reason. The capital sits in the District of Columbia. So a second Columbia would confuse people.",
"One man warned them. There were already towns and counties called Washington all over the country. That would confuse people too. But they voted for it anyway.",
"So to avoid having two Columbias, America ended up with two Washingtons.",
"And the name Columbia? Look just across the border. In 1858, Queen Victoria chose it for the land next door. British Columbia.",
"So before you book a flight to Washington, check your ticket. They're more than two thousand miles apart."],
["Monticello convention, 25 November 1852, asked for a Territory of Columbia (Washington Secretary of State).","Richard Stanton of Kentucky moved the change; Alexander Evans of Maryland objected that many counties and towns already had the name; law signed 2 March 1853 (Oregon Encyclopedia, Washington Secretary of State).","British Columbia named by Queen Victoria in 1858. Seattle to Washington DC is about 2,300 miles."]),
46:("Why Lake Superior Keeps Its Shipwrecks So Well","superior-wrecks",[
"At the bottom of this lake, there are wooden ships from the 1800s. And a few still have their masts standing up. How is that possible?",
"This is Lake Superior. It's the biggest of the Great Lakes, and hundreds of ships have sunk in it.",
"In the ocean, small animals called shipworms eat through wood, until almost nothing is left. But those shipworms can't live here. This water is cold, and it's fresh.",
"And deep down, it stays near thirty nine degrees all year, even in July. So everything rots very slowly.",
"But why did so many ships sink here? Look at this corner. Almost every ship leaving the lake has to squeeze past Whitefish Point.",
"And in fall, the wind can race across more than two hundred miles of open water, and push the waves right at it. That's why sailors call it the graveyard of the Great Lakes.",
"Even a modern steel ship wasn't safe. In November 1975, the Edmund Fitzgerald, longer than two football fields, sank just seventeen miles from the point. All twenty nine men were lost.",
"And on the same cold lake floor, wooden ships much older than her are still standing. With their masts pointing up at the surface."],
["Smithsonian, National Park Service and World Atlas: cold fresh water preserves wooden wrecks; shipworms cannot live in fresh water; deep water near 39 F all year.","Counts vary from about 350 known wrecks to 550; at least 200 near Whitefish Point.","SS Edmund Fitzgerald: 729 feet, sank 10 November 1975, 29 men, about 17 miles from Whitefish Point, 530 feet deep."]),
47:("Why Almost Nobody Lives in Wyoming","empty-wyoming",[
"Wyoming is bigger than the whole United Kingdom. But fewer people live here than in the city of Boston. So why is it so empty?",
"It's not because nobody came. In the 1800s, hundreds of thousands of people crossed it in wagons, on the way to Oregon and California. And almost all of them kept going.",
"First, it's high. On average, the land is more than six thousand feet above the sea. So the summers are short, and the frost comes early.",
"Second, it's dry. The mountains catch most of the rain and snow. So some valleys behind them get less than ten inches a year. That's as dry as a desert, and hard to farm.",
"Third, the wind. There's a low gap in the Rocky Mountains here, and the wind rushes through it like a tunnel. In winter, it can blow trucks over, and close the highway.",
"And fourth, almost half of the land belongs to the federal government. So a lot of it stays open.",
"So many of the oldest towns grew along one line. The railroad. Cheyenne, Laramie, Rawlins, Rock Springs. One after another, like beads on a string.",
"And around them, there are miles and miles of open country. For a lot of people here, that's exactly why they stay."],
["Wyoming 97,813 square miles, United Kingdom about 94,000. Population 587,618 (2024) against about 673,000 in Boston.","WyoHistory: almost no wagon travelers stayed; the Union Pacific created the towns in 1867 and 1868.","Mean elevation about 6,700 feet. Much of the land gets less than 10 inches of rain. Federal government owns just under half (48 percent)."]),
}
if __name__=='__main__':
    o=[]
    for n,(t,g,L,F) in S.items():print(n,sum(len(x.split()) for x in L));o.append(f"## SHORT {n}: {t}\n"+"\n".join(f"{i+1}. {x}" for i,x in enumerate(L))+"\nFacts: "+" ".join(F)+"\n")
    open('review.txt','w').write("""Review request. These are four narration scripts for 60 to 70 second YouTube Shorts on The Zoomed Map (US map channel, simple English, animated satellite maps and a globe, no subtitles).
For EACH script give: scores out of 10 for hook, clarity, story, ending, overall; every factual error or unfair simplification; any sentence that is hard to follow by ear, with a replacement of the same length or shorter; a title score with one better title if you have it; and GO or NO-GO. Be strict. Endings must sound complete when the video plays once. Do not make scripts longer.

"""+"\n".join(o))
