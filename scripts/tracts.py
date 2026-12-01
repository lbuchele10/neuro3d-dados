import nibabel as nib, numpy as np, glob, os, json
O='/home/claude/neuro3d-dados/hcp1065_tratos'; os.makedirs(O,exist_ok=True); rng=np.random.default_rng(0); meta={}
def resample(s,step=1.0):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s,axis=0),axis=1))]
    if d[-1]<step: return s
    t=np.arange(0,d[-1],step); return np.stack([np.interp(t,d,s[:,k]) for k in range(3)],1)
for f in sorted(glob.glob('/home/claude/fontes/hcp1065/x/*/*.trk.gz')):
    grp=f.split('/')[-2]; name=os.path.basename(f).replace('.trk.gz','')
    sl=nib.streamlines.load(f).streamlines; n=len(sl)
    keep=rng.choice(n,min(n,2500),replace=False) if n>2500 else np.arange(n)
    pts=[resample(np.asarray(sl[i],np.float32)) for i in keep]
    off=np.cumsum([0]+[len(p) for p in pts]).astype(np.int32)
    np.savez_compressed(f'{O}/{grp}_{name}.npz',pontos_mni_mm=np.concatenate(pts).astype(np.float16),inicio=off)
    meta[f'{grp}/{name}']=dict(n_original=n,n_salvo=len(keep),arquivo=f'{grp}_{name}.npz'); print(grp,name,n,len(keep),flush=True)
json.dump(meta,open(O+'/indice.json','w'),indent=1)
