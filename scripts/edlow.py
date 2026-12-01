import numpy as np, nibabel as nib, json, os, sys
sys.path.insert(0,'/home/claude/pack')
R='/home/claude/edlow/raw'; O='/home/claude/neuro3d-dados'
exec(open('/home/claude/pack/pack.py').read().split("f16=")[0].split("def ds2_from_gz")[0])  # reuse save()
f16=lambda x: np.asarray(x,np.float32).astype(np.float16)
idx={}
im=nib.load(R+'/Synthesized_FLASH25_in_MNI_v2_500um.nii.gz'); a=im.get_fdata(dtype=np.float32)
save('edlow_exvivo/mni_0.5mm',f16(a),'Edlow 2019 FLASH25 sintetizado, ex vivo 7T, em MNI, 0,5 mm'); idx['mni_0.5mm']=im.affine.tolist()
im=nib.load(R+'/Synthesized_FLASH25_in_MNI_v2_200um.nii.gz'); A=im.affine; inv=np.linalg.inv(A)
boxes={'hipocampo_E':((-42,-14),(-45,-2),(-32,6)),'hipocampo_D':((14,42),(-45,-2),(-32,6)),
       'nucleos_profundos':((-35,35),(-32,30),(-22,22)),'tronco_cerebelo':((-50,50),(-92,-10),(-72,2))}
for k,(bx,by,bz) in boxes.items():
    lo=np.floor(inv@[bx[0],by[0],bz[0],1])[:3].astype(int); hi=np.ceil(inv@[bx[1],by[1],bz[1],1])[:3].astype(int)
    lo=np.maximum(lo,0); hi=np.minimum(hi,im.shape)
    c=np.asarray(im.dataobj[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]],dtype=np.float32)
    aff=A.copy(); aff[:3,3]=(A@[*lo,1])[:3]
    save(f'edlow_exvivo/recorte_0.2mm_{k}',f16(c),f'Edlow 2019, recorte 0,2 mm em MNI, caixa mm {bx},{by},{bz}'); idx[k]=aff.tolist()
json.dump(dict(afins=idx,index=index),open(O+'/edlow_exvivo/afins.json','w'),indent=1,ensure_ascii=False)
