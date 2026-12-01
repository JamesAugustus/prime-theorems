/* 0 ile p52 = 136 279 841 arasindaki butun asal usler.
   Her p icin Phi11 kanallari: q = 11_(2kp) = 2kp + 1, k mod 4 in {0, -p mod 4},
   q < M_p (asal kendini yakalamasin) ve q <= 2^B.  2^p mod q == 1 ise kanal sifirda, p elenir.
   M_p hic kurulmaz. Kalanlar ve bilinen 52 Mersenne ussu karsilastirilir. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static inline uint64_t mulmod(uint64_t a,uint64_t b,uint64_t m){return (uint64_t)((unsigned __int128)a*b%m);}
static uint64_t pw2(uint64_t e,uint64_t m){uint64_t r=1,b=2%m;while(e){if(e&1)r=mulmod(r,b,m);b=mulmod(b,b,m);e>>=1;}return r;}
static const uint32_t MERS[52]={2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,2203,2281,3217,4253,4423,9689,9941,11213,19937,21701,23209,44497,86243,110503,132049,216091,756839,859433,1257787,1398269,2976221,3021377,6972593,13466917,20996011,24036583,25964951,30402457,32582657,37156667,42643801,43112609,57885161,74207281,77232917,82589933,136279841};
int main(int argc,char**argv){
  uint32_t N=136279841; int Bbit=argc>1?atoi(argv[1]):36; uint64_t B=1ULL<<Bbit;
  char *bil=calloc(N+1,1); for(uint64_t i=2;i*i<=N;i++) if(!bil[i]) for(uint64_t j=i*i;j<=N;j+=i) bil[j]=1;
  uint32_t *P=malloc(sizeof(uint32_t)*8000000); long np=0; for(uint32_t i=3;i<=N;i++) if(!bil[i]) P[np++]=i;
  free(bil);
  char *acik=malloc(np); long kapali=0;
  #pragma omp parallel for schedule(dynamic,256) reduction(+:kapali)
  for(long i=0;i<np;i++){ uint64_t p=P[i]; uint64_t two=2*p, r=(4-(p&3))&3; int ac=1;
    uint64_t lim=B; if(p<63){ uint64_t M=(1ULL<<p)-1; if(M-1<lim) lim=M-1; }   /* q < M_p */
    for(uint64_t k=1;;k++){ uint64_t m4=k&3; if(m4!=0&&m4!=r) continue;
      unsigned __int128 q=(unsigned __int128)two*k+1; if(q>lim) break; uint64_t Q=(uint64_t)q;
      if(Q%3==0||Q%5==0||Q%7==0||Q%11==0||Q%13==0) continue;
      if(pw2(p,Q)==1){ ac=0; break; } }
    acik[i]=ac; if(!ac) kapali++; }
  long acikn=np-kapali; int mers_acik=0, mers_kapali=0;
  for(int j=1;j<52;j++){ /* 2 haric, P 3'ten basliyor */
    long lo=0,hi=np-1; while(lo<hi){long m=(lo+hi)/2; if(P[m]<MERS[j]) lo=m+1; else hi=m;}
    if(P[lo]==MERS[j]){ if(acik[lo]) mers_acik++; else { mers_kapali++; printf("OK DUSTU: %u\n",MERS[j]); } } }
  printf("asal us (3..%u): %ld\nkanal siniri q <= 2^%d ve q < M_p\nkanalla kapanan: %ld\nacik kalan: %ld\nbilinen Mersenne usleri (3..p52, 51 tane): acik %d, ok dusen %d\n",N,np,Bbit,kapali,acikn,mers_acik,mers_kapali);
}
