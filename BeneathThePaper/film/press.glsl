#version 330
// Each fragment is a point under the platen. Small independent slips of the
// red and blue inks, fixed paper relief, and a separate moving exposure grain.
uniform sampler2D plate;
uniform sampler2D stock;
uniform vec2 size;
uniform float time;
uniform float strength;
in vec2 uv;
out vec4 result;
float grain(vec2 p) {
    vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
    p3+=dot(p3,p3.yzx+33.33);
    return fract((p3.x+p3.y)*p3.z);
}
uniform sampler2D world;
uniform sampler2D zmap;
uniform vec4 optics;
uniform int spatial;
uniform float fade;
vec3 inkAt(vec2 p){
    vec4 type=texture(plate,p);
    if(spatial==0)return type.rgb;
    vec4 bg=textureLod(world,p,0.0);
    if(spatial==1)return type.rgb+bg.rgb*(1.-type.a)*fade;
    if(spatial==2)return mix(type.rgb,bg.rgb,bg.a*fade);
    return bg.rgb;
}
void main(){
    vec2 at=(uv-.5)*size/size.y;
    vec2 sheet=at*vec2(.5625,1.)+.5;
    vec4 paper=texture(stock,sheet);
    vec3 w=paper.rgb-.5;
    vec2 offset=vec2(w.g+w.b*.3,w.r-w.g*.3);
    vec2 p=uv+offset*(.0025*strength)*size.y/size;
    vec2 slip=(vec2(.63,-.3)+vec2(w.b,w.b)*1.3+at*.49)*strength*.001*size.y/size;
    float cinema=optics.x;
    p=mix(p,uv,.7*cinema);
    vec3 dye=inkAt(p);
    if (cinema>.01 && spatial>0){
        vec4 title=texture(plate,p);
        vec3 scene=textureLod(world,p,0.).rgb;
        float protect=spatial==1 ? 1.-title.a:1.;
        float z=8./max(0.00015,1.-texture(zmap,p).r+.000138);
        float coc=optics.z>0.?clamp(abs(1.-optics.z/z)-.20,0.,1.75):0.;
        vec3 halfsize=textureLod(world,p,1.+coc).rgb;
        vec3 wide=textureLod(world,p,3.25).rgb;
        vec3 flare=textureLod(world,p,4.96).rgb;
        vec3 glow=max(vec3(0.),wide-.39)*.36+max(vec3(0.),flare-.23)*.34;
        vec3 lift=mix(scene,halfsize,smoothstep(.0,1.45,coc)*.87);
        vec3 lit=(lift-0.19)*1.09+.182+glow;
        if(optics.y<-.01){
           // Screen-space contact shadows for the tiny pieces on the press.
           float cavity=0.;
           const vec2 axis=vec2(.588,.809);
           vec2 dir=vec2(1,0);
           for(int i=0;i<8;i++){
               float reach=.0036+.0029*float(i);
               float testZ=8./max(.00015,1.-texture(zmap,p+dir*reach*size.y/size).r+.000138);
               float delta=1.-testZ/z;
               cavity+=smoothstep(reach*.45,reach*4.,delta)*(1.-smoothstep(.12,.44,delta));
               dir=mat2(-.73737,.67549,-.67549,-.73737)*dir;
           }
           lit*=1.-.092*cavity;
           vec2 source=vec2(.392+.24*sin(time*1.7),.13+.17*cos(time*1.6));
           vec2 q=source-p;
           vec3 shafts=vec3(0.);
           for(int i=0;i<10;i++){
               vec2 proj=p+q*(float(i)*.052+.009);
               vec3 tap=textureLod(world,proj,3.5).rgb;
               shafts+=max(tap-.38,0.)*(.078-.005*float(i));
           }
           lit+=shafts+glow*.59;
           lit+=vec3(.022,.09,.153)*exp(-3.7*length(q))*smoothstep(.62,2.3,z/max(optics.z,500.));
           lit*=1.-.29*smoothstep(.37,1.04,length(at));
        }
        lit*=optics.w;
        lit=lit-.55*max(vec3(0.),lit-.78);
        lit+=vec3(.012,.028,.048)*max(0.,.8-lit.g);
        dye+=protect*cinema*(lit-scene);
    }
    vec3 shifted=vec3(inkAt(p+slip).r,dye.g,inkAt(p-slip*.84).b);
    dye=mix(dye,shifted,.56-.45*cinema);
    float ton=dot(dye,vec3(.299,.587,.114));
    vec2 h=mat2(.86,.50,-.50,.86)*(at+offset*.0005);
    vec2 lattice=cos(h*min(1430.,size.y*1.48));
    float screen=lattice.x*lattice.y;
    float noise=grain(gl_FragCoord.xy+floor(time*24.)*vec2(11.13,23.47))-.5;
    float speck=paper.a-.5;
    vec3 color=dye;
    float fade=dot(at,at);
    float mid=4.*ton*(1.-ton);
    color*=1.-fade*.093*strength;
    color+=strength*(1.-cinema*.71)*((.086+.047*mid)*w.r+.057*w.b+.081*speck+.037*noise+.055*mid*screen);
    color+=strength*vec3(.92,.72,.40)*.26*smoothstep(.31,.49,speck)*(1.-ton);
    color-=strength*.17*smoothstep(.34,.49,-speck)*ton;
    color+=vec3(.006,.003,.002)*sin(floor(time*18.)*7.618)*strength;
    result=vec4(clamp(color,0.,1.),1.);
}
