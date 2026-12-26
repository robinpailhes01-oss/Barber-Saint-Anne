#!/usr/bin/env python3
"""Monte un réel 9:16 à partir d'une liste de plans (fichier JSON).
Usage : python3 monter.py <reel.json> <dossier des rushs> <dossier de travail> <sortie.mp4>
"""
import json, os, subprocess, sys
spec = json.load(open(sys.argv[1])); RUSH, WORK, OUT = sys.argv[2], sys.argv[3], sys.argv[4]
os.makedirs(WORK, exist_ok=True)
FPS = spec.get('fps', 30)
HLG = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=100,format=gbrpf32le,"
       "zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,")
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-1500:])
def probe(f):
    p = json.loads(subprocess.run(['ffprobe', '-v', '0', '-print_format', 'json', '-show_streams', f], capture_output=True, text=True).stdout)
    v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]
    return v.get('color_transfer'), any(s['codec_type'] == 'audio' for s in p['streams'])
def plan(arg):
    i, s = arg
    src = os.path.join(RUSH, s['src']); trc, has_a = probe(src)
    speed = s.get('speed', 1.0); dur = s['dur']
    o = os.path.join(WORK, f"{i:02d}.mp4")
    z = s.get('zoom', 1.0); cx, cy = s.get('cx', 0.5), s.get('cy', 0.5)
    vf = f"setpts=PTS/{speed},fps={FPS},"
    # cadrage : on remplit 1080x1920, avec un zoom et un point de visée éventuels
    vf += f"scale={int(1080*1)}*{z}:1920*{z}:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy},"
    vf += (HLG if trc == 'arib-std-b67' else '')
    vf += s.get('grade', spec.get('grade', 'eq=contrast=1.04:saturation=1.03')) + ",format=yuv420p"
    cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', str(s['in']), '-t', str(dur * speed), '-i', src]
    if has_a and speed == 1.0 and not s.get('mute'):
        cmd += ['-af', f"aresample=48000,volume={s.get('vol', 1.0)},afade=t=in:d=0.04,afade=t=out:st={dur-0.05}:d=0.05,apad", '-ac', '2']
    else:
        cmd += ['-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v:0', '-map', '1:a']
    cmd += ['-vf', vf, '-t', str(dur), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-c:a', 'aac', '-b:a', '192k', o]
    sig = json.dumps([s, spec.get('grade')] + ([FPS] if FPS != 30 else []), sort_keys=True)
    if not (os.path.exists(o) and os.path.exists(o + '.sig') and open(o + '.sig').read() == sig):
        run(cmd); open(o + '.sig', 'w').write(sig)
    print('plan', i, s['src'].split('/')[-1], dur)
    return o
segs = [plan(x) for x in enumerate(spec['plans'])]  # un par un : la 4K sature la mémoire
lst = os.path.join(WORK, 'liste.txt')
open(lst, 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in segs))
total = sum(s['dur'] for s in spec['plans'])
# habillage : titres en fondu, assombrissement final
inputs = ['-f', 'concat', '-safe', '0', '-i', lst]; fc = []; last = '0:v'
dim = spec.get('fin'); n0 = 1
if dim:
    t0 = total - dim['dur']
    inputs += ['-f', 'lavfi', '-t', str(total), '-i', f'color=black:s=1080x1920:r={FPS}']; n0 = 2
    fc.append(f"[1:v]format=rgba,colorchannelmixer=aa={dim.get('force', 0.68)},fade=t=in:st={t0}:d=0.5:alpha=1[v]")
    fc.append(f"[{last}][v]overlay=0:0:enable='gte(t,{t0})'[d]"); last = 'd'
for k, t in enumerate(spec['texts']):
    inputs += ['-loop', '1', '-t', str(total), '-i', os.path.join(WORK, 'txt', t['id'] + '.png')]
    a, b = t['de'], t['a'] if t['a'] > 0 else total
    fade_out = f",fade=t=out:st={b-0.3}:d=0.3:alpha=1" if t['a'] > 0 else ''
    fc.append(f"[{k+n0}:v]format=rgba,fade=t=in:st={a}:d=0.35:alpha=1{fade_out}[t{k}]")
    fc.append(f"[{last}][t{k}]overlay=0:0:enable='between(t,{a},{b})'[o{k}]"); last = f"o{k}"
if last == '0:v': fc.append('[0:v]null[o]'); last = 'o'
fc.append(f"[0:a]afade=t=in:d=0.3,afade=t=out:st={total-0.8}:d=0.8[a]")
run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-map', '[a]', '-t', str(total),
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p',
     '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT])
print('OK', OUT, round(total, 2), 's')
