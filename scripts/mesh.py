import numpy as np, trimesh, json
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
W='/home/claude/lusebrink/work/'; O='/home/claude/lusebrink/meshes/'
L=dict(np.load(W+'labels.npz')); A=np.load(W+'roi_affine.npy')
print('RAS?', np.sign(np.diag(A)[:3]))
cores={'RN':('nucleo_rubro','#c9463d',2.0),'STN':('nucleo_subtalamico','#3fae6a',1.6),'SN':('substancia_negra','#e2c48a',2.4)}
scene=trimesh.Scene(); info={}
for k,v in L.items():
    base=k.split('_')[0]; nome,cor,sig=cores[base]
    f=ndi.gaussian_filter(np.pad(v,4).astype(np.float32),sig)
    vs,fs,_,_=marching_cubes(f,0.5)
    vs=vs-4; vw=(A[:3,:3]@vs.T).T+A[:3,3]
    m=trimesh.Trimesh(vw,fs[:,::-1],process=True); m=max(m.split(only_watertight=False),key=lambda g:len(g.faces)); trimesh.smoothing.filter_taubin(m,iterations=15)
    if len(m.faces)>12000: m=m.simplify_quadric_decimation(face_count=12000)
    lado='esq' if m.centroid[0]<0 else 'dir'
    name=f'{nome}_{lado}'
    rgb=[int(cor[i:i+2],16) for i in (1,3,5)]
    m.visual.face_colors=rgb+[255]
    m.export(O+name+'.obj'); m.export(O+name+'.stl')
    scene.add_geometry(m,node_name=name,geom_name=name)
    info[name]={'volume_mm3':round(float(v.sum()/64),1),'volume_malha_mm3':round(float(m.volume),1),'centroide_mm':[round(float(c),1) for c in m.centroid],'faces':int(len(m.faces)),'watertight':bool(m.is_watertight)}
scene.export(O+'nucleos_mesencefalo_7T.glb')
json.dump(info,open(O+'nucleos_info.json','w'),indent=1,ensure_ascii=False)
for k,v in info.items(): print(k,v)
