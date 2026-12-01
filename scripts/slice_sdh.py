import numpy as np, nibabel as nib, json, glob
from PIL import Image
from scipy import ndimage as ndi
OUT='/home/claude/proj/assets7t/slices/'; info=json.load(open(OUT+'slices.json'))
t1=nib.load('work/t1orig.nii'); A=t1.affine; T1=np.asanyarray(t1.dataobj)
bm=np.asanyarray(nib.load(glob.glob('data/**/brainmask_250um.nii.gz',recursive=True)[0]).dataobj)
A4=np.load('work/A_ds2.npy').copy(); A4[:3,:3]*=2
DD=np.load('work/dist_to_dura.npy'); TT=np.load('work/sdh_T.npy')
ymm=-14.0; j=int(round((ymm-A[1,3])/A[1,1]))
img=np.asarray(T1[:,j,:],np.float32); m=np.asarray(bm[:,j,:])>0.5   # (x, z)
lo,hi=np.percentile(img[m],[1,99.5]); g=np.clip((img-lo*0.3)/(hi-lo*0.3),0,1)**0.9*255
i,k=np.meshgrid(np.arange(img.shape[0]),np.arange(img.shape[1]),indexing='ij')
X=A[0,0]*i+A[0,3]; Z=A[2,2]*k+A[2,3]
inv=np.linalg.inv(A4); qi=inv[0,0]*X+inv[0,3]; qj=np.full_like(X,inv[1,1]*ymm+inv[1,3]); qk=inv[2,2]*Z+inv[2,3]
d=ndi.map_coordinates(DD,[qi,qj,qk],order=1); T=ndi.map_coordinates(TT,[qi,qj,qk],order=1)
f=np.where((T>0.3)&(d>0.05),np.clip(d/14.0,0,1),1.0)
f=ndi.gaussian_filter(f,1.5)
Bc=ndi.gaussian_filter(m.astype(np.float32),2)*255
rgba=np.stack([g,np.clip(f*255,0,255),Bc,np.full_like(g,255)],-1).astype(np.uint8)
Image.fromarray(np.transpose(rgba,(1,0,2))[::-1]).save(OUT+'sdh_cor.png')
info['sdh_cor']=dict(axis='cor',y=ymm,x0=float(A[0,3]),x1=float(A[0,3]+img.shape[0]*A[0,0]),z0=float(A[2,3]),z1=float(A[2,3]+img.shape[1]*A[2,2]),w=img.shape[0],h=img.shape[1])
json.dump(info,open(OUT+'slices.json','w'),indent=1); print(info['sdh_cor'])
a=np.array(Image.open(OUT+'sdh_cor.png')); gg=a[...,0].astype(float); ff=a[...,1]/255
rgb=np.stack([gg]*3,-1); bl=ff<0.9; rgb[bl]=np.array([70,22,26])*(0.6+0.6*gg[bl,None]/255)
Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).resize((320,360)).save('/tmp/sdh_cor.png')
