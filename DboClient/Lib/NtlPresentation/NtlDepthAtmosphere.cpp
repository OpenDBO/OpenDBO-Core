#include "precomp_ntlpresentation.h"
#include "NtlDepthAtmosphere.h"
#include "NtlDebug.h"

#include <d3dx9.h>
#include <math.h>

#include "NtlDepthAtmosphereShader.h"

// RW D3D9 driver (Ntl_Plugin_World/driver/d3d9/d3d9device.c)
extern "C" int RwD3D9WorldDepthRequest(unsigned int user);
extern "C" void RwD3D9WorldDepthRelease(unsigned int user);
extern "C" IDirect3DTexture9* RwD3D9WorldDepthTexture(void);

namespace
{
    const unsigned int kWorldDepthUser = 1u;   // this effect's bit in RwD3D9WorldDepthRequest

    template <class T> void SafeRelease(T*& p) { if (p) { p->Release(); p = NULL; } }

    // Tuning (the option only controls the strength).
    const float kHazeAtFogEnd = 0.80f;   // haze reached at the zone's fog end for a level ray, at strength 100
    const float kHazeMax      = 0.90f;   // never fully hides geometry (the fixed-function fog does that)
    const float kStartMax     = 40.f;    // metres around the camera that stay clear
    const float kStartRatio   = 0.15f;   // ... or this share of the fog range when it is short (dungeons)
    const float kHeightRatio  = 0.30f;   // height falloff scale as a share of the fog range,
    const float kHeightMin    = 30.f;    // clamped to these metres
    const float kHeightMax    = 150.f;
    const float kSkyTint      = 0.75f;   // how far upward rays take the colour of the sky behind them
    const float kFadeStart    = 0.80f;   // far-clip dissolve, as shares of the far clip distance
    const float kFadeEnd      = 0.985f;

    struct SState
    {
        bool enabled;
        int strength;
        ID3DXEffect* effect;
        IDirect3DStateBlock9* block;
        IDirect3DTexture9* sky[3];        // 1/2, 1/8 and 1/32 of the world target
        UINT skyWidth, skyHeight;         // world target size the sky copies were made for
        D3DFORMAT skyFormat;
        bool tried;                       // one attempt per device; failure keeps the original image
        RwCamera* camera;                 // armed world camera (NULL outside the world pass)
        bool fog, fogEnabled, skyDrawn, captured, applied;
        float fogColor[3], fogStart, fogEnd;
    };
    SState g = { false, 60 };

    void ReleaseSky()
    {
        for (int i = 0; i < 3; ++i) SafeRelease(g.sky[i]);
        g.skyWidth = g.skyHeight = 0;
    }

    // Stops drawing until the device is recreated / Reset (Release() clears 'tried').
    void Disable(const char* reason)
    {
        DBO_WARNING_MESSAGE(reason);
        ReleaseSky(); SafeRelease(g.block); SafeRelease(g.effect);
        g.tried = true;
    }

    // True when the depth bound right now is the INTZ world depth, i.e. the world camera renders
    // with the window-size depth/stencil surface (not with SSAA 2x, which has its own Z raster).
    bool WorldDepthBound(IDirect3DDevice9* device, IDirect3DTexture9* depth)
    {
        IDirect3DSurface9* bound = NULL;
        IDirect3DSurface9* level = NULL;
        bool same = SUCCEEDED(device->GetDepthStencilSurface(&bound)) && bound &&
                    SUCCEEDED(depth->GetSurfaceLevel(0, &level)) && level == bound;
        SafeRelease(level);
        SafeRelease(bound);
        return same;
    }

    bool Wanted()
    {
        return g.enabled && g.camera && RwCameraGetCurrentCamera() == g.camera && RwD3D9WorldDepthTexture() != NULL;
    }

    bool EnsureEffect(IDirect3DDevice9* device)
    {
        if (g.effect && g.block) return true;
        if (g.tried || !device) return false;
        g.tried = true;
        D3DCAPS9 caps = {};
        if (FAILED(device->GetDeviceCaps(&caps)) || caps.PixelShaderVersion < D3DPS_VERSION(3, 0) ||
            caps.VertexShaderVersion < D3DVS_VERSION(3, 0))
        { DBO_WARNING_MESSAGE("Depth atmosphere: unavailable (shader model 3 required)"); return false; }
        ID3DXBuffer* errors = NULL;
        HRESULT hr = D3DXCreateEffect(device, DEPTH_ATMOSPHERE_SHADER_SOURCE, (UINT)(sizeof(DEPTH_ATMOSPHERE_SHADER_SOURCE) - 1),
                                      NULL, NULL, 0, NULL, &g.effect, &errors);
        if (errors)
        {
            OutputDebugStringA((const char*)errors->GetBufferPointer());
            errors->Release();
        }
        D3DXHANDLE technique = SUCCEEDED(hr) && g.effect ? g.effect->GetTechniqueByName("Atmosphere") : NULL;
        if (!technique || FAILED(g.effect->ValidateTechnique(technique)) || FAILED(g.effect->SetTechnique(technique)) ||
            FAILED(device->CreateStateBlock(D3DSBT_ALL, &g.block)))
        { Disable("Depth atmosphere: effect unavailable"); return false; }
        return true;
    }

    bool EnsureSky(IDirect3DDevice9* device, UINT width, UINT height, D3DFORMAT format)
    {
        if (g.sky[0] && g.sky[1] && g.sky[2] && g.skyWidth == width && g.skyHeight == height && g.skyFormat == format)
            return true;
        ReleaseSky();
        static const UINT divisor[3] = { 2, 8, 32 };
        for (int i = 0; i < 3; ++i)
        {
            const UINT w = (width + divisor[i] - 1) / divisor[i], h = (height + divisor[i] - 1) / divisor[i];
            if (FAILED(device->CreateTexture(w ? w : 1, h ? h : 1, 1, D3DUSAGE_RENDERTARGET, format, D3DPOOL_DEFAULT,
                                             &g.sky[i], NULL)))
            { ReleaseSky(); return false; }
        }
        g.skyWidth = width; g.skyHeight = height; g.skyFormat = format;
        return true;
    }

    bool Stretch(IDirect3DDevice9* device, IDirect3DSurface9* source, const RECT* rect, IDirect3DTexture9* target)
    {
        IDirect3DSurface9* surface = NULL;
        if (FAILED(target->GetSurfaceLevel(0, &surface))) return false;
        const bool ok = SUCCEEDED(device->StretchRect(source, rect, surface, NULL, D3DTEXF_LINEAR));
        surface->Release();
        return ok;
    }

    bool StretchTexture(IDirect3DDevice9* device, IDirect3DTexture9* source, IDirect3DTexture9* target)
    {
        IDirect3DSurface9* surface = NULL;
        if (FAILED(source->GetSurfaceLevel(0, &surface))) return false;
        const bool ok = Stretch(device, surface, NULL, target);
        surface->Release();
        return ok;
    }

    bool Draw(IDirect3DDevice9* device, IDirect3DTexture9* depth, const D3DVIEWPORT9& viewport)
    {
        D3DSURFACE_DESC desc = {};
        if (FAILED(depth->GetLevelDesc(0, &desc)) || !desc.Width || !desc.Height) return false;
        const UINT width = viewport.Width, height = viewport.Height;
        if (!width || !height || width > desc.Width || height > desc.Height) return false;

        const float n = RwCameraGetNearClipPlane(g.camera) > 1e-4f ? RwCameraGetNearClipPlane(g.camera) : 1e-4f;
        const float f = RwCameraGetFarClipPlane(g.camera) > n * 1.001f ? RwCameraGetFarClipPlane(g.camera) : n * 1.001f;
        const RwV2d* window = RwCameraGetViewWindow(g.camera);
        const float vy = window && window->y > 0.f ? window->y : 0.57735f;
        const float vx = window && window->x > 0.f ? window->x : vy * (float)width / (float)height;
        const RwMatrix* ltm = RwFrameGetLTM(RwCameraGetFrame(g.camera));

        // Calibrated to the zone: the haze reaches its nominal amount where the zone's own fog ends.
        const float strength = g.strength * .01f;
        float range = g.fogEnabled ? g.fogEnd : f * 0.9f;
        range = range > f ? f : range; range = range < 60.f ? 60.f : range;
        const float start = kStartMax < range * kStartRatio ? kStartMax : range * kStartRatio;
        const float target = kHazeAtFogEnd * (strength < 0.f ? 0.f : strength > 1.f ? 1.f : strength);
        const float density = target > 0.f ? -logf(1.f - target) / (range - start) : 0.f;
        float heightScale = range * kHeightRatio;
        heightScale = heightScale < kHeightMin ? kHeightMin : heightScale > kHeightMax ? kHeightMax : heightScale;
        const float fogSpan = g.fogEnd - g.fogStart > 1.f ? g.fogEnd - g.fogStart : 1.f;

        const float metrics[4] = { 1.f / width, 1.f / height, (float)width, (float)height };
        const float depthScale[2] = { (float)width / desc.Width, (float)height / desc.Height };
        const float clip[4] = { n * f, f, f - n, 0.f };
        const float view[4] = { vx, vy, 0.f, 0.f };
        // RenderWare's camera "right" axis points to the left of the screen.
        const float camY[4] = { -ltm->right.y, ltm->up.y, ltm->at.y, 0.f };
        const float haze[4] = { start, density, 1.f / heightScale, kHazeMax };
        const float fogColor[4] = { g.fogColor[0], g.fogColor[1], g.fogColor[2], g.skyDrawn ? kSkyTint : 0.f };
        const float legacy[4] = { g.fogStart, 1.f / fogSpan, g.fogEnabled ? 1.f : 0.f, 0.f };
        const float fade[4] = { f * kFadeStart, 1.f / (f * (kFadeEnd - kFadeStart)), 0.f, 0.f };
        D3DSURFACE_DESC smallDesc = {};
        g.sky[2]->GetLevelDesc(0, &smallDesc);
        const float skyStep[2] = { 1.f / (smallDesc.Width ? smallDesc.Width : 1), 1.f / (smallDesc.Height ? smallDesc.Height : 1) };

        bool ok = SUCCEEDED(g.effect->SetVector("gRtMetrics", (const D3DXVECTOR4*)metrics));
        ok = SUCCEEDED(g.effect->SetFloatArray("gDepthScale", depthScale, 2)) && ok;
        ok = SUCCEEDED(g.effect->SetVector("gClip", (const D3DXVECTOR4*)clip)) && ok;
        ok = SUCCEEDED(g.effect->SetVector("gView", (const D3DXVECTOR4*)view)) && ok;
        ok = SUCCEEDED(g.effect->SetVector("gCamY", (const D3DXVECTOR4*)camY)) && ok;
        ok = SUCCEEDED(g.effect->SetVector("gHaze", (const D3DXVECTOR4*)haze)) && ok;
        ok = SUCCEEDED(g.effect->SetVector("gFogColor", (const D3DXVECTOR4*)fogColor)) && ok;
        ok = SUCCEEDED(g.effect->SetVector("gLegacyFog", (const D3DXVECTOR4*)legacy)) && ok;
        ok = SUCCEEDED(g.effect->SetVector("gFarFade", (const D3DXVECTOR4*)fade)) && ok;
        ok = SUCCEEDED(g.effect->SetFloatArray("gSkyStep", skyStep, 2)) && ok;
        ok = SUCCEEDED(g.effect->SetTexture("depthTex", depth)) && ok;
        ok = SUCCEEDED(g.effect->SetTexture("skyTex", g.sky[0])) && ok;
        ok = SUCCEEDED(g.effect->SetTexture("skySmallTex", g.sky[2])) && ok;
        if (!ok) return false;

        struct Vertex { float x, y, z, u, v; };
        const Vertex quad[4] = { { -1.f, 1.f, 0.f, 0.f, 0.f }, { 1.f, 1.f, 0.f, 1.f, 0.f },
                                 { -1.f, -1.f, 0.f, 0.f, 1.f }, { 1.f, -1.f, 0.f, 1.f, 1.f } };
        for (DWORD i = 0; i < 8; ++i) device->SetTexture(i, NULL);
        UINT passes = 0;
        // The caller's state block restores everything as well.
        if (FAILED(g.effect->Begin(&passes, 0))) return false;
        for (UINT pass = 0; pass < passes && ok; ++pass)
        {
            if (FAILED(g.effect->BeginPass(pass))) { ok = false; break; }
            device->SetFVF(D3DFVF_XYZ | D3DFVF_TEX1);
            ok = SUCCEEDED(device->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, quad, sizeof(Vertex)));
            g.effect->EndPass();
        }
        g.effect->End();
        return ok;
    }
}

void NtlDepthAtmosphere::SetOptions(bool bEnable, int nStrength)
{
    g.strength = nStrength < 0 ? 0 : nStrength > 100 ? 100 : nStrength;
    if (bEnable && !g.enabled)
        RwD3D9WorldDepthRequest(kWorldDepthUser); // creates the INTZ depth now, or when the device is created
    else if (!bEnable && g.enabled)
    {
        Release();
        RwD3D9WorldDepthRelease(kWorldDepthUser);
    }
    g.enabled = bEnable;
}

bool NtlDepthAtmosphere::IsEnabled()
{
    return g.enabled;
}

void NtlDepthAtmosphere::BeginWorld(RwCamera* camera)
{
    g.camera = camera;
    g.fog = g.fogEnabled = g.skyDrawn = g.captured = g.applied = false;
}

void NtlDepthAtmosphere::EndWorld()
{
    g.camera = NULL;
}

void NtlDepthAtmosphere::NoteFog(unsigned char red, unsigned char green, unsigned char blue, float start, float end, bool enabled)
{
    if (!g.camera) return;
    g.fogColor[0] = red / 255.f; g.fogColor[1] = green / 255.f; g.fogColor[2] = blue / 255.f;
    g.fogStart = start; g.fogEnd = end; g.fogEnabled = enabled && end > start;
    g.fog = true;
}

void NtlDepthAtmosphere::NoteSkyDrawn()
{
    if (g.camera) g.skyDrawn = true;
}

void NtlDepthAtmosphere::CaptureSky()
{
    if (g.captured || !Wanted()) return;
    IDirect3DDevice9* device = (IDirect3DDevice9*)RwD3D9GetCurrentD3DDevice();
    if (!device || !WorldDepthBound(device, RwD3D9WorldDepthTexture()) || !EnsureEffect(device)) return;
    IDirect3DSurface9* target = NULL;
    D3DVIEWPORT9 viewport = {};
    D3DSURFACE_DESC desc = {};
    if (FAILED(device->GetRenderTarget(0, &target)) || !target) return;
    bool ok = SUCCEEDED(device->GetViewport(&viewport)) && SUCCEEDED(target->GetDesc(&desc)) &&
              desc.MultiSampleType == D3DMULTISAMPLE_NONE && viewport.Width && viewport.Height &&
              EnsureSky(device, viewport.Width, viewport.Height, desc.Format);
    if (ok)
    {
        const RECT rect = { (LONG)viewport.X, (LONG)viewport.Y, (LONG)(viewport.X + viewport.Width), (LONG)(viewport.Y + viewport.Height) };
        ok = Stretch(device, target, &rect, g.sky[0]) && StretchTexture(device, g.sky[0], g.sky[1]) &&
             StretchTexture(device, g.sky[1], g.sky[2]);
    }
    target->Release();
    if (!ok) { Disable("Depth atmosphere: sky copy failed; disabled for this device"); return; }
    g.captured = true;
}

void NtlDepthAtmosphere::Apply()
{
    if (g.applied || !g.captured || !g.fog || !Wanted() || !g.effect || !g.block) return;
    g.applied = true;
    IDirect3DDevice9* device = (IDirect3DDevice9*)RwD3D9GetCurrentD3DDevice();
    IDirect3DTexture9* depth = RwD3D9WorldDepthTexture();   // re-queried every frame (reset-safe)
    D3DVIEWPORT9 viewport = {};
    if (!device || !depth || FAILED(device->GetViewport(&viewport)) || viewport.X || viewport.Y) return;
    if (!WorldDepthBound(device, depth)) return;
    if (FAILED(g.block->Capture())) return;
    IDirect3DSurface9* depthSurface = NULL;
    device->GetDepthStencilSurface(&depthSurface);
    // The INTZ depth must not be bound as depth/stencil while it is sampled.
    bool ok = SUCCEEDED(device->SetDepthStencilSurface(NULL)) && Draw(device, depth, viewport);
    // Never keep the INTZ depth or the sky copies referenced by the effect.
    g.effect->SetTexture("depthTex", NULL); g.effect->SetTexture("skyTex", NULL); g.effect->SetTexture("skySmallTex", NULL);
    ok = SUCCEEDED(device->SetDepthStencilSurface(depthSurface)) && ok;
    ok = SUCCEEDED(g.block->Apply()) && ok;
    SafeRelease(depthSurface);
    if (!ok) Disable("Depth atmosphere: draw failed; disabled for this device");
}

void NtlDepthAtmosphere::Release()
{
    ReleaseSky();
    SafeRelease(g.block);
    SafeRelease(g.effect);
    g.tried = false;
    g.captured = false;
}
