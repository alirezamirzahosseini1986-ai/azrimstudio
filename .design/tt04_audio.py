import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
S=[2.4,5.6,8.8,12.0,15.2]
c=[(.05,'hit',.6,1.0)]
for s in S: c.append((s-.05,'swoosh',.6,0))
c += [(2.7,'whoosh',.6,0),(6.6,'ding',.5,1.2),(8.95,'whoosh',.5,0),(9.5,'hit',.7,1.0),(12.2,'whoosh',.5,0),(15.8,'pop',.7,0),(16.05,'pop2',.6,0),(18.4,'swoosh',.7,0),(19.2,'hit',.7,1.0),(19.4,'scribble',.4,1.0)]
mix('/home/claude/music_src/pixabay/sleigh.mp3',7.0,21.0,c,'/home/claude/work/tt04/mix.wav')
