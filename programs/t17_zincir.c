/* T17 taramasi: [ALT, UST] icindeki asal p'ler, q = 11_(2p) = 2p + 1 asal mi.
   p = 3 (mod 4) ise q | 2^p - 1 (k = 1 dislisi sifirda). Zincir uzunluklari da sayilir. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static inline uint64_t mm(uint64_t a,uint64_t b,uint64_t m){return (uint64_t)((unsigned __int128)a*b%m);}
static uint64_t pw2(uint64_t e,uint64_t m){uint64_t r=1,b=2;while(e){if(e&1)r=mm(r,b,m);b=mm(b,b,m);e>>=1;}return r;}
static int mr(uint64_t n){ if(n<2) return 0; static const uint64_t A[]={2,3,5,7,11,13,17,19,23,29,31,37};
  for(int i=0;i<12;i++){ if(n%A[i]==0) return n==A[i]; }
  uint64_t d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  for(int i=0;i<12;i++){ uint64_t x=1,b=A[i],e=d; while(e){ if(e&1) x=mm(x,b,n); b=mm(b,b,n); e>>=1; }
    if(x==1||x==n-1) continue; int ok=0; for(int r=1;r<s;r++){ x=mm(x,x,n); if(x==n-1){ok=1;break;} } if(!ok) return 0; }
  return 1; }
int main(int argc,char**argv){
  uint64_t ALT=strtoull(argv[1],0,10), UST=strtoull(argv[2],0,10), N=2*UST+1;
  char *b=calloc(N+1,1); b[0]=b[1]=1;
  for(uint64_t i=2;i*i<=N;i++) if(!b[i]) for(uint64_t j=i*i;j<=N;j+=i) b[j]=1;
  long asal=0, q_asal=0, p3=0, p1=0, dogrulama_hata=0; long zin[16]={0}; uint64_t en_uzun_bas=0; int en_uzun=0;
  FILE *f=fopen("k1_elenen.txt","w");
  for(uint64_t p=ALT;p<=UST;p++){ if(b[p]) continue; asal++;
    uint64_t q=2*p+1; if(b[q]) continue; q_asal++;
    if(p%4==3){ p3++; fprintf(f,"%llu %llu\n",(unsigned long long)p,(unsigned long long)q); if(pw2(p,q)!=1) dogrulama_hata++; }
    else { p1++; if(pw2(p,q)!=q-1) dogrulama_hata++; }
    /* zincir basi mi: (p-1)/2 asal degilse ya da tek degilse */
    uint64_t on=(p-1)/2; int bas = !(p%2==1 && on>=2 && (p-1)%2==0 && !b[on]);
    if(bas){ int L=1; uint64_t x=p; while(mr(2*x+1)){ x=2*x+1; L++; } if(L<16) zin[L]++; if(L>en_uzun){en_uzun=L; en_uzun_bas=p;} }
  }
  fclose(f);
  printf("aralik %llu .. %llu\nasal p: %ld\n2p+1 de asal: %ld\n  p = 3 mod 4 (k = 1 dislisi sifirda, M_p bilesik): %ld\n  p = 1 mod 4 (2^p = -1 mod q, elenmez): %ld\ndogrulama hatasi: %ld\nzincir uzunluklari (bu araliktan baslayan, 2 ve ustu):",
    (unsigned long long)ALT,(unsigned long long)UST,asal,q_asal,p3,p1,dogrulama_hata);
  for(int L=2;L<16;L++) if(zin[L]) printf(" %d:%ld",L,zin[L]);
  printf("\nen uzun zincir: %d uye, basi %llu\n",en_uzun,(unsigned long long)en_uzun_bas);
}
