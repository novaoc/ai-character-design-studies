from pathlib import Path
import sys,json,math,os
from PIL import Image as I, ImageDraw, ImageFont
import numpy as np
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"]="1"
import pygame,live2d as l
from OpenGL.GL import glReadPixels,GL_RGBA,GL_UNSIGNED_BYTE,glFinish,glViewport
if len(sys.argv)!=2 or sys.argv[1] not in ('poses','motion','demo'):
 raise SystemExit('Use native.py with poses, motion or demo')
base=Path(__file__).resolve().parents[1]
dest=Path.cwd()/('native-'+sys.argv[1]);dest.mkdir(exist_ok=False)
src=base/'Cubism'/'Lyra.model3.json'
data=json.loads(src.read_text(encoding='utf8'))
pygame.display.init()
w,h=1882,3344
pygame.display.set_mode((w,h),pygame.OPENGL|pygame.DOUBLEBUF|pygame.HIDDEN)
l.init();l.glInit()
model=l.Model()
model.LoadModelJson(str(src))
model.Resize(w,h);glViewport(0,0,w,h)
print('canvas',model.GetCanvasSizePixel(),model.GetCanvasSize(),model.GetPixelsPerUnit(),flush=True)
print('motion',model.GetMotionGroups(),'expressions',model.GetExpressions())
model.SetAutoBlink(False);model.SetAutoBreath(False)
ids=model.GetParamIds()
defaults={p:model.GetParamDefaultById(p) for p in ids}
draws=model.GetDrawableIds()
print('ids',draws)
print('parameters',defaults,flush=True)
def params():return {p:round(model.GetParamValueById(p),5) for p in ids}
def drive(kw,steps=1,reset=True):
 for _ in range(steps):
  if reset:
   for p,v in defaults.items():model.SetParamById(p,v)
  for p,v in kw.items():
   assert p in ids,p
   model.SetParamById(p,v)
  model.SaveParameters()
  model.Update(1/60)
def read():
 l.clearBuffer(.896,.879,.946,1.0);model.Draw();glFinish()
 return I.frombytes('RGBA',(w,h),glReadPixels(0,0,w,h,GL_RGBA,GL_UNSIGNED_BYTE)).transpose(I.Transpose.FLIP_TOP_BOTTOM).convert('RGB')
def get(kw={},steps=1):
 drive(kw,steps);return read()
def crop(im,b=(312,121,642,451)):return im.crop(tuple(int(v*2) for v in b))
def tile(ims,n,m,file,cols=3,labels=None):
 rows=(len(ims)+cols-1)//cols
 dst=I.new('RGB',(cols*n,rows*m),'#e5e0f1')
 for i,im in enumerate(ims):
  x=(i%cols)*n;y=(i//cols)*m;dst.paste(im.resize((n,m),I.Resampling.LANCZOS),(x,y))
  if labels:ImageDraw.Draw(dst).text((x+8,y+6),labels[i],fill='#33244d',font=ImageFont.truetype("arialbd.ttf",max(14,int(n*.047))))
 dst.save(dest/file)
rest=get({},75)
rest.resize((941,1672),I.Resampling.LANCZOS).save(dest/'rest.png')
crop(rest).save(dest/'face.png')
print('actual',params(),flush=True)

if sys.argv[1]=='poses':
 rec={}
 def take(label,kw,steps=5,rect=None):
  im=get(kw,steps)
  rec[label]=dict(inputs=kw,actual=params())
  return crop(im,rect) if rect else crop(im)
 turns=[take(f'{x},{y}',dict(ParamAngleX=x,ParamAngleY=y),20) for y in (18,0,-18) for x in (-25,0,25)]
 tile(turns,353,353,'head.png')
 vowels=[take(x,dict(ParamMouthOpenY=0,**{'Param'+x:1}),4,(445,328,505,378)) for x in 'AIUEO']
 tile(vowels,214,180,'vowels.png',5,list('AIUEO'))
 eyes=[take(f'open{e}',dict(ParamEyeLOpen=e,ParamEyeROpen=e,ParamMouthOpenY=1-e),3,(389,263,561,379)) for e in [1,.75,.5,.28,.1,0]]
 eyes+=[take(f'gaze{x}',dict(ParamEyeBallX=x,ParamEyeBallY=.5*x,ParamEyeLOpen=0 if x==-1 else 1,ParamEyeROpen=0 if x==1 else 1,ParamMouthOpenY=.61),8,(389,263,561,379))for x in [-1,0,1]]
 tile(eyes,355,239,'eyes.png')
 wings=[]
 for v in (-1,0,1):
  im=take('fan'+str(v),dict(ParamWingFan=v,ParamBodyAngleX=6*v,ParamBodyAngleZ=3*v,ParamAngleZ=v*10,ParamAngleX=v*20),15,(0,0,941,1672))
  wings.append(im.resize((400,711)))
 tile(wings,400,711,'wing.png')
 allfaces=[];names=model.GetExpressions()
 for n in names:
  model.ResetExpressions()
  drive({},36)
  model.SetExpression(n)
  drive({},47)
  im=read();allfaces.append(crop(im))
  rec[n]=dict(expression=n,actual=params())
 tile(allfaces,352,352,'expressions.png',3,names)
 model.ResetExpressions()
 drive({},45)
 trace=[]
 for i in range(240):
  x=math.sin(i*math.pi/60)
  drive(dict(ParamAngleX=25*x,ParamAngleZ=8*x,ParamAngleY=12*math.sin(i*math.pi/40),ParamBodyAngleX=6*x))
  model.Draw()
  pp=params()
  d={k:pp[k] for k in ids if k.startswith(('ParamWing','ParamHair','ParamLocks','ParamAngle'))}
  for j,n in enumerate(draws):
   if 'Wings' in n or 'Hair' in n:
    v=np.array(model.GetDrawableVertices(j)).reshape(-1,2)*941
    d[n]=[v[:,0].min(),v[:,0].max(),v[:,1].min(),v[:,1].max()]
  trace.append(d)
 (dest/'trace.json').write_text(json.dumps(trace))
 (dest/'poses.json').write_text(json.dumps(rec,indent=2))
 print({k:[min(d[k] for d in trace),max(d[k] for d in trace)] for k in trace[0] if k.startswith('Param')},flush=True)


if sys.argv[1]=='motion':
 # Additional native render checks: assembled mouth, motion files and gaze axes.
 dst=dest
 def motion_probe():
  result={};sheets=[]
  for group in model.GetMotionGroups():
   model.StopAllMotions();model.ResetExpressions()
   drive({},60);model.StartMotion(group,0,3)
   duration=json.loads((src.parent/data['FileReferences']['Motions'][group][0]['File']).read_text())['Meta']['Duration']
   count=max(30,math.ceil(60*duration))
   values=[];shots=[]
   for i in range(count):
    model.Update(1/60)
    values.append(params())
    if i in [round(k*(count-1)/4) for k in range(5)]:shots.append(crop(read()).resize((237,237)))
   sheets+=shots
   metrics={p:round(max(v[p] for v in values)-min(v[p] for v in values),4) for p in ids}
   result[group]=dict(frames=count,range={k:v for k,v in metrics.items() if v>.0001})
   print('motion',group,result[group],flush=True)
  model.StopAllMotions();drive({},60)
  tile(sheets,237,237,'clips.png',5,[n if i==0 else '' for n in result for i in range(5)])
  return result
 def point(n):
  v=np.array(model.GetDrawableVertices(draws.index('ArtMesh'+n))).reshape(-1,2)*[941,-941]+[470.5,836]
  return v.mean(0)
 def spots():return {n:point(n) for n in ('IridesL','IridesR','Nose','Topwear','WingsR','WingsR2','WingsL','WingsL2','FrontHair','BackHair')}
 def probe():
  r={};captures=[]
  for p in ['EyeBallLX','EyeBallLY','EyeBallRX','EyeBallRY','EyeBallX','EyeBallY','AngleX','AngleY','AngleZ','BodyAngleX','BodyAngleY','BodyAngleZ','WingFan']:
   pid='Param'+p
   seq=[]
   for s in (-1,1):
    val=model.GetParamMaxById(pid)*s;drive({pid:val},24);model.Draw()
    seq.append(spots())
    if p.startswith('Eye'):captures.append(crop(read(),(391,275,558,341)))
   r[p]={k:np.round(seq[1][k]-seq[0][k],3).tolist()for k in seq[0]}
   print('delta',p,r[p]['IridesL'],r[p]['IridesR'],r[p]['Topwear'],r[p]['WingsL'])
  tile(captures,335,133,'gaze.png',4)
  return r
 def sweep():
  shut=[]
  for f in (0,.9,-.9):
   for v in [0,.0125,.025,.0375,.05,.08,.12,.16,.33,.66,1]:
    im=get(dict(ParamMouthOpenY=v,ParamMouthForm=f),2);shut.append(crop(im,(451,338,499,369)))
  tile(shut,105,68,'release.png',11)
  eyes=[];metrics=[]
  for i in range(48):
   a=min(1,abs(i-24)/8)
   vals={'ParamMouthOpenY':.55+.35*math.cos(i*math.pi/12),'ParamEyeLOpen':a,'ParamEyeROpen':a,'ParamEyeBallX':.5*math.sin(i/17)}
   im=get(vals);metrics.append({k:params()[k] for k in vals})
   if i%3==0:eyes.append(crop(im,(393,270,556,371)))
  tile(eyes,294,182,'speak.png',4)
  seq=[]
  model.SetExpression('Angry')
  for i in range(36):
   drive({'ParamMouthOpenY':.36+.28*math.sin(i/4)})
   if i%3==0:seq.append(crop(read(),(393,267,560,374)))
  model.SetExpression('Smile')
  for i in range(36):
   drive({'ParamMouthOpenY':.36+.28*math.sin(i/4)})
   if i%3==0:seq.append(crop(read(),(393,267,560,374)))
  tile(seq,190,122,'transitions.png',6)
  return metrics
 results={'clips':motion_probe(),'travel_px':probe(),'concurrent':sweep()}
 (dest/'motion.json').write_text(json.dumps(results,indent=2))

if sys.argv[1]=='demo':
 # Silent local capture from Cubism Core draw calls, 60 Hz evaluation, 30 fps presentation
 import subprocess
 fps=30
 vid=dest/'Lyra - runtime.mp4'
 q=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','1280x960','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(vid)],stdin=subprocess.PIPE)
 def font(size,bold=False):return ImageFont.truetype(''+('arialbd.ttf' if bold else 'arial.ttf'),size)
 bold=font(45,True);small=font(19,True);detail=font(21)
 def ease(x):return (1-math.cos(math.pi*max(0,min(1,x))))/2
 def pulse(t,start,d):
  k=(t-start)/d
  return ease(min(k,1-k)*3.6)
 def bp(t,c):return 1-ease((.145-abs(t-c))/.115)
 pi=math.pi
 shots=[];stats=[]
 model.ResetExpressions()
 drive({},72)
 for i in range(60*16):
  t=i/60; ph=2*pi*t
  blink=min(bp(t,c) for c in (1.74,3.92,6.13,8.48,10.84,12.88,15.37))
  kw=dict(ParamEyeLOpen=blink,ParamEyeROpen=blink,ParamBreath=.5-.5*math.cos(ph*.28))
  mood={0:'',540:'Smile',642:'Surprised',739:'Teasing',826:'Shy',905:''}
  if i in mood:
   if mood[i]:model.SetExpression(mood[i])
   else:model.ResetExpressions()
  Y=0
  if t<4.8:
   u=t/4.8
   X=24*math.sin(ph/4.8)*math.sin(pi*u)**.45;Y=15*math.sin(ph/2.4)*math.sin(pi*u);Z=9*math.sin(ph/4.8)
   label='Head and body turns';legend='Yaw, pitch and roll with eye tracking'
   kw.update(ParamEyeBallX=-X/38,ParamEyeBallY=Y/35)
  elif t<9:
   X,Y,Z=[0]*3
   label='Speech and blink';legend='Five vowel weights with independent eyelids'
   for j,v in enumerate('AIUEO'):
    amp=pulse(t,4.8+j*.84,.84)
    kw['Param'+v]=amp
    if amp>.01:label='Vowel  /  '+v
   kw.update(ParamEyeBallX=.28*math.sin(ph*.39))
  elif t<14.9:
   X=10*math.sin((t-9)*2.2);Y=6*math.sin((t-9)*3);Z=7*math.sin((t-9)*1.4)
   label='Smile' if t<10.7 else 'Surprised' if t<12.31 else 'Teasing' if t<13.77 else 'Shy'
   legend='Live expression changes and feather movement'
   if t<10.5:kw['ParamMouthOpenY']=.65*math.sin((t-9)*6)**2
  else:
   X=10*math.sin(5.9*2.2)*(1-ease((t-14.9)*1.3));Z=7*math.sin(5.9*1.4)*(1-ease((t-14.9)*1.3));Y=6*math.sin(5.9*3)*(1-ease((t-14.9)*1.3));label='Neutral';legend='Return to rest'
  kw.update(ParamAngleX=X,ParamAngleY=Y,ParamAngleZ=Z,ParamBodyAngleX=X*.22,ParamBodyAngleY=Y*.23,ParamBodyAngleZ=Z*.24,ParamWingFan=.85*math.sin(ph*.47)*pulse(t,8.6,7.4))
  drive(kw)
  if i%2:continue
  im=read()
  frame=I.new('RGB',(1280,960),im.getpixel((0,0)))
  frame.paste(im.resize((540,960),I.Resampling.LANCZOS),(16,0))
  detailview=crop(im,(288,99,664,475))
  frame.paste(detailview.resize((685,685),I.Resampling.LANCZOS),(566,95))
  draw=ImageDraw.Draw(frame)
  draw.line((557,53,557,901),fill='#cec6de',width=2)
  draw.text((605,68),'L Y R A     /     C U B I S M     0 1',font=small,fill='#735097')
  draw.text((607,787),label,font=bold,fill='#322146')
  draw.text((607,852),legend,font=detail,fill='#604b78')
  draw.line((607,904,1192,904),fill='#ccc2dc',width=4)
  draw.line((607,904,607+585*t/16,904),fill='#8755ab',width=4)
  if i in [64,104,198,368,548,678,780,886,946]:shots.append(frame.resize((400,300)))
  stats.append(dict(time=round(t,4),params=params()))
  q.stdin.write(frame.tobytes())
 q.stdin.close();assert q.wait()==0
 tile(shots,400,300,'sample.png')
 (dest/'playback.json').write_text(json.dumps(stats))

del model
l.glRelease();l.dispose();pygame.display.quit()
