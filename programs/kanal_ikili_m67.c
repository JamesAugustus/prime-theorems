#include <stdio.h>
#include <stdint.h>
#include <time.h>
/* mod 3: r <- 2r (mod q), r0=1, c adim, kapi r==1
   mod 2 a=2 d=1: r <- 2r+1 (mod q), r0=0, c adim, kapi r==0 (Resolver, N = 11..1 ikili) */
int main(){
  const int c=67; struct timespec t0,t1;
  for(int mode=0;mode<2;mode++){
    clock_gettime(CLOCK_MONOTONIC,&t0); uint64_t kanal=0,bul=0;
    for(uint64_t k=1;;k++){
      if(k%4!=0 && k%4!=(uint64_t)((-c)&3)) continue;
      uint64_t q=2*k*c+1; kanal++;
      uint64_t r = mode==0 ? 1 : 0;
      for(int i=0;i<c;i++){ r = mode==0 ? r+r : r+r+1; if(r>=q) r-=q; if(r>=q) r-=q; }
      if((mode==0 && r==1) || (mode==1 && r==0)){ bul=q; break; }
    }
    clock_gettime(CLOCK_MONOTONIC,&t1);
    printf("%s: q=%llu, %llu. kanal, %.3f s\n", mode==0?"a=2 d=0, kapi r=1":"a=2 d=1, kapi r=0",
      (unsigned long long)bul,(unsigned long long)kanal,(t1.tv_sec-t0.tv_sec)+(t1.tv_nsec-t0.tv_nsec)/1e9);
  }
}
