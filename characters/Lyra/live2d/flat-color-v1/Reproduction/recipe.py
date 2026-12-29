import json,sys,shutil
from pathlib import Path
from PIL import Image
root=Path.cwd()
rev=sys.argv[1]; art=root/('art'+rev); reg=root/('reg'+rev)
folder=root/sys.argv[2];folder.mkdir(exist_ok=False)
(folder/'parts').mkdir()
def write(f,obj):(folder/f).write_text(json.dumps(obj,indent=2))
rows=json.loads((art/'layers.json').read_text())
layout=json.loads((reg/'layout.json').read_text());neutral={r['id']:r for r in layout['layers']}
seq=[];groups=[]
for r in rows:
 n=r['id']; tags=r['tags']
 if n.startswith('vowel_'):continue
 # use true four-texel per pixel mouth sources
 if (art/'Speech4x'/f'{n}.png').exists():
  a=Image.open(art/'Speech4x'/f'{n}.png')
  b=a.getbbox();im=a.crop(b); x,y=455+b[0]/4,340+b[1]/4;ratio=4
 elif n.startswith("iris_") or n not in neutral:
  a=Image.open(art/r['file']);b=a.getbbox();im=a.crop(b); x,y=b[:2];ratio=1
 else:
  old=neutral[n];im=Image.open(reg/old['image']['path']);x,y=[old['rect'][key] for key in ['left','top']];ratio=1
 im.save(folder/'parts'/f'{n}.png')
 name=r['group']
 if name not in groups:groups.append(name)
 row=dict(id=n,name=n,tags=tags,group=name,visible=True,opacity=1.0,image=dict(path=f'parts/{n}.png',width=im.width,height=im.height),rect=dict(left=x,top=y,width=im.width/ratio,height=im.height/ratio))
 if n=='cheek':
  row['tags']=['object']
  row['variant']=dict(type='toggle',parameter='ParamBlush')
 seq.append(row)
layout.update(layers=seq,groups=[dict(path=g,visible=True,opacity=1) for g in groups]);write('layout.json',layout)
axes=[];physics=[]
def channel(label,targets,degrees,pivot,weight,amp,length,mode='X'):
 pid='Param'+label;shapes=[]
 for i,n in enumerate(targets):
  for v in [-1,1]:
   op=dict(type='rotate',degrees=v*degrees,pivot=pivot[i] if isinstance(pivot[0],list) else pivot)
   if mode=='Y': op=dict(type='scale',factors=[1,1+v*degrees],pivot=pivot)
   shapes.append(dict(target=('deformer:'+('Front Hair Physics' if n=='fringe' else 'Back Hair Physics')) if mode=='Y' else 'layer:'+n,value=v,operations=[op]))
 axes.append(dict(summary=label,parameter=dict(id=pid,name=label,min=-1,max=1,default=0),shapes=shapes))
 inp=[dict(parameter='ParamAngleX',weight=weight,type='x'),dict(parameter='ParamAngleZ',weight=100-weight,type='angle')] if mode=='X' else [dict(parameter='ParamAngleY',weight=100,type='angle')]
 physics.append(dict(id='Phys'+label,name=label,layer_ids=targets,inputs=inp,outputs=[dict(parameter=pid,vertex=len(length),scale=amp)],segments=[dict(length=v,mobility=.86,delay=.86,acceleration=1.05) for v in length]))
for label,t,ang,piv,amp,l in [('HairFX',['fringe'],1.35,[.5,.12],2.0,[11]),('HairBX',['bob_rear'],1.55,[.5,.24],1.85,[11,10,9]),('Locks',['sidelock_right','sidelock_left'],2.25,[.5,.24],2.2,[16,12]),('WingUpper',['wing_upper_right','wing_upper_left'],2.7,[[.90,.07],[.1,.07]],2.3,[18,15]),('WingLower',['wing_lower_right','wing_lower_left'],3.15,[[.90,.07],[.1,.07]],2.4,[20,17,12])]:
 channel(label,t,ang,piv,72,amp,l)
channel('HairFY',['fringe'],.018,[.5,.1],100,2,[10],'Y')
channel('HairBY',['bob_rear'],.018,[.5,.15],100,2,[14,12],'Y')
def wingfan():
 shapes=[]
 for n in [x['id'] for x in seq if x['id'].startswith('wing_')]:
  right='right' in n;sign=1 if right else -1
  for v in [-1,1]:
   shapes.append(dict(target='layer:'+n,value=v,operations=[dict(type='rotate',degrees=v*sign*(3 if 'upper' in n else 1.6),pivot=[.88 if right else .12,.06])]))
 axes.append(dict(summary='Wing fan',parameter=dict(id='ParamWingFan',name='Wing spread',min=-1,max=1,default=0),shapes=shapes))
wingfan()
rig=dict(disable_modifiers=['hair','mouth.outline','eye.see-through','brow.see-through','simulation','outfit.creature','outfit.skirt','outfit.ribbons','brow.blink'],author_axes=axes,physics_modifiers=physics,vts_tracking=True,
 web_ui=dict(title='Lyra',camera=False,sliders=dict(groups={'Wings':['ParamWingFan','ParamWingUpper','ParamWingLower'],'Vowels':['ParamA','ParamI','ParamU','ParamE','ParamO']}),toggles=[]))
exp=[]
def expression(n,eye,brow,tilt,mouth,cheek=0,openy=0,wink=None):
 entries=[]
 for side in 'LR':
  for k,v,blend in [('Eye'+side+'Open',0 if wink==side else eye,'MULTIPLY'),('Brow'+side+'Y',brow,'ADD'),('Brow'+side+'Angle',tilt,'ADD')]:
   entries.append(dict(parameter='Param'+k,value=v,blend=blend))
 entries.append(dict(parameter='ParamMouthForm',value=mouth,blend='OVERWRITE'))
 for k,v in [('Blush',cheek),('MouthOpenY',openy)]:
  if v:entries.append(dict(parameter='Param'+k,value=v,blend='ADD'))
 exp.append(dict(id=n,name=n.title(),entries=entries))
expression('smile',.86,.22,.12,1,.28)
expression('sad',.81,.16,-.85,-.82)
expression('angry',.84,-.5,.92,-.95)
expression('surprised',1.55,.9,0,-.15,0,.55)
expression('shy',.72,.15,-.5,.4,.86)
expression('sleepy',.42,-.23,-.25,-.22)
expression('flustered',1.22,.47,-.7,-.37,1,.29)
expression('teasing',.95,.28,.15,.8,.54,0,'L')
expression('smug',.68,.15,.45,.75)
extra=[dict(ParamMouthOpenY=0,**{'Param'+v:1.0}) for v in 'AIUEO']+[dict(ParamEyeLOpen=0,ParamMouthOpenY=.72),dict(ParamEyeROpen=0,ParamEyeLOpen=0,ParamMouthOpenY=.9)]
rig['disable_modifiers']+=['eye.emotion','eye.smile','mouth.interior-depth','eye.lid-fade']
rig['modifier_updates']={'face/fitted':dict(strength=.78,tuning=dict(headShellTurn=.63),values=dict(turn=32,look=76,depth=70)),
 'eye/fitted':dict(tuning=dict(gazeX=14,gazeY=10)), 'mouth.jaw':dict(values=dict(share=5)),
 'body/legacy':dict(strength=1,tuning=dict(turnDegrees=9,bodyZDegrees=4,hipShift=2.2,armSwingDegrees=4,breathLift=2.4,breathWiden=1.6,sink=2.2,rise=1.2))}
rig['bind_to_deformer']=[dict(deformer_name='Face Warp Deformer',layer_ids=['cheek'])]
rig['motion_scale']=dict(clips=['Idle','Nod','Shake'],parameters={'ParamAngle'+a:.73 for a in 'XYZ'}|{'ParamBodyAngle'+a:.7 for a in 'XYZ'})
rig['parameter_defaults']={'ParamAngle'+a:dict(min=-v,max=v) for a,v in zip('XYZ',[25,18,15])}
write('post_rig.json',rig);write('expressions.json',exp);write('extra_poses.json',extra)
