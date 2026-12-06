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
static unsigned W,H; static uint32_t* buf; static struct mCore* core;
static void shot(const char* name){
  FILE* f=fopen(name,"wb"); png_structp p=png_create_write_struct(PNG_LIBPNG_VER_STRING,0,0,0);
  png_infop i=png_create_info_struct(p); png_init_io(p,f);
  png_set_IHDR(p,i,W,H,8,PNG_COLOR_TYPE_RGB,PNG_INTERLACE_NONE,PNG_COMPRESSION_TYPE_DEFAULT,PNG_FILTER_TYPE_DEFAULT);
  png_write_info(p,i); unsigned char* row=malloc(W*3);
  for(unsigned y=0;y<H;y++){ for(unsigned x=0;x<W;x++){ uint32_t c=buf[y*W+x]; row[3*x]=c&0xFF; row[3*x+1]=(c>>8)&0xFF; row[3*x+2]=(c>>16)&0xFF;} png_write_row(p,row);}
  png_write_end(p,0); png_destroy_write_struct(&p,&i); fclose(f); free(row);
}
#define NW 4
#define WL 400
static uint32_t waddr[NW]; static int nw=0; static unsigned char last[NW][WL];
static void checkwatch(void){
  for(int i=0;i<nw;i++){ unsigned char cur[WL]; int n=0;
    for(;n<WL-1;n++){ cur[n]=core->busRead8(core,waddr[i]+n); if(cur[n]==0xFF){n++;break;} }
    if(memcmp(cur,last[i],n)){ memset(last[i],0,WL); memcpy(last[i],cur,n); printf("T%d ",i); for(int k=0;k<n;k++) printf("%02x",cur[k]); printf("\n"); }
  }
}
int main(int argc,char**argv){
  mLogSetDefaultLogger(&L);
  core=mCoreFind(argv[1]); core->init(core); mCoreInitConfig(core,0);
  core->desiredVideoDimensions(core,&W,&H); buf=calloc(W*H,4); core->setVideoBuffer(core,(void*)buf,W);
  mCoreLoadFile(core,argv[1]); core->reset(core);
  char line[4096];
  while(fgets(line,sizeof line,stdin)){
    char c[32],a[2048]="",b[64]="",d[64]=""; int n=sscanf(line,"%31s %2047s %63s %63s",c,a,b,d); if(n<1) continue;
    if(!strcmp(c,"shot")) shot(a);
    else if(!strcmp(c,"save")){ struct VFile* vf=VFileOpen(a,O_CREAT|O_TRUNC|O_RDWR); mCoreSaveStateNamed(core,vf,SAVESTATE_ALL); vf->close(vf);}
    else if(!strcmp(c,"load")){ struct VFile* vf=VFileOpen(a,O_RDONLY); if(vf){mCoreLoadStateNamed(core,vf,SAVESTATE_ALL); vf->close(vf);} else printf("ERR noload\n");}
    else if(!strcmp(c,"watch")){ waddr[nw++]=strtoul(a,0,0); }
    else if(!strcmp(c,"r")){ uint32_t ad=strtoul(a,0,0); int len=atoi(b); for(int k=0;k<len;k++) printf("%02x",core->busRead8(core,ad+k)); printf("\n"); }
    else if(!strcmp(c,"w")){ uint32_t ad=strtoul(a,0,0); for(int k=0;b[2*k]&&b[2*k+1];k++){ unsigned v; sscanf(b+2*k,"%2x",&v); core->rawWrite8(core,ad+k,-1,v);} }
    else if(!strcmp(c,"k")){ int m=atoi(a), fr=atoi(b), per=n>3?atoi(d):0;
      for(int f=0;f<fr;f++){ core->setKeys(core,(per==0||(f%per)<2)?m:0); core->runFrame(core); checkwatch(); } }
    printf("OK\n"); fflush(stdout);
  }
  return 0;
}
