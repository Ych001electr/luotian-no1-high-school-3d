"""Fengshan, After the Rain — original 15-bar score, six beats per shot."""
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
N = 60 * SR
S = np.float32
rng = np.random.default_rng(27210)
pno, strings, ambience, air = [np.zeros((N, 2), dtype=S) for _ in range(4)]
uniform = rng.uniform
def seconds(t):
    return np.arange(round(t * SR), dtype=S) / SR
def smooth(t, a, b):
    u = np.clip((t-a)/(b-a), 0., 1.)
    return u*u*(3.-2.*u)
def filt(y, cutoff, kind="lowpass", order=2):
    z = signal.butter(order, cutoff, btype=kind, fs=SR, output='sos')
    return signal.sosfilt(z, y,axis=0).astype(S)
def noise(n, freq, mode="bandpass"):
    x = rng.standard_normal(n, dtype=S)
    x = filt(x, freq, mode)
    return x / max(.00001, x.std())
def add(bus, at, tone, pan=0.):
    i = int(round(at * SR))
    l = max(0, -i)
    h = min(len(tone), N-i)
    if h<=l: return
    bus[i+l:i+h,0] += tone[l:h] * np.sqrt(.5-.5*pan)
    bus[i+l:i+h,1] += tone[l:h] * np.sqrt(.5+.5*pan)
def hz(m): return 440.*2**((m-69)/12.)

# Dampened hammer, multiple speaking lengths, inharmonic partials and slow unison beating.
def piano(at, key, length, strength):
    at += uniform(-.018, .018)
    vel = strength*uniform(.93,1.06)
    f = hz(key) * 2**((key-60)*.000068)
    sustained = length + .82
    t = seconds(sustained)
    pan = np.clip((key-60)*.0105,-.43,.39)
    damp = smooth(t,0,.007)* (1-smooth(t,length-.02,sustained))
    energy = (.34+.66*vel)*vel * (.87 if key>=75 else 1.)
    phase = t * (2*np.pi*f)
    tone = np.zeros_like(t)
    B = .00014 + .00000037*(key-48)**2
    bright = np.clip(vel*.85,.2,1.)
    for j, level in enumerate([1.,.52,.33,.21,.123,.099,.066,.053,.032,.019,.011,.009],1):
        if j*f > 6000: break
        q = j*np.sqrt((1+B*j*j)/(1+B))
        a = level * (bright**(.28*(j-1))) * (.68 if key<42 and j==1 else 1.)
        a *= (1+.28*np.exp(-((j*f-272)/94)**2)+.21*np.exp(-((j*f-610)/130)**2))
        phi = q * phase + uniform(-.25,.32)
        osc = .56*np.sin(phi)+.29*np.sin(phi*1.00084+.09)+.15*np.sin(phi*.99928-.16)
        tau = (2.5 / (f/223)**.36) / (1.+.226*(j-1))
        tone += (a * osc * (.60*np.exp(-t/tau) + .40*np.exp(-t/(.18/j+.045)))).astype(S)
    # close mechanical contact and felt
    k = min(len(t),int(.108*SR))
    tone[:k] += noise(k,[280.,2950.])*.102*np.exp(-t[:k]*76)
    tone[:k] += noise(k,[77.,310.])*.164*np.exp(-t[:k]*39)
    add(pno, at, tone*damp*energy, pan)
    
# Single breath-length string voice, very slightly detuned desk of players.
def bow(at, length, key, intensity, home):
    f=hz(key)
    t=seconds(length+1.36)
    env = smooth(t,0,uniform(.91,1.63)) * (1.-smooth(t,length-.28,length+1.36))
    env *= (.90+.08*np.sin(t*1.17+uniform(0,6.28))+.05*np.sin(t*2.79))
    for player in range(4):
        detune = 2**((player*3.55-5.325+uniform(-1,1))/1200)
        vib = uniform(4.5,5.8)
        pitch = (1+.0017*np.sin(2*np.pi*vib*t+.3*np.sin(1.67*t)+uniform(0,6.28))+
                 .0011*np.sin(uniform(1.2,2.3)*t+uniform(0,6.28)))
        phase = np.cumsum(pitch, dtype=np.float64)*2*np.pi*f*detune/SR + uniform(0,6.28)
        voice=np.zeros_like(t)
        for k,a in enumerate([1,.58,.27,.25,.156,.121,.063,.056,.038,.028,.015,.01],1):
            if k*f>4400: break
            res = .67+.34*np.exp(-((k*f-475)/165)**2)+.21*np.exp(-((k*f-1130)/410)**2)
            y=(a*res*uniform(.74,1.1))*np.sin(phase*k+uniform(.0,.24))
            voice+=y.astype(S)
        voice+=noise(len(t),[550.,2100.])*.023
        add(strings,at-.73+uniform(-.06,.06),voice*env*intensity*.34,
            np.clip(home+uniform(-.43,.43),-.86,.86))

# D major, 90 BPM, 6/4. The high D–E–F# cell comes back as the sun appears.
# Bass and inner voice notes are rolled independently. Midbar dominants change halfway through.
chords=[
(0,4,[38,45,54,57,64],.53),
(4,4,[43,50,54,59,62],.64),
(8,4,[42,49,57,62,66],.73),
(12,4,[35,42,50,54,57],.58),
(16,4,[43,50,54,59,62],.55),
(20,2,[45,52,57,62,64],.66),
(22,2,[45,52,57,61,64],.76),
(24,4,[38,45,54,57,64],.83),
(28,4,[37,45,52,57,61],.74),
(32,4,[35,42,50,54,57],.72),
(36,4,[43,50,54,59,62],.78),
(40,4,[42,45,50,57,62],.72),
(44,4,[40,47,55,59,62],.68),
(48,4,[43,50,54,59,62],.85),
(52,2,[45,52,57,62,67],.83),
(54,2,[45,52,57,61,64],.74),
(56,4,[38,45,50,54,62],.74)]
for start,length,keys,v in chords:
    base=start+.11 if start==0 else start
    pattern = [(0,0,.57),(.33,1,.43),(.666,2,.37),(1.,3,.34),(1.334,4,.31)]
    if start in (12,16,44):
        pattern=[(0,0,.50),(.64,1,.42),(.73,2,.35),(1.31,4,.35)]
    if start in (22,54):
        pattern=[(0,1,.44),(.07,2,.37),(.16,3,.31)]
    if start==56: pattern=[(0,0,.69),(.057,1,.53),(.11,2,.49),(.19,3,.4),(.32,4,.31)]
    if length==4 and start not in (0,56):
        pattern+=[(2,1,.39),(2.34,2,.32),(2.66,3,.35),(3.31,2,.32)]
        if start in (8,24,28,32,36,40,48):
            pattern+=[(3.,4,.32),(3.65,1,.32)]
    for offset,index,volume in pattern:
        piano(base+offset,keys[index],min(length-offset+.06,3.94),volume*v)
    for n,key in enumerate(keys):
        if n==2 and start not in (20,22,24,36,48,52,54,56): continue
        volume=[.24,.108,.088,.106,.125][n]
        if start<8: volume*=.48
        bow(start,length,key,v*volume,[.06,.33,-.44,.22,-.27][n])
        
melody=[
 [(0.08,69),(1.98,74),(2.94,76),(3.95,78)],
 [(.15,76),(1.85,74),(3,71),(4.65,69)],
 [(.04,69),(1.88,74),(2.96,78),(4.37,76)],
 [(.09,74),(2.83,71),(4.04,69)],
 [(.11,71),(1.86,74),(3.32,69)],
 [(.03,71),(1.52,74),(3,76),(5,69)],
 [(.01,74),(.98,76),(2.02,78),(3.55,81),(4.4,78),(5.14,76)],
 [(.03,76),(1.52,73),(2.56,69),(4.1,76)],
 [(.03,78),(1.57,74),(2.94,71),(4.38,69),(5.1,71)],
 [(.05,74),(1.57,76),(3.09,81),(4.82,79)],
 [(.08,78),(1.58,76),(2.99,74),(4.42,73)],
 [(.06,71),(1.9,76),(3.06,79),(4.,78),(5.11,76)],
 [(.04,74),(1,76),(2.05,78),(3.61,81),(5.06,79)],
 [(.11,76),(1.77,74),(3.07,73),(4.75,76)],
 [(.05,74)]]
notes=[(4*i+beat*2/3,key,i) for i,line in enumerate(melody) for beat,key in line]
for k,(at,key,bar) in enumerate(notes):
    tail=notes[k+1][0] if k<len(notes)-1 else 60
    intensity=[.57,.56,.61,.49,.49,.58,.70,.63,.61,.64,.61,.6,.73,.63,.57][bar]
    intensity*=1. if at-4*bar < .34 else .89
    piano(at,key,max(.38,tail-at+.15),intensity)
    if at-4*bar<.25 and bar in (2,6,9,12,14):piano(at+.036,key-12,2.45,.284)
for t0,key in [(20,69),(22,73),(24,74),(28,73),(32,71),(36,74),(40,69),
               (44,67),(48,71),(52,74),(54,73),(56,74)]:
    bow(t0,2 if t0 in (20,22,52,54) else 4,key,.081,-.23)
for at,k in [(56.53,66),(56.79,69),(57.11,76),(57.45,81)]:
    piano(at,k,59.9-at,.21)

# Wind through high trees and soft, close droplets over a wide bed of rainfall.
T=seconds(60)
rain=smooth(T,11.68,14.61)*(1-smooth(T,16.17,20.31))
for ch in range(2):
    gust=.75+.14*np.sin(2.37*T+ch*.48)+.072*np.sin(4.3*T+.2)
    ambience[:,ch]+=.0024*noise(N,[210,720])*(.75+.18*np.sin(T*1.3+ch*.5))
    ambience[:,ch]+=.001*noise(N,[1300,3700])
    ambience[:,ch]+=rain*gust*(.022*noise(N,[135.,535.])+.029*noise(N,[530.,2440.])+.018*noise(N,[2200.,9200.]))
for j in range(1020):
    at=uniform(11.69,20.27)
    t=seconds(.049)
    f=uniform(810,4600)
    d=t*uniform(70,295)
    x=noise(len(t),[f,f*1.68])+.31*np.sin(2*np.pi*f*t*(1.+t*4.8))
    drop=x*smooth(t,0,.002)*np.exp(-d)*rain[int(at*SR)]
    add(ambience,at,drop*(.015+.098*rng.random()**4),uniform(-.93,.93))
# Sparse reverse shimmers at the transition from outlines and the cut to the gate.
for at,keys in [(9.36,[69,74]),(23.99,[69,76]),(47.95,[74,81]),(56,[69,81])]:
    t=seconds(3.4)
    for f in map(hz,keys):
        wave=np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t)
        add(air,at-2.62,wave*.027*smooth(t,0,2.62)*(1-smooth(t,2.42,3.4)),uniform(-.5,.5))
        
# Soft room high-frequency damping, scattered early reflections, stereo late field.
def room(x,dur,size):
    y=np.zeros_like(x)
    t=seconds(dur)
    for ch in range(2):
        echo=rng.standard_normal(len(t), dtype=S)*smooth(t,.008,.091)
        ir=filt(echo,4200)*np.exp(-6.91*t/dur)
        ir+=filt(echo,9500)*np.exp(-13.8*t/dur)*.43
        ir=ir/np.linalg.norm(ir)
        for a,d in [(.18,.026),(-.20,.039),(.14,.052),(.11,.078),(-.065,.080)]:
            ir[round((d+uniform(-.004,.004))*SR)]+=a
        dry=x[:,ch]*.73+x[:,1-ch]*.27
        y[:,ch]=signal.oaconvolve(dry,ir,mode='full')[:N]*size
    return y
pno=filt(filt(pno,45,'highpass'),5260)
strings=filt(filt(strings,49,'highpass'),3225)
mix=pno+strings+room(pno,3.31,.32)+room(strings,4.53,.49)+ambience+air
mix*=smooth(T,0,.18)[:,None]*(1-smooth(T,57.81,59.993))[:,None]
mix=filt(mix,37,'highpass')
mix*=.151/np.sqrt(np.mean(mix*mix))
mix=.895*np.tanh(mix/.895)
print('duration',len(mix)/SR,'peak dBFS',20*np.log10(abs(mix).max()),'RMS dBFS',20*np.log10(np.sqrt((mix**2).mean())))
print('3-second RMS',np.round(20*np.log10(np.sqrt((mix.reshape(20,-1)**2).mean(axis=1))),1))
out=Path(__file__).with_suffix('.wav')
wavfile.write(out,SR,np.round(mix*32767).astype('<i2'))
