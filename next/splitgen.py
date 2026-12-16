"""Install dyadic chord ranges in the degree-colored verifier.
Proposal masks need only guide. Exact child domains are always complementary
runs of the integer Bernstein table, in units of four panels."""
from pathlib import Path
src=Path('pathcolor.cpp').read_text()
s=src[:src.index('int main(')]
s=s.replace(' Choice colors;', ''' Choice colors;
 int l[256]={}, u[256]={};
 float low[256],upper[256];
 void interval(int p,int left,int right){
    assert(p>=0&&p<num&&left>=0&&right<=8&&left<right);
    l[p]=left;u[p]=right;
    int id=pairs[p].id;
    float start[]={-1,2*.3122*.3122-1,4*.3122*.3122/1.808-1,6*.3122*.3122/2.616-1,8*.3122*.3122/3.424-1,.3122,-1,-1,-1,-1,-.8051};
    float end[]={.105,.460,.530,.530,.530,.808,0,-.259,-.690,-.950,.460};
    float a=sqrtf(2-2*end[id]),b=sqrtf(2-2*start[id]);
    float x=(b-a)/8;
    low[p]=1-.5f*powf(a+right*x,2)-.00001f;upper[p]=1-.5f*powf(a+left*x,2)+.00001f;
 }
''')
s=s.replace('  if(n==N)return;', '''  assert(n==N&&num==253&&primary.size()==253);
  for(int p=0;p<num;p++)interval(p,0,8);
  if(n==N)return;''')
s=s.replace('int row=0;\n       for(auto& w:tab.rows[id]){','''int row=7*l[p];
       for(int a=row;a<7*u[p];a++){
           auto& w=tab.rows[id][a];''')
s=s.replace('   if(bound<best){','''   if(bound<best){''')
s=s.replace('      v16 r[K],Y[MAXG],best0=vec(-1e10f);','''      v16 r[K],Y[MAXG],best0=vec(-1e10f);
      alignas(64) float lo[16]={},hi[16]={};
      bool any=false;
      for(int i=0;i<min(16,count-base);i++){
          any|=dom.l[offset+i]!=0||dom.u[offset+i]!=8;lo[i]=dom.low[offset+i];hi[i]=dom.upper[offset+i];
      }''')
s=s.replace('         Y[j]=a;best0=', '''         if(any){
             auto t=vec(.5f*T[j][1]);
             auto drop=_mm512_cmp_ps_mask(t,_mm512_load_ps(lo),_CMP_LT_OQ)|_mm512_cmp_ps_mask(t,_mm512_load_ps(hi),_CMP_GT_OQ);
             a=_mm512_mask_mov_ps(a,drop,vec(-5.f));
         }
         Y[j]=a;best0=''')
Path('split.h').write_text(s)
