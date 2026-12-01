import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
P='/home/claude/music_src/pixabay/'
def S(lst,sp): return [(t/sp,n,g,ml) for (t,n,g,ml) in lst]
# bd03 speed 1.3
c=[(.45,'pop2',.8,0),(2.6-1.0,'riser',.6,0),(2.6,'hit',.7,1.2)]
for a in (2.6,9.0,14.6):
    c+= [(a,'whoosh',.7,0),(a+.5,'marker',.7,.7),(a+.9,'paper',.6,0),(a+3.2,'swoosh',.8,0),(a+3.7,'pop',.7,0)]
c+= [(20.2,'hit',.8,1.2),(21.4,'scribble',.5,.8),(22.2,'ding',.5,1.2)]
mix(P+'sleigh.mp3',8.0,530/30,S(c,1.3),'/home/claude/work/bd03/mix.wav')
# l02 speed 1.35
c=[(1.0,'paper',.6,0),(5.3,'pop2',.7,0),(5.8,'pop2',.7,0),(7.0,'marker',.7,.5),(7.6,'marker',.7,.5),(12.9,'pop',.6,0),(14.4,'marker',.7,.7),(20.3,'scribble',.6,1.3),(21.9,'ding',.7,1.5),(26.7,'pop',.6,0),(27.1,'pop',.6,0),(27.5,'pop',.6,0),(28.8,'marker',.6,.4),(29.3,'marker',.6,.4),(29.9,'marker',.7,.5),(33.7,'pop2',.7,0),(34.9,'pop2',.7,0),(36.3,'pop2',.7,0),(39.1,'riser',.7,0),(40.1,'hit',.8,1.5),(42.1,'pop',.6,0)]
c+=[(a,'whoosh',.7,0) for a in (4.5,11,18,26,33)]
mix(P+'neon.mp3',4.0,999/30,S(c,1.35),'/home/claude/work/l02/mix.wav')
# pr01 speed 1.25
c=[(.5,'pop2',.8,0),(1.6,'scribble',.4,.6),(3.4,'riser',.7,0),(4.4,'swoosh',.8,0),(7.2,'paper',.6,0),(9.4,'whoosh',.7,0),(9.6,'pop2',.7,0),(11.2,'pop2',.7,0),(12.4,'pop2',.7,0),(15.4,'hit',.8,1.2),(17.4,'scribble',.5,1.0),(18.6,'ding',.6,1.2)]
mix(P+'brass.mp3',15.0,528/30,S(c,1.25),'/home/claude/work/pr01/mix.wav')
