/* Verify the permutation action supplied as a candidate for row 22.
   Independently evaluate every literal word on every point. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include "rows.h"
#define check(x) do {if(!(x)){fprintf(stderr,"failure on line %d: %s\n",__LINE__,#x);exit(1);}} while(0)
enum {N=8835156, D=12, CHUNK=32768};
static uint32_t *g[D];
static uint32_t block[CHUNK][D];
static void read_rows(const char *path) {
    uint32_t one=1;
    check(CHAR_BIT==8 && sizeof(uint32_t)==4 && *(unsigned char *)&one==1);
    FILE *f=fopen(path,"rb");
    check(f);
    for(int j=0;j<D;j++){g[j]=malloc((size_t)N*sizeof(uint32_t));check(g[j]);}
    for(int i=0;i<N;i+=CHUNK){
        int n=i+CHUNK<=N?CHUNK:N-i;
        check(fread(block,sizeof(block[0]),(size_t)n,f)==(size_t)n);
        for(int j=0;j<D;j++)for(int k=0;k<n;k++){
            uint32_t y=block[k][j];
            check(y<N);
            g[j][i+k]=y;
        }
    }
    check(fgetc(f)==EOF && !ferror(f));
    check(!fclose(f));
}
static int inverse(int j) {
    for(int i=0;i<N;i++) if(g[j^1][g[j][i]]!=(uint32_t)i)return 0;
    return 1;
}
static int word(const int *w) {
    int len=w[0];
    check(0<len && len<100);
    for(int i=1;i<=len;i++)check(w[i]>=0&&w[i]<D);
    uint32_t p[CHUNK];
    for(int s=0;s<N;s+=CHUNK){
        int n=s+CHUNK<=N?CHUNK:N-s;
        memcpy(p,g[w[1]]+s,(size_t)n*sizeof(uint32_t));
        for(int j=2;j<=len;j++){
            const uint32_t *l=g[w[j]];
            for(int i=0;i<n;i++)p[i]=l[p[i]];
        }
        for(int i=0;i<n;i++)if(p[i]!=(uint32_t)(s+i))return 0;
    }
    return 1;
}
static int orbit(int start,int end,unsigned char *seen,uint32_t *list) {
    memset(seen,0,N);
    int total=1;
    list[0]=(uint32_t)start;seen[start]=1;
    for(int i=0;i<total;i++){
        for(int j=0;j<end;j+=2){
            uint32_t y=g[j][list[i]];
            if(!seen[y]){
                seen[y]=1;
                list[total++]=y;
            }
        }
    }
    return total;
}
int main(int argc,char **argv) {
    check(argc==2);
    read_rows(argv[1]);
    for(int j=0;j<D;j++)check(inverse(j));
    for(int j=0;j<10;j++)check(!g[j][0]);
    unsigned char *seen=malloc(N);
    uint32_t *list=malloc((size_t)N*sizeof(uint32_t));
    check(seen&&list);
    check(orbit(0,D,seen,list)==N);
    printf("sides %d points %d transitive\n",D,N);
    for(int j=0;j<53;j++)check(word(row22[j]));
    puts("literal relators 53");
    int m=orbit(1,10,seen,list);
    int a=0,b=0;
    for(int i=0;i<N;i++){
        uint32_t j=g[0][g[0][g[0][g[0][i]]]];
        if(j==(uint32_t)i){a++;if(seen[i])b++;}
    }
    printf("fixed %d H-orbit %d fixed inside %d\n",a,m,b);
    check(a==2772);
    static const int false_word[]={4,0,0,0,0};
    check(!word(false_word));
    g[0][1]=g[0][0];
    check(!inverse(0));
    puts("negative checks 2");
    for(int j=0;j<D;j++)free(g[j]);
    free(seen);free(list);
    return 0;
}
