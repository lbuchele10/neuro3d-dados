import numpy as np, nibabel as nib, json, glob
from PIL import Image
from scipy import ndimage as ndi
OUT='/home/claude/proj/assets7t/slices/'
sig=lambda x: 1/(1+np.exp(-x))
t1=nib.load('work/t1orig.nii'); A=t1.affine; T1=np.asanyarray(t1.dataobj)
bm=np.asanyarray(nib.load(glob.glob('data/**/brainmask_250um.nii.gz',recursive=True)[0]).dataobj)
info={}
def axial(name, zmm, src, lo, hi, field_fn):
    k=int(round((zmm-A[2,3])/A[2,2])); img=np.asarray(src[:,:,k],np.float32); m=np.asarray(bm[:,:,k])>0.5
    g=np.clip((img-lo)/(hi-lo),0,1)**0.9*255
    i,j=np.meshgrid(np.arange(img.shape[0]),np.arange(img.shape[1]),indexing='ij')
    X=A[0,0]*i+A[0,3]; Y=A[1,1]*j+A[1,3]
    G=np.clip(field_fn(X,Y,m)*255,0,255)
    Bc=ndi.gaussian_filter(m.astype(np.float32),2)*255
    rgba=np.stack([g,G,Bc,np.full_like(g,255)],-1).astype(np.uint8)
    # image rows = -y (anterior up), cols = x (left of image = right of patient? we keep RAS: x increasing to the right of image = patient left? no: x RAS +=patient right)
    im=Image.fromarray(np.transpose(rgba,(1,0,2))[::-1])  # rows: y descending (anterior at top), cols: x ascending
    im=im.resize((im.width//2*2//2, im.height//2*2//2)) if False else im
    im.save(OUT+name+'.png')
    info[name]=dict(z=float(A[2,3]+k*A[2,2]),x0=float(X.min()),x1=float(X.max()+A[0,0]),y0=float(Y.min()),y1=float(Y.max()+A[1,1]),w=im.width,h=im.height)
    print(name,info[name])
# ep1: left MCA territory field: 0 at deep core seed -> ~1 at territory edge, 1 outside
def mca_field(X,Y,m,z=8.0):
    terr=sig((-20-X)/2.5)*sig((Y+62)/4)*sig((44-Y)/4)
    r=np.hypot(X+26,(Y-2)*0.8)/42
    me=ndi.binary_erosion(m,iterations=14); f=np.where((terr>0.5)&me,np.clip(r,0,0.98),1.0)
    return ndi.gaussian_filter(f,3)
axial('ep1_axial', 8.0, T1, 300, 1350, mca_field)
json.dump(info,open(OUT+'slices.json','w'),indent=1)
