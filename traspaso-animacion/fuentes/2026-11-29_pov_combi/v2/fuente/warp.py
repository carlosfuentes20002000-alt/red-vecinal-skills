import json, subprocess, os
FPS=30; NSRC=700
HERE=os.path.dirname(os.path.abspath(__file__))
SEGS=[(0,60,1),(60,92,2.5),(92,140,1),(140,200,2),(200,306,1),(306,398,1.15),(398,478,1.1),(478,700,1.45)]
B=[];t=0
for a,b,s in SEGS: B.append((a,b,s,t)); t+=(b-a)/FPS/s
TOTAL=t
def s2o(f):
    for a,b,s,t0 in B:
        if f<=b: return t0+(f-a)/FPS/s
    return TOTAL+(f-NSRC)/FPS
def o2s(t):
    for a,b,s,t0 in B:
        if t<=t0+(b-a)/FPS/s: return a+(t-t0)*FPS*s
    return NSRC
if __name__=='__main__':
    def dur(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{HERE}/audio/vo/{n}.wav'],capture_output=True,text=True).stdout)
    VO=[('combi1','',3),('combi2','',18),('combi3','vo',93),('combi4','va',209),('combi5','vo',275),('combi6','va',306),('combi7','vo',401),('combi7b','va',482),('combi8','va',558)]
    P={};prev=-1
    for n,who,f in VO:
        st=max(s2o(f),prev+0.1); d=dur(n); P[n]=[who,round(st,3),round(d,3)]; prev=st+d
    out={'segs':SEGS,'total':round(max(TOTAL,prev+0.8),3),'vo':P}
    json.dump(out,open(f'{HERE}/warp.json','w'));print(json.dumps(out))
