#include "precomp_ntlpresentation.h"
#include "NtlScreenBloom.h"

#include "NtlScreenBloomShader.h"

namespace
{
    template <class T> void SafeRelease(T*& p) { if (p) { p->Release(); p = NULL; } }

    // Tuning (the option controls strength and threshold; the rest lives here).
    const float kBoost      = 2.0f;   // pixels at full brightness emit (1 + kBoost) times their colour
    const float kMix        = 0.65f;  // weight of the wider level at each upsample step (higher = wider glow)
    const float kGain       = 1.6f;   // strength 100 -> composite intensity
    const float kScreen     = 0.5f;   // 0 = additive, 1 = screen
    const float kRange8Bit  = 4.0f;   // 8-bit chain stores emission / 4 (emission peaks at 1 + kBoost = 3)
    const UINT  kMinLevelSize = 4;    // stop the chain before a level gets smaller than this

    // Render target + bilinear filtering + alpha blending for 'format' on this device's adapter.
    bool ChainFormatUsable(IDirect3DDevice9* device, D3DFORMAT format)
    {
        IDirect3D9* d3d = NULL;
        D3DDEVICE_CREATION_PARAMETERS creation = {};
        D3DDISPLAYMODE mode = {};
        bool ok = SUCCEEDED(device->GetDirect3D(&d3d)) && d3d &&
                  SUCCEEDED(device->GetCreationParameters(&creation)) &&
                  SUCCEEDED(device->GetDisplayMode(0, &mode));
        ok = ok && SUCCEEDED(d3d->CheckDeviceFormat(creation.AdapterOrdinal, creation.DeviceType, mode.Format,
                 D3DUSAGE_RENDERTARGET | D3DUSAGE_QUERY_FILTER | D3DUSAGE_QUERY_POSTPIXELSHADER_BLENDING,
                 D3DRTYPE_TEXTURE, format));
        SafeRelease(d3d);
        return ok;
    }
}

CNtlScreenBloom::CNtlScreenBloom() : m_effect(NULL), m_state(NULL), m_levels(0), m_width(0), m_height(0),
    m_chainFormat(D3DFMT_A8R8G8B8)
{
    for (UINT i = 0; i < MAX_LEVELS; ++i) { m_level[i] = NULL; m_levelW[i] = m_levelH[i] = 0; }
}

bool CNtlScreenBloom::Create(IDirect3DDevice9* device)
{
    Release();
    D3DCAPS9 caps = {};
    if (!device || FAILED(device->GetDeviceCaps(&caps)) || caps.PixelShaderVersion < D3DPS_VERSION(3, 0) ||
        caps.VertexShaderVersion < D3DVS_VERSION(3, 0)) return false;
    ID3DXBuffer* errors = NULL;
    HRESULT hr = D3DXCreateEffect(device, SCREEN_BLOOM_SHADER_SOURCE, (UINT)(sizeof(SCREEN_BLOOM_SHADER_SOURCE) - 1),
                                  NULL, NULL, 0, NULL, &m_effect, &errors);
    if (errors)
    {
        OutputDebugStringA((const char*)errors->GetBufferPointer());
        errors->Release();
    }
    if (FAILED(hr) || !m_effect) { Release(); return false; }
    const char* techniques[] = { "Prefilter", "Downsample", "Upsample", "Composite" };
    for (UINT i = 0; i < sizeof(techniques) / sizeof(techniques[0]); ++i)
    {
        D3DXHANDLE t = m_effect->GetTechniqueByName(techniques[i]);
        if (!t || FAILED(m_effect->ValidateTechnique(t))) { Release(); return false; }
    }
    if (FAILED(device->CreateStateBlock(D3DSBT_ALL, &m_state))) { Release(); return false; }
    m_chainFormat = ChainFormatUsable(device, D3DFMT_A16B16G16R16F) ? D3DFMT_A16B16G16R16F : D3DFMT_A8R8G8B8;
    return true;
}

void CNtlScreenBloom::Release()
{
    ReleaseTargets();
    SafeRelease(m_state);
    SafeRelease(m_effect);
}

void CNtlScreenBloom::ReleaseTargets()
{
    for (UINT i = 0; i < MAX_LEVELS; ++i) { SafeRelease(m_level[i]); m_levelW[i] = m_levelH[i] = 0; }
    m_levels = 0;
    m_width = m_height = 0;
}

bool CNtlScreenBloom::EnsureTargets(IDirect3DDevice9* device, UINT width, UINT height)
{
    if (m_width == width && m_height == height && m_levels > 0) return true;
    ReleaseTargets();
    UINT w = width, h = height;
    for (UINT i = 0; i < MAX_LEVELS; ++i)
    {
        w = (w + 1) / 2; h = (h + 1) / 2;
        if (i > 0 && (w < kMinLevelSize || h < kMinLevelSize)) break;
        if (FAILED(device->CreateTexture(w, h, 1, D3DUSAGE_RENDERTARGET, m_chainFormat, D3DPOOL_DEFAULT,
            &m_level[i], NULL))) { ReleaseTargets(); return false; }
        m_levelW[i] = w; m_levelH[i] = h;
        m_levels = i + 1;
    }
    m_width = width; m_height = height;
    return true;
}

bool CNtlScreenBloom::Bind(IDirect3DDevice9* device, IDirect3DTexture9* texture, UINT width, UINT height)
{
    IDirect3DSurface9* surface = NULL;
    if (FAILED(texture->GetSurfaceLevel(0, &surface))) return false;
    for (DWORD i = 0; i < 8; ++i) device->SetTexture(i, NULL);
    bool ok = SUCCEEDED(device->SetRenderTarget(0, surface));
    surface->Release();
    D3DVIEWPORT9 v = { 0, 0, width, height, 0.f, 1.f };
    return SUCCEEDED(device->SetViewport(&v)) && ok;
}

bool CNtlScreenBloom::DrawPass(IDirect3DDevice9* device, const char* technique, UINT targetW, UINT targetH,
                               UINT sourceW, UINT sourceH)
{
    struct Vertex { float x, y, z, u, v; };
    const Vertex quad[4] = { { -1.f, 1.f, 0.f, 0.f, 0.f }, { 1.f, 1.f, 0.f, 1.f, 0.f },
                             { -1.f, -1.f, 0.f, 0.f, 1.f }, { 1.f, -1.f, 0.f, 1.f, 1.f } };
    const float target[4] = { 1.f / targetW, 1.f / targetH, (float)targetW, (float)targetH };
    const float source[4] = { 1.f / sourceW, 1.f / sourceH, (float)sourceW, (float)sourceH };
    bool ok = SUCCEEDED(m_effect->SetVector("gTargetMetrics", (const D3DXVECTOR4*)target)) &&
              SUCCEEDED(m_effect->SetVector("gSourceMetrics", (const D3DXVECTOR4*)source)) &&
              SUCCEEDED(m_effect->SetTechnique(technique));
    UINT passes = 0;
    // Apply() also restores everything with its state block.
    if (!ok || FAILED(m_effect->Begin(&passes, 0))) return false;
    for (UINT pass = 0; pass < passes && ok; ++pass)
    {
        if (FAILED(m_effect->BeginPass(pass))) { ok = false; break; }
        device->SetFVF(D3DFVF_XYZ | D3DFVF_TEX1);
        ok = SUCCEEDED(device->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, quad, sizeof(Vertex)));
        m_effect->EndPass();
    }
    m_effect->End();
    return ok;
}

bool CNtlScreenBloom::Run(IDirect3DDevice9* device, IDirect3DBaseTexture9* input, IDirect3DTexture9* output,
                          UINT width, UINT height, int strength, int threshold)
{
    const float t = threshold < 0 ? 0.f : threshold > 95 ? .95f : threshold * .01f;
    const float s = strength < 0 ? 0.f : strength > 100 ? 1.f : strength * .01f;
    const float range = m_chainFormat == D3DFMT_A16B16G16R16F ? 1.f : kRange8Bit;

    bool ok = EnsureTargets(device, width, height);
    ok = ok && SUCCEEDED(device->SetDepthStencilSurface(NULL)) &&
         SUCCEEDED(m_effect->SetFloat("gThreshold", t)) &&
         SUCCEEDED(m_effect->SetFloat("gBoost", kBoost)) &&
         SUCCEEDED(m_effect->SetFloat("gRange", range)) &&
         SUCCEEDED(m_effect->SetFloat("gMix", kMix)) &&
         SUCCEEDED(m_effect->SetFloat("gIntensity", s * kGain)) &&
         SUCCEEDED(m_effect->SetFloat("gScreen", kScreen));
    // 1) threshold + Karis downsample, full -> half resolution
    ok = ok && SUCCEEDED(m_effect->SetTexture("colorTex", input)) &&
         Bind(device, m_level[0], m_levelW[0], m_levelH[0]) &&
         DrawPass(device, "Prefilter", m_levelW[0], m_levelH[0], width, height);
    // 2) down the chain
    for (UINT i = 1; ok && i < m_levels; ++i)
        ok = Bind(device, m_level[i], m_levelW[i], m_levelH[i]) &&
             SUCCEEDED(m_effect->SetTexture("bloomTex", m_level[i - 1])) &&
             DrawPass(device, "Downsample", m_levelW[i], m_levelH[i], m_levelW[i - 1], m_levelH[i - 1]);
    // 3) back up: blend each wider level into the next sharper one
    for (UINT i = m_levels; ok && i-- > 1; )
        ok = Bind(device, m_level[i - 1], m_levelW[i - 1], m_levelH[i - 1]) &&
             SUCCEEDED(m_effect->SetTexture("bloomTex", m_level[i])) &&
             DrawPass(device, "Upsample", m_levelW[i - 1], m_levelH[i - 1], m_levelW[i], m_levelH[i]);
    // 4) world + bloom into the full-resolution output
    ok = ok && Bind(device, output, width, height) &&
         SUCCEEDED(m_effect->SetTexture("colorTex", input)) &&
         SUCCEEDED(m_effect->SetTexture("bloomTex", m_level[0])) &&
         DrawPass(device, "Composite", width, height, m_levelW[0], m_levelH[0]);

    // Never keep the world image or own targets bound inside the effect across reset/resize.
    m_effect->SetTexture("colorTex", NULL); m_effect->SetTexture("bloomTex", NULL);
    return ok;
}

bool CNtlScreenBloom::Apply(IDirect3DDevice9* device, IDirect3DBaseTexture9* input, IDirect3DTexture9* output,
                            UINT width, UINT height, int strength, int threshold)
{
    if (!Ready() || !device || !input || !output || !width || !height || input == output) return false;

    IDirect3DSurface9* target = NULL; IDirect3DSurface9* depth = NULL;
    D3DVIEWPORT9 viewport = {};
    if (FAILED(device->GetRenderTarget(0, &target)) || FAILED(device->GetViewport(&viewport)) ||
        FAILED(m_state->Capture()))
    { SafeRelease(target); return false; }
    device->GetDepthStencilSurface(&depth); // may legitimately be NULL

    const bool ok = Run(device, input, output, width, height, strength, threshold);

    device->SetRenderTarget(0, target);
    device->SetDepthStencilSurface(depth);
    m_state->Apply();
    device->SetViewport(&viewport);
    SafeRelease(depth);
    SafeRelease(target);
    return ok;
}
