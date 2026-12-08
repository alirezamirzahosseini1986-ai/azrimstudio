import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
c=[(.02,'hit',.55,1.0),(.45,'whoosh',.6,0),(.58,'pop',.8,0),(1.65,'whoosh',.6,0),(3.2,'pop2',.6,0),(3.7,'pop',.6,0),(4.25,'ding',.45,1.2),
   (6.05,'scribble',.45,1.2),(7.55,'swoosh',.7,0),(7.75,'hit',.5,1.0),(9.35,'swoosh',.7,0),(11.15,'swoosh',.7,0),(11.4,'paper',.5,0),(12.95,'swoosh',.6,0),
   (13.3,'pop2',.6,0),(13.55,'pop2',.55,0),(13.8,'pop2',.5,0),(14.9,'hit',.75,1.0),(15.9,'scribble',.4,1.2),(16.6,'ding',.5,1.4)]
mix('/home/claude/music_src/pixabay/brass.mp3',14.0,19.0,c,'/home/claude/work/mf/mix.wav')
