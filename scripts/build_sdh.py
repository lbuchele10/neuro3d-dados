import numpy as np, trimesh, json, nibabel as nib, glob
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
OUT='/home/claude/proj/assets7t/'; man=json.load(open(OUT+'manifest.json'))
A=np.load('work/A_ds2.npy').copy(); A[:3,:3]*=2; B0=np.load('work/brainseg_ds2.npy'); B=B0[::2,::2,::2].copy(); del B0; vs=1.0
def save(name,v,f,attr=None):
    v3=np.c_[v[:,0],v[:,2],-v[:,1]].astype(np.float32); f=np.asarray(f,np.uint32)
    with open(OUT+name+'.bin','wb') as fh:
        fh.write(v3.tobytes()); fh.write(f.tobytes()); na=0
        if attr is not None: Aa=np.asarray(attr,np.float32).reshape(len(v3),-1); na=Aa.shape[1]; fh.write(np.ascontiguousarray(Aa).tobytes())
    man[name]=dict(nv=len(v3),nf=len(f),nattr=na,center=v3.mean(0).round(2).tolist()); print(name,len(v3),len(f))
def mesh(mask,sig=1.0,faces=None,smooth=8):
    f=ndi.gaussian_filter(np.pad(mask,4).astype(np.float32),sig); v,fc,_,_=marching_cubes(f,0.5); v-=4
    m=trimesh.Trimesh((A[:3,:3]@v.T).T+A[:3,3],fc[:,::-1]); m=max(m.split(only_watertight=False),key=lambda g:len(g.faces))
    trimesh.smoothing.filter_taubin(m,iterations=smooth)
    if faces and len(m.faces)>faces: m=m.simplify_quadric_decimation(face_count=faces)
    return m
st=ndi.generate_binary_structure(3,1)
# smooth hull of the brain (dura does not dip into the sulci) -> dura = hull + 1.5 mm
dt_out=ndi.distance_transform_edt(~B)*vs
hull=dt_out<6.0; hull=ndi.binary_fill_holes(hull); dt_in=ndi.distance_transform_edt(hull)*vs; hull=dt_in>4.5   # closing r=6mm minus 4.5 => ~1.5 mm outside brain
dura=hull
# skull: 6.5 mm shell outside the dura, cut below the skull base plane
dt_d=ndi.distance_transform_edt(~dura)*vs
skull_out=dt_d<6.5
ii,jj,kk=np.meshgrid(np.arange(B.shape[0],dtype=np.float32),np.arange(B.shape[1],dtype=np.float32),np.arange(B.shape[2],dtype=np.float32),indexing='ij'); Xmm=A[0,0]*ii+A[0,3]; Ymm=A[1,1]*jj+A[1,3]; Zmm=A[2,2]*kk+A[2,3]; del ii,jj,kk
base=(Zmm < -28+0.35*np.clip(Ymm-10,0,None))   # tilted plane: lower in the back (posterior fossa), higher in front (orbits)
md=dura&~base; ms=skull_out&~base
D=mesh(md,0.8,90000,6); S=mesh(ms,0.9,90000,6)
# hematoma: left fronto-parietal convexity, between brain and dura, max ~14 mm
c=np.array([-4.,-14.,18.]); u=np.array([-1.,0.05,0.62]); u/=np.linalg.norm(u)
Px,Py,Pz=Xmm-c[0],Ymm-c[1],Zmm-c[2]; r=np.sqrt(Px**2+Py**2+Pz**2)+1e-6; cosang=(Px*u[0]+Py*u[1]+Pz*u[2])/r; del Px,Py,Pz,r
prof=np.clip((cosang-np.cos(np.radians(58)))/(1-np.cos(np.radians(58))),0,1)**0.8
T=14.0*prof
dist_to_dura=ndi.distance_transform_edt(dura)*vs   # inside dura: mm from dura surface
H=dura&(dist_to_dura<T)&(prof>0.02)&~base
H=ndi.binary_opening(H,structure=st)
Hm=mesh(H,0.7,40000,6)
# per-vertex distance to the dura (for growth animation)
ijk=np.round((np.c_[Hm.vertices,np.ones(len(Hm.vertices))]@np.linalg.inv(A).T)[:,:3]).astype(int); ijk=np.clip(ijk,0,np.array(B.shape)-1)
dd=dist_to_dura[ijk[:,0],ijk[:,1],ijk[:,2]]
save('dura7t',D.vertices,D.faces); save('skull7t',S.vertices,S.faces); save('hema7t',Hm.vertices,Hm.faces,np.c_[dd,np.zeros_like(dd)])
# key points: hematoma centre on the dura and on the skull, along u
def surf_hit(mask,start,d):
    for t in np.arange(0,120,0.25):
        p=start+d*t; q=np.round(np.linalg.inv(A)@np.r_[p,1])[:3].astype(int)
        if not mask[tuple(np.clip(q,0,np.array(mask.shape)-1))]: return p.tolist()
hole_dir=np.array([-1.,-0.25,0.45]); hole_dir/=np.linalg.norm(hole_dir)   # above the ear, slightly behind
pts=dict(hemaC_dura=surf_hit(dura,c,u),hemaC_brain=surf_hit(B,c,u),hole_skull=surf_hit(skull_out,c,hole_dir),hole_dura=surf_hit(dura,c,hole_dir),hole_brain=surf_hit(B,c,hole_dir),hole_dir=hole_dir.tolist(),c=c.tolist(),Tmax=14.0)
# bridging veins: parasagittal left, from brain surface up to the dura near the midline
veins=[]
for yv in [-38,-26,-14,-2,10,22]:
    p0=None
    for t in np.arange(0,100,0.25):
        p=np.array([-14.0,yv,20.0])+np.array([0,0,1.])*t; q=np.round(np.linalg.inv(A)@np.r_[p,1])[:3].astype(int)
        if not B[tuple(q)]: p0=p-np.array([0,0,0.8]); break
    p1=None
    for t in np.arange(0,100,0.25):
        p=np.array([-4.0,yv+3,20.0])+np.array([0,0,1.])*t; q=np.round(np.linalg.inv(A)@np.r_[p,1])[:3].astype(int)
        if not dura[tuple(q)]: p1=p-np.array([0,0,0.4]); break
    if p0 is not None and p1 is not None: veins.append([p0.tolist(),p1.tolist()])
pts['veins']=veins
json.dump(pts,open(OUT+'sdh_points.json','w'),indent=1); print(json.dumps({k:(np.round(v,1).tolist() if k!='veins' else len(v)) for k,v in pts.items()}))
json.dump(man,open(OUT+'manifest.json','w'),indent=1)
np.save('work/sdh_T.npy',T.astype(np.float32)); np.save('work/dist_to_dura.npy',dist_to_dura.astype(np.float32)); np.save('work/dura_ds2.npy',dura)
