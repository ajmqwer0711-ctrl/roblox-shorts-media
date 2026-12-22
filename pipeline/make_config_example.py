"""Example: writes config.json + meta.json for stories 005-007 from (shot, offset) times. Copy it for new stories."""
import json,re
import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'stories','')
def mk(slug,mood,sfx,cards,meta,**kw):
    D=eval(re.search(r'^DUR = (\[.*?\])',open(R+slug+'/shots.py').read(),re.M).group(1)); D=[round(d*24)/24 for d in D]; st=[round(sum(D[:i]),3) for i in range(len(D)+1)]
    A=lambda s,o:round(st[s]+o,3)
    c=dict(title_slug=slug[4:],voice=None,dur=D,music=[[mood,i] for i in range(len(D))],rain_shots=[],wind_shots=kw.pop('wind',[]),fade_out=0.15,
      sfx=[[k,A(s,o)]+r for k,s,o,*r in sfx],cards=[[A(s,o),min(A(s2,o2),sum(D)),sty,tx] for s,o,s2,o2,sty,tx in cards],**kw)
    json.dump(c,open(R+slug+'/config.json','w'),indent=1,ensure_ascii=False); json.dump(meta,open(R+slug+'/meta.json','w'),indent=1,ensure_ascii=False); print(slug,sum(D))
def M(title,desc,tags,pin): return dict(title=title,description=desc,tags=tags,category_id="1",made_for_kids=False,pinned_comment=pin)
G="{\\c&HFFFFFF&}"
mk('005-grandma-hungry','funny',[
 ('gasp',0,.4),('thud',0,.42),('scream',0,.5,.7),('huh',1,.45),('whoosh',2,.15),('slam',2,.32),('evil',2,.7),('gulp',3,.15),('gulp',3,.3),('gulp',3,.45),('boing',3,.8),
 ('evil',4,.1),('slam',5,.18),('slam',5,.62),('slam',5,1.02),('slam',5,1.36),('boing',5,1.4),('twinkle',6,.55),('run',7,0,.3),('thud',7,.3),('scream',7,.45,1.0),
 ('whoosh',8,.5),('slam',8,.68),('thud',9,.4),('pop',9,.45),('scream',9,.6,.4),('roll',10,0,1.6),('boing',10,.0),('boing',10,.62),('scream',10,.62,.5),('roll',11,0,.35),('slam',11,.35),
 ('huh',12,.1),('blah',12,.5,.7),('womp',13,-.05),('whoosh',13,.78),('slam',13,1.0),('scream',13,1.1,.8)],
 [(0,.45,1,-.02,'Say','"HUNGRY?!"'),(2,.35,3,-.05,'Say','EAT!'),(4,.05,5,-.05,'Say','THAT WAS A SNACK.'),(6,.55,7,-.05,'Say','NOW... DESSERT?'),(7,.35,8,-.05,'Say','HELP!!'),(8,.0,8,.66,'Say','ONE MORE BITE!'),
  (12,.45,13,-.02,'Say','DID *YOU* EAT?!'),(13,1.0,13,2,'Say','NOOO!')],
 M("Never Tell Grandma You're Hungry 😭🍗 #roblox #shorts","I said I was a LITTLE hungry. ONE time. 💀\n\nWait for Grandma's mom... 😳\n\nWhat does your grandma ALWAYS make you eat? 👇\n\n#roblox #robloxanimation #grandma #funny #relatable #shorts",
  ["roblox","roblox animation","roblox funny","grandma","grandma cooking","hungry","family comedy","relatable","funny animation","3d animation","shorts"],"What food does your grandma never let you say no to? 🍗👇"),
 premise="{\\fs70}TELLING GRANDMA\\N{\\c&H00E1FF&}\"I'M A LITTLE HUNGRY\"")
hud=[]
def H(s,o,s2,o2,t): hud.append((s,o,s2,o2,'Hud',t))
H(1,0,2,-.02,'DOG: 3.0 MILES AWAY'); H(2,0,3,.2,'DOG: 3.0 MILES AWAY')
def run(s,o,e,a,b,fmt):
    n=max(1,int((e-o)/.125))
    for i in range(n): H(s,o+i*(e-o)/n,s,o+(i+1)*(e-o)/n,fmt(a+(b-a)*i/n))
mi=lambda v:f'DOG: {v:.1f} MILES AWAY'
run(3,.2,1.1,3.0,2.6,mi); run(4,0,1.4,2.6,2.0,mi); run(5,0,1.2,2.0,1.5,mi); run(6,0,1.1,1.5,1.1,mi); run(7,0,1.2,1.1,.5,mi); run(8,0,1.2,2600,120,lambda v:f'DOG: {int(v)//10*10} FEET AWAY'); H(9,.25,10,0,'DOG: HERE.')
mk('006-snack-dog','chase',[
 ('crinkle',0,.1,.5),('crinkle',0,.85,.6),('pop',0,.68),('boing',1,.45),('boing',1,.62),('sniff',1,.85),('ding',2,.0),('whoosh',3,.15),('run',3,.22,.88),('bark',3,.5),('run',4,0,1.4),('scream',4,.57,.5),('whoosh',4,.47),
 ('run',5,0,.38),('crash',5,.38),('huh',6,.1),('whoosh',7,0),('bark',7,.35),('bark',7,.6),('roll',8,0,1.2),('crash',9,.25),('slam',9,.25),('huh',10,.4),('whimper',10,.65),('sniff',11,.35),('sniff',11,.8),
 ('womp',12,.1),('crinkle',13,.3,.3),('whoosh',14,.3),('thud',14,.45),('sniff',14,.8),('sniff',14,1.3)],
 [(0,0,1,-.02,'Card','{\\fs92}OPENING CHIPS...\\NVERY QUIETLY'),(11,.1,12,-.02,'Say','OK. ONE CHIP.'),(12,.25,13,-.02,'Say','NO THANKS.'),(13,.05,13,.65,'Say','...FINE.'),(14,.5,14,2,'Say','THAT ONE. I WANT\\NTHAT ONE.')]+hud,
 M("He Heard The Chip Bag From 3 MILES Away 😭🐶 #roblox #shorts","I opened ONE bag of chips. My dog was 3 miles away. 💀\n\nHow far away can YOUR dog hear a snack? 👇\n\n#roblox #robloxanimation #dog #funnydog #relatable #shorts",
  ["roblox","roblox animation","roblox funny","dog","funny dog","dog hears snack","chip bag","pets","relatable","3d animation","shorts"],"How far away can your dog (or cat) hear a snack bag? 🐶👇"),wind=[1,3])
T=['5 MINUTES','1 HOUR','6 HOURS','4 MONTHS','7 MONTHS','1 YEAR','10 YEARS','60 YEARS','75 YEARS','75 YEARS']
hud=[]
for s in range(1,10): H(s,0,s+1,0,'WAITING: '+T[s-0] if s<10 else '')
H(10,0,11,0,'WAITING: 75 YEARS'); H(11,0,12,0,'WAITING: 75 YEARS'); 
run(13,.7,2.1,0,14,lambda v:f'MOM IS WAITING: {int(v)} MIN'); H(13,0,13,.7,'MOM IS WAITING: 0 MIN')
mk('007-five-minutes','lounge',[
 ('scream',0,.05,.65),('ding',0,.8),('huh',1,.4),('blah',2,0,1.2),('blah',3,0,1.0),('whoosh',3,0),('blah',4,0,1.0),('whoosh',4,0),('twinkle',5,.05),('yip',5,.4),('yip',5,.7),('blah',5,0,1.0),('whoosh',6,0),('blah',6,0,1.1),('womp',7,.1),
 ('blah',8,0,1.4),('whoosh',8,.4),('blah',9,.05,.6),('ding',9,.6),('scream',10,.52,.8),('gasp',11,.2),('blahlow',11,.45,.8),('evil',12,.3),('ding',12,.12),('blahlow',13,0,2.1)],
 [(0,0,0,.76,'Hook','{\\fs80}HOW LONG IS\\NMOM\'S "5 MINUTES"?'),(0,.78,1,0,'Say','"JUST 5 MINUTES!"'),(2,.1,3,-.05,'Say','BLAH BLAH BLAH'),(8,.3,9,-.05,'Say','"...AND THEN SHE SAID"'),(9,.1,10,-.05,'Say','"OK BYEEE!"'),(10,.52,11,-.02,'Say','"SWEETIE?!"'),(11,.45,12,-.02,'Say','"KEVIN?!"'),(12,.12,13,-.02,'Say','JUST 5 MINUTES, MOM.')]+hud,
 M("Mom Said \"Just 5 Minutes\"... 75 YEARS Later 😭 #roblox #shorts","She met ONE friend outside the store. 💀\n\nWait for his revenge... 😳\n\nWhat's the longest you ever waited for your mom? 👇\n\n#roblox #robloxanimation #mom #funny #relatable #shorts",
  ["roblox","roblox animation","roblox funny","mom","just 5 minutes","moms be like","family comedy","relatable","funny animation","3d animation","shorts"],"Longest you've ever waited while your mom talked? ⏰👇"),wind=[4])
