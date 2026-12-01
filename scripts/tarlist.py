import sys, subprocess
url=sys.argv[1]
def rng(a,b):
    return subprocess.run(["curl","-sSL","--max-time","30","-r",f"{a}-{b}",url],capture_output=True).stdout
off=0; n=0; longname=None
while n<400:
    h=rng(off,off+511)
    if len(h)<512 or h==b"\0"*512: break
    name=h[0:100].rstrip(b"\0").decode(errors="replace")
    prefix=h[345:500].rstrip(b"\0").decode(errors="replace")
    sz=h[124:136].rstrip(b"\0 ").decode()
    size=int(sz,8) if sz else 0
    t=chr(h[156]) if h[156] else "0"
    if t=="L":
        longname=rng(off+512,off+511+size).rstrip(b"\0").decode(); 
    else:
        nm=longname or ((prefix+"/" if prefix else "")+name); longname=None
        if t=="0": print(f"{off+512}\t{size}\t{size/1e9:7.3f} GB\t{nm}")
    off+=512+((size+511)//512)*512; n+=1
