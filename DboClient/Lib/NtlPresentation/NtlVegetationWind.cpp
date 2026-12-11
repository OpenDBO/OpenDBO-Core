#include "precomp_ntlpresentation.h"
#include "NtlVegetationWind.h"

#include <d3dx9.h>
#include <map>
#include <math.h>
#include <string.h>

#include "NtlAtomic.h"
#include "NtlPLEntity.h"
#include "NtlPLObject.h"
#include "NtlPLObjectType.h"

#include "NtlVegetationWindShader.h"

// View/projection of the camera being rendered (d3d9device.c, set at every camera BeginUpdate).
// Not RwD3D9GetTransform(D3DTS_VIEW / D3DTS_PROJECTION): that cache can be stale mid-frame.
extern "C" D3DMATRIX _RwD3D9D3D9ViewTransform;
extern "C" D3DMATRIX _RwD3D9D3D9ProjTransform;
// D3D9 driver (Ntl_Plugin_World\driver\d3d9).
extern "C" void (*_rwD3D9WindPreDrawHook)(void);   // d3d9rendst.c, before every draw
extern "C" void* _rwD3D9LastVertexShaderUsed;             // shader RenderWare last set (NULL = fixed function)
extern "C" void* _rwD3D9LastVertexDeclarationUsed;
extern "C" void RwD3D9GetLastMaterial(void* material);
extern "C" RwBool RwD3D9RasterHasAlpha(const RwRaster* raster);
extern "C" RwInt32 RwD3D9GetLightCount(void);
extern "C" RwBool RwD3D9GetLightEnabled(RwInt32 index);

namespace
{
// Tuning; the player only sets the strength (WIND_STRENGTH 50 = these values).
const float kGrassSway      = 0.11f;  // grass tip travel, fraction of the model height
const float kGrassFlutter   = 0.02f;
const float kLeafSway       = 0.010f; // canopy travel, fraction of the model height ...
const float kLeafSwayMax    = 0.30f;  // ... capped (metres)
const float kLeafFlutter    = 0.03f;  // metres
const float kLeafStart      = 0.30f;  // the lower 30 % of a tree model (trunk) never moves
const int   kMaxLights      = 8;

// Constant registers of vegetation_wind.hlsl.
const int kRegViewProj = 0, kRegDraw = 4, kRegDrawCount = 9, kRegViewZ = 13, kRegScopeTailCount = 4;
const int kRegLit = 17, kRegLights = 22;

enum EMode { MODE_NONE, MODE_GRASS, MODE_FOLIAGE };

struct SState
{
    bool tried;
    void* vs[4];                       // [normal * 2 + colour]
    std::map<void*, int> layouts;      // vertex declaration -> variant, -1 = not drawable by the shader

    EMode mode;
    float time, dirX, dirZ, strength;
    D3DXMATRIX viewProj;
    float scopeTail[kRegScopeTailCount * 4]; // c13..c16
    bool scopeUploaded;                // c0..c3 and c13..c16 are on the device for this scope
    float lit[(5 + kMaxLights * 4) * 4];
    int litRegisters;
    bool litUploaded;
    float modelHeight;                 // grass: object units from the root
    float treeHeight;                  // foliage: object units from the origin
    bool hasPlane, planeInClip;
    D3DXPLANE worldPlane, clipPlane;
};
SState g = {};

bool g_enabled = false;
int g_strength = 50;

IDirect3DDevice9* Device() { return static_cast<IDirect3DDevice9*>(RwD3D9GetCurrentD3DDevice()); }

// Matrix helpers the minimal d3dx9math.h does not declare.
bool Invert(D3DXMATRIX* out, const D3DXMATRIX* in)
{
    const float* m = &in->_11;
    float inv[16];
    inv[0]  =  m[5]*m[10]*m[15] - m[5]*m[11]*m[14] - m[9]*m[6]*m[15] + m[9]*m[7]*m[14] + m[13]*m[6]*m[11] - m[13]*m[7]*m[10];
    inv[4]  = -m[4]*m[10]*m[15] + m[4]*m[11]*m[14] + m[8]*m[6]*m[15] - m[8]*m[7]*m[14] - m[12]*m[6]*m[11] + m[12]*m[7]*m[10];
    inv[8]  =  m[4]*m[9]*m[15]  - m[4]*m[11]*m[13] - m[8]*m[5]*m[15] + m[8]*m[7]*m[13] + m[12]*m[5]*m[11] - m[12]*m[7]*m[9];
    inv[12] = -m[4]*m[9]*m[14]  + m[4]*m[10]*m[13] + m[8]*m[5]*m[14] - m[8]*m[6]*m[13] - m[12]*m[5]*m[10] + m[12]*m[6]*m[9];
    inv[1]  = -m[1]*m[10]*m[15] + m[1]*m[11]*m[14] + m[9]*m[2]*m[15] - m[9]*m[3]*m[14] - m[13]*m[2]*m[11] + m[13]*m[3]*m[10];
    inv[5]  =  m[0]*m[10]*m[15] - m[0]*m[11]*m[14] - m[8]*m[2]*m[15] + m[8]*m[3]*m[14] + m[12]*m[2]*m[11] - m[12]*m[3]*m[10];
    inv[9]  = -m[0]*m[9]*m[15]  + m[0]*m[11]*m[13] + m[8]*m[1]*m[15] - m[8]*m[3]*m[13] - m[12]*m[1]*m[11] + m[12]*m[3]*m[9];
    inv[13] =  m[0]*m[9]*m[14]  - m[0]*m[10]*m[13] - m[8]*m[1]*m[14] + m[8]*m[2]*m[13] + m[12]*m[1]*m[10] - m[12]*m[2]*m[9];
    inv[2]  =  m[1]*m[6]*m[15]  - m[1]*m[7]*m[14]  - m[5]*m[2]*m[15] + m[5]*m[3]*m[14] + m[13]*m[2]*m[7]  - m[13]*m[3]*m[6];
    inv[6]  = -m[0]*m[6]*m[15]  + m[0]*m[7]*m[14]  + m[4]*m[2]*m[15] - m[4]*m[3]*m[14] - m[12]*m[2]*m[7]  + m[12]*m[3]*m[6];
    inv[10] =  m[0]*m[5]*m[15]  - m[0]*m[7]*m[13]  - m[4]*m[1]*m[15] + m[4]*m[3]*m[13] + m[12]*m[1]*m[7]  - m[12]*m[3]*m[5];
    inv[14] = -m[0]*m[5]*m[14]  + m[0]*m[6]*m[13]  + m[4]*m[1]*m[14] - m[4]*m[2]*m[13] - m[12]*m[1]*m[6]  + m[12]*m[2]*m[5];
    inv[3]  = -m[1]*m[6]*m[11]  + m[1]*m[7]*m[10]  + m[5]*m[2]*m[11] - m[5]*m[3]*m[10] - m[9]*m[2]*m[7]   + m[9]*m[3]*m[6];
    inv[7]  =  m[0]*m[6]*m[11]  - m[0]*m[7]*m[10]  - m[4]*m[2]*m[11] + m[4]*m[3]*m[10] + m[8]*m[2]*m[7]   - m[8]*m[3]*m[6];
    inv[11] = -m[0]*m[5]*m[11]  + m[0]*m[7]*m[9]   + m[4]*m[1]*m[11] - m[4]*m[3]*m[9]  - m[8]*m[1]*m[7]   + m[8]*m[3]*m[5];
    inv[15] =  m[0]*m[5]*m[10]  - m[0]*m[6]*m[9]   - m[4]*m[1]*m[10] + m[4]*m[2]*m[9]  + m[8]*m[1]*m[6]   - m[8]*m[2]*m[5];
    const double det = (double)m[0] * inv[0] + (double)m[1] * inv[4] + (double)m[2] * inv[8] + (double)m[3] * inv[12];
    if (fabs(det) < 1e-30)
        return false;
    const float k = (float)(1.0 / det);
    float* o = &out->_11;
    for (int i = 0; i < 16; ++i)
        o[i] = inv[i] * k;
    return true;
}

void Transpose(D3DXMATRIX* out, const D3DXMATRIX* in)
{
    const D3DXMATRIX copy = *in;
    for (int r = 0; r < 4; ++r)
        for (int c = 0; c < 4; ++c)
            out->m[r][c] = copy.m[c][r];
}

// Row vector (a, b, c, d) times the matrix, as D3DXPlaneTransform.
void TransformPlane(D3DXPLANE* out, const D3DXPLANE* p, const D3DXMATRIX* m)
{
    const D3DXPLANE in = *p;
    out->a = in.a * m->_11 + in.b * m->_21 + in.c * m->_31 + in.d * m->_41;
    out->b = in.a * m->_12 + in.b * m->_22 + in.c * m->_32 + in.d * m->_42;
    out->c = in.a * m->_13 + in.b * m->_23 + in.c * m->_33 + in.d * m->_43;
    out->d = in.a * m->_14 + in.b * m->_24 + in.c * m->_34 + in.d * m->_44;
}

RwUInt32 RenderState(RwUInt32 state)
{
    RwUInt32 value = 0;
    RwD3D9GetRenderState(state, &value);
    return value;
}

// RenderWare's cache starts every state at 0xffffffff ("unknown") and only sets some of them at
// start-up; until a state is first set the device holds the Direct3D default. Only for the states
// below, whose valid values never are 0xffffffff.
RwUInt32 RenderStateOr(RwUInt32 state, RwUInt32 deviceDefault)
{
    const RwUInt32 value = RenderState(state);
    return value == 0xffffffffu ? deviceDefault : value;
}

RwUInt32 StageState(RwUInt32 stage, RwUInt32 type)
{
    RwUInt32 value = 0xffffffffu;
    RwD3D9GetTextureStageState(stage, type, &value);
    if (value != 0xffffffffu)
        return value;
    switch (type)
    {
    case D3DTSS_COLOROP:               return stage == 0 ? D3DTOP_MODULATE : D3DTOP_DISABLE;
    case D3DTSS_ALPHAOP:               return stage == 0 ? D3DTOP_SELECTARG1 : D3DTOP_DISABLE;
    case D3DTSS_COLORARG1:
    case D3DTSS_ALPHAARG1:             return D3DTA_TEXTURE;
    case D3DTSS_TEXCOORDINDEX:         return stage;
    case D3DTSS_TEXTURETRANSFORMFLAGS: return D3DTTFF_DISABLE;
    default:                           return D3DTA_CURRENT; // COLORARG0/2, ALPHAARG0/2
    }
}

float AsFloat(RwUInt32 bits) { float f; memcpy(&f, &bits, sizeof(f)); return f; }

void ColorOf(D3DCOLOR c, float* out)
{
    out[0] = ((c >> 16) & 0xff) / 255.f; out[1] = ((c >> 8) & 0xff) / 255.f; out[2] = (c & 0xff) / 255.f;
}

bool CreateShaders()
{
    if (g.tried)
        return g.vs[0] != NULL;
    g.tried = true;
    const D3DCAPS9* caps = static_cast<const D3DCAPS9*>(RwD3D9GetCaps());
    if (!caps || caps->VertexShaderVersion < D3DVS_VERSION(2, 0) || caps->MaxVertexShaderConst < 64)
    {
        OutputDebugStringA("Vegetation wind: no vs_2_0; off\n");
        return false;
    }
    // Variant i = normal * 2 + colour: HAS_NORMAL and HAS_COLOR of the shader source.
    bool ok = true;
    for (int i = 0; i < 4 && ok; ++i)
    {
        const char normal[2] = { (char)('0' + i / 2), 0 };
        const char colour[2] = { (char)('0' + i % 2), 0 };
        const D3DXMACRO defines[3] = { { "HAS_NORMAL", normal }, { "HAS_COLOR", colour }, { NULL, NULL } };
        ID3DXBuffer* code = NULL;
        ID3DXBuffer* errors = NULL;
        ok = SUCCEEDED(D3DXCompileShader(VEGETATION_WIND_SHADER_SOURCE, (UINT)(sizeof(VEGETATION_WIND_SHADER_SOURCE) - 1),
                                         defines, NULL, "vs_main", "vs_2_0", 0, &code, &errors, NULL)) && code;
        if (errors)
        {
            OutputDebugStringA((const char*)errors->GetBufferPointer());
            errors->Release();
        }
        ok = ok && RwD3D9CreateVertexShader(static_cast<const RwUInt32*>(code->GetBufferPointer()), &g.vs[i]) && g.vs[i];
        if (code)
            code->Release();
    }
    if (!ok)
    {
        OutputDebugStringA("Vegetation wind: shader creation failed; off\n");
        for (int i = 0; i < 4; ++i)
        {
            if (g.vs[i])
                RwD3D9DeleteVertexShader(g.vs[i]);
            g.vs[i] = NULL;
        }
        return false;
    }
    return true;
}

bool IsOurs(void* shader)
{
    return shader && (shader == g.vs[0] || shader == g.vs[1] || shader == g.vs[2] || shader == g.vs[3]);
}

// Variant for the current vertex declaration: POSITION and TEXCOORD0 required, NORMAL / COLOR0 optional.
int Layout(void* declaration)
{
    if (!declaration || declaration == (void*)(size_t)0xffffffffu)
        return -1;
    std::map<void*, int>::iterator found = g.layouts.find(declaration);
    if (found != g.layouts.end())
        return found->second;
    D3DVERTEXELEMENT9 elements[MAXD3DDECLLENGTH + 1];
    UINT count = MAXD3DDECLLENGTH + 1;
    bool position = false, uv = false, normal = false, color = false, other = false;
    if (SUCCEEDED(static_cast<IDirect3DVertexDeclaration9*>(declaration)->GetDeclaration(elements, &count)))
    {
        for (UINT i = 0; i < count && elements[i].Stream != 0xFF; ++i)
        {
            const D3DVERTEXELEMENT9& e = elements[i];
            if (e.Usage == D3DDECLUSAGE_POSITION && e.UsageIndex == 0)
                position = true;
            else if (e.Usage == D3DDECLUSAGE_TEXCOORD && e.UsageIndex == 0)
                uv = true;
            else if (e.Usage == D3DDECLUSAGE_NORMAL && e.UsageIndex == 0)
                normal = true;
            else if (e.Usage == D3DDECLUSAGE_COLOR && e.UsageIndex == 0)
                color = true;
            else if (e.Usage == D3DDECLUSAGE_POSITIONT || e.Usage == D3DDECLUSAGE_BLENDWEIGHT ||
                     e.Usage == D3DDECLUSAGE_BLENDINDICES || (e.Usage == D3DDECLUSAGE_POSITION && e.UsageIndex > 0))
                other = true; // pre-transformed, blended or tweened: fixed function only
        }
    }
    const int variant = (position && uv && !other) ? (normal ? 2 : 0) + (color ? 1 : 0) : -1;
    g.layouts[declaration] = variant;
    return variant;
}

bool HasColor(int variant) { return (variant & 1) != 0; }

// Fixed-function state the shader reproduces: only texture stage 0 may read a texture, with
// coordinate set 0 and no texture transform; no vertex blending.
bool StatesSupported()
{
    if (RenderStateOr(D3DRS_VERTEXBLEND, D3DVBF_DISABLE) != D3DVBF_DISABLE || RenderStateOr(D3DRS_INDEXEDVERTEXBLENDENABLE, FALSE))
        return false;
    const RwUInt32 clip = RenderStateOr(D3DRS_CLIPPLANEENABLE, 0);
    if (clip && !(g.mode == MODE_GRASS && g.hasPlane && clip == D3DCLIPPLANE0))
        return false;
    for (RwUInt32 stage = 0; stage < 8; ++stage)
    {
        if (StageState(stage, D3DTSS_COLOROP) == D3DTOP_DISABLE)
            break;
        static const RwUInt32 args[6] = { D3DTSS_COLORARG0, D3DTSS_COLORARG1, D3DTSS_COLORARG2,
                                          D3DTSS_ALPHAARG0, D3DTSS_ALPHAARG1, D3DTSS_ALPHAARG2 };
        bool texture = false;
        for (int a = 0; a < 6 && !texture; ++a)
            texture = (StageState(stage, args[a]) & D3DTA_SELECTMASK) == D3DTA_TEXTURE;
        if (!texture)
            continue;
        if (stage != 0 || StageState(stage, D3DTSS_TEXCOORDINDEX) != 0 ||
            StageState(stage, D3DTSS_TEXTURETRANSFORMFLAGS) != D3DTTFF_DISABLE)
            return false;
    }
    if (g.mode == MODE_FOLIAGE)
    {
        // Leaves only: an alpha-tested draw whose texture really has alpha. Trunks and the rest stay static.
        if (RenderStateOr(D3DRS_ALPHATESTENABLE, FALSE) == FALSE)
            return false;
        RwRaster* raster = NULL;
        RwRenderStateGet(rwRENDERSTATETEXTURERASTER, (void*)&raster);
        if (!raster || !RwD3D9RasterHasAlpha(raster))
            return false;
    }
    return true;
}

// c17..: global ambient, material, material sources and lights. FALSE = state the shader does not
// reproduce (spot light, more than 8 lights, specular vertex colour as a material source).
bool BuildLighting(int variant, float* out, int& registers, int& lightCount)
{
    memset(out, 0, sizeof(g.lit));
    const bool lighting = RenderStateOr(D3DRS_LIGHTING, TRUE) != 0;
    ColorOf(RenderState(D3DRS_AMBIENT), &out[0]);
    out[3] = lighting ? 1.f : 0.f;
    D3DMATERIAL9 m;
    RwD3D9GetLastMaterial(&m);
    memcpy(&out[4], &m.Diffuse, 4 * sizeof(float));
    memcpy(&out[8], &m.Ambient, 4 * sizeof(float));
    memcpy(&out[12], &m.Emissive, 4 * sizeof(float));
    const bool colorVertex = RenderStateOr(D3DRS_COLORVERTEX, TRUE) != 0 && HasColor(variant);
    const RwUInt32 sources[3] = { RenderStateOr(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1),
                                  RenderStateOr(D3DRS_AMBIENTMATERIALSOURCE, D3DMCS_MATERIAL),
                                  RenderStateOr(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL) };
    for (int i = 0; i < 3; ++i)
    {
        if (lighting && colorVertex && sources[i] == D3DMCS_COLOR2)
            return false;
        out[16 + i] = (colorVertex && sources[i] == D3DMCS_COLOR1) ? 1.f : 0.f;
    }
    out[19] = RenderStateOr(D3DRS_NORMALIZENORMALS, FALSE) ? 1.f : 0.f;

    lightCount = 0;
    float* l = &out[20];
    if (lighting)
    {
        const RwInt32 slots = RwD3D9GetLightCount();
        for (RwInt32 i = 0; i < slots; ++i)
        {
            if (!RwD3D9GetLightEnabled(i))
                continue;
            D3DLIGHT9 light;
            RwD3D9GetLight(i, &light);
            if ((light.Type != D3DLIGHT_DIRECTIONAL && light.Type != D3DLIGHT_POINT) || lightCount == kMaxLights)
                return false;
            float* p = &l[lightCount * 16];
            p[0] = light.Diffuse.r; p[1] = light.Diffuse.g; p[2] = light.Diffuse.b;
            p[4] = light.Ambient.r; p[5] = light.Ambient.g; p[6] = light.Ambient.b;
            if (light.Type == D3DLIGHT_DIRECTIONAL)
            {
                const float len = sqrtf(light.Direction.x * light.Direction.x + light.Direction.y * light.Direction.y +
                                        light.Direction.z * light.Direction.z);
                if (len < 1e-6f)
                    continue;
                p[3] = 0.f; p[7] = 1e30f;
                p[8] = -light.Direction.x / len; p[9] = -light.Direction.y / len; p[10] = -light.Direction.z / len;
                p[11] = 1.f;
            }
            else
            {
                if (light.Attenuation0 + light.Attenuation1 + light.Attenuation2 <= 0.f)
                    return false;
                p[3] = 1.f; p[7] = light.Range;
                p[8] = light.Position.x; p[9] = light.Position.y; p[10] = light.Position.z;
                p[11] = light.Attenuation0; p[12] = light.Attenuation1; p[13] = light.Attenuation2;
            }
            ++lightCount;
        }
    }
    if (lightCount == 0)
    {
        // One light that adds nothing: the shader loop always runs at least once.
        l[7] = 1e30f; l[10] = 1.f; l[11] = 1.f;
        lightCount = 1;
    }
    registers = 5 + lightCount * 4;
    return true;
}

float Phase(float x, float z)
{
    const float h = sinf(x * 12.9898f + z * 78.233f) * 43758.5453f;
    return (h - floorf(h)) * 6.2831853f;
}

// Per draw: c4..c12 (world, normal matrix, wind, shape, pivot).
bool BuildDraw(float* c)
{
    D3DXMATRIX world, inverse;
    RwD3D9GetTransform(D3DTS_WORLD, &world);
    if (!Invert(&inverse, &world))
        return false;
    for (int r = 0; r < 3; ++r)
    {
        c[r * 4 + 0] = world.m[0][r]; c[r * 4 + 1] = world.m[1][r]; c[r * 4 + 2] = world.m[2][r]; c[r * 4 + 3] = world.m[3][r];
        c[12 + r * 4 + 0] = inverse.m[r][0]; c[12 + r * 4 + 1] = inverse.m[r][1]; c[12 + r * 4 + 2] = inverse.m[r][2];
        c[12 + r * 4 + 3] = 0.f;
    }
    const float yScale = sqrtf(world._21 * world._21 + world._22 * world._22 + world._23 * world._23);
    c[24] = g.dirX; c[25] = g.dirZ; c[26] = g.time; c[27] = yScale;
    if (g.mode == MODE_GRASS)
    {
        const float h = g.modelHeight;
        c[28] = 1.f / h; c[29] = 0.f;
        c[30] = kGrassSway * g.strength * h * yScale;
        c[31] = kGrassFlutter * g.strength * h * yScale;
    }
    else
    {
        const float h = g.treeHeight;
        c[28] = 1.f / (h * (1.f - kLeafStart)); c[29] = h * kLeafStart;
        const float sway = kLeafSway * g.strength * h * yScale;
        c[30] = sway > kLeafSwayMax ? kLeafSwayMax : sway;
        c[31] = kLeafFlutter * g.strength;
    }
    c[32] = world._41; c[33] = world._42; c[34] = world._43; c[35] = Phase(world._41, world._43);
    return true;
}

void BuildScope()
{
    D3DXMATRIX view, projection;
    memcpy(&view, &_RwD3D9D3D9ViewTransform, sizeof(view)); // camera matrices: the transform cache can be stale
    memcpy(&projection, &_RwD3D9D3D9ProjTransform, sizeof(projection));
    D3DXMatrixMultiply(&g.viewProj, &view, &projection);
    D3DXMATRIX inverseView;
    if (!Invert(&inverseView, &view))
        D3DXMatrixIdentity(&inverseView);
    float* c = g.scopeTail;
    memset(c, 0, sizeof(g.scopeTail));
    c[0] = view._13; c[1] = view._23; c[2] = view._33; c[3] = view._43;          // c13 view-space depth
    c[4] = inverseView._41; c[5] = inverseView._42; c[6] = inverseView._43;      // c14 camera
    c[7] = RenderStateOr(D3DRS_RANGEFOGENABLE, FALSE) ? 1.f : 0.f;
    const float start = AsFloat(RenderState(D3DRS_FOGSTART)), end = AsFloat(RenderState(D3DRS_FOGEND));
    c[8] = end; c[9] = end - start > 1e-4f ? 1.f / (end - start) : 1e4f; c[10] = AsFloat(RenderState(D3DRS_FOGDENSITY)); // c15
    float* select = &c[12];                                                       // c16
    select[3] = 1.f;
    if (RenderStateOr(D3DRS_FOGENABLE, FALSE) && RenderStateOr(D3DRS_FOGTABLEMODE, D3DFOG_NONE) == D3DFOG_NONE)
    {
        switch (RenderStateOr(D3DRS_FOGVERTEXMODE, D3DFOG_NONE))
        {
        case D3DFOG_LINEAR: select[0] = 1.f; select[3] = 0.f; break;
        case D3DFOG_EXP:    select[1] = 1.f; select[3] = 0.f; break;
        case D3DFOG_EXP2:   select[2] = 1.f; select[3] = 0.f; break;
        default: break;
        }
    }
    if (g.hasPlane)
    {
        // Clip planes are in clip space for shader draws: p_clip = p_world * (viewProj^-1)^T.
        D3DXMATRIX inverse, inverseTranspose;
        if (Invert(&inverse, &g.viewProj))
        {
            Transpose(&inverseTranspose, &inverse);
            TransformPlane(&g.clipPlane, &g.worldPlane, &inverseTranspose);
        }
        else
            g.hasPlane = false;
    }
}

void UseWorldPlane()
{
    if (g.planeInClip)
    {
        Device()->SetClipPlane(0, (const float*)&g.worldPlane);
        g.planeInClip = false;
    }
}

void Decline()
{
    if (IsOurs(_rwD3D9LastVertexShaderUsed))
        RwD3D9SetVertexShader(NULL);
    UseWorldPlane();
}

void PreDraw()
{
    if (g.mode == MODE_NONE)
        return;
    void* wanted = _rwD3D9LastVertexShaderUsed;
    if (wanted && !IsOurs(wanted))
    {
        // Somebody else's vertex shader: our registers may be overwritten by its constants.
        g.scopeUploaded = g.litUploaded = false;
        UseWorldPlane();
        return;
    }
    const int variant = Layout(_rwD3D9LastVertexDeclarationUsed);
    if (variant < 0 || !StatesSupported())
    {
        Decline();
        return;
    }
    float lit[sizeof(g.lit) / sizeof(float)];
    int litRegisters = 0, lightCount = 0;
    float draw[kRegDrawCount * 4];
    if (!BuildLighting(variant, lit, litRegisters, lightCount) || !BuildDraw(draw))
    {
        Decline();
        return;
    }
    IDirect3DDevice9* device = Device();
    if (!g.scopeUploaded)
    {
        float viewProj[16];
        for (int r = 0; r < 4; ++r)
            for (int col = 0; col < 4; ++col)
                viewProj[col * 4 + r] = g.viewProj.m[r][col];
        device->SetVertexShaderConstantF(kRegViewProj, viewProj, 4);
        device->SetVertexShaderConstantF(kRegViewZ, g.scopeTail, kRegScopeTailCount);
        g.scopeUploaded = true;
    }
    if (!g.litUploaded || litRegisters != g.litRegisters || memcmp(lit, g.lit, litRegisters * 4 * sizeof(float)) != 0)
    {
        memcpy(g.lit, lit, litRegisters * 4 * sizeof(float));
        g.litRegisters = litRegisters;
        device->SetVertexShaderConstantF(kRegLit, g.lit, litRegisters);
        const int loop[4] = { lightCount, 0, 1, 0 };
        device->SetVertexShaderConstantI(0, loop, 1);
        g.litUploaded = true;
    }
    device->SetVertexShaderConstantF(kRegDraw, draw, kRegDrawCount);
    if (wanted != g.vs[variant])
        RwD3D9SetVertexShader(g.vs[variant]);
    if (g.hasPlane && RenderStateOr(D3DRS_CLIPPLANEENABLE, 0) && !g.planeInClip)
    {
        device->SetClipPlane(0, (const float*)&g.clipPlane);
        g.planeInClip = true;
    }
}

float Seconds()
{
    static LARGE_INTEGER frequency = {}, start = {};
    LARGE_INTEGER now;
    if (!frequency.QuadPart)
    {
        QueryPerformanceFrequency(&frequency);
        QueryPerformanceCounter(&start);
    }
    QueryPerformanceCounter(&now);
    const double seconds = (double)(now.QuadPart - start.QuadPart) / (double)(frequency.QuadPart ? frequency.QuadPart : 1);
    return (float)fmod(seconds, 4096.0);
}

// Opens a scope; false = nothing happens (option off, no shaders, nested scope).
bool Begin(EMode mode, const float* worldPlane)
{
    if (g.mode != MODE_NONE)
        return false;
    if (!g_enabled || g_strength <= 0 || !CreateShaders())
        return false;
    g.mode = mode;
    g.strength = g_strength / 50.f;
    g.time = Seconds();
    const float angle = 0.6f + 0.35f * sinf(g.time * 0.021f);
    g.dirX = cosf(angle); g.dirZ = sinf(angle);
    g.hasPlane = worldPlane != NULL;
    g.planeInClip = false;
    if (worldPlane)
    {
        g.worldPlane.a = worldPlane[0]; g.worldPlane.b = worldPlane[1];
        g.worldPlane.c = worldPlane[2]; g.worldPlane.d = worldPlane[3];
    }
    g.modelHeight = 1.f;
    BuildScope();
    g.scopeUploaded = g.litUploaded = false;
    _rwD3D9WindPreDrawHook = PreDraw;
    return true;
}

void End()
{
    _rwD3D9WindPreDrawHook = NULL;
    Decline();
    g.mode = MODE_NONE;
    g.hasPlane = false;
}

// Top of a tree model in object units, from its bounding sphere; 0 when unknown.
float AtomicTop(RpAtomic* atomic)
{
    RpGeometry* geometry = RpAtomicGetGeometry(atomic);
    if (!geometry || RpGeometryGetNumMorphTargets(geometry) <= 0)
        return 0.f;
    const RwSphere* sphere = RpMorphTargetGetBoundingSphere(RpGeometryGetMorphTarget(geometry, 0));
    return sphere ? sphere->center.y + sphere->radius : 0.f;
}
} // namespace

namespace NtlVegetationWind
{
void SetOptions(bool enabled, int strength)
{
    g_enabled = enabled;
    g_strength = strength < 0 ? 0 : strength > 100 ? 100 : strength;
}

GrassScope::GrassScope(const float* worldClipPlane)
    : m_on(Begin(MODE_GRASS, worldClipPlane))
{
}

GrassScope::~GrassScope()
{
    if (m_on)
        End();
}

void GrassScope::SetModelHeight(float height)
{
    if (m_on)
        g.modelHeight = height > 0.05f ? height : 0.05f;
}

FoliageScope::FoliageScope(RpAtomic* atomic, unsigned int ntlAtomicFlags)
    : m_on(false)
{
    if (!(ntlAtomicFlags & NTL_ALPHATEST) || (ntlAtomicFlags & NTL_FINAL_SORT) || !atomic)
        return;
    if (!g_enabled)
        return;
    CNtlPLEntity* entity = reinterpret_cast<CNtlPLEntity*>(RpNtlAtomicGetData(atomic));
    if (!entity || entity->GetClassType() != PLENTITY_OBJECT)
        return;
    CNtlPLObject* object = static_cast<CNtlPLObject*>(entity);
    if (object->GetToonData() || object->GetObjectType() != EPL_OBJECT_TYPE_OUTDOOR_OBJECT)
        return;
    const float top = AtomicTop(atomic);
    if (top < 1.f)
        return;
    if (!Begin(MODE_FOLIAGE, NULL))
        return;
    g.treeHeight = top;
    m_on = true;
}

FoliageScope::~FoliageScope()
{
    if (m_on)
        End();
}

void Release()
{
    _rwD3D9WindPreDrawHook = NULL;
    g.mode = MODE_NONE;
    if (RwD3D9GetCurrentD3DDevice())
    {
        for (int i = 0; i < 4; ++i)
        {
            if (g.vs[i])
                RwD3D9DeleteVertexShader(g.vs[i]);
        }
    }
    for (int i = 0; i < 4; ++i)
        g.vs[i] = NULL;
    g.tried = false;
    g.layouts.clear();
}
} // namespace NtlVegetationWind
