import os,sys
from mus import F
T='\n\nObey the process. Link in bio.\n\n'
C=dict(
year27="""2027 is days away.

We built the whole year inside one Notion page. All 365 days are already in there. You only have to open today.

Inside: seven habits with streaks, a focus timer, a gym log with a rest clock, the Eisenhower matrix, your mood in pixels, a money page, a vision board, a life wheel, and 27 things to do before the year runs out.

It works on the free Notion plan. It costs nothing.

1. Follow @themettlemethod
2. Comment OBEY
3. We send you the link

What is your one word for 2027? Write it with your OBEY.|#notiontemplate #2027goals #habittracker #newyearreset #themettlemethod""",
voyager="""In 1977 we sent a small machine into the dark. We asked it for a few years.

This November Voyager 1 went silent. No data, only a thin empty signal. It is so far away that every question needs a whole day to get there, and every answer needs a whole day to come home.

The engineers went back to notes from 1981. On 19 December the science data came home again. After 49 years.

Some months, you will be only an empty signal too. Keep sending.

What are you still sending, even when nobody answers? Write it below.

Voice and film: NASA, "Voyager: The Grand Tour". NASA does not endorse this page.|#voyager1 #nasa #space #nevergiveup #themettlemethod""",
sari="""Pune, 1848. Savitribai Phule is seventeen, and she is walking to a school to teach girls. People throw mud, stones and dung at her on the way.

So it is said that she carried two saris. One to wear on the road. One for the classroom.

Almost fifty years later she caught the plague while helping a sick boy.

3 January is her birthday.

Who taught you when nobody else would? Tag them.|#savitribaiphule #womenshistory #education #truestory #themettlemethod""",
petrov="""September 1983. Just after midnight, a screen in a Soviet bunker says: launch. One American missile. Then five.

Stanislav Petrov's job was to report an attack. He thought: nobody starts a war with five. He said it was a false alarm. He did not know. He waited.

It was sunlight on the clouds.

The next time everything is screaming at you, wait.

What did you almost send, and are glad you did not? Tell me below.

Voice: John F. Kennedy, American University, 10 June 1963. Some words are cut.|#stanislavpetrov #history #calm #stoicism #themettlemethod""",
winton="""1988. A woman finds an old scrapbook in the attic. It is full of children's names.

Before the war, her husband Nicholas Winton had helped to get 669 children out of Prague. He almost never spoke about it, for nearly fifty years.

Then a television show filled the seats around him with those children, grown up. And they stood up.

Do something good. Then put it in the attic.

Who did something for you and never told anyone? Write their name.

Film: Prague airport, January 1939, public domain. The television scene is drawn.|#nicholaswinton #kindness #history #truestory #themettlemethod""",
land="""A man is told: all the land you can walk around in one day is yours. But be back before the sun goes down.

At noon he should turn back. But there is one more field.

Leo Tolstoy wrote this story in 1886. It is called "How Much Land Does a Man Need?", and it is short. Read it tonight. (Retold here in our own words.)

What is your one more field? One line below.|#tolstoy #enough #stoicism #storytime #themettlemethod""",
onoda="""1945. The war is over. Hiroo Onoda does not believe it. He hides in the jungle for 29 years, for a war that does not exist. His friends die. People on the island die too.

In 1974 his old commander, who now sells books, flies there and reads him one last order: stop.

Somebody hurt you years ago. They have forgotten. And you are still in the jungle.

What are you ready to put down? You do not have to say who.|#hirooonoda #lettinggo #forgiveness #truestory #themettlemethod""",
zeno="""A rich merchant loses everything in a shipwreck near Athens. He sits down in a bookshop. The bookseller is reading about Socrates.

"Where can I find a man like that?"

Years later he teaches under a painted porch. In Greek, a stoa. That is where the word Stoic comes from.

His name was Zeno. This is how ancient writers tell it.

What did you lose that brought you here? Tell me below.|#stoicism #zeno #philosophy #resilience #themettlemethod""",
wald="""The bombers come home full of holes. The army wants to put more armour where the holes are.

Abraham Wald, a mathematician, says no. Put it where the holes are not. The planes that were hit there never came home.

You study the winners and copy their mornings. The ones who did the same and failed are not here to tell you.

It is called survivorship bias. The scene is retold in a simple way.

Which advice do you not trust any more? Write it below.

Film: The Memphis Belle, U.S. Army Air Forces, 1944.|#survivorshipbias #mentalmodels #abrahamwald #thinking #themettlemethod""",
beethoven="""Vienna, 7 May 1824. The Ninth Symphony, for the first time. The man at the front is almost completely deaf.

The music ends. People who were there say he was still beating time. A young singer, Caroline Unger, turned him around so he could see it: hats in the air, a whole room cheering without a sound.

He could not hear it. He made it anyway.

What are you making that nobody can see yet? Tell me below.|#beethoven #classicalmusic #creativity #nevergiveup #themettlemethod""",
maybe="""An old farmer's horse runs away. What bad luck. Maybe.

It comes back with three wild horses. What good luck! Maybe.

This story is from China and more than two thousand years old. You are in the middle of yours, and you do not know yet what this is.

What looked like bad luck and was not? Tell me below.|#storytime #wisdom #stoicism #mindset #themettlemethod""",
akhwari="""Mexico City, 1968. The marathon is over. The winner has his medal. Then one more runner comes out of the dark with a bandage around his leg.

John Stephen Akhwari of Tanzania. He finished last. They asked him why he did not stop.

"My country did not send me 5,000 miles to start the race. They sent me to finish it."

Nobody will remember when you started. What are you going to finish? Write it below.

All scenes with him are drawings.|#johnstephenakhwari #marathon #running #nevergiveup #themettlemethod""",
jo="""1891. A young widow has a baby and an apartment full of paintings nobody wants.

Her name is Jo van Gogh-Bonger. She reads the letters at night. She writes to critics, lends paintings and plans exhibitions, for more than thirty years.

You know the name Vincent van Gogh because she never let go of it.

Not everyone is the painter. Some people are the one who kept the paintings. Tag yours.|#vangogh #jovangoghbonger #arthistory #gratitude #themettlemethod""",
nachiketa="""A boy waits at the door of Death for three days. Death is ashamed and offers him three wishes.

The third one is a question: what happens after we die? Death says, take gold, take horses, take a thousand years, only do not ask me that.

The boy says: keep your horses. All of it ends.

His name is Nachiketa. The story is from the Katha Upanishad, retold here in simple words.

The pleasant or the good. Which road called you today?|#upanishads #nachiketa #indianphilosophy #wisdom #themettlemethod""",
semmelweis="""Vienna, 1847. In one ward far more mothers die than in the other, and nobody knows why.

Ignaz Semmelweis counts and compares. The doctors come straight from the dead, and they do not wash their hands. He puts a bowl at the door. The deaths fall fast.

The doctors were insulted. He lost his post. He died in an asylum at 47.

Being right too early feels exactly like being wrong.

What were you right about too early? Tell me below.|#semmelweis #medicine #history #courage #themettlemethod""",
gandhi="""South Africa, 1893. A young Indian lawyer with a first class ticket is thrown off a train because of his skin. He sits on a cold platform all night. Do I go home, or do I stay?

He stayed.

Everybody has one cold platform. What did you decide on yours?

Voice: Mahatma Gandhi, "His Spiritual Message to the World", London, 17 October 1931. Some words are cut. Photographs: public domain.|#gandhi #mahatmagandhi #courage #truestory #themettlemethod""",
cave="""People are chained in a cave, facing a wall. Behind them there is a fire. They see shadows, give them names and argue about them. They think this is the world.

Plato wrote this more than two thousand years ago. (Retold here in our own words.)

Now look at what is in your hand. Turn around.

How many hours was your screen time yesterday? Be honest.|#plato #philosophy #screentime #digitaldetox #themettlemethod""",
doss="""Okinawa, 1945. The soldiers are ordered back, and the wounded are still on top of the cliff. One man stays. He has no gun, because he refused to carry one. They had called him a coward.

Desmond Doss lowered the men down on a rope, one by one, for hours. About 75 of them lived. His prayer was: let me get one more.

You cannot fix all of it. What is your one more today?

Photographs: U.S. government, public domain.|#desmonddoss #courage #history #onemore #themettlemethod""",
payeng="""Assam, 1979. A teenage boy finds a sandbar covered with dead snakes. The heat killed them. There is not one tree. The elders give him bamboo.

The others finished and went home. Jadav Payeng stayed.

About thirty years later forest officers followed a herd of elephants into a forest that was on no map. It is bigger than Central Park.

You want to see the forest. Plant today's tree. What is yours? One word below.

All scenes with him are drawings.|#jadavpayeng #forestmanofindia #trees #consistency #themettlemethod""",
ashoka="""More than two thousand years ago a king wins a war. Then he learns what it cost. His own edict says a hundred thousand were killed.

Ashoka could have taken the rest. Instead he had his regret cut into rock for everyone to read. He planted trees, dug wells and sent medicine for people and for animals.

Many men can win. Very few can stop.

What do you need to stop? Write it below.

Voice and film: Eleanor Roosevelt, Human Rights Day film, public domain. Some words are cut.|#ashoka #indianhistory #eleanorroosevelt #peace #themettlemethod""",
hachiko="""Tokyo, 1925. Every evening a dog walks to the station to meet his friend. One evening in May, his friend is not there. The professor died that day.

Hachiko came back for almost ten years.

There is a statue of him at Shibuya. People still meet each other next to it.

Somebody is listening for your key in the door. Go home tonight.

Show me who waits for you.|#hachiko #dogsofinstagram #loyalty #family #themettlemethod""")
if __name__=='__main__':
    for r in sys.argv[1:] or C:
        b,h=C[r].split('|');assert h.count('#')==5,r;o=f'final/{F[r]}';os.makedirs(o,exist_ok=True)
        open(f'{o}/{F[r]}-caption.txt','w').write(b+(T if r!='year27' else '\n\nObey the process.\n\n')+h+'\n');os.system(f'cp out/{r}-cover.jpg {o}/{F[r]}-cover.jpg')
    print(len(C))
