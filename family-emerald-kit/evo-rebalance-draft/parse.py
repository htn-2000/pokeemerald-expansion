import re,glob,json
PE='/tmp/claude-0/-home-user/4a07adf5-a5ea-546a-819f-ec521d6c2f50/scratchpad/pe'
out=[]
for f in sorted(glob.glob(PE+'/src/data/pokemon/species_info/gen_*_families.h')):
    s=open(f).read()
    for m in re.finditer(r'\[SPECIES_(\w+)\]\s*=\s*\{',s):
        sp=m.group(1)
        # find end of block: next "\n    }," at indent 4
        end=s.find('\n    },',m.end())
        blk=s[m.end():end]
        i=blk.find('.evolutions = EVOLUTION(')
        if i<0: continue
        j=i+len('.evolutions = EVOLUTION('); d=1; k=j
        while d:
            c=blk[k]
            if c=='(':d+=1
            elif c==')':d-=1
            k+=1
        txt=blk[j:k-1]
        out.append((sp,' '.join(txt.split()),f.split('/')[-1]))
json.dump(out,open('raw.json','w'),indent=0)
print(len(out))
