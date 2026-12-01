import numpy as np
from scipy import ndimage as ndi
from skimage.segmentation import watershed
W='/home/claude/lusebrink/work/'
q=np.load(W+'qsm_roi.npy'); qs=ndi.gaussian_filter(q,1.0)
X,Y,Z=np.ogrid[:q.shape[0],:q.shape[1],:q.shape[2]]
out={}
def largest(v):
    l,n=ndi.label(v); 
    return l==(np.argmax(ndi.sum(v,l,range(1,n+1)))+1) if n else v
def fill2d(v):
    return np.stack([ndi.binary_fill_holes(v[:,:,k]) for k in range(v.shape[2])],2)
# red nuclei
for k,(cx,cy,cz) in {'RN_R':(127,90,97),'RN_L':(165,90,97)}.items():
    sph=((X-cx)**2+(Y-cy)**2+((Z-cz)/1.4)**2)<17**2
    v=(qs>0.012)&sph; v=fill2d(v); v=ndi.binary_opening(v,iterations=2); v=largest(v); v=ndi.binary_fill_holes(v)
    out[k]=v
rn=ndi.binary_dilation(out['RN_R']|out['RN_L'],iterations=3)
for s,sg in {'R':-1,'L':1}.items():
    mx=lambda x: 147+sg*(147-x) if sg==1 else x  # mirror x for left side
    stn_seed=(mx(108),116,104); sn_seed=(mx(117),100,73)
    xb=sorted([mx(86),mx(146)]); 
    reg=np.zeros(q.shape,bool); reg[xb[0]:xb[1],62:140,52:120]=1
    m=(qs>0.02)&reg&~rn; m=ndi.binary_opening(m,iterations=1)
    mk=np.zeros(q.shape,np.int32)
    for i,(x,y,z) in enumerate([stn_seed,sn_seed]): mk[x-2:x+3,y-2:y+3,z-2:z+3]=i+1
    ws=watershed(-qs,mk,mask=m|(mk>0))
    for i,name in enumerate(['STN','SN']):
        v=largest(ws==i+1); v=ndi.binary_closing(v,iterations=2); v=ndi.binary_fill_holes(v)&~rn
        out[f'{name}_{s}']=v
for k,v in out.items():
    bb=ndi.find_objects(v.astype(int))[0]; c=ndi.center_of_mass(v)
    print(k,f'{v.sum()/64:.0f} mm3','centro',[round(x) for x in c],'bbox',[(b.start,b.stop) for b in bb])
np.savez_compressed(W+'labels.npz',**out)
