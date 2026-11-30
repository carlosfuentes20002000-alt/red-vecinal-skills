# uso: lines.py <archivo.tsv> <carpeta_salida>
# cada línea del tsv: nombre<TAB>voz<TAB>velocidad<TAB>texto
import sys, os, subprocess, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro(os.path.join(os.path.dirname(__file__), 'models/kokoro-v1.0.onnx'), os.path.join(os.path.dirname(__file__), 'models/voices-v1.0.bin'))
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for row in open(src, encoding='utf-8'):
    row = row.rstrip('\n')
    if not row or row.startswith('#'): continue
    name, voice, speed, text = row.split('\t')
    s, sr = k.create(text, voice=voice, speed=float(speed), lang='es-419')
    raw = os.path.join(out, name + '_raw.wav'); fin = os.path.join(out, name + '.wav')
    sf.write(raw, s, sr)
    # recorta silencio al inicio y al final, y deja 30 ms de aire
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af',
        'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse',
        '-ar', '48000', fin], check=True)
    os.remove(raw)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', fin], capture_output=True, text=True).stdout)
    print(f'{name}\t{voice}\t{speed}\t{d:.2f}s\t{text}')
