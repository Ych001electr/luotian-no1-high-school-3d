#version 430
in vec3 inpos;
in vec4 col;
in vec3 basis;
in mat4 model;
uniform mat4 VP;
uniform mat4 lightmat;
uniform float secs,build,wind;
uniform int kind;
out vec3 world;
out vec3 rgb;
out vec3 bar;
out float order;
out vec4 lightPos;
void main(){
 vec3 p=(model*vec4(inpos,1)).xyz;
 if(kind==3){
  float k=smoothstep(2.,8.,inpos.z);
  p.xy+=vec2(.052,.034)*k*(sin(p.x*.5+p.y*.27+secs*1.65)+.35*sin(p.x*3+secs*2.4))*wind;
 }
 if(kind==7&&p.x>-14.01&&p.x<-10.74&&p.y>48.7&&p.y<49.65&&p.z>11.32){
  float u=smoothstep(-14.,-11.,p.x);
  p.y+=.25*u*sin(secs*3.2-3.9*p.x+.28*p.z);
  p.z+=.093*u*cos(secs*3.2-3.9*p.x+.28*p.z);
 }
 if(kind==6){
  float wave=sin(8.5*p.z+4.*secs+1.31*p.x)*smoothstep(6.72,7.7,p.z);
  float edge=smoothstep(.02,.57,-86.0-p.y);
  p.x+=.16*wave*edge;
  p.y+=.08*wave*edge;
 }
 rgb=col.rgb;
 bar=basis;
 world=p;
 float level=clamp(.022*(p.z+2.4)+.062*abs(p.x)/48.+.002*(p.y+15.),.04,.82);
 if(kind==3)level=.75+.03*sin(model[3].x)+.16*clamp(inpos.z/10.,0.,1.);
 if(kind==4)level=.51+.012*clamp(p.z,0.,26.);
 if(kind==5)level=.53+.015*clamp(p.z,0.,22.);
 if(kind==2)level=.12+.073*clamp(length(p.xy)*.013,0.,1.)+.028*p.z;
 if(kind==8)level=.28+.016*p.z;
 if(kind==9)level=.13;
 if(kind==7)level=.358+.03*p.z;
 if(kind==0)level=.1;
 order=level;
 gl_Position=VP*vec4(p,1.);
 lightPos=lightmat*vec4(p,1.);
}
