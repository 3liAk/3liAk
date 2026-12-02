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
for t0 in [0.9,3.6,8.4,11.1]:
    add(t0+.45,click()); add(t0+.75,click(.25)); add(t0+2.05,pop())
S3=15
add(S3+.7,click()); add(S3+1.4,sweep(1.3,300,900)); add(S3+2.7,boing())
add(S3+3.4,click()); add(S3+3.9,sweep(2.1,200,1200,.14)); add(S3+6.0,pop(1200,.35))
add(22.5,chime())
w=wave.open('sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,v))*32000)) for v in buf)); w.close()
