import numpy as np, nibabel as nib, json
exec(open('/home/claude/pack/pack.py').read().split("def ds2_from_gz")[0])
B='/home/claude/fontes/bollmann/'; f16=lambda x: np.asarray(x,np.float32).astype(np.float16)
im=nib.load(B+'tof140_raw.nii.gz'); a=im.get_fdata(dtype=np.float32)
save('bollmann_tof140/tof_140um',f16(a),'Bollmann 2022, sujeito 2: TOF 7T de 140 µm, lâmina axial de ~2 cm (espaço do sujeito)')
mip=a.max(2); del a
for k,n in [('arterias_seg_140','arterias_seg'),('veias_seg_140','veias_seg')]:
    save('bollmann_tof140/'+n,nib.load(B+k+'.nii.gz').get_fdata(dtype=np.float32)>0.5,'segmentação dos autores')
json.dump(dict(afim=im.affine.tolist(),voxel_mm=[float(z) for z in im.header.get_zooms()],index=index),open(O+'/bollmann_tof140/afim.json','w'),indent=1,ensure_ascii=False)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.figure(figsize=(8,10)); plt.imshow(mip.T,cmap='gray',origin='lower',vmax=np.percentile(mip,99.7)); plt.axis('off'); plt.tight_layout(); plt.savefig('/tmp/bollmann_mip.png',dpi=80)
