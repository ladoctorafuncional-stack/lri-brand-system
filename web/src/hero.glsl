// Hero LRI · Platino Glacial: burbujas de vidrio líquido que se funden sobre un horizonte planetario con atmósfera, órbita, polvo, burbujas y moléculas
precision highp float;
uniform vec2 r;uniform float t;uniform vec2 m;uniform float s;
float px;float asp;
const vec3 NOC=vec3(.043,.078,.114);
const vec3 ABI=vec3(.075,.125,.176);
const vec3 ACE=vec3(.243,.373,.478);
const vec3 NIE=vec3(.561,.663,.737);
const vec3 HIE=vec3(.847,.894,.925);
float hash(float n){return fract(sin(n*12.9898)*43758.5453);}
vec2 rot(vec2 v,float a){float c=cos(a),z=sin(a);return vec2(c*v.x-z*v.y,z*v.x+c*v.y);}
float seg(vec2 p,vec2 a,vec2 b){vec2 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h);}
float fillf(float d){return 1.-smoothstep(-px,px,d);}
vec2 mol(vec2 q,vec2 c,float sc,float a,float k){
  vec2 p=rot(q-c,-a)/sc;
  vec2 S=vec2(1.,.45+.55*abs(cos(t*.25+k*1.7)));
  float da=1e3,db=1e3;float ty=mod(k,3.);
  if(ty<.5){
    for(int i=0;i<6;i++){float th=float(i)*1.0472;vec2 v=vec2(cos(th),sin(th))*S;vec2 w=vec2(cos(th+1.0472),sin(th+1.0472))*S;
      da=min(da,length(p-v)-.22);db=min(db,seg(p,v,w));
      if(i==0||i==3){vec2 o=v*1.95;db=min(db,seg(p,v,o));da=min(da,length(p-o)-.28);}}
  }else if(ty<1.5){
    vec2 prev=vec2(-2.,-.31)*S;
    for(int i=0;i<5;i++){vec2 v=vec2(float(i)-2.,mod(float(i),2.)*.62-.31)*S;
      da=min(da,length(p-v)-(i==2?.32:.22));if(i>0)db=min(db,seg(p,prev,v));prev=v;}
    vec2 br=vec2(0.,1.25)*S;db=min(db,seg(p,vec2(0.,.31)*S,br));da=min(da,length(p-br)-.24);
  }else{
    da=length(p)-.36;
    for(int i=0;i<4;i++){float th=float(i)*1.5708+.4;vec2 v=vec2(cos(th),sin(th)*.8)*(i==1?.8:1.25)*S;
      db=min(db,seg(p,vec2(0.),v));da=min(da,length(p-v)-.2);}
  }
  return vec2(da,db)*sc;
}
vec3 scene(vec2 p){
  vec3 col=mix(ABI,NOC,smoothstep(-.15,.55,p.y));
  vec2 q1=vec2(-.32*asp+.08*sin(t*.07),.22+.06*cos(t*.09));
  vec2 q2=vec2(.36*asp+.07*cos(t*.06),.06+.08*sin(t*.08));
  col=mix(col,ACE*.8,(1.-smoothstep(0.,.95,length(p-q1)))*.32);
  col=mix(col,ACE*.65,(1.-smoothstep(0.,.8,length(p-q2)))*.28);

  float R=1.55;
  vec2 C=vec2(m.x*.015,-.25-R+s*.22);
  vec2 dv=p-C;float dist=length(dv);float d=dist-R;vec2 dir=dv/dist;
  float top=pow(max(dir.y,0.),4.);
  float br=.9+.1*sin(t*.45);
  float od=max(d,0.);
  float outside=step(0.,d);

  // polvo estelar
  for(int i=0;i<40;i++){
    float fi=float(i);
    vec2 c=vec2((hash(fi+.7)*2.-1.)*.5*asp,hash(fi+3.3)*.95-.3);
    c+=m*(.006+.01*hash(fi+2.));
    float tw=.45+.55*sin(t*(.8+hash(fi+5.)*2.)+fi*3.);
    float dd=length(p-c);
    col+=HIE*(1.-smoothstep(0.,px*1.3+.0012*hash(fi+9.),dd))*.6*tw*outside;
  }
  // moléculas de vidrio, discretas, a los lados
  for(int k=0;k<4;k++){
    float fk=float(k);
    float side=mod(fk,2.)*2.-1.;
    vec2 c=vec2(side*(.33+.1*hash(fk+1.))*asp,.05+.3*hash(fk+4.)-.06*fk);
    c+=vec2(.04*sin(t*.15+fk*2.),.035*cos(t*.12+fk))+m*(.02+.01*fk);
    float sc=.03+.022*hash(fk+9.7);
    vec2 dm=mol(p,c,sc,t*(.06+.04*hash(fk))*side+fk,fk);
    col=mix(col,mix(NIE,HIE,.4),fillf(dm.y-sc*.06)*.3*outside);
    float at=fillf(dm.x);
    vec3 ac=mix(NIE,HIE,.55)+(1.-smoothstep(0.,sc*.22,dm.x+sc*.12))*.25;
    col=mix(col,ac,at*.55*outside);
  }
  // burbujas que suben desde el horizonte
  for(int i=0;i<14;i++){
    float fi=float(i);
    float sp=.02+.035*hash(fi+1.3);
    float rad=.005+.024*pow(hash(fi+2.7),2.);
    float x=(hash(fi+4.1)*2.-1.)*.46*asp;
    float y=mod(hash(fi+6.3)*.9+t*sp,.9)-.3;
    vec2 c=vec2(x+.02*sin(t*.6+fi*1.9),y)+m*.01;
    float fade=smoothstep(-.3,-.18,y)*(1.-smoothstep(.35,.6,y));
    float dd=length(p-c)-rad;
    float ring=1.-smoothstep(0.,px*1.2+rad*.12,abs(dd));
    float f=fillf(dd);
    float h=1.-smoothstep(0.,rad*.4,length(p-c-vec2(-.34,.38)*rad));
    col=mix(col,HIE,(f*.06+ring*.45+h*f*.7)*fade*outside);
  }
  // órbita inclinada con satélite
  vec2 op=rot(p-vec2(0.,.02+s*.1),.11);
  float a=.46*asp*.92,b=.13;
  float e=(length(op/vec2(a,b))-1.)*b;
  float behind=step(0.,op.y);
  col+=HIE*(1.-smoothstep(0.,px*1.1,abs(e)))*(.16+.1*behind)*outside;
  float w=t*.22;
  vec2 dp=rot(vec2(a*cos(w),b*sin(w)),-.11)+vec2(0.,.02+s*.1);
  float ddp=length(p-dp);
  col+=HIE*(exp(-ddp*70.)*.55+(1.-smoothstep(0.,.0055,ddp)))*outside;

  // atmósfera
  col+=HIE*(exp(-od*16.)*.6+exp(-od*5.)*.24+exp(-od*1.7)*.09)*br*(.2+.8*top);
  // planeta: degradé interno
  if(d<px*2.){
    float dep=-d;
    vec3 inn=mix(HIE,NIE,smoothstep(0.,.012,dep));
    inn=mix(inn,ACE,smoothstep(.006,.09,dep));
    inn=mix(inn,ABI,smoothstep(.07,.42,dep));
    inn=mix(inn,NOC,smoothstep(.35,1.,dep));
    inn*=.5+.5*top;
    float band=.5+.5*sin(p.x*3.5+sin(p.y*8.+t*.1)*1.3+t*.04);
    inn+=ACE*band*.07*smoothstep(.03,.3,dep);
    col=mix(col,inn,fillf(d));
  }
  col+=HIE*exp(-abs(d)*650.)*(.3+.7*top)*.95;
  float ang=atan(dir.x,dir.y);
  float sh=exp(-pow((ang-.5*sin(t*.18))*4.,2.));
  col+=HIE*exp(-abs(d)*80.)*sh*.3;

  return col;
}
float smin(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float blobs(vec2 p){
  float a=length(p-vec2(.03*sin(t*.21),.7+.02*sin(t*.33)+s*.4))-.56;
  float b=length(p-vec2(.05*cos(t*.27),-.09+.15*sin(t*.32)-s*.15))-.19;
  float c=length(p-vec2(m.x*.42,-.02+m.y*.16+.02*sin(t*.9)))-.055;
  float e=length(p-vec2(-.38*asp+.03*sin(t*.4),.05+.06*cos(t*.3)))-.045;
  float d=smin(a,b,.2);d=smin(d,c,.15);return min(d,e);
}
void main(){
  vec2 uv=gl_FragCoord.xy/r;
  vec2 p=(gl_FragCoord.xy-.5*r)/r.y;
  px=1.4/r.y;asp=r.x/r.y;
  float dd=blobs(p);
  vec3 col;
  if(dd>px){ col=scene(p); }
  else{
    vec2 e=vec2(.002,0.);
    vec2 g=normalize(vec2(blobs(p+e.xy)-blobs(p-e.xy),blobs(p+e.yx)-blobs(p-e.yx))+1e-6);
    float q=clamp(-dd/.18,0.,1.);
    vec3 N=normalize(vec3(g*(1.-q)*1.15,sqrt(q*(2.-q))+.06));
    vec3 inner=scene(p-N.xy*.13+vec2(0.,.03));
    inner=inner*1.1+vec3(.025,.04,.06);
    float fr=pow(1.-N.z,2.4);
    float ang=atan(g.y,g.x);
    vec3 iri=mix(NIE,HIE,.5+.5*sin(ang*2.+t*.5));
    inner=mix(inner,iri,fr*.55);
    vec3 L=normalize(vec3(-.45,.7,.6));
    inner+=pow(max(dot(reflect(-L,N),vec3(0.,0.,1.)),0.),42.)*.6;
    col=dd<-px?inner:mix(scene(p),inner,1.-smoothstep(-px,px,dd));
  }
  col+=HIE*exp(-abs(dd)*320.)*.45;
  col*=1.-.22*smoothstep(.45,1.05,length((uv-.5)*vec2(1.,1.25)));
  col+=(hash(dot(gl_FragCoord.xy,vec2(1.,57.))+t)-.5)*.014;
  gl_FragColor=vec4(col,1.);
}
