#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/core/serialize.h>
#include <mgba-util/vfs.h>
#include <png.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void nolog(struct mLogger* l, int c, enum mLogLevel lv, const char* f, va_list a){}
static struct mLogger L = { .log = nolog };
static unsigned W,H; static uint32_t* buf;
static void shot(const char* name){
  FILE* f=fopen(name,"wb"); png_structp p=png_create_write_struct(PNG_LIBPNG_VER_STRING,0,0,0);
  png_infop i=png_create_info_struct(p); png_init_io(p,f);
  png_set_IHDR(p,i,W,H,8,PNG_COLOR_TYPE_RGB,PNG_INTERLACE_NONE,PNG_COMPRESSION_TYPE_DEFAULT,PNG_FILTER_TYPE_DEFAULT);
  png_write_info(p,i); unsigned char* row=malloc(W*3);
  for(unsigned y=0;y<H;y++){ for(unsigned x=0;x<W;x++){ uint32_t c=buf[y*W+x]; row[3*x]=c&0xFF; row[3*x+1]=(c>>8)&0xFF; row[3*x+2]=(c>>16)&0xFF;} png_write_row(p,row);}
  png_write_end(p,0); png_destroy_write_struct(&p,&i); fclose(f); free(row);
}
static int keymask(const char* s){
  const char* n[]={"A","B","SELECT","START","RIGHT","LEFT","UP","DOWN","R","L"}; int m=0;
  char tmp[128]; strncpy(tmp,s,127); tmp[127]=0;
  for(char* t=strtok(tmp,"+");t;t=strtok(0,"+")) for(int k=0;k<10;k++) if(!strcmp(t,n[k])) m|=1<<k;
  return m;
}
int main(int argc,char**argv){ // drive rom script [loadstate]
  mLogSetDefaultLogger(&L);
  struct mCore* core=mCoreFind(argv[1]); core->init(core); mCoreInitConfig(core,0);
  core->desiredVideoDimensions(core,&W,&H); buf=calloc(W*H,4); core->setVideoBuffer(core,(void*)buf,W);
  mCoreLoadFile(core,argv[1]); core->reset(core);
  if(argc>3){ struct VFile* vf=VFileOpen(argv[3],O_RDONLY); mCoreLoadStateNamed(core,vf,SAVESTATE_ALL); vf->close(vf);}
  FILE* sc=fopen(argv[2],"r"); char line[256];
  while(fgets(line,sizeof line,sc)){
    char a[128],b[128]; int n=sscanf(line,"%127s %127s",a,b); if(n<1||a[0]=='#') continue;
    if(!strcmp(a,"shot")) { shot(b); continue; }
    if(!strcmp(a,"save")) { struct VFile* vf=VFileOpen(b,O_CREAT|O_TRUNC|O_RDWR); mCoreSaveStateNamed(core,vf,SAVESTATE_ALL); vf->close(vf); continue;}
    int frames = n>1? atoi(b):1; int m = strcmp(a,"none")? keymask(a):0;
    for(int f=0;f<frames;f++){ core->setKeys(core,m); core->runFrame(core);} 
  }
  core->deinit(core); return 0;
}
