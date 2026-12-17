#version 330
uniform sampler2D woodcut;
uniform vec3 chalk;
uniform float mist;
uniform vec2 size;
uniform bool printed;
in vec2 uv;
in vec3 n,local;
in vec4 pigment;
out vec4 result;
void main(){
  vec3 rgb=pigment.rgb;
  float light=pigment.a;
  // Crop each incarnation exactly at the centre plane of the two iris gates.
  if(light>1.5){
    if(abs(local.x)>654.0)discard;
    light-=2.;
  }
  float coverage=1.;
  if(printed){
    vec4 proof=texture(woodcut,uv);
    if(proof.a<.065) discard;
    coverage=proof.a;
    if(light<0.){light=-light;}else rgb*=proof.rgb;
  }
  vec3 normal=normalize(n);
  float f=dot(normal,normalize(vec3(-.42,-.56,.82)));
  float edge=smoothstep(.15,.9,f);
  float level=.38+.24*smoothstep(-.28,-.15,f)+.20*smoothstep(.18,.24,f)+.21*smoothstep(.54,.68,f);
  vec3 shade=rgb*level+vec3(.02,.035,.047)*(1.-edge);
  vec2 pos=gl_FragCoord.xy*1080./size.y;
  float lines=sin(dot(pos,vec2(.93,1.36)));
  float crosshatch=sin(dot(pos,vec2(-1.17,1.08)));
  float k=.21*smoothstep(.35,.86,lines)*(1.-edge)+.13*smoothstep(.45,.85,crosshatch)*(1.-smoothstep(-.2,.08,f));
  shade=shade*(1.-k)+vec3(1.,.8,.47)*.12*smoothstep(.92,.97,f);
  rgb=mix(shade,rgb,light);
  float depth=1./gl_FragCoord.w;
  float haze=mist>0.?smoothstep(mist*.5,mist*1.8,depth)*.85:0.;
  result=vec4(mix(rgb,chalk,haze),coverage);
}
