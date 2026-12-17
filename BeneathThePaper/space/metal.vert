#version 330
uniform mat4 camera;
in vec3 point, normal;
in vec2 coord;
in mat4 model;
in vec4 tint;
uniform int surface;
uniform float song;
flat out float facing;
out vec2 uv;
out vec3 n,local;
out vec4 pigment;
void main(){
    facing=normal.z;
    vec4 p=model*vec4(point,1.);
    if(surface==8){
        vec2 source=point.xy,target=normal.xy;
        float seed=point.z,second=normal.z;
        float radius=length(source);
        float began=78.60+(1.-radius/488.)*2.89+.43*second;
        float landed=82.71+(1.-length(target)/488.)*2.89+.57*second;
        float k=smoothstep(began,landed,song);
        float lift=sin(3.141592*k);
        float angle=6.2831853*(seed*2.+k*1.25);
        float alive=smoothstep(began-.12,began+.14,song)*(1.-smoothstep(landed,landed+1.34,song));
        vec3 pos=vec3(mix(source,target,k),6.);
        float flow=(second*.79+.21)*lift;
        pos+=vec3(80.+188.*sin(angle),-148.+137.*cos(angle),490.*sin(angle+.5))*flow;
        pos.xy+=coord*alive*(1.39+second*2.65);
        gl_Position=camera*model*vec4(pos,1.);
        uv=coord;n=vec3(0,0,1);local=pos;
        pigment=vec4(mix(mix(vec3(1.,.21,.019),vec3(1.,.99,.56),seed),vec3(.51,.98,1.),smoothstep(.60,1.,k)),alive);
        return;
    }
    gl_Position=camera*p;
    mat3 m=mat3(model);
    n=normalize(m*(normal/vec3(dot(m[0],m[0]),dot(m[1],m[1]),dot(m[2],m[2]))));
    local=p.xyz;
    uv=coord;
    pigment=tint;
}
