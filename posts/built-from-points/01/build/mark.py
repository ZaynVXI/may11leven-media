# Same Day mark: one switchback road down the hill, farms as points, the station at the end.
# Units: a 12x12 grid. Stroke 1.6 units, corner radius 2.2 units.
import math, json
G=12
# switchback legs (each leg descends a little: it's a road on a slope)
P=[(10.2,1.8),(2.8,2.55),(2.8,5.6),(9.2,6.4),(9.2,9.45),(3.9,10.0)]
STATION=(1.9,10.2)
R=2.2; SW=1.38
def unit(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); return dx/L,dy/L,L
def path_d(pts,r,s=1.0,ox=0,oy=0):
    # polyline with rounded joins (quadratic through the corner)
    d=[];f=lambda p:f"{ox+p[0]*s:.3f} {oy+p[1]*s:.3f}"
    d.append("M "+f(pts[0]))
    for i in range(1,len(pts)-1):
        a,b,c=pts[i-1],pts[i],pts[i+1]
        ux,uy,L1=unit(b,a); vx,vy,L2=unit(b,c)
        rr=min(r,L1/2,L2/2)
        p1=(b[0]+ux*rr,b[1]+uy*rr); p2=(b[0]+vx*rr,b[1]+vy*rr)
        d.append("L "+f(p1)); d.append("Q "+f(b)+" "+f(p2))
    d.append("L "+f(pts[-1]))
    return " ".join(d)
# farms: points along the road (fraction along each leg), with delivery times
farms=[(0,0.0,"6:40 AM"),(0,0.6,"7:15 AM"),(2,0.08,"8:05 AM"),(2,0.72,"9:30 AM"),(4,0.0,"10:50 AM"),(4,0.62,"12:20 PM")]
def along(leg,t):
    a,b=P[leg],P[leg+1]; return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
fp=[along(l,t) for l,t,_ in farms]
json.dump({"P":P,"R":R,"SW":SW,"farms":[[x,y,lab] for (x,y),(_,_,lab) in zip(fp,farms)],"station":STATION,"d":path_d(P,R)},open('mark.json','w'),indent=1)
print(path_d(P,R))
