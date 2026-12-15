from math import cos, sin

import moderngl as gl
import numpy as np

ctx = gl.create_standalone_context(require=330)
print(ctx.info["GL_RENDERER"], flush=True)


def rot(y=0, x=0, z=0):
    a, b, c, d, e, f = cos(y), sin(y), cos(x), sin(x), cos(z), sin(z)
    return (
        np.array([[e, -f, 0], [f, e, 0], [0, 0, 1]])
        @ np.array([[a, 0, b], [0, 1, 0], [-b, 0, a]])
        @ np.array([[1, 0, 0], [0, c, -d], [0, d, c]])
    )


head = """#version 330
uniform mat3 R;
uniform vec3 T;
uniform float scale;
vec4 project(vec3 p){
 float w=1.-p.z/20.;
 return vec4(p.x/8.-.296*w,p.y/4.5-.018*w,-p.z*.04,w);
}
out vec3 color, norm, pos;
out float glow;
"""
balls = (
    head
    + """
in vec4 pr,al;
in vec2 corner;
out vec2 uv;
out float r;
void main(){
 vec3 p=R*pr.xyz*scale+T;
 r=pr.w*scale;
 pos=p;norm=vec3(0,0,1);color=al.rgb;glow=al.a;
 uv=corner;
 gl_Position=project(p+vec3(corner*r,0));
}
"""
)
surface = (
    head
    + """
uniform vec3 stretch;
in vec3 xyz,n,col;
void main(){
 pos=R*(xyz*stretch)*scale+T; norm=R*(n/stretch); color=col;
 glow=0.;
 gl_Position=project(pos);
}
"""
)
lighting = """
in vec3 color,norm,pos;
in float glow;
out vec4 pixel;
uniform sampler3D noiseTex;
float cellnoise(vec3 p){return texture(noiseTex,p).r-.5;}
void main(){
 vec3 N=normalize(norm);
 vec3 P=pos;
 #ifdef BALLS
 float h=1.-dot(uv,uv);
 if(h<0.) discard;
 N=vec3(uv,sqrt(h)); P+=N*r;
 gl_FragDepth=.5-.02*P.z/(1.-P.z/20.);
 #else
 if(!gl_FrontFacing)N=-N;
 if(N.z<0.)N=-N;
 #endif
 vec3 V=normalize(vec3(0.,0.,20.)-P);
 vec3 L=normalize(vec3(-.52,.74,.48));
 vec3 H=normalize(L+V);
 vec3 tint=color;
 #ifndef BALLS
 vec3 q=transpose(R)*(P-T)/scale;
 float a=cellnoise(q*.09),b=cellnoise(q*.35);
 vec3 nc=texture(noiseTex,q*.76).rgb-.5;
 N=normalize(N+(.10*nc+.07*(texture(noiseTex,q*.19).rgb-.5)));
 tint*=1.+.14*a+.16*b+.10*nc.x+.16*cellnoise(q*.026);
 #endif
 float d=dot(N,L),f=pow(1.-max(0.,dot(N,V)),3.);
 vec3 c=tint*(vec3(.49,.46,.50)+vec3(1.,.92,.83)*(.58*max(0.,d)+.14*max(0.,d+.6)));
 c+=tint*max(dot(N,vec3(.88,-.55,.12)),0.)*vec3(.42,.23,.21);
 c+=vec3(.62,.84,1.)*pow(max(dot(N,normalize(vec3(.6,.8,-.23))),0.),5.)*.34;
 c+=vec3(1.,.91,.73)*(.27*pow(max(0.,dot(H,N)),42.)+.15*pow(max(0.,dot(H,N)),10.));
 c+=vec3(.42,.82,1.)*f*.29;
 c=mix(c,tint*1.2+vec3(.39)*pow(max(N.z,0.),3.),min(glow,1.));
 pixel=vec4(c,glow);
}
"""
quad = """#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}
"""
post = """#version 330
in vec2 uv;
out vec4 pixel;
uniform sampler2D rgb,depth;
float zAt(vec2 p){float a=.5-texture(depth,p).r;return a<-.35 ? -100. : a/(.02+.05*a);}
vec3 haze(vec2 p){
 float shadow=exp(-pow((p.x-.35)*4.5,2.)-pow((p.y-.205)*24.,2.));
 return mix(vec3(.90,.95,.965),vec3(.998,.997,.985),smoothstep(0.,.70,p.y)) - vec3(.125,.10,.08)*shadow;
}
void main(){
 float z=zAt(uv);
 vec4 c=texture(rgb,uv);
 vec3 fog=haze(uv);
 if(z< -15. || texture(depth,uv).r>.9999){pixel=vec4(fog,0.);return;}
 float ao=0.;
 vec2 d=vec2(.5625,1.);
 vec2 a=vec2(.78,.62);
 for(int i=0;i<18;i++){
  float rad=(.003+.0017*float(i)) / (1.-z*.05);
  float s=zAt(uv+rad*d*a)-z;
  ao+=smoothstep(0.,rad*10.,s)*(1.-smoothstep(.23,1.3,s));
  a=mat2(-.737,.676,-.676,-.737)*a;
 }
 c.rgb*=mix(clamp(1.025-ao*.059,.42,1.),1.,c.a);
 float m=smoothstep(.3,13.,-z);
 c.rgb=mix(c.rgb,fog,m*.50);
 pixel=c;
}
"""
finish = """#version 330
in vec2 uv;
out vec4 pixel;
uniform sampler2D rgb,depth,overlay;
uniform float focus,aperture,fade;
void main(){
 float a=.5-texture(depth,uv).r;
 float z=a/(.02+.05*a);
 if (a<-.35) z=0.;
 float b=clamp((abs(z-focus)-1.05)*aperture,0.,5.2);
 vec4 s=textureLod(rgb,uv,b);
 vec3 c=s.rgb;
 vec4 label=texture(overlay,vec2(uv.x,1.-uv.y));
 pixel=vec4(mix(vec3(.988,.993,1.), mix(c,label.rgb,label.a),fade),1.);
}
"""


def init(w, h):
    global W, H, A, B, C, ball, mesh, fs, ps, overlay, depth, layer, quadv, noise
    W, H = w, h

    def texture(n=4):
        t = ctx.texture((w, h), n)
        t.repeat_x = t.repeat_y = False
        return t

    depth = ctx.depth_texture((w, h))
    depth.compare_func = ""
    depth.repeat_x = depth.repeat_y = False
    depth.filter = (gl.NEAREST, gl.NEAREST)
    layer = texture()
    A = ctx.framebuffer([texture()], depth)
    B = ctx.framebuffer([layer])
    C = ctx.framebuffer([texture()])
    overlay = texture()
    noise = ctx.texture3d(
        (64, 64, 64),
        3,
        np.random.default_rng(0).integers(0, 256, (64**3, 3), dtype="u1").tobytes(),
    )
    quadv = ctx.buffer(np.array([[-1, -1], [1, -1], [-1, 1], [1, 1]], "f4"))
    ball = ctx.program(
        vertex_shader=balls,
        fragment_shader="#version 330\n#define BALLS\nin vec2 uv;in float r;\n"
        + lighting,
    )
    mesh = ctx.program(
        vertex_shader=surface,
        fragment_shader="#version 330\nuniform mat3 R;uniform vec3 T;uniform float scale;\n"
        + lighting,
    )
    mesh["noiseTex"] = 3

    def full(f):
        p = ctx.program(vertex_shader=quad, fragment_shader=f)
        p["rgb"] = 0
        p["depth"] = 1
        return ctx.vertex_array(p, [])

    ps = full(post)
    fs = full(finish)
    fs.program["overlay"] = 2


def begin():
    A.use()
    ctx.enable(gl.DEPTH_TEST)
    A.clear()
    noise.use(3)


def end(focus=0, aperture=0.65, fade=1):
    ctx.disable(gl.DEPTH_TEST)
    B.use()
    A.color_attachments[0].use(0)
    depth.use(1)
    ps.render(vertices=3)
    C.use()
    layer.build_mipmaps(max_level=6)
    layer.use(0)
    overlay.use(2)
    for k, v in locals().copy().items():
        fs.program[k] = float(v)
    fs.render(vertices=3)
    return C.read(components=4)


class Object:
    def __init__(self, data, index=None):
        self.v = ctx.buffer(np.array(data, "f4").tobytes())
        if index is None:
            self.m = gl.TRIANGLE_STRIP
            self.va = ctx.vertex_array(
                ball, [(quadv, "2f", "corner"), (self.v, "4f 4f /i", "pr", "al")]
            )
            self.n = len(data)
        else:
            self.m = gl.TRIANGLES
            self.n = 1
            self.idx = ctx.buffer(index.astype("u4").tobytes())
            self.va = ctx.vertex_array(
                mesh, [(self.v, "3f 3f 3f", "xyz", "n", "col")], self.idx
            )

    def draw(self, T=(0, 0, 0), s=1, R=None, stretch=(1, 1, 1)):
        if R is None:
            R = np.eye(3)
        p = self.va.program
        if hasattr(self, "idx"):
            p["stretch"] = tuple(stretch)
        p["R"].write(R.T.astype("f4").tobytes())
        p["T"] = tuple(T)
        p["scale"] = s
        self.va.render(self.m, instances=self.n)

    def release(self):
        self.va.release()
        self.v.release()
        if hasattr(self, "idx"):
            self.idx.release()


def show(items):
    if len(items):
        ob = Object(items)
        ob.draw()
        ob.release()
