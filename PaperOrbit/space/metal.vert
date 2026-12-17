#version 330
uniform mat4 camera;
in vec3 point, normal;
in vec2 coord;
in mat4 model;
in vec4 tint;
out vec2 uv;
out vec3 n,local;
out vec4 pigment;
void main(){
    vec4 p=model*vec4(point,1.);
    gl_Position=camera*p;
    mat3 m=mat3(model);
    n=normalize(m*(normal/vec3(dot(m[0],m[0]),dot(m[1],m[1]),dot(m[2],m[2]))));
    local=p.xyz;
    uv=coord;
    pigment=tint;
}
