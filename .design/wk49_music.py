import sys; sys.path.insert(0,'/home/claude/design')
from music import make
def sc(lst, sp): return [(t/sp, k) for t,k in lst]
# bd03: 23s content /1.3
make('/home/claude/work/bd03/music.wav', 530/30, bpm=122, style='pop', seed=3, drop=2.6/1.3,
     sfx=sc([(2.6,'riser'),(2.6,'hit'),(9.0,'whoosh'),(14.6,'whoosh'),(20.2,'hit'),(5.8,'whoosh'),(12.2,'whoosh'),(17.8,'whoosh')],1.3))
# l02: 45s /1.35
make('/home/claude/work/l02/music.wav', 999/30, bpm=120, style='house', seed=5, drop=4.5/1.35,
     sfx=sc([(4.5,'riser'),(4.5,'hit'),(11,'whoosh'),(18,'whoosh'),(20.4,'riser'),(22.0,'hit'),(26,'whoosh'),(33,'whoosh'),(40.1,'riser'),(40.1,'hit')]+[(x,'pop') for x in (1.0,5.3,5.8,26.7,27.1,27.5,33.7,34.9,36.3)],1.35))
# pr01: 22s /1.25
make('/home/claude/work/pr01/music.wav', 528/30, bpm=116, style='lofi', seed=7, drop=4.2/1.25,
     sfx=sc([(4.2,'riser'),(4.4,'hit'),(9.4,'whoosh'),(15.4,'riser'),(15.5,'hit')]+[(x,'pop') for x in (.5,9.6,11.2,12.4)],1.25))
