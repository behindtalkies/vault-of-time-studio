from scr4 import S as O
S={}
def r(n,t,g,L,X):S[n]=(t,g,L,O[n][3]+["ChatGPT fact check 1 Jan 2027, fixes made: "+X])
r(60,"Half of This River Falls Into a Hole","devils-kettle",[
"About half of this river falls into a hole. And you can't see where it comes back out. So where does all that water go?",
"This is northern Minnesota, near Lake Superior. The Brule River comes down through the forest. Then it hits a big rock, and splits in two. This half drops fifty feet into a pool, like a normal waterfall. But this half drops into a giant hole in the rock.",
"People call it the Devil's Kettle. For years, visitors threw things in, to see if they would come back out. Sticks. Even a ping-pong ball.",
"Some people said there must be a secret tunnel down there. Maybe a hidden river, all the way to the lake. But there's a problem. Water can carve long tunnels in limestone. And this rock is volcanic. It's as hard as granite.",
"So in 2016, scientists tried something simple. Above the falls, they measured the whole river. A hundred and twenty-three cubic feet of water, every second.",
"Then, several hundred feet below the falls, they measured it again. If half the river was really gone, the number should drop to about sixty. It didn't. It was a hundred and twenty-one.",
"That's almost the same. So the water does come back, somewhere in between. Exactly where? The test couldn't say. And the things people threw in? The water in there spins so hard, it can hold them under, and break them apart. So the river comes back. Your stick might not."],
"split not measured, say about half; the test did not find the exact way back, draw it as a dotted line only; sticks may or may not come out.")
r(61,"There Was a Steamboat Under This Cornfield","steamboat-cornfield",[
"There was a steamboat under this Kansas cornfield. And its cargo was still inside. So how does a ship end up under a farm, half a mile from the river?",
"Go back to 1856. This is the Arabia. She's going up the Missouri River, with about a hundred and thirty passengers, and two hundred tons of supplies for new towns out west. Near Kansas City, she hits a fallen tree, hidden under the water. It rips her open.",
"In less than ten minutes, she's on the bottom. All the people get off alive. Only one mule, still tied up on board, does not.",
"And then, the ship disappeared. But the ship didn't move. The river did. Over time, it shifted to the east. The old riverbed filled up with mud. The mud turned into land. And the land turned into a farm.",
"In 1987, a man named David Hawley used old maps to find the river's old path. Then he walked through the corn, with a machine that chirps over buried iron. And right here, it went crazy. The ship was about forty-five feet down.",
"But the ground was full of water. So they ran twenty big pumps. Twenty thousand gallons, every minute. And then, 1856 came out of the mud. Boots. Buttons. Fancy dishes, still packed in straw. Even jars of pickles. And the museum says they were still good to eat.",
"The men who found it had planned to sell it all. But then they saw what they had. So they kept it together. A whole store from 1856, that sat under a cornfield."],
"found 1987, dug from November 1988; pilot house also showed, line cut; pickles claim given to the museum; 45 ft is the museum's number (Smithsonian says about 30).")
r(62,"They Moved a Whole River to Build This Dam","hoover-river",[
"Hoover Dam sits where a river used to be. But how do you build a dam in the middle of a river? First, you have to move the river.",
"It's 1931. This is Black Canyon, on the border of Nevada and Arizona. The Colorado River runs right through it. And there's no room to go around. So they decide to send the river through the walls.",
"They dig four tunnels, two on each side. Each one is fifty-six feet across. You could stand a five-story building inside. Together, they're about three miles long.",
"They drive in trucks with up to thirty drills on the back, all drilling at once. Then they pack the holes with dynamite. About a ton of it, for every fourteen feet.",
"By November 1932, two of the tunnels are ready. They blow open the entrance. Then truck after truck dumps rock into the river. The water rises. And then, the Colorado River turns, and runs into the mountain.",
"They build two temporary dams, and pump out the water in between. Now, they're standing on the bottom of the river. They dig down to solid rock. And for almost two years, they pour concrete, while the river runs around them.",
"In 1935, they lower a thousand-ton steel gate over one of the tunnels. The water starts backing up behind the dam. That's how Lake Mead begins. And the tunnels? They're still there. Inside two of them, giant pipes feed the dam's power plant. The river still goes through the walls."],
"two temporary dams added; the 1935 gate closed one Arizona tunnel while water still ran through a Nevada tunnel.")
r(63,"Las Vegas Drilled Into a Lake From Below","vegas-third-straw",[
"How do you put a water pipe in the bottom of a lake, when the lake is still full? In Las Vegas, they went in from underneath.",
"This is Lake Mead. About ninety percent of the water in Las Vegas comes from here. It came out through two big pipes. But after 2000, the lake dropped more than a hundred feet. If it kept falling, the first pipe would stop working. Then the second.",
"They needed a third pipe, much deeper. So in 2008, they started on the shore, and dug a shaft six hundred feet straight down. The plan was to dig three miles under the lake, with a machine six hundred and twenty feet long.",
"But the first short tunnel flooded. Three times. They had to give it up, and dig in a new direction. The water pushed on the machine so hard, it set a world record. And in 2012, one worker was killed down there.",
"Up on the lake, another crew was getting the target ready. They sank a concrete tower, a hundred feet tall, into the lake bed. And they locked it in place with more than a thousand truckloads of concrete.",
"Now the machine had to hit it. Deep under the lake, after three miles of rock. In December 2014, it broke through. Right into the tower. They were off by less than an inch.",
"Then they filled the tunnel with water, and pulled off the cap. Today, even if the lake drops so low that Hoover Dam can't let any water out, Las Vegas can still drink."],
"it is a drinking water intake, not a drain; the short starter tunnel flooded, not the main one; the tower stands in a hole in the lake bed.")
if __name__=='__main__':
    for n,v in S.items():print(n,v[0],len(v[0]),sum(len(x.split()) for x in v[2]))
