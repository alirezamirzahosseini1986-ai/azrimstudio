import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
c=[(.02,'pop2',.5,0),(.72,'whoosh',.65,0),(1.15,'hit',.7,1.0),(1.45,'pop',.75,0),(.85,'ding',.35,1.0),
   (2.78,'whoosh',.65,0),(2.95,'swoosh',.6,0),(3.4,'pop2',.6,0),(2.9,'ding',.38,1.0),
   (4.95,'whoosh',.65,0),(5.1,'ding',.4,1.0),(5.3,'riser',.45,.7),(5.9,'pop',.8,0),(6.05,'hit',.75,1.2),(6.25,'ding',.5,1.4),
   (8.15,'swoosh',.6,0),(8.7,'pop',.6,0),(8.85,'pop',.6,0),(9.0,'pop',.6,0),(11.2,'hit',.7,1.0),(12.0,'scribble',.4,1.0)]
mix('/home/claude/music_src/pixabay/strut.mp3',7.2,14.6,c,'/home/claude/work/mz2/mix.wav')
