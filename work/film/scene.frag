#version 430
#include common
in vec3 world,rgb,bar;
in float order;
in vec4 lightPos;
uniform int kind;
uniform int reflection;
uniform float plane;
uniform float clearAir;
uniform sampler2DShadow sunMap;
uniform sampler2D mirrorTex;
layout(location=0) out vec4 pixel;
// 16-tap rotated Vogel-disk soft PCF shadows for smooth area-light penumbras
float shadow(vec3 n,float c){
 vec3 z=lightPos.xyz/lightPos.w*.5+.5;
 if(min(min(z.x,z.y),min(1.-z.x,1.-z.y))<.001||z.z<0.||z.z>1.)return 1.;
 z.z-=.000048+.000095*sqrt(sat(1.-c*c))/(abs(c)+.08);
 float texel=1./float(textureSize(sunMap,0).x);
 float radius=mix(1.75,3.4,dusk)*texel;
 float ang0=grain(gl_FragCoord.xy)*6.2831853;
 float sh=0.;
 for(int i=0;i<16;i++){
  float r=sqrt((float(i)+.5)/16.)*radius;
  float th=float(i)*2.39996323+ang0;
  sh+=texture(sunMap,z+vec3(vec2(cos(th),sin(th))*r,0));
 }
 return sh/16.;
}
void main(){
 vec3 N=normalize(cross(dFdx(world),dFdy(world)));
 vec3 V=eye-world;
 float dist=length(V);
 V/=max(.0001,dist);
 if(dot(N,V)<0.)N=-N;
 vec3 dv=fwidth(bar);
 float outline=1.-min(1.,min(min(smoothstep(0.,dv.x*.99+.00001,bar.x),smoothstep(0.,dv.y*.99+.00001,bar.y)),smoothstep(0.,dv.z*.99+.00001,bar.z)));
 if(reflection==1&&world.z<plane+.02)discard;
 float lead=(build-order);
 gl_FragDepth=log2(1.+1./gl_FragCoord.w)/log2(3001.);
 if(kind>0 && lead<-.13)discard;
 float direct=max(0.,dot(N,sun));
 float up=max(0.,N.z);
 vec3 base=rgb;
 bool leaf=(kind==3 || kind==5)&&base.g>base.r*1.03;
 bool glass=(base.b>base.r*1.45&&base.g>base.r*1.36&&base.r<.28&&abs(N.z)<.46&&kind!=2);
 bool water=(kind==4&&abs(world.z-1.551)<.0012&&world.x<106.18&&world.y<61.51);
 float s=shadow(N,dot(N,sun));
 float cShad=cloudShadow(world,sun);
 float sEff=s*cShad;
 if(leaf){direct=max(direct,-dot(N,sun)*.54);base*=vec3(1.22,1.05,.91);}
 vec3 light=mix(vec3(1.16,.96,.77),vec3(1.62,.69,.22),dusk)*(1.-storm*.974);
 vec3 sky=mix(vec3(.482,.597,.765),vec3(.505,.31,.29),dusk);
 sky=mix(sky,vec3(.40,.482,.56),storm);
 float hemi=.50+N.z*.28;
 if(leaf)hemi=.66+.16*N.z;
 vec2 uv=world.xy*.168;
 if(abs(N.z)<.5)uv=vec2(abs(N.x)>.65?world.y:world.x,world.z)*.18;
 float textureValue=(noise2(uv*.29)-.50)*.13+(noise2(uv*.005)-.5)*.133;
 if(kind==2||up>.9){
  textureValue*=1.52;
  float coarse=noise2(uv*.015);
  if(kind==2&&base.g>base.r*1.6)textureValue+=.046*sin(3.6*world.y)+.2*(coarse-.5);
 }
 if(kind==0&&dist>350.)textureValue+=.27*(noise2(world.xy*.0005)-.5);
 base*=1.+textureValue;
 // Multi-bounce fake GI: sky vault + warm sunlit ground bounce on vertical facades & undersides
 vec3 bounceCol=mix(vec3(.26,.28,.24),vec3(.48,.24,.14),dusk)*(1.-storm*.72)*(.62+.38*cShad);
 float bounceW=(1.-abs(N.z))*smoothstep(28.,-.5,world.z)*.34+max(0.,-N.z)*.42;
 vec3 C=base*(mix(sky,vec3(.425,.352,.292),.19*(1.-up))*hemi+bounceCol*bounceW+light*direct*sEff);
 // Backlit foliage subsurface translucency (emerald-gold glow through sunlit canopies!)
 if(leaf){
  float back=pow(max(0.,dot(-V,sun)),3.0)*(.30+.70*sEff);
  C+=base*light*back*mix(vec3(.85,.92,.42),vec3(1.22,.82,.35),dusk)*.52;
 }
 if(abs(N.z)<.3&&kind!=3)C+=vec3(.045,.038,.031)*base;
 // Warm glowing streetlamps (strictly matching warm lamp globes FFE4AB/FFE8B7/F7D97E, never white walls or gold text!) & gate red lanterns
 bool isLamp=(kind!=2&&kind!=0&&world.z>1.2&&abs(N.z)<.95)&&((base.r>.96&&base.g>.72&&base.b>.34&&base.b<.52)||(base.r>.91&&base.r<.96&&base.g>.66&&base.g<.73&&base.b>.19&&base.b<.25));
 bool isLantern=(world.y<-82.&&world.z>1.8&&world.z<4.8&&base.r>.55&&base.g<.18&&base.b<.16&&kind==6);
 if(isLamp)C+=vec3(1.45,1.02,.46)*smoothstep(.35,.92,dusk)*(1.0+1.1*dusk);
 if(isLantern)C+=vec3(1.25,.22,.08)*smoothstep(.30,.88,dusk)*1.2;
 // Architectural glass: live animated skyCol(R) cloud reflection + crisp dual-lobe sun glint + subtle warm dusk classroom glow
 if(glass){
  vec3 R=reflect(-V,N);
  float fresnel=.08+.84*pow(1.-max(0.,dot(N,V)),3.6);
  vec3 skyRefl=skyCol(normalize(vec3(R.xy,max(.03,R.z+.06))));
  vec3 groundRefl=mix(vec3(.13,.16,.17),vec3(.24,.15,.12),dusk)*(1.-.45*storm);
  vec3 env=mix(groundRefl,skyRefl,smoothstep(-.18,.26,R.z));
  env*=(.76+.28*noise2(uv*.018));
  C=mix(C,env,clamp(fresnel*.74+.14,0.,.92));
  float RdotS=max(0.,dot(R,sun));
  C+=light*(.68*pow(RdotS,320.)+.14*pow(RdotS,26.))*sEff;
  // Subtle warm interior lights in ~36% of campus classroom bays at dusk
  if(dusk>.48&&world.z>1.&&dist<240.){
   vec3 cell=floor(vec3(world.xy*.26,world.z*.27));
   float hLit=fract(sin(dot(cell,vec3(12.9898,78.233,37.719)))*43758.5453);
   float litMask=step(.64,hLit)*smoothstep(.48,.96,dusk);
   C+=vec3(.92,.58,.24)*litMask*(.28+.24*fract(hLit*17.3));
  }
 }
 if(water&&reflection==0){
  vec2 ripple=vec2(noise2(world.xy*vec2(.018,.058)+secs*.016),noise2(world.yx*.031-secs*.023))-.5;
  vec2 coord=gl_FragCoord.xy/screen;
  vec3 reflected=texture(mirrorTex,coord+ripple*vec2(.009,.022)).rgb;
  C=mix(vec3(.02,.086,.071)+.045*direct*sEff,reflected,.34+.56*pow(1.-V.z,2.));
  C+=.03*(ripple.x+ripple.y)+light*.42*pow(max(0.,dot(reflect(-V,normalize(vec3(ripple*.35,1.))),sun)),140.)*sEff;
 }
 // Rain-kissed / polished planar grazing reflections on roads, plazas, stone walkways & track across ALL shots
 if(wet>.005&&up>.92&&!water&&kind!=3&&abs(world.z-plane)<.42){
  float puddle=smoothstep(.26,.74,noise2(world.xy*vec2(.0024,.0064))*.68+noise2(world.xy*.019)*.32);
  vec2 r=vec2(noise2(world.xy*.016+secs*.009),noise2(world.yx*.038-secs*.016))-.5;
  float grassMask=step(base.r*1.58,base.g)*step(.18,base.g);
  float fres=.05+.72*pow(1.-max(0.,dot(N,V)),3.4);
  if(reflection==0){
   vec3 reflected=texture(mirrorTex,clamp(gl_FragCoord.xy/screen+r*vec2(.006,.020),vec2(.002),vec2(.998))).rgb;
   float surfaceGain=mix(.48,.11,grassMask);
   float refAmt=clamp(wet*(.20+.80*puddle)*fres*surfaceGain,0.,.56);
   C=mix(C*(1.-.16*wet*surfaceGain),reflected,refAmt);
  }
  // Grazing low-angle sun specular shimmer across damp asphalt, plazas & red track
  vec3 microN=normalize(vec3(r*.12,1.));
  float spec=pow(max(0.,dot(reflect(-V,microN),sun)),mix(42.,96.,1.-grassMask));
  C+=light*spec*wet*(.18+.42*puddle)*(1.-.65*grassMask)*sEff*.48;
 }
 vec3 fog=haze();
 float fogScale=mix(1.,.12,clearAir);
 float amt=1.-exp(-max(0.,dist-9.)*(mix(.00050,.00060,dusk)*fogScale+storm*.0050));
 if(kind==0&&dist>330.)amt*=.77;
 C=mix(C,fog,amt);
 if(kind>0&&build<1.4){
  vec3 clay=vec3(.71,.72,.69)*(.42+.41*N.z+.49*direct*(.15+.85*s));
  vec3 ink=mix(vec3(.024,.066,.098),vec3(.092,.163,.202),sat(.4+up*.62));
  float tile=0.;
  if(up>.91){
   vec2 G=world.xy*.5;
   vec2 v=abs(fract(G-.5)-.5)/max(fwidth(G),vec2(.0001));
   tile=.051*(1.-smoothstep(.0,.75,min(v.x,v.y)));
  }
  ink+=vec3(tile);
  ink=mix(ink,vec3(.54,.85,.93),outline*.82);
  clay*=1.-.19*outline;
  vec3 progress=mix(ink,clay,smoothstep(-.027,.045,lead));
  progress=mix(progress,C,smoothstep(.109,.195,lead));
  progress+=vec3(.78,.47,.196)*exp(-abs(lead-.125)*103.)*.66;
  C=progress;
 }
 if(build<.88){
  float start=1.-smoothstep(.18,.88,build);
  if(kind==0){
   vec2 G=world.xy*.12;
   vec2 v=abs(fract(G-.5)-.5)/max(fwidth(G),vec2(.0001));
   float tile=(1.-smoothstep(.0,1.12,min(v.x,v.y)));
   C=mix(C,vec3(.019,.047,.075)+vec3(.019,.041,.045)*tile+.017*up,start);
  }else if(kind==2){
   float l=max(rgb.r,max(rgb.g,rgb.b));
   C=mix(C,mix(vec3(.036,.089,.131),vec3(.66,.94,1.1),max(smoothstep(.56,.79,l),.18*outline)),start);
  }else if(kind==9){
   C=mix(C,vec3(.024,.054,.082)+.009*outline,start);
  }else{
   float blue=1.-smoothstep(.13,.31,build);
   C=mix(C,mix(vec3(.028,.064,.095),vec3(.52,.832,.911),outline*.84),blue);
  }
 }
 pixel=vec4(C,dist);
}
