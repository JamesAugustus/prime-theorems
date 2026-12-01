/* p52'den sonra: [ALT, UST] arasindaki butun asal usler, Phi11 kanallari.
   Asal olup kanallarin HICBIRINE yakalanmayan (kurala gore kapanmayan) usleri yazar.
   q = 11_(2kp) = 2kp + 1, k mod 4 in {0, -p mod 4}, q <= 2^B. M_p kurulmaz. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static inline uint64_t mulmod(uint64_t a,uint64_t b,uint64_t m){return (uint64_t)((unsigned __int128)a*b%m);}
static uint64_t pw2(uint64_t e,uint64_t m){uint64_t r=1,b=2%m;while(e){if(e&1)r=mulmod(r,b,m);b=mulmod(b,b,m);e>>=1;}return r;}
int main(int argc,char**argv){
  uint64_t ALT=strtoull(argv[1],0,10), UST=strtoull(argv[2],0,10); int Bbit=atoi(argv[3]); uint64_t B=1ULL<<Bbit;
  uint64_t n=UST-ALT+1, kok=(uint64_t)sqrt((double)UST)+1;
  char *kb=calloc(kok+1,1); for(uint64_t i=2;i*i<=kok;i++) if(!kb[i]) for(uint64_t j=i*i;j<=kok;j+=i) kb[j]=1;
  char *b=calloc(n,1);
  for(uint64_t d=2; d<=kok; d++) if(!kb[d]){ uint64_t s=((ALT+d-1)/d)*d; if(s<d*d) s=d*d; for(uint64_t j=s;j<=UST;j+=d) b[j-ALT]=1; }
  uint32_t *P=malloc(sizeof(uint32_t)*n/8+1024); long np=0; for(uint64_t i=0;i<n;i++) if(!b[i] && ALT+i>2) P[np++]=(uint32_t)(ALT+i);
  free(b);
  char *acik=malloc(np); uint64_t *dis=calloc(np,8); long ka=0;
  #pragma omp parallel for schedule(dynamic,256) reduction(+:ka)
  for(long i=0;i<np;i++){ uint64_t p=P[i], two=2*p, r=(4-(p&3))&3; int ac=1;
    for(uint64_t k=1;;k++){ uint64_t m4=k&3; if(m4!=0&&m4!=r) continue;
      unsigned __int128 q=(unsigned __int128)two*k+1; if(q>B) break; uint64_t Q=(uint64_t)q;
      if(Q%3==0||Q%5==0||Q%7==0||Q%11==0||Q%13==0) continue;
      if(pw2(p,Q)==1){ ac=0; dis[i]=Q; break; } }
    acik[i]=ac; if(!ac) ka++; }
  FILE *f=fopen("acik_usler.txt","w"); long ilk=-1;
  for(long i=0;i<np;i++) if(acik[i]){ fprintf(f,"%u\n",P[i]); if(ilk<0) ilk=i; }
  fclose(f); FILE *g=fopen("uyan_usler_ve_disli.txt","w"); for(long i=0;i<np;i++) if(!acik[i]) fprintf(g,"%u %llu\n",P[i],(unsigned long long)dis[i]); fclose(g);
  fprintf(stderr,"aralik %llu .. %llu, asal us %ld, kanalla kapanan %ld, acik %ld, ilk acik %u\n",
    (unsigned long long)ALT,(unsigned long long)UST,np,ka,np-ka,ilk>=0?P[ilk]:0);
}
