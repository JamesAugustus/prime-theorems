#include <stdio.h>
#include <stdint.h>
#include <time.h>
int main(){
  const int c=67, h=1, m=22; struct timespec t0,t1;
  clock_gettime(CLOCK_MONOTONIC,&t0); uint64_t kanal=0,bul=0;
  for(uint64_t k=1;;k++){
    if(k%4!=0 && k%4!=(uint64_t)((-c)&3)) continue;
    uint64_t q=2*k*c+1; kanal++;
    unsigned __int128 r=(1u<<h)-1;
    for(int i=0;i<m;i++){ r=8*r+7; while(r>=q) r-=q; }   /* yalniz toplama ve geri alma */
    if(r==0){ bul=q; break; }
  }
  clock_gettime(CLOCK_MONOTONIC,&t1);
  printf("sekizlik akis: q=%llu, %llu. kanal, %d adim/kanal, %.3f s\n",(unsigned long long)bul,(unsigned long long)kanal,m,(t1.tv_sec-t0.tv_sec)+(t1.tv_nsec-t0.tv_nsec)/1e9);
}
