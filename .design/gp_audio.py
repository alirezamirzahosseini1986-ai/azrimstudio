import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
S=[4.4,8.0,11.6]
c=[(1.55,'pop',.8,0),(2.45,'whoosh',.6,0)]
for s in S: c.append((s-.05,'swoosh',.55,0))
c += [(4.9,'paper',.5,0),(5.02,'paper',.45,0),(5.14,'paper',.45,0),(8.8,'ding',.5,1.2),(12.2,'pop2',.6,0),(15.15,'whoosh',.6,0),(16.35,'pop',.8,0),(16.45,'ding',.55,1.2),(18.0,'hit',.7,1.0),(18.9,'scribble',.4,1.0)]
mix('/home/claude/music_src/pixabay/neon.mp3',3.0,22.0,c,'/home/claude/work/gp/mix.wav')
