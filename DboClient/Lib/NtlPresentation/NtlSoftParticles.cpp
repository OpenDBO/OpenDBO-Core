#include "precomp_ntlpresentation.h"
#include "NtlSoftParticles.h"

#include <d3dx9.h>
#include <math.h>
#include <string.h>

#include "NtlPLGlobal.h"
#include "NtlResourceComponentSystem.h"
#include "NtlDebug.h"

#include "NtlSoftParticlesShader.h"

// View / projection of the camera being rendered (d3d9device.c, set at every camera BeginUpdate).
// RwD3D9GetTransform(D3DTS_VIEW / D3DTS_PROJECTION) can return a stale cache in later passes.
extern "C" D3DMATRIX _RwD3D9D3D9ViewTransform;
extern "C" D3DMATRIX _RwD3D9D3D9ProjTransform;
// D3D9 driver (Ntl_Plugin_World\driver\d3d9).
extern "C" int RwD3D9WorldDepthRequest(void);
extern "C" IDirect3DTexture9* RwD3D9WorldDepthTexture(void);
extern "C" int RwD3D9HookDraws(void* const* hooks, void** originals);
extern "C" RwRaster* _rwD3D9RWGetRasterStage(RwUInt32 stage);
// RenderWare's cache of what is bound (the draw macros read and write the same variables).
extern "C" RwUInt32 _rwD3D9LastFVFUsed;
extern "C" void* _rwD3D9LastVertexDeclarationUsed;
extern "C" void* _rwD3D9LastVertexShaderUsed;
extern "C" void* _rwD3D9LastPixelShaderUsed;

namespace
{
    template <class T> void SafeRelease(T*& p) { if (p) { p->Release(); p = NULL; } }

    const DWORD kDepthSampler = 15;   // pixel shader only: RenderWare's stage cache stops at 7
    const int kLayoutCache = 16;

    // Vertex inputs of the draw: position (3 floats) in stream 0, optional diffuse colour and uv0 (2 floats).
    struct SLayout { bool ok, diffuse, uv, specular; };

    typedef HRESULT (STDMETHODCALLTYPE* DrawPrimitiveFn)(IDirect3DDevice9*, D3DPRIMITIVETYPE, UINT, UINT);
    typedef HRESULT (STDMETHODCALLTYPE* DrawIndexedPrimitiveFn)(IDirect3DDevice9*, D3DPRIMITIVETYPE, INT, UINT, UINT, UINT, UINT);
    typedef HRESULT (STDMETHODCALLTYPE* DrawPrimitiveUPFn)(IDirect3DDevice9*, D3DPRIMITIVETYPE, UINT, CONST void*, UINT);
    typedef HRESULT (STDMETHODCALLTYPE* DrawIndexedPrimitiveUPFn)(IDirect3DDevice9*, D3DPRIMITIVETYPE, UINT, UINT, UINT, CONST void*, D3DFORMAT, CONST void*, UINT);

    struct SState
    {
        IDirect3DVertexShader9* vs;
        IDirect3DPixelShader9* ps;
        bool tried;                  // one attempt per device; failure keeps the original effects
        bool hooked;                 // draw entries routed through this module
        void* originals[4];          // never cleared: the vtable keeps pointing at the hooks
        bool frameReady;             // BeginFrame: option on, shaders, hooks and INTZ depth

        // Between BeginEffect() and EndEffect().
        bool scope;
        IDirect3DDevice9* device;
        IDirect3DTexture9* depth;
        IDirect3DSurface9* depthSurface;   // referenced while the scope lasts
        D3DXMATRIX view, viewProj;
        float depthInfo[4];
        float invRange;

        // One replaced draw: what Finish() puts back (RenderWare's cached values).
        DWORD zEnable, fogEnable, alphaTest;

        // Vertex declarations already inspected (CurrentLayout).
        void* layoutKey[kLayoutCache];
        SLayout layout[kLayoutCache];
        int layoutNext;
    };
    SState g = {};

    bool g_enabled = false;
    int g_rangeCm = 40;

    IDirect3DDevice9* Device() { return static_cast<IDirect3DDevice9*>(RwD3D9GetCurrentD3DDevice()); }

    void Disable(const char* reason)
    {
        DBO_WARNING_MESSAGE(reason);
        SafeRelease(g.vs); SafeRelease(g.ps);
        g.tried = true;
        g.frameReady = false;
    }

    bool Compile(const char* entry, const char* profile, ID3DXBuffer** code)
    {
        ID3DXBuffer* errors = NULL;
        const HRESULT hr = D3DXCompileShader(SOFT_PARTICLES_SHADER_SOURCE, (UINT)(sizeof(SOFT_PARTICLES_SHADER_SOURCE) - 1),
                                             NULL, NULL, entry, profile, 0, code, &errors, NULL);
        if (errors)
        {
            OutputDebugStringA((const char*)errors->GetBufferPointer());
            errors->Release();
        }
        return SUCCEEDED(hr) && *code;
    }

    bool EnsureObjects(IDirect3DDevice9* device)
    {
        if (g.vs && g.ps) return true;
        if (g.tried || !device) return false;
        g.tried = true;
        D3DCAPS9 caps = {};
        if (FAILED(device->GetDeviceCaps(&caps)) || caps.PixelShaderVersion < D3DPS_VERSION(3, 0) ||
            caps.VertexShaderVersion < D3DVS_VERSION(3, 0))
        { DBO_WARNING_MESSAGE("Soft particles: unavailable (shader model 3 required)"); return false; }
        ID3DXBuffer* vsCode = NULL;
        ID3DXBuffer* psCode = NULL;
        bool ok = Compile("vs_main", "vs_3_0", &vsCode) && Compile("ps_main", "ps_3_0", &psCode);
        ok = ok && SUCCEEDED(device->CreateVertexShader(static_cast<const DWORD*>(vsCode->GetBufferPointer()), &g.vs)) && g.vs;
        ok = ok && SUCCEEDED(device->CreatePixelShader(static_cast<const DWORD*>(psCode->GetBufferPointer()), &g.ps)) && g.ps;
        SafeRelease(vsCode);
        SafeRelease(psCode);
        if (!ok) { Disable("Soft particles: unavailable (shader creation failed)"); return false; }
        return true;
    }

    DWORD RS(D3DRENDERSTATETYPE state) { RwUInt32 value = 0; RwD3D9GetRenderState(state, &value); return value; }
    DWORD TSS(RwUInt32 stage, D3DTEXTURESTAGESTATETYPE type) { RwUInt32 value = 0; RwD3D9GetTextureStageState(stage, type, &value); return value; }
    float AsFloat(DWORD bits) { float f; memcpy(&f, &bits, sizeof(f)); return f; }

    // Weights of (texture, diffuse, texture factor) for one stage 0 argument; false for anything else
    // (specular, temp, constant, complement / alpha-replicate modifiers).
    bool Arg(DWORD arg, float* w, bool& usesTexture)
    {
        w[0] = w[1] = w[2] = w[3] = 0.f;
        switch (arg)
        {
        case D3DTA_TEXTURE: w[0] = 1.f; usesTexture = true; return true;
        case D3DTA_DIFFUSE:
        case D3DTA_CURRENT: w[1] = 1.f; return true;    // stage 0: current is the diffuse colour
        case D3DTA_TFACTOR: w[2] = 1.f; return true;
        default: return false;
        }
    }

    // result = saturate((k.x * arg1 + k.y * arg2 + k.z * arg1 * arg2 + k.w) * scale)
    bool Op(DWORD op, float* k, float& scale)
    {
        k[0] = k[1] = k[2] = k[3] = 0.f;
        scale = 1.f;
        switch (op)
        {
        case D3DTOP_SELECTARG1: k[0] = 1.f; return true;
        case D3DTOP_SELECTARG2: k[1] = 1.f; return true;
        case D3DTOP_MODULATE: k[2] = 1.f; return true;
        case D3DTOP_MODULATE2X: k[2] = 1.f; scale = 2.f; return true;
        case D3DTOP_MODULATE4X: k[2] = 1.f; scale = 4.f; return true;
        case D3DTOP_ADD: k[0] = k[1] = 1.f; return true;
        case D3DTOP_ADDSIGNED: k[0] = k[1] = 1.f; k[3] = -.5f; return true;
        case D3DTOP_ADDSIGNED2X: k[0] = k[1] = 1.f; k[3] = -.5f; scale = 2.f; return true;
        case D3DTOP_SUBTRACT: k[0] = 1.f; k[1] = -1.f; return true;
        default: return false;
        }
    }

    // One colour or alpha channel of stage 0: the op and only the arguments it reads.
    bool Channel(DWORD op, DWORD arg1, DWORD arg2, float* w1, float* w2, float* k, float& scale, bool& usesTexture)
    {
        if (!Op(op, k, scale)) return false;
        w1[0] = w1[1] = w1[2] = w1[3] = 0.f;
        w2[0] = w2[1] = w2[2] = w2[3] = 0.f;
        if ((k[0] != 0.f || k[2] != 0.f) && !Arg(arg1, w1, usesTexture)) return false;
        if ((k[1] != 0.f || k[2] != 0.f) && !Arg(arg2, w2, usesTexture)) return false;
        return true;
    }

    void Columns(const D3DXMATRIX& m, float* out, int count)
    {
        for (int column = 0; column < count; ++column)
            for (int row = 0; row < 4; ++row)
                out[column * 4 + row] = m.m[row][column];
    }

    bool LayoutFromFvf(DWORD fvf, SLayout& layout)
    {
        if ((fvf & D3DFVF_POSITION_MASK) != D3DFVF_XYZ)
            return false;
        const DWORD texCount = (fvf & D3DFVF_TEXCOUNT_MASK) >> D3DFVF_TEXCOUNT_SHIFT;
        if (texCount && (fvf & (3 << 16)) != D3DFVF_TEXCOORDSIZE2(0))
            return false;
        layout.diffuse = (fvf & D3DFVF_DIFFUSE) != 0;
        layout.uv = texCount != 0;
        layout.specular = (fvf & D3DFVF_SPECULAR) != 0;
        return true;
    }

    // RenderWare's Im3D (nodeD3D9SubmitNoLight.c) and some plugins bind declarations instead of an FVF.
    bool LayoutFromDeclaration(IDirect3DVertexDeclaration9* declaration, SLayout& layout)
    {
        D3DVERTEXELEMENT9 elements[MAXD3DDECLLENGTH + 1];
        UINT count = MAXD3DDECLLENGTH + 1;
        if (FAILED(declaration->GetDeclaration(elements, &count)))
            return false;
        bool position = false;
        layout.diffuse = layout.uv = layout.specular = false;
        for (UINT i = 0; i < count && elements[i].Stream != 0xff; ++i)
        {
            const D3DVERTEXELEMENT9& e = elements[i];
            switch (e.Usage)
            {
            case D3DDECLUSAGE_POSITION:
                if (e.UsageIndex != 0) break;
                if (e.Stream != 0 || e.Type != D3DDECLTYPE_FLOAT3) return false;
                position = true; break;
            case D3DDECLUSAGE_COLOR:
                if (e.UsageIndex == 1) { layout.specular = true; break; }
                if (e.UsageIndex != 0) break;
                if (e.Type != D3DDECLTYPE_D3DCOLOR) return false;
                layout.diffuse = true; break;
            case D3DDECLUSAGE_TEXCOORD:
                if (e.UsageIndex != 0) break;
                if (e.Type != D3DDECLTYPE_FLOAT2) return false;
                layout.uv = true; break;
            case D3DDECLUSAGE_NORMAL:
            case D3DDECLUSAGE_TANGENT:
            case D3DDECLUSAGE_BINORMAL:
                break;   // lighting is off: unused by the fixed function as well
            default:
                return false;   // positiont, blend weights, point size, tessellation, fog, depth
            }
        }
        return position;
    }

    bool CurrentLayout(SLayout& layout)
    {
        const DWORD fvf = _rwD3D9LastFVFUsed;
        void* const declaration = _rwD3D9LastVertexDeclarationUsed;
        if (fvf != 0xffffffff && fvf != 0)
            return LayoutFromFvf(fvf, layout);
        if (declaration == NULL || declaration == reinterpret_cast<void*>(0xffffffff))
            return false;
        // RenderWare keeps its declarations for the life of the device: remember what each one holds.
        for (int i = 0; i < kLayoutCache; ++i)
            if (g.layoutKey[i] == declaration)
            {
                layout = g.layout[i];
                return layout.ok;
            }
        layout.ok = LayoutFromDeclaration(static_cast<IDirect3DVertexDeclaration9*>(declaration), layout);
        const int slot = g.layoutNext++ % kLayoutCache;
        g.layoutKey[slot] = declaration;
        g.layout[slot] = layout;
        return layout.ok;
    }

    // The fixed-function setup of the draw about to be issued, read from RenderWare's caches (the draw
    // macro has just flushed them to the device). Sets up the shader path and returns true, or returns
    // false with nothing changed (the original draw then runs exactly as it always did).
    bool Prepare(IDirect3DDevice9* device, D3DPRIMITIVETYPE type)
    {
        if (type != D3DPT_TRIANGLELIST && type != D3DPT_TRIANGLESTRIP && type != D3DPT_TRIANGLEFAN)
            return false;
        if (_rwD3D9LastVertexShaderUsed != NULL || _rwD3D9LastPixelShaderUsed != NULL)
            return false;
        SLayout layout;
        if (!CurrentLayout(layout))
            return false;

        // Blending: what the fade scales so that the sprite vanishes into what is behind it.
        if (!RS(D3DRS_ALPHABLENDENABLE) || RS(D3DRS_SEPARATEALPHABLENDENABLE) || RS(D3DRS_BLENDOP) != D3DBLENDOP_ADD)
            return false;
        const DWORD src = RS(D3DRS_SRCBLEND), dst = RS(D3DRS_DESTBLEND);
        float soft[4] = { 0.f, 0.f, 0.f, g.invRange };   // colour weight, alpha weight, neutral colour, 1 / range
        if (src == D3DBLEND_SRCALPHA && (dst == D3DBLEND_INVSRCALPHA || dst == D3DBLEND_ONE))
            soft[1] = 1.f;
        else if (src == D3DBLEND_ONE && (dst == D3DBLEND_ONE || dst == D3DBLEND_INVSRCCOLOR))
            soft[0] = 1.f;
        else if (src == D3DBLEND_ONE && dst == D3DBLEND_INVSRCALPHA)
            soft[0] = soft[1] = 1.f;
        else if ((src == D3DBLEND_ZERO && dst == D3DBLEND_SRCCOLOR) || (src == D3DBLEND_DESTCOLOR && dst == D3DBLEND_ZERO))
        { soft[0] = 1.f; soft[2] = 1.f; }
        else
            return false;

        // Depth: tested, not written (the shader replaces the test; nothing could write the unbound depth).
        const DWORD zFunc = RS(D3DRS_ZFUNC);
        if (!RS(D3DRS_ZENABLE) || RS(D3DRS_ZWRITEENABLE) || RS(D3DRS_STENCILENABLE) ||
            (zFunc != D3DCMP_LESSEQUAL && zFunc != D3DCMP_LESS))
            return false;
        // Vertex processing the shader does not reproduce.
        if (RS(D3DRS_LIGHTING) || RS(D3DRS_VERTEXBLEND) != D3DVBF_DISABLE || RS(D3DRS_INDEXEDVERTEXBLENDENABLE) ||
            RS(D3DRS_CLIPPLANEENABLE) || RS(D3DRS_POINTSPRITEENABLE) || (layout.specular && RS(D3DRS_SPECULARENABLE)))
            return false;

        // Fog: linear only, table (depth) or vertex (depth, or distance with range fog).
        const DWORD fogEnable = RS(D3DRS_FOGENABLE);
        float fogColor[4] = { 0.f, 0.f, 0.f, 0.f }, fog[4] = { 0.f, 0.f, 0.f, 0.f };
        if (fogEnable)
        {
            const DWORD table = RS(D3DRS_FOGTABLEMODE), vertex = RS(D3DRS_FOGVERTEXMODE);
            if (table != D3DFOG_LINEAR && !(table == D3DFOG_NONE && vertex == D3DFOG_LINEAR))
                return false;
            const DWORD color = RS(D3DRS_FOGCOLOR);
            const float start = AsFloat(RS(D3DRS_FOGSTART)), end = AsFloat(RS(D3DRS_FOGEND));
            fogColor[0] = ((color >> 16) & 0xff) / 255.f; fogColor[1] = ((color >> 8) & 0xff) / 255.f;
            fogColor[2] = (color & 0xff) / 255.f; fogColor[3] = 1.f;
            fog[0] = end;
            fog[1] = end - start > 1e-4f ? 1.f / (end - start) : 1e4f;
            fog[2] = table == D3DFOG_NONE && RS(D3DRS_RANGEFOGENABLE) ? 1.f : 0.f;
        }

        // Alpha test: done in the shader on the authored alpha, before the fade.
        const DWORD alphaTest = RS(D3DRS_ALPHATESTENABLE);
        float alphaTestInfo[4] = { 0.f, 0.f, 0.f, 0.f };
        if (alphaTest)
        {
            const DWORD func = RS(D3DRS_ALPHAFUNC), ref = RS(D3DRS_ALPHAREF) & 0xff;
            if (func == D3DCMP_GREATER || (func == D3DCMP_NOTEQUAL && ref == 0))
            { alphaTestInfo[0] = 1.f; alphaTestInfo[1] = (ref + .5f) / 255.f; }
            else if (func == D3DCMP_GREATEREQUAL)
            { alphaTestInfo[0] = ref ? 1.f : 0.f; alphaTestInfo[1] = (ref - .5f) / 255.f; }
            else if (func != D3DCMP_ALWAYS)
                return false;
        }

        // Texture stages: stage 0 as described above, stage 1 off.
        if (TSS(1, D3DTSS_COLOROP) != D3DTOP_DISABLE || TSS(0, D3DTSS_TEXCOORDINDEX) != 0 ||
            TSS(0, D3DTSS_RESULTARG) != D3DTA_CURRENT)
            return false;
        const DWORD texTransform = TSS(0, D3DTSS_TEXTURETRANSFORMFLAGS);
        if (texTransform != D3DTTFF_DISABLE && texTransform != D3DTTFF_COUNT2)
            return false;
        float pc[13 * 4];
        float colorScale = 1.f, alphaScale = 1.f;
        bool usesTexture = false;
        if (!Channel(TSS(0, D3DTSS_COLOROP), TSS(0, D3DTSS_COLORARG1), TSS(0, D3DTSS_COLORARG2),
                     &pc[0 * 4], &pc[1 * 4], &pc[2 * 4], colorScale, usesTexture) ||
            !Channel(TSS(0, D3DTSS_ALPHAOP), TSS(0, D3DTSS_ALPHAARG1), TSS(0, D3DTSS_ALPHAARG2),
                     &pc[3 * 4], &pc[4 * 4], &pc[5 * 4], alphaScale, usesTexture))
            return false;
        const bool textureBound = _rwD3D9RWGetRasterStage(0) != NULL;
        if (usesTexture && textureBound && !layout.uv)
            return false;
        pc[6 * 4 + 0] = colorScale; pc[6 * 4 + 1] = alphaScale; pc[6 * 4 + 2] = textureBound ? 1.f : 0.f; pc[6 * 4 + 3] = 0.f;
        const DWORD factor = RS(D3DRS_TEXTUREFACTOR);
        pc[7 * 4 + 0] = ((factor >> 16) & 0xff) / 255.f; pc[7 * 4 + 1] = ((factor >> 8) & 0xff) / 255.f;
        pc[7 * 4 + 2] = (factor & 0xff) / 255.f; pc[7 * 4 + 3] = ((factor >> 24) & 0xff) / 255.f;
        memcpy(&pc[8 * 4], soft, sizeof(soft));
        memcpy(&pc[9 * 4], g.depthInfo, sizeof(g.depthInfo));
        memcpy(&pc[10 * 4], fogColor, sizeof(fogColor));
        memcpy(&pc[11 * 4], fog, sizeof(fog));
        memcpy(&pc[12 * 4], alphaTestInfo, sizeof(alphaTestInfo));

        // Vertex constants: the world matrix RenderWare set for this draw.
        D3DXMATRIX world, worldViewProj, worldView;
        RwD3D9GetTransform(D3DTS_WORLD, &world);
        D3DXMatrixMultiply(&worldViewProj, &world, &g.viewProj);
        D3DXMatrixMultiply(&worldView, &world, &g.view);
        float vc[10 * 4] = {};
        Columns(worldViewProj, &vc[0], 4);
        Columns(worldView, &vc[4 * 4], 3);
        if (texTransform == D3DTTFF_COUNT2)
        {
            D3DXMATRIX t;
            RwD3D9GetTransform(D3DTS_TEXTURE0, &t);
            vc[7 * 4 + 0] = t._11; vc[7 * 4 + 1] = t._21; vc[7 * 4 + 2] = t._31;
            vc[8 * 4 + 0] = t._12; vc[8 * 4 + 1] = t._22; vc[8 * 4 + 2] = t._32;
        }
        else
        {
            vc[7 * 4 + 0] = 1.f; vc[8 * 4 + 1] = 1.f;
        }
        vc[9 * 4 + 0] = layout.diffuse ? 1.f : 0.f;

        // ---- device state; Finish() puts back exactly what RenderWare has cached.
        if (FAILED(device->SetDepthStencilSurface(NULL)))
            return false;
        g.zEnable = RS(D3DRS_ZENABLE);
        g.fogEnable = fogEnable;
        g.alphaTest = alphaTest;
        device->SetRenderState(D3DRS_ZENABLE, D3DZB_FALSE);
        if (fogEnable) device->SetRenderState(D3DRS_FOGENABLE, FALSE);      // the pixel shader fogs
        if (alphaTest) device->SetRenderState(D3DRS_ALPHATESTENABLE, FALSE); // the pixel shader tests
        device->SetVertexShader(g.vs);
        device->SetPixelShader(g.ps);
        device->SetTexture(kDepthSampler, g.depth);
        device->SetVertexShaderConstantF(0, vc, 10);
        device->SetPixelShaderConstantF(0, pc, 13);
        return true;
    }

    void Finish(IDirect3DDevice9* device)
    {
        device->SetTexture(kDepthSampler, NULL);   // never leave the INTZ depth bound as a texture
        device->SetVertexShader(NULL);
        device->SetPixelShader(NULL);
        device->SetRenderState(D3DRS_ZENABLE, g.zEnable);
        if (g.fogEnable) device->SetRenderState(D3DRS_FOGENABLE, g.fogEnable);
        if (g.alphaTest) device->SetRenderState(D3DRS_ALPHATESTENABLE, g.alphaTest);
        device->SetDepthStencilSurface(g.depthSurface);
    }

    bool Wanted(IDirect3DDevice9* self)
    {
        return g.scope && self == g.device;
    }

    HRESULT STDMETHODCALLTYPE HookDrawPrimitive(IDirect3DDevice9* self, D3DPRIMITIVETYPE type, UINT startVertex, UINT primitiveCount)
    {
        const DrawPrimitiveFn original = reinterpret_cast<DrawPrimitiveFn>(g.originals[0]);
        if (!Wanted(self) || !Prepare(self, type))
            return original(self, type, startVertex, primitiveCount);
        const HRESULT hr = original(self, type, startVertex, primitiveCount);
        Finish(self);
        return hr;
    }

    HRESULT STDMETHODCALLTYPE HookDrawIndexedPrimitive(IDirect3DDevice9* self, D3DPRIMITIVETYPE type, INT baseVertexIndex,
                                                       UINT minVertexIndex, UINT numVertices, UINT startIndex, UINT primitiveCount)
    {
        const DrawIndexedPrimitiveFn original = reinterpret_cast<DrawIndexedPrimitiveFn>(g.originals[1]);
        if (!Wanted(self) || !Prepare(self, type))
            return original(self, type, baseVertexIndex, minVertexIndex, numVertices, startIndex, primitiveCount);
        const HRESULT hr = original(self, type, baseVertexIndex, minVertexIndex, numVertices, startIndex, primitiveCount);
        Finish(self);
        return hr;
    }

    HRESULT STDMETHODCALLTYPE HookDrawPrimitiveUP(IDirect3DDevice9* self, D3DPRIMITIVETYPE type, UINT primitiveCount,
                                                  CONST void* vertices, UINT stride)
    {
        const DrawPrimitiveUPFn original = reinterpret_cast<DrawPrimitiveUPFn>(g.originals[2]);
        if (!Wanted(self) || !Prepare(self, type))
            return original(self, type, primitiveCount, vertices, stride);
        const HRESULT hr = original(self, type, primitiveCount, vertices, stride);
        Finish(self);
        return hr;
    }

    HRESULT STDMETHODCALLTYPE HookDrawIndexedPrimitiveUP(IDirect3DDevice9* self, D3DPRIMITIVETYPE type, UINT minVertexIndex,
                                                         UINT numVertices, UINT primitiveCount, CONST void* indices,
                                                         D3DFORMAT indexFormat, CONST void* vertices, UINT stride)
    {
        const DrawIndexedPrimitiveUPFn original = reinterpret_cast<DrawIndexedPrimitiveUPFn>(g.originals[3]);
        if (!Wanted(self) || !Prepare(self, type))
            return original(self, type, minVertexIndex, numVertices, primitiveCount, indices, indexFormat, vertices, stride);
        const HRESULT hr = original(self, type, minVertexIndex, numVertices, primitiveCount, indices, indexFormat, vertices, stride);
        Finish(self);
        return hr;
    }

    bool SoftType(int systemType)
    {
        switch (systemType)
        {
        case CNtlResourceComponentSystem::RESOURCE_SYSTEMTYPE_PARTICLE:
        case CNtlResourceComponentSystem::RESOURCE_SYSTEMTYPE_BEAM:
        case CNtlResourceComponentSystem::RESOURCE_SYSTEMTYPE_HURRICANE:
        case CNtlResourceComponentSystem::RESOURCE_SYSTEMTYPE_LIGHTNING:
        case CNtlResourceComponentSystem::RESOURCE_SYSTEMTYPE_LINE:
            return true;
        default:
            // Decals and upgrade glows lie on a surface, meshes and traces hug the body that carries
            // them, post effects are screen space: a depth fade would eat them.
            return false;
        }
    }
}

void NtlSoftParticles::SetOptions(bool enabled, int rangeCm)
{
    g_enabled = enabled;
    g_rangeCm = rangeCm < 5 ? 5 : rangeCm > 400 ? 400 : rangeCm;
}

void NtlSoftParticles::BeginFrame()
{
    g.frameReady = false;
    if (!g_enabled)
        return;
    IDirect3DDevice9* device = Device();
    if (!device || RwCameraGetCurrentCamera() || !EnsureObjects(device))
        return;
    // Creates the sampleable depth on demand (no restart needed); false without INTZ support.
    if (!RwD3D9WorldDepthRequest())
        return;
    if (!g.hooked)
    {
        static void* const hooks[4] = {
            reinterpret_cast<void*>(&HookDrawPrimitive), reinterpret_cast<void*>(&HookDrawIndexedPrimitive),
            reinterpret_cast<void*>(&HookDrawPrimitiveUP), reinterpret_cast<void*>(&HookDrawIndexedPrimitiveUP) };
        if (!RwD3D9HookDraws(hooks, g.originals))
        {
            Disable("Soft particles: unavailable (draw hook failed)");
            return;
        }
        g.hooked = true;
    }
    g.frameReady = true;
}

bool NtlSoftParticles::BeginEffect(int systemType)
{
    if (!g.frameReady || g.scope || !SoftType(systemType))
        return false;
    if (!CNtlPLGlobal::m_RwCamera || RwCameraGetCurrentCamera() != CNtlPLGlobal::m_RwCamera)
        return false;
    IDirect3DDevice9* device = Device();
    IDirect3DTexture9* depth = RwD3D9WorldDepthTexture();   // re-queried every time (reset-safe)
    if (!device || !depth || !g.vs || !g.ps)
        return false;

    D3DXMATRIX projection;
    memcpy(&projection, &_RwD3D9D3D9ProjTransform, sizeof(projection));
    // Perspective camera only: clip w is the view depth, and the depth buffer converts back with _33 / _43.
    if (fabsf(projection._34 - 1.f) > 1e-3f || fabsf(projection._44) > 1e-5f || fabsf(projection._43) < 1e-7f)
        return false;

    // The world depth must be the INTZ texture, and it must be what is bound right now.
    D3DSURFACE_DESC depthDesc = {};
    IDirect3DSurface9* level = NULL;
    IDirect3DSurface9* bound = NULL;
    const bool depthOk = SUCCEEDED(depth->GetLevelDesc(0, &depthDesc)) && depthDesc.Width && depthDesc.Height &&
                         SUCCEEDED(depth->GetSurfaceLevel(0, &level)) && SUCCEEDED(device->GetDepthStencilSurface(&bound)) &&
                         level == bound;
    SafeRelease(level);
    if (!depthOk) { SafeRelease(bound); return false; }

    memcpy(&g.view, &_RwD3D9D3D9ViewTransform, sizeof(g.view));
    D3DXMatrixMultiply(&g.viewProj, &g.view, &projection);
    g.depthInfo[0] = 1.f / depthDesc.Width; g.depthInfo[1] = 1.f / depthDesc.Height;
    g.depthInfo[2] = projection._43; g.depthInfo[3] = projection._33;
    g.invRange = 100.f / (float)g_rangeCm;   // cm -> world units (m)

    device->SetSamplerState(kDepthSampler, D3DSAMP_ADDRESSU, D3DTADDRESS_CLAMP);
    device->SetSamplerState(kDepthSampler, D3DSAMP_ADDRESSV, D3DTADDRESS_CLAMP);
    device->SetSamplerState(kDepthSampler, D3DSAMP_MINFILTER, D3DTEXF_POINT);
    device->SetSamplerState(kDepthSampler, D3DSAMP_MAGFILTER, D3DTEXF_POINT);
    device->SetSamplerState(kDepthSampler, D3DSAMP_MIPFILTER, D3DTEXF_NONE);
    device->SetSamplerState(kDepthSampler, D3DSAMP_SRGBTEXTURE, FALSE);

    g.device = device;
    g.depth = depth;
    g.depthSurface = bound;   // keeps its reference until EndEffect
    g.scope = true;
    return true;
}

void NtlSoftParticles::EndEffect()
{
    if (!g.scope)
        return;
    g.scope = false;
    g.device = NULL;
    g.depth = NULL;
    SafeRelease(g.depthSurface);
}

void NtlSoftParticles::Release()
{
    EndEffect();
    SafeRelease(g.vs);
    SafeRelease(g.ps);
    g.tried = false;
    g.frameReady = false;
    memset(g.layoutKey, 0, sizeof(g.layoutKey));   // declarations die with the device
    g.hooked = false;   // a recreated device is hooked again (idempotent for the same vtable)
}
