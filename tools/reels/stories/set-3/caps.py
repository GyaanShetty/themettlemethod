import os
from mus import F,M,N
T='\n\nObey the process. Link in bio.\n\n'
C=dict(
mountain="""1959, a village in Bihar. A woman falls on the mountain and the doctor is too far away.

Her husband, Dashrath Manjhi, was a poor labourer. He sold his goats, bought a hammer and a chisel, and started to hit the mountain. People laughed. They called him mad.

Twenty-two years later there was a road. A trip of about 55 kilometres became about 15.

One man. One hammer. One road. What is your mountain? Write it in the comments.

All scenes with him are drawings.|#dashrathmanjhi #mountainman #bihar #truestory #nevergiveup #discipline #themettlemethod""",
barefoot="""Rome, 1960. The Olympic marathon. One runner has no shoes, and almost nobody knows his name.

Abebe Bikila of Ethiopia ran 26 miles barefoot, on stone, into the dark, and won gold. Four years later in Tokyo he ran about six weeks after surgery on his appendix. Gold again. He was the first person to win the Olympic marathon twice.

You are still waiting for the right shoes. What would you start today without them?

Film and voice: Universal newsreel, Tokyo, 1964. Some words are cut.|#abebebikila #marathon #running #ethiopia #truestory #noexcuses #themettlemethod""",
helen="""She was six. She could not see, hear or speak.

Then Anne Sullivan came. She put Helen Keller's small hand on her own face, so she could feel how words are made. Helen started speech lessons a few years later. She went to college. She wrote books.

One person did not give up on her. Somebody once took your hand too. Tag them.

Voices and film: Anne Sullivan and Helen Keller, Fox Movietone, about 1930. Some pauses are cut. "Dumb" is Helen's own word. In her time it meant unable to speak.|#helenkeller #annesullivan #teacher #truestory #nevergiveup #kindness #themettlemethod""",
numbers="""1962. John Glenn is about to orbit the Earth, and he does not trust the computer. He says: get the girl to check the numbers.

The girl was Katherine Johnson. She was forty-three. As a child, her county had no high school for Black students, so her father moved the family 120 miles. She checked the computer's numbers by hand. Glenn went three times around the world and came home.

They called her the girl. Be so good that they learn your name.

Whose name should more people know? Write it below.

Voice: John Glenn in orbit, 20 February 1962, Universal newsreel. Some words are cut. Photographs: NASA.|#katherinejohnson #nasa #johnglenn #womeninstem #truestory #workhard #themettlemethod""",
letter="""Madras, 1913. A poor clerk writes a letter to a famous mathematician in England.

He had no degree. He had failed his college exams twice. Just pages and pages of numbers. G. H. Hardy first wondered if it was a joke. Then he looked again.

Five years later Srinivasa Ramanujan was a Fellow of the Royal Society.

You are one letter away. Who will you write to this week?

Photographs: public domain portraits of Ramanujan and Hardy.|#ramanujan #mathematics #india #truestory #takeyourshot #motivation #themettlemethod""",
visits="""Your mother is sixty. You see her twice a year.

If she lives to eighty, you do not have twenty years. You have forty visits. Forty times she opens the door. Forty times she asks if you have eaten.

And one of them is the last one. Nobody will tell you which.

Don't text. Call her. Then come back and write CALLED.|#mother #family #callyourmom #mementomori #timematters #stoicism #themettlemethod""",
sixty="""Four hours a day on your phone. In one year that is about sixty full days. Day and night.

Not working. Not sleeping. Scrolling.

In sixty days you could learn to swim, learn to cook, get strong. Nobody is stealing your time. You are handing it over.

Check your screen time right now and write the number below. Then take one hour back tonight.|#screentime #digitaldetox #focus #discipline #habits #timemanagement #themettlemethod""",
domino="""One domino can knock down a bigger one. Then a bigger one. Then a bigger one.

One late night. You miss the workout, you eat badly, you feel terrible, you stay up late again. It was never about one night. It was about what came next.

Before you do it, ask one question: and then what?

What is your first good domino? Write it below.|#secondorderthinking #mentalmodels #habits #discipline #decisions #mindset #themettlemethod""",
arena="""Paris, 23 April 1910. Theodore Roosevelt stands up at the Sorbonne and gives a speech called Citizenship in a Republic. This is the part people never forgot.

They are in the seats. You are in the arena. Get back up.

Send this to someone who is fighting for something right now.

Words: Theodore Roosevelt, shortened, read by our narrator. Photographs: Library of Congress.|#maninthearena #theodoreroosevelt #daregreatly #courage #motivation #stoicism #themettlemethod""",
doubt="""Everybody else looks so sure, and you feel like a fake.

Victor Glover flew fighter jets. NASA chose him to be an astronaut. He says he felt not good enough too. His answer: get comfortable with the doubt.

In April 2026 he flew around the Moon.

Doubt is not a stop sign. It is a passenger. Let it sit in the back seat, and keep driving. What are you doing anyway?

Voice and film: Victor Glover, NASA video, 2020. Some words are cut. NASA does not endorse this page.|#victorglover #artemis #nasa #impostorsyndrome #selfdoubt #motivation #themettlemethod""")
for r,s in C.items():
    b,h=s.split('|');o=f'final/{F[r]}';os.makedirs(o,exist_ok=True)
    open(f'{o}/{F[r]}-description.txt','w').write(b+T+h+'\n')
    os.system(f'cp out/{r}-cover.jpg {o}/{F[r]}-cover.jpg')
    for L,i in zip('AB',M[r]): print(r,L,N[str(i)][0],'/',N[str(i)][2],'/',N[str(i)][1])
