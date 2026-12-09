"""Analiza todas las pistas de anim/musica y escribe musica.json (duración, bpm, beats, golpes fuertes, energía, ambiente).
python3 anim/musica/analizar.py   (requiere: pip install --break-system-packages librosa)"""
import librosa, numpy as np, json, glob, os
D = os.path.dirname(os.path.abspath(__file__))
AMBIENTE = {
 'apple_music_concept': 'electrónica elegante tipo Apple, limpia y con pegada; ideal demo de producto (familia: producto)',
 'money_trees': 'hip-hop lento y con flow (~72 bpm), cool, nocturno; piezas con actitud o "un día de…" (familia: producto)',
 'langease': 'corporativa moderna y optimista, crece; ideal "4 pasos" (33 s: usa un trozo con inicio_musica) (familia: producto)',
 'dropbox': 'electrónica con energía (~123 bpm), golpes claros; tipografía cinética rápida (familia: producto)',
 'gta_how_long_1': 'pop retro ochentero/funk (~123 bpm), luminoso y emocional (familia: producto)',
 'gta_how_long_2': 'pop retro ochentero, parte con más energía (familia: producto)',
 'navidad_1': 'navideña sped-up, alegre (familia: navidad — solo hasta el 6 de enero, para piezas con temática navideña)',
 'navidad_2': 'navideña sped-up (familia: navidad)', 'navidad_3': 'navideña sped-up (familia: navidad)', 'navidad_4': 'navideña sped-up (familia: navidad)',
 'chill_1': 'chill / lo-fi suave (familia: chill — piezas calmadas: ritual del domingo, enfoque, cocinar, noche)',
 'chill_2': 'chill / lo-fi suave (familia: chill)', 'chill_3': 'chill / lo-fi suave (familia: chill)', 'chill_4': 'chill / lo-fi suave (familia: chill)',
}
meta = {}
for f in sorted(glob.glob(os.path.join(D, '*.mp3'))):
    k = os.path.basename(f)[:-4]; y, sr = librosa.load(f, sr=22050)
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units='time')
    env = librosa.onset.onset_strength(y=y, sr=sr); t = librosa.times_like(env, sr=sr)
    pk = librosa.util.peak_pick(env, pre_max=10, post_max=10, pre_avg=20, post_avg=20, delta=env.std() * 1.2, wait=15)
    golpes = sorted(t[pk][np.argsort(-env[pk])][:20].tolist())
    rms = librosa.feature.rms(y=y)[0]; tr = librosa.times_like(rms, sr=sr)
    energia = [round(float(rms[(tr >= s) & (tr < s + 1)].mean() / rms.max()), 2) for s in range(int(len(y) / sr))]
    meta[k] = {'archivo': f'anim/musica/{k}.mp3', 'duracion': round(len(y) / sr, 2), 'bpm': round(float(np.atleast_1d(tempo)[0]), 1),
               'ambiente': AMBIENTE.get(k, ''), 'beats': [round(x, 2) for x in beats.tolist()], 'golpes_fuertes': [round(x, 2) for x in golpes],
               'energia_por_segundo': energia}
json.dump(meta, open(os.path.join(D, 'musica.json'), 'w'), ensure_ascii=False, indent=1)
for k, v in meta.items(): print(k, v['duracion'], v['bpm'])
