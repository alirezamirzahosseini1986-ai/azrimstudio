import sys; sys.path.insert(0,'/home/claude/design')
from sfxmix import mix
R=[0.0,6.4,12.4]; END=18.6
c=[]
for s in R:
    c += [(s+.02,'swoosh',.5,0),(s+.5,'pop2',.6,0),(s+1.5,'whoosh',.55,0),(s+1.95,'pop',.7,0),(s+2.9,'swoosh',.45,0),(s+3.85,'whoosh',.6,0),(s+4.25,'ding',.5,1.2)]
c += [(R[2]+4.6+i*.14,'pop2',.35,0) for i in range(6)]
c += [(END,'hit',.7,1.0),(END+.9,'scribble',.4,1.0)]
mix('/home/claude/music_src/pixabay/swagger.mp3',9.0,22.0,c,'/home/claude/work/cc/mix.wav')
