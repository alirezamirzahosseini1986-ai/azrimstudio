import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
c=[(.05,'pop2',.7,0),(1.2,'pop',.8,0),(1.25,'paper',.4,0),(2.55,'whoosh',.7,0),(4.2,'pop',.8,0),(5.2,'paper',.5,0),
   (6.3,'scribble',.45,1.0),(8.55,'swoosh',.8,0),(10.85,'whoosh',.75,0),(13.05,'swoosh',.7,0),(13.5,'pop2',.7,0),(13.8,'pop2',.6,0),(14.1,'pop2',.5,0),
   (15.2,'hit',.8,1.2),(16.5,'scribble',.45,1.0),(17.3,'ding',.6,1.4)]
mix('/home/claude/music_src/pixabay/strut.mp3',7.0,19.0,c,'/home/claude/work/l03b/mix.wav')
