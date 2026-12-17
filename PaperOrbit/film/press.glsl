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
uniform int spatial;
uniform float fade;
vec3 inkAt(vec2 p){
    vec4 type=texture(plate,p);
    if(spatial==0)return type.rgb;
    vec4 bg=texture(world,p);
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
    vec3 dye=inkAt(p);
    vec3 shifted=vec3(inkAt(p+slip).r,dye.g,inkAt(p-slip*.84).b);
    dye=mix(dye,shifted,.56);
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
    color+=strength*((.086+.047*mid)*w.r+.057*w.b+.081*speck+.037*noise+.055*mid*screen);
    color+=strength*vec3(.92,.72,.40)*.26*smoothstep(.31,.49,speck)*(1.-ton);
    color-=strength*.17*smoothstep(.34,.49,-speck)*ton;
    color+=vec3(.006,.003,.002)*sin(floor(time*18.)*7.618)*strength;
    result=vec4(clamp(color,0.,1.),1.);
}
