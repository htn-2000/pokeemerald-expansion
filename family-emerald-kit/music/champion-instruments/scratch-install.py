"""Run inside the scratch game (after rival-themes/scratch-setup.py): adds the orchestra and Champion instruments, points mus_prev_* at custom_champ."""
import glob, os, re, shutil
K = '/mnt/project-files/emerald-setup/music'; O = K + '/orchestra-instruments'; C = K + '/champion-instruments'
rd = lambda p: open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
s = rd('sound/direct_sound_data.inc')
for f in sorted(glob.glob(O + '/*.wav') + glob.glob(C + '/*.wav')):
    n = os.path.basename(f)[:-4]; shutil.copy(f, 'sound/direct_sound_samples/')
    if f'_{n}::' not in s: s = s.rstrip('\n') + f'\n\n\t.align 2\nDirectSoundWaveData_{n}::\n\t.incbin "sound/direct_sound_samples/{n}.bin"\n'
wr('sound/direct_sound_data.inc', s); s = rd('sound/keysplit_tables.inc')
for b in re.split(r'\n\n+', rd(O + '/keysplits_orch.inc').strip() + '\n\n' + rd(C + '/keysplits_champ.inc').strip()):
    if b.split(',')[0] + ',' not in s: s = s.rstrip('\n') + '\n\n' + b + '\n'
wr('sound/keysplit_tables.inc', s); s = rd('sound/voice_groups.inc')
for d, n in ((O, 'custom_orch'), (O, 'custom_remix'), (O, 'custom_boss'), (C, 'custom_champ')):
    shutil.copy(f'{d}/{n}.inc', 'sound/voicegroups/')
    if n + '.inc' not in s: s = s.rstrip('\n') + f'\n.include "sound/voicegroups/{n}.inc"\n'
wr('sound/voice_groups.inc', s); s = rd('sound/songs/midi/midi.cfg')
wr('sound/songs/midi/midi.cfg', re.sub(r'(mus_prev_\d+\.mid:.*-G_custom_)\w+', r'\1champ', s))
