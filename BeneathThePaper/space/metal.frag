#version 330
uniform sampler2D woodcut;
uniform vec3 pupil;
uniform vec4 lighting;
uniform float song;
uniform int surface;
flat in float facing;
in vec3 n,local;
float hash(vec2 p){
    vec3 x=fract(vec3(p.xyx)*vec3(.1031,.103,.0973));
    x+=dot(x,x.yzx+31.32);
    return fract((x.x+x.y)*x.z);
}
float snoise2(vec2 p){
    vec2 i=floor(p),f=fract(p);
    f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
float grain(vec2 a){
    return .54*snoise2(a)+.27*snoise2(a*2.24-6.)+.13*snoise2(a*4.43+4.)+.06*snoise2(a*9.2);
}
vec3 blackbody(float f){
    vec3 flame=mix(vec3(.043,.039,.079),vec3(.61,.053,.016),smoothstep(.01,.49,f));
    flame=mix(flame,vec3(1.,.36,.015),smoothstep(.36,.7,f));
    return mix(flame,vec3(1.,.941,.673),smoothstep(.69,.99,f));
}
vec3 furnace(vec2 q,float t){
    float dist=length(q);
    vec2 p=q*vec2(5.,2.7)+vec2(t*.12,t*1.93);
    float a=grain(p);
    float b=grain(2.1*p+vec2(a*3.4,t*.62));
    float g=1.-dist*.78+.55*(a-.45)+.28*(b-.4)+q.y*.2;
    return blackbody(g);
}
// Cold sky, two photographic strip lights and the orange reflection of the hearth.
vec3 rolledMetal(vec3 albedo,vec3 normal,vec3 V){
    vec3 N=faceforward(normal,-V,normal);
    vec3 R=reflect(-V,N);
    float edge=pow(1.-max(0.,dot(N,V)),3.);
    float brush=sin((local.y+local.z*.62+local.x*.252)*2.12)*.04;
    float lit=dot(N,normalize(vec3(-.52,-.68,.49)));
    float strip=abs(dot(R,vec3(.12,.94,.318))+.24+.1*sin(.8*song));
    float slit=abs(dot(R,vec3(.932,.22,-.285))-.18);
    float reflection=(.66*smoothstep(.35,.81,-R.y)+.34*smoothstep(.21,.78,R.x)+brush);
    float fresnel=pow(1.-abs(dot(N,V)),2.);
    float brass=smoothstep(.08,.58,albedo.r-albedo.b);
    vec3 alloy=mix(vec3(.40,.76,.96),vec3(1.,.69,.3),brass);
    vec3 base=albedo*(.18+.64*max(0.,lit)+.44*reflection);
    vec3 hot=vec3(1.,.31,.055)*(.35+lighting.y*.74)*smoothstep(.02,.96,R.y);
    vec3 spec=vec3(1.,.90,.67)*(.27*exp(-strip*8.)+.98*exp(-strip*58.))+
              vec3(.45,.89,1.)*(.28*exp(-slit*11.)+.81*exp(-slit*76.));
    return base+(hot+spec+.49*edge*alloy+.15*reflection*vec3(.32,.68,.89))*
           (vec3(.14)+albedo*.49+alloy*(.25+.41*fresnel));
}
uniform vec3 chalk;
uniform float mist;
uniform vec2 size;
uniform bool printed;
in vec2 uv;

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
  if(surface==6){
    float st=song-153.;
    float lift=smoothstep(1.74,3.26,st);
    if(facing<.91){
        vec3 flank=mix(vec3(.026,.047,.067),vec3(.52,.31,.09),smoothstep(.86,.9,uv.y));
        if(facing<-.91)flank=vec3(.66,.26,.07);
        result=vec4(flank,1.);
        return;
    }
    vec2 d=abs(uv-.5);
    float frame=max(d.x*2.09,d.y*2.15);
    float channel=floor(.1+pigment.a*16.);
    vec2 offset=vec2(mod(channel,4.),floor(channel/4.));
    vec2 loc=clamp((uv-.5)*vec2(1.07,1.109)+.5,.013,.987);
    vec3 replay=texture(woodcut,(loc+offset)*.25).rgb;
    float hot=smoothstep(.17,.68,pigment.r);
    vec3 detail=mix(vec3(.012,.147,.22),vec3(1.,.52,.075),hot);
    vec3 tile=mix(replay,replay*(.14+.29*hot)+detail*.87,lift);
    vec3 edge=mix(vec3(.015,.028,.04),vec3(.91,.50,.098),smoothstep(.98,1.003,frame));
    float band=smoothstep(.935,.95,frame)*(1.-smoothstep(.957,.969,frame));
    tile=mix(tile,edge,smoothstep(.975,1.,frame));
    tile+=band*vec3(.5,.42,.29);
    result=vec4(tile,1.);return;
  }
  if(surface==8){
    if(dot(uv,uv)>1.)discard;
    result=pigment;return;
  }
  if(surface==5){
    result=vec4(furnace((uv-.5)*2.,song)*mix(1.,.69,smoothstep(77.,79.88,song)),1.);
    return;
  }
  if(surface==7){
    float rr=length(uv-.5)*2.;
    result=vec4(rgb*(1.05-.46*rr),1.);
    return;
  }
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
  float lux=lighting.x;
  if(lux>.02 && light<.96){
    vec3 metal=rolledMetal(rgb,normal,normalize(pupil-local));
    shade=mix(shade,metal,printed?.37*lux:lux);
  }
  if(lighting.y<-.01&&!printed){
      vec3 V=normalize(pupil-local);
      vec3 N=faceforward(normal,-V,normal);
      vec3 rr=reflect(-V,N);
      float above=dot(N,normalize(vec3(-.35,-.59,.65)));
      float falloff=1.-smoothstep(850.,4800.,length(pupil-local));
      float rim=pow(1.-abs(dot(N,V)),3.);
      vec3 lightA=normalize(vec3(-.71,-.36,.58));
      float brush=sin(local.x*.8+local.z*2.71+local.y*1.16);
      float highlight=abs(dot(rr,lightA)-.32);
      float glint=exp(-highlight*45.)+.28*exp(-highlight*8.);
      float sodium=exp(-abs(rr.z*.4+rr.x*.94-.46)*33.);
      float sky=clamp(.45-.9*rr.y,0.,1.);
      float scan=.58+.42*sin(.0061*local.x+.0043*local.z+1.9*song+.16*brush);
      vec3 ink=rgb*rgb*.64+rgb*.22;
      vec3 cold=vec3(.12,.52,.66);
      vec3 amber=vec3(1.,.54,.147);
      vec3 reflected=mix(amber,cold,sky)*(.074+.1*scan)+.18*ink;
      vec3 film=ink*(.14+.31*max(0.,above)+.26*sky+.17*scan);
      film+=(.64*glint*vec3(.69,.96,1.)+.56*sodium*amber)*(.41+.49*scan);
      film+=rim*reflected+(.12+.45*max(0.,rr.y))*vec3(.47,.16,.02)*scan;
      film+=.27*pow(max(0.,dot(rr,lightA)),11.)*vec3(.57,.87,1.);
      shade=mix(vec3(.013,.056,.093),film,.67+.33*falloff);
      if(song>4.4&&song<8. && rgb.r>rgb.b*2.4&&rgb.r>rgb.g*2.07)shade=shade*.44+.49*rgb;
  }
  rgb=mix(shade,rgb,light);
  if(surface>0 && surface<=4 && song>=75.5 && song<95.88){
    vec2 xy=surface==1?(uv-.5)*vec2(462,347)+vec2(224,-83):
            surface==2?(uv-.5)*vec2(330,462)+vec2(155,173):
            surface==4?(uv-.5)*vec2(520,707)+vec2(236,55):(uv-.5)*vec2(155,322);
    float f=grain(xy*.023);
    float reach=length(xy)/488.;
    float timing=(1.-reach)*2.89+.71*(f-.42)+.18*sin(.017*xy.y);
    if(surface!=4){
      float elapsed=song-78.52-timing;
      if(elapsed>.59)discard;
      vec3 charred=mix(vec3(.044,.026,.035),vec3(.82,.198,.047),smoothstep(.55,.9,f));
      rgb=mix(rgb,charred,smoothstep(-.71,.09,elapsed));
      rgb=mix(rgb,blackbody(1.-abs(elapsed-.34)*1.4),smoothstep(.02,.28,elapsed));
    }else{
      float reveal=song-82.47-timing;
      if(reveal<-.33)discard;
      float trace=texture(woodcut,uv).r;
      vec3 plan=mix(vec3(.034,.126,.18),vec3(.53,1.,.94),smoothstep(.18,.71,trace));
      vec3 gold=mix(vec3(.317,.072,.01),vec3(1.,.9,.41),smoothstep(.14,.65,trace));
      plan=mix(gold,plan,smoothstep(.0,1.12,reveal));
      rgb=mix(plan,rgb,smoothstep(86.04,87.64,song+reach*1.15));
    }
  }
  float depth=1./gl_FragCoord.w;
  float haze=mist>0.?smoothstep(mist*.5,mist*1.8,depth)*.85:0.;
  if(song>=75.5 && song<95.88 && local.z < -375. && surface==0)
    rgb*=.44+.39*smoothstep(-1550.,-375.,local.z);
  if(song>=75.5 && song<76.24 && surface==0 && local.z < -360.){
      float outside=smoothstep(755.,1057.,length(local.xy-vec2(0.,874.)));
      rgb=mix(rgb,chalk,outside*(1.-smoothstep(75.5,76.24,song)));
  }
  result=vec4(mix(rgb,chalk,haze),coverage);
}
