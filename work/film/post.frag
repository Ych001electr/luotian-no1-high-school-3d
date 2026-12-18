#version 430
#include common
uniform sampler2D colorTex;
uniform vec2 sunUV;
uniform float aspect;
in vec2 uv;
out vec4 frag;
vec3 sampleFilm(vec2 xy){return texture(colorTex,xy).rgb;}
float hash12(vec2 x){
 vec3 q=fract(x.xyx*vec3(.1031,.1030,.0973));
 q+=dot(q,q.yzx+33.33);
 return fract((q.x+q.y)*q.z);
}
float shower(vec2 coord,float seed,float speed,float size){
 vec2 st=coord*vec2(aspect,1.);
 st.x+=.16*coord.y;
 st.y+=secs*speed;
 st.x+=seed;
 vec2 cells=st*vec2(234.,8.9)*size;
 vec2 id=floor(cells);
 float random=hash12(id);
 vec2 q=fract(cells)-.5;
 q.x-=(fract(random*126.38)-.5)*.81;
 q.y-=(fract(random*77.31)-.5)*.66;
 return smoothstep(.83,1.,random)*(1.-smoothstep(0.,.18,abs(q.x)))*(1.-smoothstep(0.,.21,abs(q.y)));
}
vec3 tonemap(vec3 x){
 x=max(x,vec3(.0));
 x=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14);
 return pow(clamp(x,0.,1.),vec3(.4545));
}
void main(){
 vec4 px=texture(colorTex,uv);
 float dist=px.a;
 vec3 color=px.rgb;
 vec2 delta=(uv-sunUV)*vec2(aspect,1.);
 float dSun=length(delta);
 if(dist<205.){
  float ao=0.;
  float dry=clamp(45./(dist+1.),.45,2.35);
  for(int i=0;i<12;i++){
   float f=float(i);
   vec2 d=vec2(cos(f*2.4),sin(f*2.4))*(1.85+f*.94)*dry/screen;
   float a=texture(colorTex,uv+d).a;
   float b=texture(colorTex,uv-d).a;
   float z=(dist-min(a,b));
   float r=dist*length(d)*1.1;
   float cavity=smoothstep(.13,.88,(dist*2.-a-b)/(.031+r));
   ao+=max(.2,cavity)*smoothstep(.04,.78,z/(r+.02))*(1.-smoothstep(.1,.83,z));
  }
  color*=1.-.57*ao/12.;
 }
 if(rain>.0){
  float drops=shower(uv,0.,.87,1.55)+shower(uv,12.03,1.17,1.)+shower(uv,32.1,1.43,.73)+shower(uv,9.21,.65,2.14);
  color=mix(color,vec3(.87,.906,1.),rain*min(.46,.33*drops)*smoothstep(0.,3.,dist));
 }
 // True 28-step screen-space volumetric sun shafts (god-rays) streaming past buildings, trees & Tashan!
 if(sunUV.x>-.35&&sunUV.x<1.35&&sunUV.y>-.35&&sunUV.y<1.35&&storm<.90){
  vec2 rayStep=(sunUV-uv)/28.;
  float dither=grain(gl_FragCoord.xy);
  vec2 sampleP=uv+rayStep*dither;
  float decay=1.0,shafts=0.0;
  for(int i=0;i<28;i++){
   sampleP+=rayStep;
   if(sampleP.x>0.&&sampleP.x<1.&&sampleP.y>0.&&sampleP.y<1.){
    float skyMask=smoothstep(1400.,2500.,texture(colorTex,sampleP).a);
    shafts+=skyMask*decay;
   }
   decay*=.935;
  }
  shafts/=28.;
  float radial=exp(-2.6*dSun);
  vec3 shaftCol=mix(vec3(1.0,.91,.72),vec3(1.22,.56,.19),dusk);
  color+=shaftCol*shafts*radial*(.14+.28*dusk)*(1.-storm)*smoothstep(.55,.95,build);
 }
 if(dSun<.68&&sunUV.x>0.&&sunUV.y>0.&&sunUV.x<1.&&sunUV.y<1.){
  float visible=0.;
  for(int i=0;i<18;i++){
   float f=float(i);
   vec2 ofs=vec2(cos(f*2.4)/aspect,sin(f*2.4))*(.004+.00082*f);
   visible+=smoothstep(1650.,2600.,texture(colorTex,sunUV+ofs).a);
  }
  color+=vec3(1.,.61,.22)*(visible/18.)*exp(-8.*dSun)*(.195+.21*dusk)*(1.-storm);
 }
 // Dual-ring cinema bloom (tight glow + wide golden atmospheric halo)
 vec3 bloom=vec3(0.);
 for(int j=0;j<16;j++){
  float phi=float(j)*2.39996323;
  vec2 o1=vec2(cos(phi),sin(phi))*(float(j)+1.)*1.9/screen;
  vec2 o2=vec2(cos(phi),sin(phi))*(float(j)+1.)*5.2/screen;
  bloom+=max(sampleFilm(uv+o1)-.88,vec3(.0))*.68;
  bloom+=max(sampleFilm(uv+o2)-.94,vec3(.0))*.32;
 }
 color+=bloom*.014;
 float rad=dot(uv-.5,uv-.5);
 color*=1.-.39*rad;
 color=tonemap(color*(.80+.06*dusk));
 float y=dot(color,vec3(.2126,.7152,.0722));
 color=mix(vec3(y),color,1.098);
 color+=vec3(.005,.012,.022)*(1.-smoothstep(.02,.42,y));
 color+=vec3((grain(gl_FragCoord.xy)-.5)/255.);
 frag=vec4(color,1.);
}
