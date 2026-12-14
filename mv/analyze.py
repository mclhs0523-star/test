import librosa, numpy as np, json, sys
y, sr = librosa.load(sys.argv[1], sr=22050, mono=True)
dur = len(y)/sr
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units='time')
onset_env = librosa.onset.onset_strength(y=y, sr=sr)
fps = 30
hop = int(sr/fps)
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop))
mel = librosa.feature.melspectrogram(S=S**2, sr=sr, n_mels=16)
mel = librosa.power_to_db(mel, ref=np.max)
mel = np.clip((mel + 70) / 70, 0, 1)
rms = librosa.feature.rms(S=S)[0]
rms = rms / np.percentile(rms, 99)
n = int(dur*fps)+1
def fit(a): 
    a = np.asarray(a); return np.pad(a, (0, max(0, n-len(a))))[:n]
bands = [fit(mel[i]).round(3).tolist() for i in range(16)]
on = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
on = on/np.percentile(on, 99)
out = dict(duration=dur, fps=fps, tempo=float(np.atleast_1d(tempo)[0]), beats=[round(float(b),3) for b in beats],
           rms=np.clip(fit(rms),0,1.5).round(3).tolist(), onset=np.clip(fit(on),0,1.5).round(3).tolist(), bands=bands)
json.dump(out, open(sys.argv[2],'w'))
print(out['tempo'], len(beats), beats[:12])
# section energy summary every 2s
r = np.array(out['rms'])
print(' '.join(f"{i*2}:{r[i*60:(i+1)*60].mean():.2f}" for i in range(int(dur/2))))
