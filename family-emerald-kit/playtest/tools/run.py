import subprocess,sys
from PIL import Image
def run(cmds, st_in, st_out, tag):
    lines=[]; shots=[]
    for c in cmds:
        if c.startswith("shot"):
            n=f"{tag}{len(shots)}.png"; shots.append(n); lines.append("shot "+n)
        else: lines.append(c)
    lines.append("save "+st_out)
    open("cur.txt","w").write("\n".join(lines)+"\n")
    args=["./drive","build/pokeemerald.gba","cur.txt"]+([st_in] if st_in else [])
    subprocess.run(args,check=True)
    if shots:
        ims=[Image.open(s) for s in shots]; cols=min(3,len(ims)); rows=(len(ims)+cols-1)//cols
        G=Image.new("RGB",(240*cols,160*rows))
        for k,im in enumerate(ims): G.paste(im,((k%cols)*240,(k//cols)*160))
        G.save(tag+"grid.png")
