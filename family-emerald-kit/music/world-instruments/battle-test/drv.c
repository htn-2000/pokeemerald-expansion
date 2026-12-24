#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/core/serialize.h>
#include <mgba-util/vfs.h>
#include <png.h>
#include <mgba/core/blip_buf.h>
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
static FILE* wav; static long wtot;
static void w32(FILE*f,unsigned v){fwrite(&v,4,1,f);} static void w16(FILE*f,unsigned short v){fwrite(&v,2,1,f);}
static void audio(void){ short tmp[8192]; struct blip_t*l=core->getAudioChannel(core,0),*r=core->getAudioChannel(core,1); int n=blip_samples_avail(l); if(n>4096)n=4096; blip_read_samples(l,tmp,n,1); blip_read_samples(r,tmp+1,n,1); if(wav){fwrite(tmp,4,n,wav); wtot+=n;} }
/* sound statistics, sampled every frame */
static uint32_t SI,BGM; static int son; struct C{int on,gate,key,trk;}; static struct C pv[12]; static long cgbse,nf,occ[13],cutbgm,cutother,cutbytrk[10],fullf,bgmon;
static int who(uint32_t t){ return t>=BGM&&t<BGM+10*0x50 ? (int)((t-BGM)/0x50) : t?100:-1; }
static void stat(void){ if(!son) return; nf++; int n=0;
  for(int i=0;i<12;i++){ uint32_t a=SI+0x50+i*0x40; int st=core->busRead8(core,a); struct C c={ (st&0xC7)?((st&0x40)?2:1):0, core->busRead8(core,a+0x10), core->busRead8(core,a+0x11), who(core->busRead32(core,a+0x2C)) };
    if(c.on) n++; struct C p=pv[i];
    if(p.on==1&&p.trk>=0&&p.trk<10&&p.gate>4&&c.on&&(c.trk!=p.trk)){ if(c.trk<10) cutbgm++; else cutother++; cutbytrk[p.trk]++; }
    pv[i]=c; }
  occ[n]++; uint32_t cg=core->busRead32(core,SI+0x1C); int any=0; for(int i=0;i<4;i++){ int st=core->busRead8(core,cg+i*0x40); if((st&0xC7)&&who(core->busRead32(core,cg+i*0x40+0x2C))==100) any=1; } cgbse+=any; }
int main(int argc,char**argv){
  mLogSetDefaultLogger(&L);
  core=mCoreFind(argv[1]); core->init(core); mCoreInitConfig(core,0);
  core->desiredVideoDimensions(core,&W,&H); buf=calloc(W*H,4); core->setVideoBuffer(core,(void*)buf,W);
  mCoreLoadFile(core,argv[1]); core->setAudioBufferSize(core,2048); core->reset(core); blip_set_rates(core->getAudioChannel(core,0),core->frequency(core),32768); blip_set_rates(core->getAudioChannel(core,1),core->frequency(core),32768);
  char line[4096];
  while(fgets(line,sizeof line,stdin)){
    char c[32],a[2048]="",b[64]="",d[64]=""; int n=sscanf(line,"%31s %2047s %63s %63s",c,a,b,d); if(n<1) continue;
    if(!strcmp(c,"shot")) shot(a);
    else if(!strcmp(c,"save")){ struct VFile* vf=VFileOpen(a,O_CREAT|O_TRUNC|O_RDWR); mCoreSaveStateNamed(core,vf,SAVESTATE_ALL); vf->close(vf);}
    else if(!strcmp(c,"load")){ struct VFile* vf=VFileOpen(a,O_RDONLY); if(vf){mCoreLoadStateNamed(core,vf,SAVESTATE_ALL); vf->close(vf);} else printf("ERR noload\n");}
    else if(!strcmp(c,"stat")){ SI=strtoul(a,0,0); BGM=strtoul(b,0,0); son=1; cgbse=nf=cutbgm=cutother=0; memset(occ,0,sizeof occ); memset(cutbytrk,0,sizeof cutbytrk); memset(pv,0,sizeof pv); }
    else if(!strcmp(c,"statp")){ printf("frames %ld cgbse %ld cutbgm %ld cutother %ld occ",nf,cgbse,cutbgm,cutother); for(int i=0;i<13;i++) printf(" %ld",occ[i]); printf(" bytrack"); for(int i=0;i<10;i++) printf(" %ld",cutbytrk[i]); printf("\n"); }
    else if(!strcmp(c,"wav")){ wav=fopen(a,"wb"); wtot=0; fwrite("RIFF\0\0\0\0WAVEfmt ",1,16,wav); w32(wav,16);w16(wav,1);w16(wav,2);w32(wav,32768);w32(wav,131072);w16(wav,4);w16(wav,16);fwrite("data\0\0\0\0",1,8,wav); }
    else if(!strcmp(c,"wavend")){ fseek(wav,4,SEEK_SET); w32(wav,36+wtot*4); fseek(wav,40,SEEK_SET); w32(wav,wtot*4); fclose(wav); wav=0; }
    else if(!strcmp(c,"watch")){ waddr[nw++]=strtoul(a,0,0); }
    else if(!strcmp(c,"r")){ uint32_t ad=strtoul(a,0,0); int len=atoi(b); for(int k=0;k<len;k++) printf("%02x",core->busRead8(core,ad+k)); printf("\n"); }
    else if(!strcmp(c,"w")){ uint32_t ad=strtoul(a,0,0); for(int k=0;b[2*k]&&b[2*k+1];k++){ unsigned v; sscanf(b+2*k,"%2x",&v); core->rawWrite8(core,ad+k,-1,v);} }
    else if(!strcmp(c,"k")){ int m=atoi(a), fr=atoi(b), per=n>3?atoi(d):0;
      for(int f=0;f<fr;f++){ core->setKeys(core,(per==0||(f%per)<2)?m:0); core->runFrame(core); audio(); stat(); checkwatch(); } }
    printf("OK\n"); fflush(stdout);
  }
  return 0;
}
