// record ROM SECONDS OUT.wav [press_start_after_frames] : run headless and save the audio
#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/core/blip_buf.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void nolog(struct mLogger* l, int c, enum mLogLevel lv, const char* f, va_list a){}
static struct mLogger L = { .log = nolog };
static void w32(FILE*f,unsigned v){fwrite(&v,4,1,f);} static void w16(FILE*f,unsigned short v){fwrite(&v,2,1,f);}
int main(int argc,char**argv){
  mLogSetDefaultLogger(&L);
  struct mCore* core=mCoreFind(argv[1]); core->init(core); mCoreInitConfig(core,0);
  unsigned W,H; core->desiredVideoDimensions(core,&W,&H); uint32_t* vb=calloc(W*H,4); core->setVideoBuffer(core,(void*)vb,W);
  core->setAudioBufferSize(core,2048);
  mCoreLoadFile(core,argv[1]); core->reset(core);
  const int RATE=32768; blip_set_rates(core->getAudioChannel(core,0),core->frequency(core),RATE);
  blip_set_rates(core->getAudioChannel(core,1),core->frequency(core),RATE);
  int frames=atoi(argv[2])*60; FILE* f=fopen(argv[3],"wb"); fwrite("RIFF\0\0\0\0WAVEfmt ",1,16,f);
  w32(f,16);w16(f,1);w16(f,2);w32(f,RATE);w32(f,RATE*4);w16(f,4);w16(f,16);fwrite("data\0\0\0\0",1,8,f);
  short tmp[4096*2]; long total=0;
  for(int i=0;i<frames;i++){ core->setKeys(core,0); core->runFrame(core);
    struct blip_t* l=core->getAudioChannel(core,0); struct blip_t* r=core->getAudioChannel(core,1);
    int n=blip_samples_avail(l); if(n>4096)n=4096;
    blip_read_samples(l,tmp,n,1); blip_read_samples(r,tmp+1,n,1); fwrite(tmp,4,n,f); total+=n; }
  fseek(f,4,SEEK_SET); w32(f,36+total*4); fseek(f,40,SEEK_SET); w32(f,total*4); fclose(f);
  core->deinit(core); return 0;
}
