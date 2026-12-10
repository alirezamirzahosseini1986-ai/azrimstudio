import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
c=[(.02,'hit',.55,1.0),(.5,'whoosh',.6,0),(.58,'pop',.75,0),(.85,'scribble',.35,.5),(1.05,'ding',.55,1.3),(1.75,'whoosh',.6,0),
   (3.6,'pop2',.6,0),(3.85,'pop2',.6,0),(4.1,'pop2',.6,0),(6.15,'scribble',.4,1.0),(7.55,'swoosh',.7,0),(9.35,'swoosh',.7,0),(9.6,'ding',.4,1.2),
   (11.15,'swoosh',.7,0),(12.95,'swoosh',.6,0),(13.3,'pop2',.6,0),(13.55,'pop2',.55,0),(13.8,'pop2',.5,0),(14.9,'hit',.75,1.0),(15.9,'scribble',.4,1.2),(16.6,'ding',.5,1.4)]
mix('/home/claude/music_src/pixabay/sleigh.mp3',7.5,19.0,c,'/home/claude/work/af/mix.wav')
