/* Yigin testi, 1. asama: kanallar oklarini atar, bos kalan asal yukseklikler yazilir. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  long Q=atol(argv[1]); int C=atoi(argv[2]);
  char *s=calloc(Q+1,1); for(long i=2;i*i<=Q;i++) if(!s[i]) for(long j=i*i;j<=Q;j+=i) s[j]=1;
  char *vur=calloc(C+1,1); long kanal=0;
  #pragma omp parallel for schedule(dynamic,4096) reduction(+:kanal)
  for(long q=3;q<=Q;q+=2){ if(s[q]) continue; kanal++;
    uint64_t r=1;
    for(int h=1;h<=C;h++){ r<<=1; if(r>=(uint64_t)q) r-=q;
      if(r==1){ if(h>1 && !s[h] && !(h<63 && (uint64_t)q==((1ULL<<h)-1))) vur[h]=1; break; } }
  }
  int asal=0,bos=0;
  for(int c=3;c<=C;c++){ if(s[c]) continue; asal++; if(!vur[c]){ bos++; printf("%d\n",c);} }
  fprintf(stderr,"kanal %ld, asal yukseklik %d, bos %d\n",kanal,asal,bos);
}
