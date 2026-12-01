import numpy as np, nibabel as nib, os, json, subprocess, sys, glob, shutil
W='/home/claude/lusebrink/work'; D='/home/claude/lusebrink/data/derivatives/sub-yv98'; O='/home/claude/neuro3d-dados'
LIM=90e6; index={}
def save(rel, arr, note=''):
    p=os.path.join(O,rel); os.makedirs(os.path.dirname(p),exist_ok=True)
    np.savez_compressed(p+'.npz', a=arr)
    parts=[rel+'.npz']
    if os.path.getsize(p+'.npz')>LIM:
        os.remove(p+'.npz'); n=int(np.ceil(arr.nbytes/ (LIM*1.6)))+1
        while True:
            parts=[]; ok=True
            for k,ch in enumerate(np.array_split(arr,n,axis=0)):
                q=f'{p}.parte{k}.npz'; np.savez_compressed(q,a=ch); parts.append(f'{rel}.parte{k}.npz')
                if os.path.getsize(q)>95e6: ok=False
            if ok: break
            for q in parts: os.remove(os.path.join(O,q))
            n+=2
    index[rel]=dict(shape=list(arr.shape),dtype=str(arr.dtype),files=parts,note=note)
    print(rel,arr.shape,arr.dtype,[round(os.path.getsize(os.path.join(O,q))/1e6,1) for q in parts],flush=True)
def ds2_from_gz(gz):
    tmp='/home/claude/pack/tmp.nii'; os.path.exists(tmp) and os.path.getsize(tmp)>3.9e9 and 'T2w' in gz or subprocess.run(f'gunzip -c "{gz}" > {tmp}',shell=True,check=True)
    im=nib.load(tmp); a=im.dataobj; out=np.zeros((320,440,440),np.float32)
    for k in range(440):
        s=np.asarray(a[:,:,2*k:2*k+2],dtype=np.float32); out[:,:,k]=s.reshape(320,2,440,2,2).mean((1,3,4))
    del a,im; os.remove(tmp); return out
f16=lambda x: np.asarray(x,np.float32).astype(np.float16)
step=sys.argv[1] if len(sys.argv)>1 else 'all'
if step in('all','a'):
    save('grade_0.5mm/t1',f16(np.load(W+'/t1_ds2.npy')),'T1w original 250 um, média em blocos 2x2x2')
    save('grade_0.5mm/tof250',f16(np.load(W+'/tof250_ds2.npy')),'TOF 250 um registrada, média 2x')
    for k,n in [('brainmask_ds2','mascara_cerebro'),('brainseg_ds2','superficie_cortical_seg'),('arteries_ds2','arterias'),('vessels_ds2','vasos_tof_bruto')]:
        save('grade_0.5mm/'+n,np.load(W+f'/{k}.npy'),k)
if step in('all','b'):
    save('grade_0.5mm/t2',f16(ds2_from_gz(glob.glob(D+'/250um/registrations/*T2w*.nii.gz')[0])),'T2w registrada à T1, média 2x')
if step in('all','c'):
    save('grade_0.5mm/qsm',f16(ds2_from_gz(glob.glob(D+'/250um/registrations/*QSM*.nii.gz')[0])),'QSM registrado à T1, média 2x')
if step in('all','d'):
    save('grade_1mm/dura',np.load(W+'/dura_ds2.npy'),'dura modelada (casca suave +1,5 mm)')
    save('grade_1mm/dist_dura',f16(np.load(W+'/dist_to_dura.npy')),'distância à dura em mm')
    save('grade_1mm/hematoma_subdural_T',f16(np.load(W+'/sdh_T.npy')),'espessura do HSD simulado (mm)')
    for k in ['t1_roi','t2_roi','qsm_roi']: save('roi_0.25mm/'+k.replace('_roi',''),f16(np.load(W+f'/{k}.npy')),'ROI de núcleos profundos, 250 um')
    z=np.load(W+'/labels.npz')
    for k in z: save('roi_0.25mm/rotulo_'+k,z[k],'segmentação QSM')
    fa=nib.load(glob.glob(D+'/DTI/*_fa.nii.gz')[0]); save('dti_0.8mm/fa',f16(fa.get_fdata()),'FA, espaço do mundo da T1')
    fc=np.asarray(nib.load(glob.glob(D+'/DTI/*_fa_color.nii.gz')[0]).dataobj); save('dti_0.8mm/fa_cor',np.stack([fc['R'],fc['G'],fc['B']],-1),'FA colorido RGB')
    shutil.copy(W+'/t2_slices.npz',O+'/cortes/t2_cortes_axiais.npz') if os.makedirs(O+'/cortes',exist_ok=True) is None else 0
if step in('all','e'):
    r=nib.load(glob.glob(D+'/250um/registrations/*DTI_mergedSlabs*.nii.gz')[0]); save('dti_0.8mm/dti_13canais',f16(r.get_fdata()),'DTI registrado (13 volumes: b0 e direções)')
json.dump(index,open(O+f'/indice_{step}.json','w'),indent=1,ensure_ascii=False)
