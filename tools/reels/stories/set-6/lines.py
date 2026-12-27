import json,sys
L=dict(
nt1="[urgent, fast] Twenty twenty-seven is days away. [mocking, loud] And your plan, is a note on your phone?",
nt2="[confident, building] We built the whole year. [excited, loud] Inside one page!",
nt3="[energetic, fast] Every single day is already inside. Open it. [excited] Today is waiting.",
nt4="[energetic, fast] Seven habits. One tap. [excited] The streaks count themselves!",
nt5="[intense] Focus timer. Twenty-five minutes. [shouting] Go!",
nt6="[energetic, fast] Your gym. Tick a set. [excited] The rest clock starts itself!",
nt7="[intense, fast] The Eisenhower matrix. Do it. Schedule it. Hand it off. [loud] Drop it!",
nt8="[fast, excited] Your mood, in pixels. Your money. [loud] Your whole life, on one wheel!",
nt9="[excited, building] And twenty-seven things to do, before the year runs out.",
na1="[low, serious] The price? [long pause] [confident, slow] Nothing. [excited] It's free!",
na2="[urgent, excited] Follow us. Comment, Obey. [confident] And we send you the whole thing.")
K=sys.argv[1:] or L
o=[dict(id=f"{k}_{i}",text=L[k],opts=dict(temperature=T,top_p=.9)) for k in K for i,T in enumerate((.9,1.0,.8,.95))]
json.dump(o,open('assets-src/reel/vo.json','w'),indent=1);print(len(o))
