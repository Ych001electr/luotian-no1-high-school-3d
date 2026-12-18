#version 430
uniform mat4 VP;
uniform float secs;
uniform int shot;
out vec3 P;
out vec2 coord;
out float phase;
float pick(float n){return fract(sin(n*12.9898+19.15)*43758.5453);}
void main(){
 float k=float(gl_InstanceID);
 float a=pick(k+23.);
 float b=pick(k-15.);
 float c=pick(k+88.);
 float d=pick(k*13.);
 float h=pick(k+98.);
 float t=secs*(.068+.044*c)+a;
 float f=fract(t),j=k+floor(t)*.857;
 float phi=j*13.+secs*(1.1+d);
 vec3 p;
 float rad=.04+.068*b;
 if(shot==3||shot==4){
  float angle=(.05+pick(j+2.)*1.04)+(shot==4?.61:.0);
  float r=48.6+c*3.6+f*5.6;
  p=vec3(38.+cos(angle)*r,sin(angle)*r,1.62+8.86*(1.-f));
  p.xy+=vec2(.59*sin(phi)+1.37*h,1.2*cos(phi*.7));
 }else{
  float r=.47+pick(j+32.3)*1.52+1.24*f;
  p=vec3(88.8+cos(h*6.28)*r+2.1*f,48.8+sin(h*6.28)*r,1.56+(3.9+.71*d)*(1.-f));
  p.xy+=vec2(.5*sin(phi),.31*cos(phi*.89));
  rad=.023+.036*b;
 }
 phase=d;
 vec2 corners[6]=vec2[6](vec2(-1,-1),vec2(1,-1),vec2(1,1),vec2(-1,-1),vec2(1,1),vec2(-1,1));
 coord=corners[gl_VertexID];
 vec3 tangent=normalize(vec3(cos(phi),sin(phi),.72*cos(phi*1.23)));
 vec3 side=normalize(cross(tangent,vec3(0,0,1)));
 vec3 wing=side*cos(phi*1.73)+cross(tangent,side)*sin(phi*1.73);
 float fade=smoothstep(0.,.13,f)*(1.-smoothstep(.87,1.,f));
 P=p+rad*fade*(coord.x*tangent+.61*coord.y*wing);
 gl_Position=VP*vec4(P,1);
}
