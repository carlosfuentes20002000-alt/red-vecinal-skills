import json, subprocess, sys
FPS=30
# (src_ini, src_fin, velocidad)
SEGS=[(20,108,2.25),(108,165,1),(165,205,3),(205,284,1),(284,390,1.8),(390,478,1),(478,505,1.5),(505,566,1),(566,660,1.25),(660,870,1.35)]
B=[];t=0
for a,b,s in SEGS: B.append((a,b,s,t)); t+=(b-a)/FPS/s
TOTAL=t
def s2o(f):
    if f<=SEGS[0][0]: return (f-SEGS[0][0])/FPS/SEGS[0][2]
    for a,b,s,t0 in B:
        if f<=b: return t0+(f-a)/FPS/s
    return TOTAL+(f-870)/FPS
def o2s(t):
    for a,b,s,t0 in B:
        if t<=t0+(b-a)/FPS/s: return a+(t-t0)*FPS*s
    return 870
def dur(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'audio/vo/{n}.wav'],capture_output=True,text=True).stdout)
VO=[('auto1','vo',30),('auto2','vo',114),('auto3','vo',232),('auto4','vo',395),('auto5','vo',452),('auto6','vo',507),('auto7','va',600),('auto8','va',657),('auto9','va',719),('auto10','va',780)]
P={};prev=0
for n,who,f in VO:
    st=max(s2o(f),prev+0.12); d=dur(n); P[n]=[who,round(st,3),round(d,3)]; prev=st+d
if __name__=='__main__':
    out={'segs':SEGS,'total':round(max(TOTAL,prev+0.6),3),'vo':P}
    json.dump(out,open('warp.json','w'));print(json.dumps(out))
