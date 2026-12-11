#ifndef NTL_SCREEN_BLOOM_H
#define NTL_SCREEN_BLOOM_H

#include <d3dx9.h>

// Optional screen bloom (graphic option BLOOM, off by default; with it off this class is never entered).
// Runs on the world image right before the main camera composite, so the AA filter and the HUD come
// after it: the HUD never glows.
// Pipeline: threshold + 13-tap Karis downsample to half resolution, a chain of 13-tap downsamples,
// tent upsamples blended back up the chain, and a composite of world + bloom into a target supplied
// by the caller (same size as the world image), which then replaces the world image for the composite.
// The chain uses A16B16G16R16F when the adapter can filter and blend it (no banding); otherwise
// A8R8G8B8 with a compressed range.
// Apply() restores render target 0, the depth surface, the viewport and every other device state
// (state block), so RenderWare's cached bindings stay valid.
class CNtlScreenBloom
{
public:
    enum { MAX_LEVELS = 6 };

    CNtlScreenBloom();
    ~CNtlScreenBloom() { Release(); }

    bool Create(IDirect3DDevice9* device);
    // D3DPOOL_DEFAULT resources: call before every device Reset and on shutdown.
    void Release();
    bool Ready() const { return m_effect != NULL && m_state != NULL; }

    // Draws 'input' + bloom into 'output' (both width x height). strength 0..100, threshold 0..95
    // (percent of white where the glow starts). Returns false when a device call failed.
    bool Apply(IDirect3DDevice9* device, IDirect3DBaseTexture9* input, IDirect3DTexture9* output,
               UINT width, UINT height, int strength, int threshold);

private:
    void ReleaseTargets();
    bool EnsureTargets(IDirect3DDevice9* device, UINT width, UINT height);
    bool Bind(IDirect3DDevice9* device, IDirect3DTexture9* texture, UINT width, UINT height);
    bool DrawPass(IDirect3DDevice9* device, const char* technique, UINT targetW, UINT targetH,
                  UINT sourceW, UINT sourceH);
    bool Run(IDirect3DDevice9* device, IDirect3DBaseTexture9* input, IDirect3DTexture9* output,
             UINT width, UINT height, int strength, int threshold);

    CNtlScreenBloom(const CNtlScreenBloom&);
    CNtlScreenBloom& operator=(const CNtlScreenBloom&);

    ID3DXEffect* m_effect;
    IDirect3DStateBlock9* m_state;
    IDirect3DTexture9* m_level[MAX_LEVELS];   // level 0 = half resolution, each next one half of the previous
    UINT m_levelW[MAX_LEVELS], m_levelH[MAX_LEVELS];
    UINT m_levels;
    UINT m_width, m_height;                   // full-resolution size the chain was made for
    D3DFORMAT m_chainFormat;                  // A16B16G16R16F or A8R8G8B8, chosen in Create()
};

#endif
