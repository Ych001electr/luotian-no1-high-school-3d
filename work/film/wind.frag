#version 430
in vec3 P;in vec2 coord;in float phase;
uniform int shot;uniform float dusk;uniform vec3 eye;
out vec4 frag;
void main(){
 float a=length(coord*vec2(1.,1.+.45*abs(coord.x)));
 if(a>.94||length(P-eye)<1.6)discard;
 gl_FragDepth=log2(1.+1./gl_FragCoord.w)/log2(3001.);
 vec3 c=shot==3||shot==4?mix(vec3(.32,.107,.016),vec3(1.,.664,.124),phase):mix(vec3(.996,.349,.486),vec3(1.,.83,.78),phase);
 c*=mix(vec3(1.),vec3(1.03,.69,.54),dusk);
 frag=vec4(c,length(P-eye));
}
