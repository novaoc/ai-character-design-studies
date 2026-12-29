# Lyra • original canvas, manually traced ownership masks and underpaint
from pathlib import Path
import sys, json, math
from PIL import Image as I, ImageDraw as D, ImageChops as C, ImageOps as O, ImageFilter as F, ImageFont
import aggdraw as G, numpy as np, cv2
from scipy import ndimage as ndi
release=Path(__file__).resolve().parents[1]
root=Path.cwd()
sys.path.insert(0,str(root/'reference/live2d-from-image/scripts'))
import live2d_pipeline as lp
srcdir=release/'Inputs'
out=root/sys.argv[1]; out.mkdir(exist_ok=False)
png=out/'PNG';png.mkdir()
S=I.open(srcdir/'Flat-concept.png').convert('RGBA')
study=I.open(srcdir/'Separation-r02.png').convert('RGB')
W,H=z=S.size
assert z==(941,1672)
S.save(out/'approved.png')
orig=np.array(S);raw=orig[:,:,3]
core=raw>105
matte=ndi.binary_dilation(core,iterations=2)
orig[:,:,3]=np.where(matte,np.clip(raw.astype(float)*1.03,0,255),0).astype('uint8')
S=I.fromarray(orig)
A=S.getchannel(3)
blank=lambda:I.new('RGBA',z)
ink='#2e1b44'
def path(s,fill=255,w=0,pen=255,size=z):
 a=I.new('L' if type(fill)==int else 'RGBA',size)
 g=G.Draw(a)
 g.symbol((0,0),G.Symbol(s),G.Pen(pen if a.mode=='L' else ink,w) if w else None,G.Brush(fill))
 g.flush()
 return a
def mask(s):return path(s)
def box(*b):
 a=I.new('L',z);D.Draw(a).rectangle(b,255);return a
def mt(a,b):return C.multiply(a,b)
def sub(a,b):return mt(a,O.invert(b))
def union(*ms):
 m=ms[0]
 for n in ms[1:]:m=C.lighter(m,n)
 return m
def clip(a,m):
 a=a.copy();a.putalpha(mt(a.getchannel(3),m));return a
def color(m,c):
 a=I.new('RGBA',z,c);a.putalpha(m);return a
def stack(*a):
 r=blank()
 for l in a:r.alpha_composite(l)
 return r
def flip(a,mid=475):
 m=I.new(a.mode,z);m.paste(O.mirror(a),(int(mid*2)-W,0));return m
def isolate(b):
 c=np.array(study.crop(b)); y=c.min(2)
 inside=ndi.binary_fill_holes(y<147)
 inside=inside & ((y<65)|ndi.binary_erosion(inside))
 alpha=np.where(inside,255,255*np.clip((251.-y)/212.,0,1))
 alpha=np.where(ndi.binary_dilation(inside,iterations=2),alpha,0)
 m=np.clip((c.astype('float32')-255)/np.maximum(.001,alpha[:,:,None]/255)+255,0,255)
 m[(alpha<255)&(alpha>0)]=[44,24,70]
 return I.fromarray(np.dstack((m,alpha)).astype('uint8'))
def placed(im,xy,sz=None):
 a=blank()
 if sz:im=im.resize(sz,I.Resampling.LANCZOS)
 a.paste(im,xy);return a
def cut(s):return clip(S,mask(s))
def outline(a):
 return a.getchannel(3)
def projected(a,occlude,d=2,f=.85):
 b=a.getbbox();r=lp.reproject_visible_pixels(np.array(a.crop(b)),b,orig,np.asarray(occlude)>60,dilate_iters=d,feather_sigma=f,feather_occluders_only=True)
 p=placed(I.fromarray(r),b[:2]);p.putalpha(outline(a));return p
def fade(a,r):return a.filter(F.GaussianBlur(r))
def expand(m,n=1):return m.filter(F.MaxFilter(2*n+1))
def stroke(s,w=2.5,c=ink):
 a=blank();g=G.Draw(a);g.symbol((0,0),G.Symbol(s),G.Pen(c,w));g.flush();return a
def solid(s,c,w=2.8):return path(s,c,w)
def paint(a,b,m):
 a=a.copy();a.paste(b,(0,0),m);return a
def region(a,m,c):
 return paint(a,I.new('RGBA',z,c),m)
def remove(a,m,r=4):
 b=expand(m,10).getbbox()
 p=np.array(a.crop(b));p[:,:,:3]=cv2.inpaint(p[:,:,:3],np.array(m.crop(b)),r,cv2.INPAINT_NS)
 a=a.copy();a.paste(I.fromarray(p),b[:2]);return a
layers={};high={};info={};extras=[]
def add(name,a,tags,group='Body',hidden=False):
 assert a.getbbox(),name
 layers[name]=a; info[name]=(tags.split(),group,hidden)
 if hidden:extras.append(name)
def studywing():
 a=isolate((653,229,819,644))
 a=a.crop(a.getbbox())
 print('Wing master',a.size)
 return a.resize((359,773),I.Resampling.BICUBIC)
# The wing root, wrist and hand orientation use character-relative side names
master=studywing()
for rank,y in [('lower',759),('upper',660)]:
 for side in ['right','left']:
  a=placed(master,(52,y))
  if side=='left': a=flip(a,472)
  add('wing_'+rank+'_'+side,a,'wings '+side,'Wings')
# Peach central extension, shaped to sit inside the jacket.
panel=solid('M341 584 Q475 559 609 584 L592 778 Q475 802 358 778 Z','#fbc1ae')
panel=stack(panel,stroke('M354 590 L367 772 Q475 794 583 772 L596 590',2,'#e3a28e'),
 stroke('M367 615 Q429 662 475 697 Q524 658 584 615 M366 657 L475 738 L584 657',4,'#f7b29e'))
add('jacket_back_panel',panel,'top','Wings')
# Original skin, leg contours, completed upper thighs and boots
for side in ['right','left']:
 rev=side=='left'
 def orient(a):return flip(a,473) if rev else a
 # full leg drawn beneath skirt, no hem residue
 legbase=orient(solid('M341 851 Q396 808 465 851 L466 951 L365 951 Z','#fbdad1'))
 if rev:
  keep='M480 929 L492 930 L548 924 L552 925 L585 922 L569 1003 L576 1250 L539 1430 L492 1431 L475 1256 L477 1140 L476 1030 Z'
  legbase=solid('M480 850 Q532 815 605 851 L581 949 L481 949 Z','#fbdad1')
 else:keep='M357 922 L409 927 L416 924 L467 929 L470 1060 L474 1220 L455 1431 L407 1431 L369 1220 L379 1050 Z'
 leg=stack(clip(legbase,box(310,790,620,936)),cut(keep))
 # Keep original contours without the semicircle of the boot rim
 for x0,x1 in ([(494,536)] if rev else [(411,451)]):
  leg=clip(leg,union(box(300,800,620,1398),box(x0,1393,x1,1431)))
  leg=stack(solid(f'M{x0+1} 1394 L{x1-1} 1394 L{x1-1} 1448 L{x0+1} 1448 Z','#efb5a9'),leg)
 leg=stack(leg,clip(S,box(487 if rev else 400,1389,547 if rev else 460,1405)))
 leg=stack(leg,clip(S,mask('M491 1402 L541 1402 L536 1423 L493 1423 Z' if rev else 'M406 1402 L456 1402 L453 1423 L408 1423 Z')))
 leg=remove(leg,mt(orient(mask('M375 920 L464 921 L464 935 L375 935 Z')),outline(leg)),6)
 add('leg_'+side,leg,'leg '+side,'Legs')
 bootcut=mask('M475 1400 L493 1400 L495 1428 Q514 1430 536 1428 L538 1400 L573 1400 L573 1620 L474 1620 Z' if rev else 'M370 1401 L408 1401 L410 1428 Q430 1431 451 1428 L453 1401 L472 1401 L472 1620 L370 1620 Z')
 boot=clip(S,mt(bootcut,box(367,1408,577,1620)))
 rim=orient(solid('M395 1418 Q427 1397 462 1418 L461 1440 L397 1440 Z','#b45f2a'))
 add('rim_'+side,rim,'foot '+side,'Legs')
 layers['leg_'+side]=layers.pop('leg_'+side)
 add('boot_'+side,boot,'foot '+side,'Legs')
# Skirt. Carry pleats through the hidden waist.
skirt=solid('M388 642 L564 642 Q609 788 641 907 L605 917 L601 913 L550 923 L546 919 L492 928 L488 922 L478 922 L477 928 L416 921 L415 925 L353 917 L351 912 L310 909 Q343 782 388 642 Z','#694596')
for s in ['M403 683 L352 917','M448 680 L415 924','M478 665 L479 923','M510 680 L550 921','M549 683 L603 914','M570 685 L630 909','M380 680 L318 909']:
 skirt=stack(skirt,stroke(s,4,'#361d50'))
skirt=clip(skirt,box(293,618,654,912))
skirt=stack(skirt,cut('M318 894 L355 903 L479 894 L625 895 L630 907 L600 917 L552 925 L494 929 L478 929 L417 923 L411 927 L355 919 L343 916 L317 911 Z'))
# Collar, jacket and original sleeve edges
armR='M331 502 C314 549 302 588 277 629 Q266 647 274 672 C239 711 245 749 280 774 L277 814 Q281 822 290 822 L320 822 L328 820 Q333 804 336 776 Q351 732 362 709 L387 651 Q395 612 390 569 Q350 518 331 502 Z'
armL='M617 502 C636 552 646 589 670 629 Q682 647 672 673 C708 709 702 750 666 774 L668 813 Q665 822 655 822 L628 822 L620 820 Q617 796 612 776 L564 648 Q554 608 558 569 Q600 516 617 502 Z'
hands=['M289 813 Q308 810 321 815 C321 830 334 833 326 877 Q325 900 318 899 Q309 898 312 865 Q298 887 321 914 Q326 920 319 922 Q323 931 316 931 L312 937 Q308 940 302 930 L287 911 L277 874 Q287 840 289 813 Z',
'M627 815 Q642 810 657 813 Q659 846 670 874 L659 911 L644 930 Q636 942 632 935 L630 931 Q622 932 627 922 Q620 921 627 912 Q650 887 637 866 Q639 898 630 899 Q622 899 622 879 C617 844 624 829 627 815 Z']
arms=[];handset=[]
for i,s in enumerate([armR,armL]):
 a=cut(s); h=cut(hands[i])
 # independent wrist tucked into cuff
 hm=mask(['M289 818 L321 820 L324 800 L287 800 Z','M625 818 L657 817 L659 800 L626 800 Z'][i])
 h=stack(color(hm,'#fedcd2'),h)
 sleeve=mask(['M279 775 Q314 757 336 775 L328 820 L321 819 L320 814 Q305 811 288 814 L287 820 L277 816 Z','M612 775 Q638 757 666 775 L668 816 L658 820 L657 814 Q638 811 628 814 L627 820 L620 820 Z'][i])
 a=clip(a,union(box(200,450,705,775),sleeve))
 arms.append(a);handset.append(h)
# Individual overlapping waist feather pins. Continue the obscured left fall behind the diagonal.
ws1='M335 776 Q336 754 346 726 C340 712 354 694 365 680 Q363 671 376 662 C377 635 400 626 438 650 L482 684 L439 739 L418 734 Q418 748 392 739 Q391 755 373 751 L362 759 Q347 776 347 763 Z'
ws2='M397 788 L445 726 C485 678 531 625 561 640 Q574 643 575 662 Q585 668 583 681 Q609 708 601 720 Q608 745 613 775 L600 763 Q594 764 586 751 Q572 765 570 740 Q544 760 546 740 Q535 751 516 754 L519 745 Q500 763 472 777 L474 770 Q454 785 431 789 L438 775 Q420 784 397 788 Z'
# Match feather-ink boundary to its underlying jacket.
def feather(s):
 m=mask(s); far=expand(m,1); rgb=orig[:,:,:3].astype(float)
 hue=(rgb[:,:,2]-rgb[:,:,0])
 aa=I.fromarray((np.clip((hue+10)/40,0,1)*255).astype('uint8'))
 m=union(mt(aa,mt(far,box(312,621,633,700))),mt(m,box(312,701,633,800)))
 return clip(S,m)
wl=feather(ws2)
wr=feather(ws1)
und=solid('M383 676 Q404 629 471 680 L499 748 Q462 736 430 700 L458 752 Q416 731 389 713 Z','#9c5abf')
wr=stack(clip(und,mask('M377 676 L410 640 L452 662 L494 701 L476 735 L450 739 L390 711 Z')),clip(wr,sub(box(313,620,483,780),outline(wl))))
wr=clip(wr,mask('M312 620 L478 620 L474 690 L428 739 L311 797 Z'))
# Complete cuffs and the bulging elbow under both waist pins.
for i in range(2):
 shield=outline([wr,wl][i])
 bk=solid(['M347 603 Q393 660 331 773 L322 738 Z','M602 603 Q547 660 615 773 L624 738 Z'][i],'#fac0aa')
 cover=mask(['M302 607 L361 611 L382 650 Q348 700 335 769 L308 759 Z','M639 601 L588 609 L565 650 Q601 702 611 771 L637 758 Z'][i])
 hold=mt(expand(shield,3),cover)
 arms[i]=stack(clip(bk,cover),clip(region(arms[i], '#fcc0ab' if False else hold,'#fcc0ab'),union(cover,sub(box(210,430,730,830),expand(shield,1)))))
# room for the fitted jersey behind the ornament and sleeve
skocc=union(*[outline(i) for i in arms+handset+[wr,wl]],box(300,600,650,700),expand(union(outline(wl),outline(wr)),1))
skirt=projected(skirt,skocc,1,.45)
skirt=stack(skirt,cut('M314 905 L357 905 L627 901 L629 909 L608 917 L554 925 L550 922 L490 929 L478 929 L416 923 L411 927 L353 918 L349 915 L319 911 Z'))
add('pleated_skirt',skirt,'bottom')
j=solid('M371 446 Q475 400 578 446 Q612 462 618 507 L566 570 Q552 600 565 622 L568 686 Q474 697 383 686 L382 631 Q389 588 381 564 L329 508 Q340 462 371 446 Z','#fcc0ab')
j=stack(j,stroke('M382 671 Q476 680 568 671',2,'#723c56'))
j=projected(j,union(outline(wl),outline(wr),*[outline(i) for i in arms],box(300,381,640,445)))
j=stack(j,cut('M369 450 L579 450 L602 463 L618 504 L616 511 L555 570 L548 639 L526 642 L481 681 L426 640 L401 636 L392 570 L333 507 L331 502 L345 464 Z'))
# hood with full back rim under neck
hood=solid('M369 401 Q383 380 475 384 Q569 380 581 402 L575 428 L581 449 Q525 460 477 476 Q416 456 370 449 L376 428 Z','#fbc2ad')
hood=stack(hood,solid('M382 400 Q475 375 568 400 L475 423 Z','#ae7390'))
hood=stack(hood,cut('M355 383 L399 386 L446 421 L459 426 L495 426 L513 419 L552 386 L597 384 L599 450 L575 455 L484 480 L374 454 L355 448 Z'))
# jacket fill graft to avoid any fringe at hood
j=stack(j,hood)
j=paint(j,solid('M382 401 Q475 374 568 401 L475 423 Z','#ae7390'),mask('M406 396 L545 396 L509 410 L439 410 Z'))
j=stack(j,cut('M324 480 L345 489 L395 525 L398 604 L381 629 L365 600 L323 531 Z'),cut('M627 480 L602 489 L553 525 L550 602 L568 627 L584 600 L624 531 Z'))
# Complete the seam and continue the center front closure behind the crossed ornaments.
flap=solid('M371 401 Q381 384 475 385 Q569 384 580 401 L572 420 L379 420 Z','#fbc2ad',2.7)
flap=stack(flap,solid('M382 400 Q475 376 568 400 L475 423 Z','#ae7390',2.4))
j=stack(j,clip(flap,mask('M378 384 L571 384 L571 401 L475 424 L378 401 Z')))
j=stack(j,clip(solid('M469 632 L484 632 L484 690 L469 690 Z','#e2bdb7',2.5),box(460,668,492,687)),stroke('M476 661 L476 688',1.5))
for y in range(669,687,5):j=stack(j,stroke(f'M475 {y} L478 {y}',1.7))
# Bring back the original front seam above the bottom band
j=stack(j,clip(S,mask('M466 625 L486 625 L484 677 L476 683 L468 676 Z')))
add('hooded_jacket',j,'top')
neck=solid('M449 334 L501 334 L501 399 Q474 409 449 399 Z','#efb9b2')
neck=stack(neck,cut('M451 372 Q475 394 499 372 L499 386 L451 386 Z'))
add('neck',neck,'neck')
collar=stack(solid('M440 386 Q476 389 510 386 L510 415 L495 420 L488 435 L463 435 L456 420 L440 415 Z','#59387d'),cut('M435 386 Q476 391 514 386 L511 407 L524 412 L496 420 L487 439 L464 439 L456 421 L429 413 L440 406 Z'))
add('rib_collar',collar,'neck accessory')
for i,side in enumerate(['right','left']):
 add('hand_'+side,handset[i],'arm '+side,'Arms')
 add('sleeve_'+side,arms[i],'arm '+side,'Arms')
wr=clip(wr,mask('M330 786 L354 695 L372 658 Q378 633 407 640 Q441 649 478 682 L477 690 L434 742 L338 788 Z'))
wl=clip(wl,mask('M380 800 L451 700 Q530 625 563 640 L579 658 L620 762 L622 801 Z'))
wr=clip(wr,mask('M334 786 L343 713 Q352 688 372 662 Q384 623 431 649 L478 682 L433 741 L337 780 Z'))
# Carry each hidden feather to a tapered end, entirely occluded on the neutral pose.
wr=stack(solid('M405 655 Q431 660 473 683 L477 710 Q453 710 437 704 L460 731 Q431 725 414 703 Z','#8047ac',2.25),solid('M403 688 L432 695 L448 724 Q424 722 403 704 Z','#f9ab47',2),wr)
# Clean stray stroke ends where the pocket meets the feather root
wr=clip(wr,mask('M330 780 L330 723 L376 658 Q388 627 429 649 L480 684 L480 734 L336 782 Z'))
add('waist_right',wr,'bottom right','Waist')
add('waist_left',wl,'bottom left','Waist')

# Head plates. Trace the bob, then close the unseen back shell and lift the pin.
pinshape='M539 242 L549 238 Q548 224 563 202 Q584 174 578 143 C594 155 596 181 593 197 Q613 184 615 178 Q623 191 606 220 L615 215 Q608 238 591 247 L595 245 Q584 262 562 262 L563 266 L548 271 Z'
pm=mask(pinshape)
pin=clip(S,pm)
top=clip(S,box(313,125,630,406))
# feather pin base repair, full strand contour beneath
repair=solid('M517 191 Q550 182 579 235 Q594 260 607 291 L572 302 L524 286 Z','#65418e')
repair=stack(repair,stroke('M550 207 Q571 241 576 276 M534 208 Q551 239 560 266',2.3))
bare=stack(clip(top,O.invert(expand(pm,1))),clip(repair,expand(pm,2)))
bare=stack(bare,clip(repair,mask('M529 229 L578 236 L592 266 L547 280 Z')))
bare=clip(bare,sub(box(318,144,620,410),mask('M559 183 L584 241 L600 269 L625 269 L624 140 L560 140 Z')))
# Rear hair owns the outside silhouette, filled from the edge towards the crown.
rearform='M365 262 Q381 224 415 195 Q471 150 542 203 Q581 237 588 301 Q592 368 524 383 L501 384 L493 388 L475 385 L460 389 L446 381 C384 384 353 321 365 262 Z'
back=solid(rearform,'#513270')
# Keep native rim, flyaway, and the rear lobes only. Close exposed nape with a smooth shade.
edge=mask('M320 140 L625 140 L625 385 L535 385 Q564 351 564 307 Q568 205 480 178 Q390 176 388 306 Q388 355 415 383 L320 380 Z')
back=stack(back,clip(bare,mt(edge,box(315,140,621,382))))
# cover the inner edge with a shadow ramp, under the front section
cap=mask('M388 269 Q405 191 477 188 Q545 193 560 269 L562 329 Q544 375 476 380 Q409 375 388 329 Z')
back=paint(back,color(outline(back),'#422c61'),fade(cap,11))
# Remove ghosted bits of ear ink
back=paint(back,color(outline(back),'#462e64'),fade(cap,8))
# Fill nape beneath the jaw with hand-lined locks
for side in range(2):
 nape=stack(solid('M397 315 Q397 362 436 382 L432 363 Q443 380 457 383 L438 345 Q413 308 397 315 Z','#563579',0),
            stroke('M397 315 Q397 362 436 382 Q420 349 418 329 M426 351 Q434 373 455 383',2.3))
 back=stack(back,flip(nape) if side else nape)
back=clip(back,sub(box(311,135,630,400),mask('M581 238 L601 272 L615 268 L622 165 L578 167 Z')))
back=stack(clip(solid('M526 188 Q561 197 582 244 L591 272 L558 274 Z','#634389',2.4),mask('M535 203 L558 197 L588 260 L556 270 Z')),back)
# Flank shadow beneath the near lock
for side in [0,1]:
 sh=stack(solid('M383 239 Q372 318 399 342 L398 316 Q393 263 414 209 Z','#603c88',0),stroke('M397 226 Q379 278 385 318',1.8))
 back=stack(back,flip(sh) if side else sh)
add('bob_rear',back,'hair back','Hair back')
# Keep the rear cap behind the neck and hood
for n in ['hooded_jacket','neck','rib_collar','waist_right','waist_left','hand_right','sleeve_right','hand_left','sleeve_left']:
 layers[n]=layers.pop(n)
# ears
for i,side in enumerate(['right','left']):
 ear=solid(['M406 305 C393 286 385 303 390 317 Q394 331 410 335 Z','M544 306 C554 284 568 300 561 318 Q555 333 540 336 Z'][i],'#fbd8ce')
 ear=stack(ear,cut(['M395 300 Q386 305 392 320 L399 328 L401 327 Z','M556 299 Q566 304 559 321 L550 329 Z'][i]))
 add('ear_'+side,ear,'ear '+side,'Head')
jaw='M395 272 C395 220 425 183 474 183 C527 183 555 226 555 273 Q555 311 533 345 C524 360 498 373 477 380 Q475 381 472 380 Q428 362 417 345 Q397 314 395 272 Z'
face=solid(jaw,'#fdded4',3.25)
# recover skin texture and chin in a window with no eyes, nose, mouth or front hair
clean=remove(S,union(box(458,345,492,356),box(471,328,480,336)),5)
window=mask('M437 320 L511 320 L510 345 L487 369 L476 375 L458 368 L441 345 Z')
face=paint(face,clean,fade(window,2.5))
# recover original chin contour only on the actual jaw line

add('face',face,'face','Head')
# ink extraction against skin. Closed mouth preserves the artist’s break at the centre.
def penonly(b,c='#301d46',bg=252,k=204):
 m=np.clip((bg-orig[:,:,0].astype('float32'))/k,0,1)
 m=np.where(m>.085,m,0)
 return color(mt(I.fromarray(np.uint8(m*255)),box(*b)),c)
add('nose',penonly((471,328,479,336)),'nose','Head')
add('mouth_rest',penonly((460,346,490,354),'#392444',252,200),'mouth closed','Mouth')
# Freehand mouth paintings at four texels per pixel, with shared corners.
def lips(w,h,curve,mode):
 sz=(160,112);x0=80-w*2;x1=80+w*2;top=40-curve*2;bot=40+h*4;ctrl=40+curve*3
 topcurve=f'M{x0} {top} C{x0+w} {ctrl} {x1-w} {ctrl} {x1} {top}'
 lowcurve=f'M{x1} {top} C{x1-w*.52} {bot+3} {x0+w*.52} {bot+3} {x0} {top}'
 edge=topcurve+' '+lowcurve[lowcurve.index('C'):]+' Z'
 cavity=path(edge,'#842f49',size=sz)
 def mark(s,w=5,c='#412039'):
  a=I.new('RGBA',sz);g=G.Draw(a);g.symbol((0,0),G.Symbol(s),G.Pen(c,w));g.flush();return a
 tongue=path(f'M{x0+3} {bot+1} C{x0+5} {bot-h*2.9} {x1-5} {bot-h*2.9} {x1-3} {bot+1} L{x1} {bot+12} L{x0} {bot+12} Z','#f68788',size=sz)
 teeth=path(f'M{x0+6} {top-7} L{x1-6} {top-7} L{x1-8} {top+8} Q80 {ctrl+13} {x0+8} {top+8} Z','#fff2e5',size=sz)
 return dict(cavity=cavity,teeth=clip(teeth,outline(cavity)),tongue=clip(tongue,outline(cavity)),lower=mark(lowcurve,5),upper=mark(topcurve,5.4))
def mouthpaint(n,a,tag,group='Speaking'):
 high[n]=a
 add(n,placed(a.resize((40,28),I.Resampling.LANCZOS),(455,340)),tag,group,True)
for k,a in lips(26,14,1.4,'base').items():
 if k=='tongue':
  shifted=I.new('RGBA',a.size);shifted.paste(a,(0,-4));a=shifted
 mouthpaint('mouth_'+k,a,dict(cavity='mouth open',teeth='teeth upper',tongue='tongue',lower='mouth lowerline',upper='mouth upperline')[k])
for letter,w,h,c in [('A',25,15,1.4),('I',28,5,1.8),('U',11,8,0),('E',26,9,1),('O',15,14,-.25)]:
 parts=lips(w,h,c,letter)
 a=I.new('RGBA',(160,112))
 for k,v in parts.items():
  if k=='teeth' and letter in 'OU':continue
  a.alpha_composite(v)
 mouthpaint('vowel_'+letter.lower(),a,'object','Vowel studies')
# warm skin overlay
blush=I.new('L',z)
for x in (429,521):D.Draw(blush).ellipse((x-15,319,x+15,330),95)
blush=color(fade(blush,5),'#ef5a65')
add('cheek',blush,'face detail','Expression',True)
# Both whites are fully painted behind the pupil. The complete amber iris is masked to the white at rest.
brows=[];lashes=[];lids=[];low=[];eyeclips={}
for i,side in enumerate(['right','left']):
 def orient(a):return flip(a,475) if i else a
 eye=orient(solid('M417 304 Q434 297 456 305 Q451 315 437 314 Q422 314 417 304 Z','#fff8f7',0))
 white=stack(eye,clip(orient(solid('M416 296 L461 297 L460 307 Q437 303 417 309 Z','#efdcd9',0)),outline(eye)))
 add('sclera_'+side,white,'eye white '+side,'Eyes')
 # iris and single embedded painted pupil. Fully continue the top under the lash.
 x=[440.6,510.5][i]
 iris=I.new('RGBA',(96,96));p=D.Draw(iris)
 p.ellipse((4,4,92,92),'#46223b')
 for j in range(11,87):
  r=math.sqrt(max(0,38**2-(j-48)**2));u=np.clip((j-35)/40,0,1)
  p.line((48-r,j,48+r,j),tuple(round(v) for v in (109+145*u,53+144*u,40+56*u)))
 p.ellipse((42,30,54,57),'#3b2039')
 ir=placed(iris.resize((24,24),I.Resampling.LANCZOS),(round(x-12),294))
 wm=mask(['M429 303 Q440 302 451 304 L448 312 L433 312 Z','M500 304 Q511 302 521 303 L518 312 L502 312 Z'][i])
 ir=paint(ir,S,mt(wm,outline(ir)))
 eyeclips['iris_'+side]=outline(white)
 add('iris_'+side,ir,'eye iris '+side,'Eyes')
 lash=orient(solid('M404 299 L415 299 Q437 292 453 300 L459 307 Q441 301.3 422 305 L426 311 Q419 308 416 305 L411 306 L414 303 Z','#29193d',0))
 # Original upper ink, including unbroken wing and inner taper
 lash=projected(lash,box(0,0,1,1),1,.3)
 oc=outline(lash);lash=region(lash,mt(oc,I.fromarray(np.uint8(np.clip((orig[:,:,0].astype(float)-55)*4,0,255)))),'#2b1b40');lash.putalpha(oc)
 lashes.append(lash)
 lid=orient(solid('M421 293 Q440 286 456 297 Q440 289 421 293 Z','#845668',0))
 lids.append(lid)
 lower=orient(stack(solid('M422 310 Q436 315 451 312 Q438 317 422 310 Z','#80596b',0),stroke('M428 312 L426 314 M432 313 L431 315',.95,'#492644')))
 low.append(lower)
 brow=orient(solid('M414 283 C422 273 448 271 457 278 C441 274 425 276 414 283 Z','#2e1b43',0))
 brows.append(brow)
for j,pair in enumerate([low,lids]):
 for i,side in enumerate(['right','left']):add(('lash_lower_' if not j else 'crease_')+side,pair[i],'eye lash '+('lower ' if not j else 'lid ')+side,'Eyes')
# Front plate and locks separate from bob and ears. Restore ink beneath the clasp and brows.
bm=union(*map(outline,brows))
erase=union(expand(bm,2),expand(union(*map(outline,lashes)),2))
hair=remove(bare,erase,4)
hair=stack(hair,clip(repair,mt(expand(pm,4),box(523,220,580,280))))
# native colour matte for the underside of fringe and cheek tips
rgb=orig[:,:,:3].astype(float)
blue=I.fromarray(np.uint8(255*np.clip((rgb[:,:,2]-rgb[:,:,0]+12)/35,0,1)))
# hand-painted strokes continue the cap under the sidelocks
fringep='M373 249 C389 211 424 162 463 164 Q474 165 477 172 Q495 156 523 170 Q563 196 570 259 L553 264 L540 301 L532 286 L528 297 L522 279 L505 244 Q510 282 496 296 L490 296 L491 276 L486 296 L469 296 L464 284 L466 296 L460 296 L453 278 L454 296 L442 291 L442 296 Q431 284 433 255 L428 277 L427 296 L421 296 L416 280 L405 301 L391 270 Z'
lockp='M426 198 Q404 226 395 266 C390 310 400 365 439 404 L441 404 Q422 368 421 335 L434 342 Q413 320 417 270 L427 228 Z'
lockq='M524 198 Q547 226 554 266 C561 310 549 365 511 404 L509 404 Q528 368 529 335 L517 342 Q539 320 533 270 L523 228 Z'
frmask=mask(fringep)
fringe=clip(hair,mt(frmask,union(box(320,152,600,229),blue,expand(pm,4))))
fringe=clip(fringe,mask('M350 157 L537 157 L569 239 L557 285 L517 298 L408 299 L364 261 Z'))
fringe=stack(clip(solid('M528 201 Q550 218 556 255 L539 270 L525 225 Z','#684594',0),expand(pm,2)),fringe)
# close hair surface under both eyebrows and lashes using strand-coloured backing
for s in ['M397 273 L416 266 L416 305 L396 305 Z','M536 267 L552 265 L553 305 L535 306 Z']:
 t=mt(mask(s),erase)
 hair=region(hair,t,'#64418e')
# visible layers: locks cover fringe flanks, lashes sit on top by design
locks=[]
for s in [lockp,lockq]:
 m=mt(mask(s),union(blue,erase,expand(pm,2),box(390,358,560,406)))
 m=sub(m,union(box(385,296,393,326),box(557,296,566,326)))
 lock=clip(hair,m)
 lock=clip(lock,union(box(381,180,565,384),blue))
 lock=stack(clip(solid(s,'#51347a',1.4),box(382,347,581,403)),lock)
 lock=stack(clip(solid(s,'#66428e',1.3),expand(pm,3)),lock)
 for q in ['M396 274 L415 270 L416 305 L397 306 Z','M536 273 L552 271 L552 305 L535 306 Z']:
  soft=mt(fade(mask(q),3),outline(lock))
  a0=outline(lock);lock=region(lock,soft,'#674390');lock.putalpha(a0)
 locks.append(lock)
# Ease the cropped lateral overlap into the same underlying hair colour
edge=mask('M366 256 L401 286 L392 237 L370 224 Z')
edge=union(edge,flip(edge))
fringe=clip(fringe,O.invert(fade(edge,6)))
add('fringe',fringe,'hair front','Fringe')
for i,side in enumerate(['right','left']):
 add('sidelock_'+side,locks[i],'hair front '+side,'Fringe')
for i,side in enumerate(['right','left']):
 add('lash_upper_'+side,lashes[i],'eye lash '+side,'Lashes')
 add('brow_'+side,brows[i],'brow '+side,'Lashes')
 closed=solid('M406 302 Q426 313 457 306 Q445 313 426 311 L422 313 L423 311 L417 309 L411 309 L414 307 Z','#29193e',0)
 add('blink_'+side,flip(closed) if i else closed,'eye closed '+side,'Lashes',True)
add('feather_pin',pin,'headwear','Pin')
# Only the iris portion inside the sclera is visible in the neutral stack.
def neutral(n):
 return clip(layers[n],eyeclips[n]) if n in eyeclips else layers[n]
def composite(ns):return stack(*[neutral(n) for n in ns if n not in extras])
check=composite(layers)
def comparison(ims,b,scale,filename):
 w,h=b[2]-b[0],b[3]-b[1]
 dst=I.new('RGB',(w*len(ims),h),'#aeafbf')
 for i,im in enumerate(ims):
  a=im.crop(b);dst.paste(a,(i*w,0),a)
 dst.resize((dst.width*scale,dst.height*scale),I.Resampling.BICUBIC).save(out/filename)
comparison([S,check],(321,135,629,449),2,'compare.png')
comparison([layers['bob_rear'],composite([k for k in layers if info[k][1] in ['Head','Mouth','Eyes','Lashes']]),composite([k for k in layers if info[k][1] in ['Fringe']])],(320,134,625,413),1,'expose.png')
# Register one neutral look, leave alternates hidden. Preserve full iris ink for Cubism clipping.
from psd_tools import PSDImage
from psd_tools.api.layers import Group,PixelLayer
ps=PSDImage.new('RGBA',z,color=(0,0,0,0))
rows=[];pn=[];last=None
(out/'NeutralMasks').mkdir()
(out/'Speech4x').mkdir()
for i,(n,a) in enumerate(layers.items()):
 tags,group,hidden=info[n]
 b=a.getbbox()
 file=f'PNG/{i+1:02d}_{n}.png'
 a.save(out/file,compress_level=3)
 if last!=group:
  last=group;g=Group.new(ps,group)
 l=PixelLayer.frompil(a.crop(b),g,name=n,left=b[0],top=b[1])
 if n in eyeclips:l.clipping=True
 l.visible=not hidden
 pn.append(dict(id=n,file=file,tags=tags,group=group,visible=not hidden,bounds=b))
 if not hidden:
  if n in eyeclips:
   file=f'NeutralMasks/{n}.png';neutral(n).save(out/file)
  rows.append(dict(id=n,file=file,tags=tags))
 if n in high:high[n].save(out/'Speech4x'/f'{n}.png')
def write(n,a): (out/n).write_text(json.dumps(a,indent=2))
write('layers.json',pn)
write('parts.json',dict(name='Lyra',reference='approved.png',layers=rows))
ps.save(out/'Lyra.psd')
ps2=PSDImage.open(out/'Lyra.psd')
assert len([l for l in ps2.descendants() if l.kind=='pixel'])==len(layers)
ps2.composite(force=True).save(out/'PSD_check.png')
check.save(out/'neutral.png')
# Foreground comparison excluding intentional reconstruction of the four wings.
B=composite([n for n in layers if not n.startswith(('wing_','jacket_back'))])
def error(b):
 r=np.array(S.crop(b)).astype(float);c=np.array(check.crop(b)).astype(float)
 use=np.array(B.crop(b).getchannel(3))>180
 diff=np.abs(r[:,:,:3]-c[:,:,:3])[use]
 return dict(mae=round(float(diff.mean()),3),within_5=float((diff.max(1)<=5).mean()),n=int(use.sum()))
result={n:error(b) for n,b in dict(head=(325,140,625,404),face=(411,270,539,378),body=(240,408,696,1615),eyes=(405,295,544,316)).items()}
for side in ['left','right']:
 for rank in ['upper','lower']:
  a=layers[f'wing_{rank}_{side}'];b=a.crop(a.getbbox())
  if side=='left':b=O.mirror(b)
  assert b.tobytes()==master.tobytes()
print(result);write('foreground_metrics.json',result)
comparison([S,check],(33,135,911,1622),1,'source_and_rebuild.png')
comparison([composite([n for n in layers if n.startswith(('wing_','jacket_back'))]),B],(33,560,911,1548),1,'construction.png')
def review():
 itemlist=list(layers)
 ref=stack(*[a for n,a in layers.items() if n not in extras])
 ref.save(out/'rough.png')
 im=I.new('RGB',(1200,((len(layers)+5)//6)*238),'#adaabd')
 for i,(n,a) in enumerate(layers.items()):
  x=(i%6)*200;y=i//6*238
  ar=a.crop(a.getbbox());ar.thumbnail((193,208))
  im.paste(ar,(x+(200-ar.width)//2,y+21+(208-ar.height)//2),ar)
  D.Draw(im).text((x+10,y+3),n,'#2b183e',font=ImageFont.truetype("arial.ttf",14))
 im.save(out/'tiles.jpg',quality=96)
review()



# Finalize the PSD merged preview from the actual clipped layers.
from psd_tools import PSDImage
from psd_tools.api.numpy_io import encode_image_data
from PIL import Image
from pathlib import Path
import numpy as np
d=out
ps=PSDImage.open(d/'Lyra.psd')
layers=ps._record.layer_and_mask_information.layer_info
layers.layer_count=-abs(layers.layer_count)
arr=np.asarray(Image.open(d/'PSD_check.png'),dtype=np.float32)/255
ps._record.image_data.set_data(encode_image_data(ps,arr[:,:,:3],arr[:,:,3:]),ps._record.header)
ps.save(d/'Lyra.psd')
q=PSDImage.open(d/'Lyra.psd')
assert [k.name for k in q.descendants()]==[k.name for k in ps.descendants()]
for a in (q.topil(),q.composite(),q.composite(force=True)):
 b=np.asarray(a).astype('float32')/255
 print(a.mode,a.getpixel((0,0)),a.getpixel((475,329)),np.abs(b[:,:,:3]*b[:,:,3:]-arr[:,:,:3]*arr[:,:,3:]).mean()*255)
 assert b[0,0,3]==0 and b[329,475,3]>.99
 assert abs(b[:,:,:3]*b[:,:,3:]-arr[:,:,:3]*arr[:,:,3:]).mean()*255<.07
