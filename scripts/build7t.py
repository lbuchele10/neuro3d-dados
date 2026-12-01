import numpy as np, trimesh, json
OUT='/home/claude/proj/assets7t/'; man={}
def save(name,v,f,attr=None):
    v3=np.c_[v[:,0],v[:,2],-v[:,1]].astype(np.float32); f=np.asarray(f,np.uint32)
    with open(OUT+name+'.bin','wb') as fh:
        fh.write(v3.tobytes()); fh.write(f.tobytes()); na=0
        if attr is not None: A=np.asarray(attr,np.float32).reshape(len(v3),-1); na=A.shape[1]; fh.write(np.ascontiguousarray(A).tobytes())
    man[name]=dict(nv=len(v3),nf=len(f),nattr=na,center=v3.mean(0).round(2).tolist()); print(name,len(v3),len(f))
sig=lambda x: 1/(1+np.exp(-x))
# brain
B=trimesh.load('/home/claude/lusebrink/work/brain7t.ply',process=False); V=B.vertices; sul=np.load('/home/claude/lusebrink/work/brain7t_sulc.npy')
x,y,z=V.T
mcaL=sig((-20-x)/2.5)*sig((y+62)/4)*sig((44-y)/4)*(1-sig((-8-z)/3)*sig((-28-y)/4))*sig((58-z)/4)
reg=np.where(mcaL>0.5,1,0)
sah=(sul>0.42)&(y>-60)&((z<-4)|((np.abs(x)>24)&(np.abs(y)<26)&(z<18))|((np.abs(x)<7)&(y>0)&(z<28)))
reg=np.where(sah,2,reg)
save('brain7t',V,B.faces,np.c_[reg,sul])
np.save('/home/claude/lusebrink/work/brain7t_mca.npy',mcaL)
# arteries
A=trimesh.load('/home/claude/lusebrink/work/arteries7t.ply',process=False); V=A.vertices; x,y,z=V.T
OCC=np.array([-18,-1,-8.5])
distal=sig((-19.5-x)/1.0)*sig((y+56)/3)*(z>-30)
d=np.linalg.norm(V-OCC,axis=1)
save('arteries7t',V,A.faces,np.c_[distal,d/100])
json.dump(man,open(OUT+'manifest.json','w'),indent=1)
