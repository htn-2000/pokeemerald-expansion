import re,subprocess,shutil,glob,os
K='/mnt/project-files/emerald-setup/music'; W=K+'/world-instruments'; V=K+'/rival-instruments'
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
# samples
names=[]
for f in sorted(glob.glob(W+'/*.wav')+glob.glob(V+'/*.wav')):
    shutil.copy(f,'sound/direct_sound_samples/'); names.append(os.path.basename(f)[:-4])
s=rd('sound/direct_sound_data.inc')
for n in names:
    if f'_{n}::' not in s: s=s.rstrip('\n')+f'\n\n\t.align 2\nDirectSoundWaveData_{n}::\n\t.incbin "sound/direct_sound_samples/{n}.bin"\n'
wr('sound/direct_sound_data.inc',s)
s=rd('sound/keysplit_tables.inc')
for n,body in (('oud','keysplit oud, 24\n\tsplit 0, 53\n\tsplit 1, 60\n\tsplit 2, 67\n\tsplit 3, 108\n'),('supersaw','keysplit supersaw, 24\n\tsplit 0, 68\n\tsplit 1, 108\n'),('rival_power','keysplit rival_power, 24\n\tsplit 0, 47\n\tsplit 1, 108\n')):
    if f'keysplit {n},' not in s: s=s.rstrip('\n')+'\n\n'+body
wr('sound/keysplit_tables.inc',s)
shutil.copy(W+'/custom_world.inc','sound/voicegroups/'); shutil.copy(V+'/custom_rival.inc','sound/voicegroups/')
s=rd('sound/voice_groups.inc')
for n in ('custom_world','custom_rival'):
    if n+'.inc' not in s: s=s.rstrip('\n')+f'\n.include "sound/voicegroups/{n}.inc"\n'
wr('sound/voice_groups.inc',s)
s=rd('src/m4a.c')
if 'gPrevSong' not in s:
    s=s.replace('void m4aSoundInit(void)','const volatile u16 gPrevSong[5] = {0xBEEF, 0x1234, 0xCAFE, 1, 8};\n\nvoid m4aSoundInit(void)').replace('(5 << SOUND_MODE_MAXCHN_SHIFT)','(gPrevSong[4] << SOUND_MODE_MAXCHN_SHIFT)')
    wr('src/m4a.c',s)
s=rd('src/main.c')
if 'gPrevSong' not in s:
    s=s.replace('    for (;;)','    {extern const volatile u16 gPrevSong[]; m4aSongNumStart(gPrevSong[3]); for (;;) VBlankIntrWait();}\n    for (;;)',1); wr('src/main.c',s)
for i in range(96):
    subprocess.run(['python3',K+'/add-song.py','--mid',K+'/songs/ariz_original/mus_ariz_original.mid','--name',f'mus_prev_{i:02d}','--voicegroup','custom_rival','--volume','100'],check=True,stdout=subprocess.DEVNULL)
