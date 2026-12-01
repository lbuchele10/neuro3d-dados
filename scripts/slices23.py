import numpy as np, nibabel as nib, json, glob
from PIL import Image
from scipy import ndimage as ndi
OUT='/home/claude/proj/assets7t/slices/'
info=json.load(open(OUT+'slices.json'))
im=nib.load(glob.glob('data/**/*T2w_registered*.nii.gz',recursive=True)[0]); A=im.affine
bmi=nib.load(glob.glob('data/**/brainmask_250um.nii.gz',recursive=True)[0])
S=np.load('work/t2_slices.npz')
def save(name,zmm,img,field,m):
    hi=np.percentile(img[img>0],99.3); g=np.clip(img/hi,0,1)**0.85*255
    G=np.clip(field*255,0,255); Bc=ndi.gaussian_filter(m.astype(np.float32),2)*255
    rgba=np.stack([g,G,Bc,np.full_like(g,255)],-1).astype(np.uint8)
    Image.fromarray(np.transpose(rgba,(1,0,2))[::-1]).save(OUT+name+'.png')
    i=np.arange(img.shape[0]); j=np.arange(img.shape[1])
    info[name]=dict(z=zmm,x0=float(A[0,3]),x1=float(A[0,3]+img.shape[0]*A[0,0]),y0=float(A[1,3]),y1=float(A[1,3]+img.shape[1]*A[1,1]),w=img.shape[0],h=img.shape[1])
    print(name,info[name])
def grid(img):
    i,j=np.meshgrid(np.arange(img.shape[0]),np.arange(img.shape[1]),indexing='ij'); return A[0,0]*i+A[0,3], A[1,1]*j+A[1,3]
# ---- ep2: haematoma in the left putamen, T2 at z=+4
img=S['4.0']; X,Y=grid(img); k=int(round((4.0-A[2,3])/A[2,2])); m=np.asarray(bmi.dataobj[:,:,k])>0.5
box=(X>-34)&(X<-16)&(Y>-15)&(Y<25)&m; thr=np.percentile(img[box],30); pu=box&(img<thr)
pu=ndi.binary_opening(pu,iterations=3); l,n=ndi.label(pu); pu=l==(np.argmax(ndi.sum(pu,l,range(1,n+1)))+1)
cx,cy=X[pu].mean(),Y[pu].mean(); print('putamen centre',round(cx,1),round(cy,1))
cx-=2.5
rng=np.random.default_rng(3); nz=ndi.gaussian_filter(rng.standard_normal(X.shape),18); nz/=np.abs(nz).max()
r=np.hypot((X-cx)/1.0,(Y-cy)/1.4)/30.0*(1+0.22*nz)
me=ndi.binary_erosion(m,iterations=14)
f=np.where(me,np.clip(r,0,1),1.0); f=ndi.gaussian_filter(f,2)
save('ep2_axial',4.0,img,f,m); info['ep2_axial']['hem']=[float(cx),float(cy)]
# ---- ep3: subarachnoid blood in the basal cisterns and sylvian fissures, T2 at z=-12
img=S['-12.0']; X,Y=grid(img); k=int(round((-12.0-A[2,3])/A[2,2])); m=np.asarray(bmi.dataobj[:,:,k])>0.5
sm=ndi.gaussian_filter(img,1.5); csf=(sm>np.percentile(img[m],88))&m&(np.abs(X)<48)&(Y>-38)&(Y<38)
csf=ndi.binary_opening(csf,iterations=1)
d=np.hypot(X-1.5,Y-9)/58.0
f=np.where(csf,np.clip(d,0,1),1.0); f=ndi.grey_erosion(f,size=3); f=ndi.gaussian_filter(f,1.2)
save('ep3_axial',-12.0,img,f,m)
json.dump(info,open(OUT+'slices.json','w'),indent=1)
