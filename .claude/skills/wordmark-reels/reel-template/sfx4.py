import math, random, struct, wave
SR=44100; T=25.5; N=int(SR*T); buf=[0.0]*N
def add(t, f):
    i0=int(t*SR)
    for k,v in enumerate(f):
        if 0<=i0+k<N: buf[i0+k]+=v
def click(vol=.35):
    return [vol*(random.uniform(-1,1))*math.exp(-k/(SR*0.004)) for k in range(int(SR*0.03))]
def pop(f0=900,vol=.3):
    return [vol*math.sin(2*math.pi*f0*(1+0.6*math.exp(-k/(SR*0.01)))*k/SR)*math.exp(-k/(SR*0.05)) for k in range(int(SR*0.2))]
def sweep(dur,f0,f1,vol=.12):
    out=[];ph=0
    for k in range(int(SR*dur)):
        x=k/(SR*dur); f=f0+(f1-f0)*x*x; ph+=2*math.pi*f/SR
        env=min(1,x*8)*min(1,(1-x)*10)
        out.append(vol*env*(math.sin(ph)+0.3*random.uniform(-1,1)))
    return out
def boing(vol=.25):
    return [vol*math.sin(2*math.pi*(220+120*math.sin(k/SR*40))*k/SR)*math.exp(-k/(SR*0.18)) for k in range(int(SR*0.5))]
def chime(vol=.2):
    return [vol*(math.sin(2*math.pi*880*k/SR)+.5*math.sin(2*math.pi*1320*k/SR))*math.exp(-k/(SR*0.4)) for k in range(int(SR*1.2))]
def flap(vol=.12):
    return [vol*random.uniform(-1,1)*math.exp(-k/(SR*0.03))*(1-math.exp(-k/(SR*0.004))) for k in range(int(SR*0.1))]
def shutter():
    return click(.5)+[0]*int(SR*0.05)+click(.4)
# 1 undo
t0=0.8; add(t0+.45,click()); add(t0+.75,click(.25)); add(t0+2.0,pop()); add(t0+2.7,sweep(.9,900,250,.13))
# 2 escape
t0=6.3; add(t0+.45,click())
for k in range(4): add(t0+1.0+k*.16,click(.12))
add(t0+1.75,sweep(.7,500,1600,.14)); add(t0+2.3,pop(1500,.2))
# 3 focus
t0=11.8; add(t0+.45,click()); add(t0+.75,click(.25)); add(t0+2.0,pop()); add(t0+2.35,shutter())
# 4 freedom
t0=17.3; add(t0+.45,click()); add(t0+.75,click(.25)); add(t0+2.0,pop())
k=0
while 2.5+k*0.22<3.9: add(t0+2.5+k*0.22,flap()); k+=1
add(22.5,chime())
w=wave.open('sfx4.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,v))*32000)) for v in buf)); w.close()
