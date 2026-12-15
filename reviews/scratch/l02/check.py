import math
W=(0.5,0.3,0.8); b=-1.5
for name,X in [("A",(0.0,1.0,0.0)),("B",(2.0,1.0,0.0))]:
    z=sum(w*x for w,x in zip(W,X))+b
    print(name, "z=",z, "step=",1.0 if z>0 else 0.0, "tanh=",round(math.tanh(z),4))
    z2=z+0.1*W[0]*X[0]  # nudge w1 by +0.1 scaled by x1
    print("  after +0.1 nudge on w1: z=",z2,"step=",1.0 if z2>0 else 0.0,"tanh=",round(math.tanh(z2),4))
