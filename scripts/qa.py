import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy import ndimage as ndi
W='/home/claude/lusebrink/work/'
qs=ndi.gaussian_filter(np.load(W+'qsm_roi.npy'),0.8); L=dict(np.load(W+'labels.npz'))
col={'RN':'#e8453c','STN':'#38c172','SN':'#4aa3ff'}
fig,ax=plt.subplots(3,5,figsize=(25,15))
def ov(a,img,masks,ext,t):
    a.imshow(img.T,origin='lower',extent=ext,cmap='gray',vmin=-0.03,vmax=0.08)
    xs=np.linspace(ext[0],ext[1],img.shape[0]); ys=np.linspace(ext[2],ext[3],img.shape[1])
    for k,m in masks.items():
        if m.any(): a.contour(xs,ys,m.T.astype(float),[0.5],colors=col[k.split('_')[0]],linewidths=1.2)
    a.set_title(t); a.set_xticks([]); a.set_yticks([])
for a,z in zip(ax[0],[60,72,84,96,106]):
    ov(a,qs[75:220,55:150,z],{k:v[75:220,55:150,z] for k,v in L.items()},[75,220,55,150],f'axial z={z}')
for a,y in zip(ax[1],[80,92,104,116,128]):
    ov(a,qs[75:220,y,45:125],{k:v[75:220,y,45:125] for k,v in L.items()},[75,220,45,125],f'coronal y={y}')
for a,x in zip(ax[2],[100,112,124,170,185]):
    ov(a,qs[x,55:150,45:125],{k:v[x,55:150,45:125] for k,v in L.items()},[55,150,45,125],f'sagital x={x} (anterior à direita)')
plt.suptitle('vermelho = núcleo rubro · verde = subtalâmico · azul = substância negra',fontsize=16)
plt.tight_layout(); plt.savefig(W+'qa.png',dpi=45)
