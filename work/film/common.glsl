uniform vec3 eye,sun;
uniform float dusk,storm,secs,wet,build,rain;
uniform sampler2D noiseTex;
uniform mat4 invVP;
uniform vec2 screen;
float sat(float x){return clamp(x,0.,1.);}
float sq(float x){return x*x;}
float grain(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
float noise2(vec2 p){return texture(noiseTex,p).r;}
float fbm(vec2 p){
 mat2 rot=mat2(.806,.592,-.592,.806);
 float val=0.,n=.515;
 for(int i=0;i<5;i++){val+=n*noise2(p);p=rot*p*2.07;n*=.51;}
 return val;
}
vec3 haze(){return mix(mix(vec3(.84,.87,.9),vec3(1.10,.43,.19),dusk),vec3(.34,.398,.459),storm);}
vec3 skyCol(vec3 dir){
 float z=max(.0,dir.z);
 float a=clamp(dot(dir,sun),0.,1.);
 float sep=length(dir-sun);
 vec3 day=mix(vec3(.89,.945,1.1),vec3(.11,.36,.79),1.-exp(-z*3.7));
 vec3 night=mix(vec3(1.14,.311,.083),vec3(.341,.088,.122),smoothstep(-.025,.334,z));
 night=mix(night,vec3(.04,.041,.137),smoothstep(.14,.62,z));
 vec3 rainy=mix(vec3(.45,.52,.57),vec3(.073,.095,.14),smoothstep(-.02,.58,z));
 vec3 bg=mix(mix(day,night,dusk),rainy,storm);
 float speed=.0022+storm*.0010;
 vec2 uv=dir.xy/max(.057,z+.14)*.019+vec2(-secs*speed,secs*.00065);
 vec2 f=vec2(.69,1.12)*uv;
 float h=fbm(f);
 float cloud=smoothstep(.524-.23*storm,.698-.123*storm,h+.18*noise2(uv*.25)-.092);
 float fine=smoothstep(.525,.674,fbm(uv*vec2(1.,2.2)+.178));
 float strength=smoothstep(.012,.19,z);
 vec3 clouds=mix(mix(vec3(1.17,1.19,1.24),vec3(1.,.436,.268),dusk),vec3(.237,.269,.31),storm);
 clouds=mix(clouds,mix(vec3(.59,.68,.78),vec3(.21,.122,.234),dusk),.56*smoothstep(.53,.81,h)*(1.-storm));
 float dim=sat((h-.36)*2.46);
 clouds*=1.-storm*.52*dim;
 bg=mix(bg,clouds,clamp((cloud*(.65-.29*dusk)+fine*.092)*strength,0.,1.));
 vec3 glow=mix(vec3(1.02,.88,.65),vec3(1.63,.57,.126),dusk);
 float sunVis=(1.-smoothstep(.1,1.,storm))*(1.-.86*cloud*strength);
 bg+=glow*(.27*pow(a,9.)+.74*exp(-sep*9.)+1.6*exp(-sep*28.))*sunVis;
 bg+=vec3(5.,3.75,2.2)*(1.-smoothstep(.019,.021,sep))*sunVis;
 return mix(bg,vec3(.145,.245,.309),1.-smoothstep(-.02,.37,build));
}
vec3 viewRay(vec2 uv){
 vec4 v=invVP*vec4(uv*2.-1.,.55,1.);
 return normalize(v.xyz/v.w-eye);
}
// Overhead sweeping cloud shadows projected along the sun ray for living, dynamic campus light
float cloudShadow(vec3 p,vec3 sDir){
 vec2 projXY=p.xy-sDir.xy/max(.22,sDir.z)*max(0.,p.z+3.);
 vec2 cuv=projXY*.0018+vec2(-secs*.0085,secs*.0028);
 float c=fbm(cuv*vec2(.85,1.15));
 float band=smoothstep(.34,.69,c);
 float strength=(1.-storm*.85)*smoothstep(.65,1.0,build)*mix(.44,.26,dusk);
 return mix(1.,mix(.54,1.10,band),strength);
}
