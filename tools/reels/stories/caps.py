import os
from mus import F,M,N
T='\n\nObey the process. Link in bio.\n\n'
C=dict(
leave="""You already paid for it. So stop paying.

The job, the habit, the plan that died in March. We keep things because of what they cost us, not because of what they give us. That is the sunk cost trap.

Ask one question tonight: if you were starting today, would you choose it again? If the answer is no, leave it in 2026.

What are you leaving behind? One word in the comments.

Voice: Jawaharlal Nehru, "Tryst with Destiny", 1947.|#stoicism #newyear2027 #mindset #sunkcost #discipline #selfimprovement #themettlemethod""",
dayone="""One day. Or day one.

Day one, you are terrible. Day ten, you are tired. Day thirty, nobody has noticed. Show up anyway.

One push-up counts. One page counts. One walk around the block counts. A zero does not.

Comment DAY 1 and begin.|#dayone #nozerodays #discipline #newyear2027 #consistency #stoicism #themettlemethod""",
compound="""One percent. That is all.

1.01 to the power of 365 is 37.8. 0.99 to the power of 365 is 0.03. Life is not this tidy, but the direction is true: small days add up, both ways.

You will not see it in a week or a month. That is where most people quit.

Save this for the day you want to stop.|#compounding #onepercentbetter #habits #discipline #mentalmodels #stoicism #themettlemethod""",
fight="""Hope, on its own, does nothing. Hope has to work.

You failed? Good. Get up. You failed again? Good. Get up. Then hope for it, and go and fight for it.

Send this to someone who is about to give up.

Voice: Michelle Obama, final remarks as First Lady, January 2017.|#hope #nevergiveup #motivation #discipline #resilience #stoicism #themettlemethod""",
old="""He is eighty years old. He has your face. And he has one question.

You were scared they would laugh. He cannot even remember their names.

You still have the legs. You still have the years. You still have today.

What would the old you ask you to start?|#regret #mementomori #stoicism #lifelessons #startnow #mindset #themettlemethod""",
wilma="""The doctor said she would never walk again. Her mother said she would.

Wilma Rudolph had polio as a child and wore a metal brace for years. In Rome in 1960 she won three gold medals: the 100 metres, the 200 metres and the relay.

"I believed my mother."

Someone will always tell you what you can't do. Choose who you believe.

Newsreel: Universal, 1962.|#wilmarudolph #olympics #truestory #nevergiveup #motivation #stoicism #themettlemethod""",
apollo="""April 1970. Three men, 200,000 miles from home, and the air is turning to poison.

The spare filters are square. The hole is round. So Houston talks the crew through building an adapter from what is on board: plastic bags, cardboard and tape. It worked. They came home.

Stop waiting for what you don't have. Use what you have.

Audio and film: NASA, Apollo 13. Some radio pauses are cut.|#apollo13 #nasa #truestory #problemsolving #motivation #stoicism #themettlemethod""",
chawla="""A girl in a small town looks up and sees a plane.

Kalpana Chawla grew up in Karnal. She studied in Chandigarh, Texas and Colorado, and in 1997 she became the first woman born in India to go to space. In 2003 she and six crewmates were lost with Columbia.

Somewhere tonight, a girl in a small town is looking up. Tell her she can.

Voice and film: NASA.|#kalpanachawla #karnal #womeninspace #india #dreambig #nasa #themettlemethod""",
mirror="""Stop pretending. You are copying somebody who is copying somebody.

There are eight billion people, and only one of you. Drop the mask.

What would you do differently if nobody was watching?

Voice: Oprah Winfrey, White House interview, 2013.|#beyourself #authenticity #mindset #selfimprovement #stoicism #confidence #themettlemethod""",
edison="""December 1914. Thomas Edison's factories are burning. Thirteen buildings, damaged or gone. He is sixty-seven.

"I am 67, but I'm not too old to make a fresh start."

They cleared the ashes and started to build again.

You are not too old. You are not too late. Start again, today.

Photographs: US National Park Service.|#thomasedison #startagain #truestory #resilience #motivation #stoicism #themettlemethod""")
for r,s in C.items():
    b,h=s.split('|');o=f'final/{F[r]}';os.makedirs(o,exist_ok=True)
    open(f'{o}/{F[r]}-description.txt','w').write(b+T+h+'\n')
    os.system(f'cp out/{r}-cover.jpg {o}/{F[r]}-cover.jpg')
    for L,i in zip('AB',M[r]): print(r,L,N[str(i)][0],'/',N[str(i)][2],'/',N[str(i)][1])
