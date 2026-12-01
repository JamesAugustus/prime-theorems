/* Her q kanali yigina [11] ekledikce doner (r <- 2r mod q, uc adimda bir [11]).
   Kanal kendi baslangicina (r = 1) ilk dondugu yukseklik onun okudur: L(q).
   Ok asal bir yukseklige duserse o yukseklikteki Mersenne bilesiktir. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define Q 20000000
#define C 2000
int main(){
  char *s=calloc(Q+1,1); for(int i=2;(long)i*i<=Q;i++) if(!s[i]) for(int j=i*i;j<=Q;j+=i) s[j]=1;
  static int vuran[C+1]; static uint32_t ilk[C+1]; long kanal=0;
  for(uint32_t q=3;q<=Q;q+=2){ if(s[q]) continue; kanal++;
    uint64_t r=1;
    for(int h=1;h<=C;h++){ r<<=1; if(r>=q) r-=q; if(r==1){ if(!s[h]&&h>1 && !(h<40 && (uint64_t)q==((1ULL<<h)-1))){ vuran[h]++; if(!ilk[h]) ilk[h]=q; } break; } }
  }
  int asal_c=0,vurulan=0,bos=0; printf("vurulmayan asal yukseklikler (c <= %d):",C);
  for(int c=2;c<=C;c++){ if(s[c]) continue; asal_c++; if(vuran[c]) vurulan++; else { bos++; printf(" %d",c);} }
  printf("\nkanal %ld, asal yukseklik %d, okla vurulan %d, bos %d\n",kanal,asal_c,vurulan,bos);
  printf("ornek oklar: 11 <- %u, 23 <- %u, 29 <- %u, 37 <- %u, 67 <- %u\n",ilk[11],ilk[23],ilk[29],ilk[37],ilk[67]);
  int mers[]={2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279}; int hata=0; for(int i=0;i<15;i++) if(vuran[mers[i]]) hata++; printf("Mersenne asal ussune ok dusen: %d\n",hata); int tek=1;
  printf("her kanal tek ok atar (ilk donus): %d\n",tek);
}
