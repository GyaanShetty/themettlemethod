import os
from mus import F,M,N
T='\n\nObey the process. Link in bio.\n\n'
C=dict(
name="""One day you will be a name, and nothing else.

In 1890 Florence Nightingale, aged seventy, spoke into a new machine: "When I am no longer even a memory, just a name, I hope my voice may perpetuate the great work of my life."

Not her money. Not her house. The work.

What are you making that will still be here when you are not? One word in the comments.

Voice: Florence Nightingale, wax cylinder, London, 30 July 1890. Some pauses are cut.|#florencenightingale #legacy #mementomori #stoicism #truestory #purpose #themettlemethod""",
pause="""Somebody insults you. Your blood goes hot. Your thumb is over the send button.

Stop. Ten seconds.

Between what happens and what you do, there is a gap. Angry people live in the spark. Strong people live in the gap.

Send this to a friend with a short fuse. Then wait ten seconds before you reply.|#selfcontrol #anger #stoicism #discipline #mindset #emotionalintelligence #themettlemethod""",
subtract="""You don't need more. You need less.

A sculptor does not add the statue. He cuts away the stone.

Cut one app. Cut one habit. Cut one yes that should have been a no. What is left is your time, your energy, and you.

What are you cutting this week?|#lessismore #focus #discipline #minimalism #stoicism #selfimprovement #themettlemethod""",
circle="""Look at the five people around you. Look carefully.

One complains. One quits. One laughs at your plans. Give it a year and you will sound just like them.

Now change the table. One who trains. One who reads. One who tells you the truth. And when you find them, be that person back.

Tag someone who makes you better.

Voice and film: Sunita Williams, NASA interview. Some words between sentences are cut.|#circle #friends #mindset #discipline #stoicism #sunitawilliams #themettlemethod""",
vows="""You don't lack confidence. You have broken too many promises to yourself.

So make it small. So small you can't break it. Ten pages. Ten push-ups. Bed by eleven.

Every promise you keep is one more plank in the bridge. Confidence is not a feeling. It is a record.

Write one small promise for today in the comments. Come back tonight and write KEPT.|#keepyourword #confidence #habits #discipline #stoicism #selfimprovement #themettlemethod""",
shack="""1915. The ice crushes the Endurance. Twenty-eight men are stranded in Antarctica and nobody knows where they are.

Ernest Shackleton takes five men and a small open boat and sails 800 miles to find help. He tries three times to get back to the others, and the ice stops him. The fourth time, on 30 August 1916, he gets through. All twenty-eight men of the Endurance lived.

The plan failed. The team did not.

Who would you go back for? Tag them.

Voice: Shackleton himself, recorded in 1909 about his earlier polar expedition. Photographs: Frank Hurley and expedition archives.|#shackleton #endurance #leadership #truestory #nevergiveup #stoicism #themettlemethod""",
wright="""Two brothers. One bicycle shop. They wanted to fly.

On 14 December 1903 they tried, and it broke. Three days later they tried again. The first flight lasted twelve seconds and covered 120 feet. By noon they had stayed up for fifty-nine.

By 1969 we were on the moon.

Your first try will be small. Do it anyway. What are you trying this week?

Film: Wright Flyer, US Army, 1909. Photographs: the 1902 glider and the first flight, Library of Congress.|#wrightbrothers #firstflight #truestory #juststart #motivation #stoicism #themettlemethod""",
phone="""A boy in Chennai. No phone in the house. No television.

When his family got their first phone, he could call the hospital instead of making a two-hour trip. He never forgot it. That boy is Sundar Pichai.

You are holding a better phone than the one that changed his life. So what are you doing with it?

Comment one thing you will learn on yours this week.

Voice: Sundar Pichai, testimony to the US House Judiciary Committee, December 2018. He has no connection with this page.|#sundarpichai #chennai #india #learnsomething #motivation #mindset #themettlemethod""",
kalam="""1979. India launches its first satellite rocket, the SLV-3. About five minutes later it is in the sea.

Abdul Kalam was in charge. Seven years of work. He did not quit. Eleven months later, on 18 July 1980, they launched again and put the Rohini satellite in orbit.

The boy who once sold newspapers became the President of India.

Don't let the problem be the captain. You be the captain. What problem are you taking the wheel from?

Voice: Dr A.P.J. Abdul Kalam, speaking by phone to award winners, May 2010. Some pauses are cut.|#abdulkalam #isro #india #truestory #nevergiveup #motivation #themettlemethod""",
hawk="""He was twenty-one. The doctors gave him two years.

Stephen Hawking lost the use of his legs, his hands and his voice. With one switch, one word at a time, he kept working. A Brief History of Time has sold more than ten million copies. He lived fifty-five more years.

They gave him a deadline. He gave them the universe.

Nobody else gets to write your ending. Send this to someone who needs it today.

Voice and film: Stephen Hawking at the White House, 1998. Courtesy William J. Clinton Presidential Library.|#stephenhawking #truestory #nevergiveup #resilience #motivation #stoicism #themettlemethod""")
for r,s in C.items():
    b,h=s.split('|');o=f'final/{F[r]}';os.makedirs(o,exist_ok=True)
    open(f'{o}/{F[r]}-description.txt','w').write(b+T+h+'\n')
    os.system(f'cp out/{r}-cover.jpg {o}/{F[r]}-cover.jpg')
    for L,i in zip('AB',M[r]): print(r,L,N[str(i)][0],'/',N[str(i)][2],'/',N[str(i)][1])
