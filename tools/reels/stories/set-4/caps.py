import os,sys
from mus import F,M,N
T='\n\nObey the process. Link in bio.\n\n'
C=dict(
enough="""You think you did nothing in 2026. Look again.

You got up on the days you could not. You lost something and still went to work. You said sorry first. You did not send that message.

Nobody clapped. Nobody posted it. You did it anyway, and that is a year.

What did you carry this year that nobody saw? One word in the comments. Then send this to someone who needs it before 2027.|#newyear2027 #selfimprovement #motivation #mindset #themettlemethod""",
goggins="""He worked nights, spraying for cockroaches. One morning he saw a show about Navy SEALs and decided he wanted that life.

The recruiter laughed. David Goggins went through three Hell Weeks. Then he started running races of 100 miles and more.

You are at mile 75. This is the part where you find out.

What is your mile 75 right now? Write it below.

Voice and film: David Goggins, official U.S. Navy SEAL and SWCC video. Some words are cut. The Navy does not endorse this page.|#davidgoggins #discipline #mentaltoughness #motivation #themettlemethod""",
braille="""A boy goes blind at three. At his school there are only a few books he can read, and each one is as heavy as a stone.

At about fifteen, Louis Braille had a better way: six dots. Later a new head of the school burned books and banned the dots. The children kept using them in secret.

Today people all over the world read with those six dots. World Braille Day is 4 January, his birthday.

What did they tell you was too hard? Tell me below.

Portrait: public domain engraving of Louis Braille.|#louisbraille #worldbrailleday #truestory #nevergiveup #themettlemethod""",
wiseman="""April 2026. Reid Wiseman commands Artemis II, and four people fly further from Earth than anyone before them.

In 2020 he lost his wife, Carroll, to cancer. He raised their two daughters. On the way round the Moon his crew asked to name a bright crater after her.

"I haven't always done it well, but I've always shown up."

Who shows up for you every single day? Tag them.

Voice and film: Reid Wiseman, NASA. NASA does not endorse this page.|#artemis2 #nasa #reidwiseman #motivation #themettlemethod""",
fog="""4 July 1952. Florence Chadwick has been swimming to California for more than 15 hours. Then the fog comes down and she cannot see the shore. She stops.

The shore was about half a mile away.

Two months later she went back. The fog came back too. This time she did not stop, and she broke the record.

Most people quit their New Year plan around the second Friday of January. You are not tired. You are in the fog.

What are you not quitting this year? Write it below and come back in December.|#quittersday #newyearsresolution #nevergiveup #truestory #themettlemethod""",
gold="""You checked the gold rate again today. Up. Down. Up. You cannot move it by one rupee.

But your body, your temper, your word, your mind? You can move those today. That is the dichotomy of control, one of the oldest Stoic ideas.

And gold only gets pure in a fire. So when life turns up the heat, remember what heat is for.

Which one are you working on: BODY, TEMPER, WORD or MIND?

Not financial advice. Just advice.|#goldrate #stoicism #mindset #selfcontrol #themettlemethod""",
viv="""Chicago, 1893. A young monk from India has lost the address he was given. He has no money and no friends in the city. He sleeps in a box at the railway yard.

Soon after, on 11 September, he stands up at the Parliament of Religions and says five words: "Sisters and brothers of America." The whole hall stands up.

12 January is his birthday, and National Youth Day in India.

Arise, awake, and stop not till the goal is reached.

What is your goal for this year? One line below.

Photographs: public domain portraits of Swami Vivekananda, 1890s.|#swamivivekananda #nationalyouthday #motivation #india #themettlemethod""",
emperor="""The most powerful man in the world did not want to get out of bed.

Marcus Aurelius had armies and palaces. He also had the same fight as you, every morning. So he wrote himself a note: was I made to lie in the bed clothes and keep myself warm?

He did not feel like it. He got up.

Save this and watch it when the alarm rings tomorrow. What time are you getting up?

Words: Marcus Aurelius, Meditations 5.1, translated by George Long, shortened.|#marcusaurelius #stoicism #morningroutine #discipline #themettlemethod""",
father="""Your father never said "I love you".

He said "Reached?" He said "Wear your helmet." He said "Check the tyres." He said "Do you need money?" He said "I was awake anyway."

That was it. That was him saying it, for twenty years.

What does your father say instead of I love you? Write it below. Then send this to him.|#father #papa #family #indianparents #themettlemethod""",
rubio="""He went to space for six months. Then his ride home sprang a leak, and six months became a year.

371 days. The longest space flight by any American. And Frank Rubio says there is still a nervous kid in him who says: man, I don't know if I can do it.

The fear does not leave. Take it with you and go.

What would you try if you did not need to be sure? Tell me below.

Voice and film: Frank Rubio, NASA. NASA does not endorse this page.|#frankrubio #nasa #fear #motivation #themettlemethod""",
young="""Australia, 1983. A race of 875 kilometres, Sydney to Melbourne, against the best runners in the country.

Cliff Young was a potato farmer. He was 61. He turned up in rubber boots, and he did not even run. He shuffled.

At night the others slept. He kept going. He won by about ten hours and beat the old record by almost two days.

You do not have to be fast. Just do not stop.

What are you doing slowly, but every day? Write it below.

All scenes with him are drawings.|#cliffyoung #running #ultramarathon #truestory #themettlemethod""",
wait="""The whole world waited thirteen years for a game.

In thirteen years a seed becomes a tree. A beginner becomes a master. A stranger becomes your family. About 4,800 days, and they will pass anyway.

Have you ever waited like that for yourself?

What are you pressing START on today? One word below.|#gaming #gamers #discipline #motivation #themettlemethod""",
coleman="""Chicago, 1920. Bessie Coleman wants to fly, and every flying school in America says no. She is a woman. She is Black.

She works in a barber shop, doing nails. So she learns French, crosses the ocean and trains in France. On 15 June 1921 she gets her pilot's licence.

They said no in English. She found a yes in French.

Which door closed on you, and what language will you learn? Tell me below.

Photographs: public domain portraits of Bessie Coleman.|#bessiecoleman #womeninaviation #truestory #nevergiveup #themettlemethod""",
walk="""Bad day? Do not fix it. Do not text it. Do not buy something. Go for a walk.

Aristotle is said to have taught while he walked. Darwin had a path made just for thinking. Beethoven walked for hours with a pencil in his pocket.

The problem did not move. You did.

Shoes on, phone off. Come back and write WALKED.|#mentalhealth #walking #baddays #stoicism #themettlemethod""",
kim="""Navy SEAL, with more than 100 combat operations. Then a doctor, from Harvard. Then an astronaut, 245 days in space.

So what would Jonny Kim tell his younger self? That failure is something to be embraced, and every mistake is a chance to learn.

You are not behind. You are on chapter one.

What was your best mistake? Tell me below.

Voice: Jonny Kim, NASA, 2017. Film: NASA and U.S. Navy. Some words are cut, and some clips show other people. NASA does not endorse this page.|#jonnykim #navyseal #nasa #motivation #themettlemethod""",
marks="""94. 81. 62. 35. A number on a paper, and the whole house goes quiet.

At seventeen everybody asks what you got. At twenty-seven nobody remembers. At forty they ask: can we trust you, can you learn, can you start again?

So study, and study hard. But you are not the number.

Send this to someone who has an exam.|#boardexams #students #examstress #studymotivation #themettlemethod""",
dyson="""Attempt 1 did not work. Attempt 500 did not work. Attempt 5,000 did not work.

James Dyson spent about five years in debt, building prototypes of a vacuum cleaner. 5,126 of them failed. Number 5,127 worked. Then the big companies said no thank you, so in the end he built his own.

You tried it three times. Try again.

What are you on attempt number two of? Write it below.

All scenes with him are drawings. James Dyson has no link to this page.|#jamesdyson #failure #entrepreneur #nevergiveup #themettlemethod""",
ten="""Find a photo of you from ten years ago. Same sun, same sky, same eyes.

That kid was scared. That kid did not know. And that kid still got you here.

Now somebody is looking at a photo of you, today. They are ten years older. They have your eyes. What do you want them to say?

Post your 2016 photo and send this to someone who was there.|#tenyearsago #2016 #growth #selfimprovement #themettlemethod""",
seneca="""It is 3 a.m. and you are losing a fight that has not happened.

The boss is angry. The money is gone. She is leaving. They are all laughing. And nobody is in the room.

Two thousand years ago Seneca wrote to a friend: we suffer more often in imagination than in reality.

Write every fear down. Most of it never comes. Save this for tonight.

What are you overthinking right now? Get it out below.

Words: Seneca, Letters 13, translated by Richard Gummere.|#overthinking #stoicism #seneca #anxiety #themettlemethod""",
ambedkar="""A boy carries a sack to school. It is his chair, because he is not allowed to sit with the others. He is thirsty, and he is not allowed to touch the tap.

So he reads. New York. London. Two doctorates.

On 26 January 1950 India's Constitution came into force. The man who led the drafting committee was that boy. Dr B. R. Ambedkar.

They would not give him water. He gave them a constitution. Pick up a book.

Which book changed you? Write it below.

Photographs: public domain portraits of Dr Ambedkar.|#ambedkar #republicday #education #truestory #themettlemethod""")
if __name__=='__main__':
    for r in sys.argv[1:] or C:
        b,h=C[r].split('|');assert h.count('#')==5,r;o=f'final/{F[r]}';os.makedirs(o,exist_ok=True)
        open(f'{o}/{F[r]}-caption.txt','w').write(b+T+h+'\n');os.system(f'cp out/{r}-cover.jpg {o}/{F[r]}-cover.jpg')
