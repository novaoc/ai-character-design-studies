# Build hook for PSD2Live 4.x • file names follow the saved project's name
from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'reference/live2d-from-image/scripts'))
import live2d_pipeline as p
make=p.build_web_viewer_html
def web(ui):
 html=make(ui)
 return html.replace('"layout.p2lrt"','"Lyra.p2lrt"')
p.build_web_viewer_html=web
# Before generating the rig, protect the close-set feather tips and fine mouth geometry.
from contextlib import contextmanager
default=p._default_client_factory
@contextmanager
def client(*args,**kwargs):
 with default(*args,**kwargs) as c:
  edit=c.edit
  def before(op,**kw):
   if op=='rig_generate':
    for side in ('left','right'):
     for tier in ('upper','lower'):
      edit('layer_mesh_update',layer_id='wing_'+tier+'_'+side,changes=dict(outerMargin=6.5,wrap=18,maxEdgeDistance=10,interiorDensity=30,alphaCoverage=True,alphaThreshold=12))
    for name in ['mouth_tongue']:
     edit('layer_mesh_update',layer_id=name,changes=dict(alphaCoverage=True,outerMargin=.6,maxEdgeDistance=6,interiorDensity=12))
   return edit(op,**kw)
  c.edit=before
  yield c
p._default_client_factory=client
sys.exit(p.main())
