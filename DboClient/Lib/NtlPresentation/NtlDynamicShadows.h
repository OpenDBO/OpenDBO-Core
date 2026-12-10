#ifndef NTL_DYNAMIC_SHADOWS_H
#define NTL_DYNAMIC_SHADOWS_H

// Pointers only: no Direct3D / RenderWare headers needed by the files that just query the state.
struct IDirect3DDevice9;
struct IDirect3DTexture9;
struct IDirect3DSurface9;
struct IDirect3DStateBlock9;
struct ID3DXEffect;
struct RwCamera;

// Dynamic sun shadows (graphic option DYNAMIC_SHADOWS, off by default).
//
//   1. Shadow maps. Before the world camera update, characters (with their equipment) and the map
//      objects near the camera are drawn from the sun into one or two orthographic cascades. The
//      casters go through their normal RenderWare pipelines (fixed function, rpskintoon on x86,
//      CPU-skinned geometry on x64, per-pixel toon...): nothing is re-implemented. Only the depth
//      matters, and it lands in an INTZ depth texture that the D3D9 driver binds in place of the
//      light camera's Z buffer (RwD3D9SetDepthOverride). The colour target is a throwaway.
//   2. Screen pass. Inside the world pass, after every opaque layer and before the sorted
//      transparent entities (water, effects, names), a ps_3_0 pass rebuilds each pixel's position
//      from the INTZ scene depth, compares it against the shadow maps and multiplies the colour.
//      The terrain and object pipelines are not touched: they only receive.
//
// Characters do not receive by default: while the world pass runs they mark stencil 1
// (CNtlPLCharacter::RenderCallBack) and the composite skips those pixels, so the toon shading is
// not striped by self-shadowing. Grass and plants are never casters.
//
// Needs ps_3_0 / vs_3_0 and INTZ depth textures, and the world camera rendering with the
// window-size depth (the INTZ world depth of the RW driver: not in MSAA mode nor with SSAA 2x).
// Does nothing without a sun, or when any resource fails to create (the frame then looks
// exactly like the option off).
struct SNtlDynamicShadowOptions
{
    int level;         // 0 off, 1 = one 2048 cascade, 2 = two 2048 cascades, 3 = two 4096 cascades
    int strength;      // 0..100: how dark the shadow is
    bool objects;      // map objects (buildings, trees, props) cast too; off = characters only
    bool self;         // characters receive the dynamic shadow as well (self-shadowing on toon shading)
    bool soft;         // slightly softened edge (4 bilinear taps) instead of the hard one
    int distance;      // metres covered from the camera; 0 = automatic for the level
};

class CNtlDynamicShadows
{
public:
    static CNtlDynamicShadows& Instance();

    // Graphic options (start-up and option apply). Takes effect on the next frame.
    static void SetOptions(const SNtlDynamicShadowOptions& options);
    static const SNtlDynamicShadowOptions& GetOptions();

    // Outside any camera update, right before the world camera's BeginUpdate: renders the maps.
    void BeginFrame(IDirect3DDevice9* device, RwCamera* worldCamera);
    // Right after the world camera's BeginUpdate succeeded.
    void WorldPassBegin(IDirect3DDevice9* device, RwCamera* worldCamera);
    // Inside the world pass, before the transparent entities (called through NtlDynamicShadowsApply).
    void Apply();
    // Before the world camera's EndUpdate.
    void WorldPassEnd();

    // D3DPOOL_DEFAULT resources: before every device Reset and on shutdown.
    void ReleaseDevice();
    // ReleaseDevice + the RenderWare light camera; before RenderWare shuts down.
    void Destroy();

private:
    CNtlDynamicShadows();
    ~CNtlDynamicShadows();
    CNtlDynamicShadows(const CNtlDynamicShadows&);
    CNtlDynamicShadows& operator=(const CNtlDynamicShadows&);

    enum { MAX_CASCADES = 2 };
    struct SCascade
    {
        IDirect3DTexture9* map;      // INTZ, size x size
        IDirect3DSurface9* surface;  // level 0 of map
        double viewProj[4][4];       // world -> light clip (row vectors), as RenderWare set it
        double halfWidth, halfHeight, range; // metres covered by clip x, y in [-1, 1] and z in [0, 1]
    };

    bool EnsureEffect(IDirect3DDevice9* device);
    bool EnsureMaps(IDirect3DDevice9* device, int count, unsigned size);
    bool EnsureLightCamera(unsigned size);
    bool EnsureMask(unsigned width, unsigned height);
    void ReleaseMaps();
    void DestroyLightCamera();
    bool SunDirection(const float focus[3], float direction[3]);
    bool RenderCascade(int index, RwCamera* worldCamera, float distance, const float direction[3], bool objects);
    bool DrawPass(const char* technique, unsigned width, unsigned height);
    bool ApplyPasses(IDirect3DTexture9* depth, unsigned width, unsigned height);

    IDirect3DDevice9* m_device;
    ID3DXEffect* m_effect;
    IDirect3DStateBlock9* m_state;
    IDirect3DTexture9* m_mask;
    unsigned m_maskWidth, m_maskHeight;
    SCascade m_cascade[MAX_CASCADES];
    int m_cascadeCount;
    unsigned m_mapSize;
    RwCamera* m_lightCamera;       // parallel camera, colour raster only (depth comes from the cascade map)
    RwCamera* m_worldCamera;       // world camera of the frame being drawn
    double m_worldViewProj[4][4];
    float m_direction[3];          // smoothed light direction (pointing away from the sun)
    bool m_hasDirection;
    unsigned m_lastTick;
    float m_fadeEnd;
    bool m_frameValid;             // maps rendered for this frame
    bool m_applied;                // screen pass done for this frame
    bool m_stencil;                // characters excluded through stencil this frame
    bool m_unavailable;            // a resource failed; retried after the next device release
};

// True while the dynamic shadows are really being drawn (last frame). The character blob shadow
// steps back then (NtlSobCharProxyDecoration.cpp); always false with the option off.
bool NtlDynamicShadowsActive();
// True while the world pass wants character pixels marked with stencil 1.
bool NtlDynamicShadowsCharacterStencil();
// Set by the game stage (CGameStage::Create / Destroy). Outside the game world (login, lobby,
// character select) the shadows never run, whatever the setting says.
void NtlDynamicShadowsSetInGame(bool inGame);
// The flag above.
bool NtlDynamicShadowsInGame();
// Hook for CNtlPLVisualManager::Render: applies the screen pass once per frame, when armed.
void NtlDynamicShadowsApply();

#endif
