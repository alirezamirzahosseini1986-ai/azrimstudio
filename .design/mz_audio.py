import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
S=[2.0,5.6,9.2]; EV=13.4; END=16.2
c=[(.1,'pop2',.5,0),(.25,'pop2',.45,0),(.4,'pop2',.45,0)]
for s in S: c.append((s-.15,'swoosh',.55,0))
c += [(2.7,'pop',.7,0),(6.4,'pop2',.6,0),(2.6,'paper',.55,0),(6.2,'paper',.5,0),(6.5,'pop2',.5,0),(9.6,'riser',.45,1.2),(10.4,'whoosh',.55,0),(10.9,'ding',.55,1.4),
      (EV,'whoosh',.5,0),(EV+.3,'pop',.6,0),(EV+.45,'pop',.6,0),(EV+.6,'pop',.6,0),(END,'hit',.7,1.0),(END+.9,'scribble',.4,1.0)]
mix('/home/claude/music_src/pixabay/magic.mp3',3.5,19.0,c,'/home/claude/work/mz/mix.wav')
