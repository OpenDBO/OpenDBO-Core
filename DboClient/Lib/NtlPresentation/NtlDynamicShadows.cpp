#include "precomp_ntlpresentation.h"
#include <d3dx9.h>
#include "NtlDynamicShadows.h"
// View/projection of the camera being rendered (d3d9device.c, set at every camera BeginUpdate).
extern "C" D3DMATRIX _RwD3D9D3D9ViewTransform;
extern "C" D3DMATRIX _RwD3D9D3D9ProjTransform;

#include <math.h>
#include <unordered_set>

#include "NtlAtomic.h"
#include "NtlPLGlobal.h"
#include "NtlPLEntity.h"
#include "NtlPLObject.h"
#include "NtlPLCharacter.h"
#include "NtlPLItem.h"
#include "NtlPLWorldState.h"
#include "NtlPLRenderState.h"
#include "NtlPLVisualManager.h"
#include "NtlPLWorldEntity.h"
#include "NtlWorldFieldManager.h"
#include "NtlWorldSector.h"
#include "NtlWorldShadow.h"
#include "NtlPLLight.h"
#include "NtlDebug.h"

#include "NtlDynamicShadowsShader.h"

// D3D9 driver (Ntl_Plugin_World\driver\d3d9\d3d9device.c).
extern "C" IDirect3DTexture9* RwD3D9WorldDepthTexture(void);
extern "C" int RwD3D9WorldDepthRequest(unsigned int user);
extern "C" void RwD3D9WorldDepthRelease(unsigned int user);
extern "C" void RwD3D9SetDepthOverride(IDirect3DSurface9* surface);
// d3d9rendst.c: sends RenderWare's deferred render states to the device (rwcore.h only declares it
// when d3d9.h was included first).
extern "C" void _rwD3D9RenderStateFlushCache(void);

namespace
{
    const D3DFORMAT kFormatINTZ = (D3DFORMAT)MAKEFOURCC('I', 'N', 'T', 'Z');
    // Casters this far towards the sun, outside the covered area, still reach it (towers, cliffs' props).
    const float kCasterMargin = 120.f;
    // Caster-side bias (rasterizer) and receiver-side bias (shader). Kept small: the normal offset does the work.
    const float kSlopeBias = 1.5f;
    const float kCasterBiasMetres = 0.015f;
    const float kReceiverBiasMetres = 0.02f;
    const float kNormalOffsetBase = 0.75f;    // texels, surface facing the sun
    const float kNormalOffsetSlope = 1.75f;   // extra texels at grazing angles
    // Sun never lower than ~20 degrees: shadows stay readable and the map is not stretched to infinity.
    const float kMinSunHeight = 0.35f;

    bool g_active = false;
    bool g_inGame = false;
    bool g_characterStencil = false;
    SNtlDynamicShadowOptions g_options = { 0, 55, true, false, true, 0 };

    const unsigned int kWorldDepthUser = 2u;   // this effect's bit in RwD3D9WorldDepthRequest

    template <class T> void SafeRelease(T*& p) { if (p) { p->Release(); p = NULL; } }

    inline DWORD FloatBits(float f) { DWORD d; memcpy(&d, &f, sizeof(d)); return d; }

    // Saves render target 0, depth/stencil, viewport and all device state; restores on Restore().
    struct SSavedTargets
    {
        IDirect3DSurface9* target;
        IDirect3DSurface9* depth;
        D3DVIEWPORT9 viewport;
        IDirect3DStateBlock9* state;
        bool valid;

        SSavedTargets(IDirect3DDevice9* device, IDirect3DStateBlock9* block) : target(NULL), depth(NULL), state(block), valid(false)
        {
            ZeroMemory(&viewport, sizeof(viewport));
            if (FAILED(device->GetRenderTarget(0, &target)) || FAILED(device->GetViewport(&viewport)) ||
                FAILED(state->Capture())) return;
            device->GetDepthStencilSurface(&depth);   // D3DERR_NOTFOUND when none is bound
            valid = true;
        }
        bool Restore(IDirect3DDevice9* device)
        {
            bool ok = valid;
            if (target) ok = SUCCEEDED(device->SetRenderTarget(0, target)) && ok;
            ok = SUCCEEDED(device->SetDepthStencilSurface(depth)) && ok;
            ok = SUCCEEDED(device->SetViewport(&viewport)) && ok;
            if (valid) ok = SUCCEEDED(state->Apply()) && ok;
            SafeRelease(depth); SafeRelease(target);
            valid = false;
            return ok;
        }
        ~SSavedTargets() { SafeRelease(depth); SafeRelease(target); }
    };

    // ---- small double-precision matrix helpers (row vectors, D3D layout) ----
    void FromD3D(const D3DMATRIX& m, double out[4][4])
    {
        for (int r = 0; r < 4; ++r) for (int c = 0; c < 4; ++c) out[r][c] = m.m[r][c];
    }
    void Multiply(const double a[4][4], const double b[4][4], double out[4][4])
    {
        double t[4][4];
        for (int r = 0; r < 4; ++r)
            for (int c = 0; c < 4; ++c)
                t[r][c] = a[r][0] * b[0][c] + a[r][1] * b[1][c] + a[r][2] * b[2][c] + a[r][3] * b[3][c];
        memcpy(out, t, sizeof(t));
    }
    bool Invert(const double m[4][4], double out[4][4])
    {
        // Gauss-Jordan with partial pivoting.
        double a[4][8];
        for (int r = 0; r < 4; ++r)
            for (int c = 0; c < 4; ++c) { a[r][c] = m[r][c]; a[r][c + 4] = r == c ? 1.0 : 0.0; }
        for (int col = 0; col < 4; ++col)
        {
            int pivot = col;
            for (int r = col + 1; r < 4; ++r) if (fabs(a[r][col]) > fabs(a[pivot][col])) pivot = r;
            if (fabs(a[pivot][col]) < 1e-30) return false;
            if (pivot != col) for (int c = 0; c < 8; ++c) { double t = a[col][c]; a[col][c] = a[pivot][c]; a[pivot][c] = t; }
            const double inv = 1.0 / a[col][col];
            for (int c = 0; c < 8; ++c) a[col][c] *= inv;
            for (int r = 0; r < 4; ++r)
            {
                if (r == col) continue;
                const double f = a[r][col];
                if (f != 0.0) for (int c = 0; c < 8; ++c) a[r][c] -= f * a[col][c];
            }
        }
        for (int r = 0; r < 4; ++r) for (int c = 0; c < 4; ++c) out[r][c] = a[r][c + 4];
        return true;
    }
    bool ReadViewProj(double out[4][4], double* projection)
    {
        D3DMATRIX view, proj;
        memcpy(&view, &_RwD3D9D3D9ViewTransform, sizeof(view)); // camera matrices: the transform cache can be stale here
        memcpy(&proj, &_RwD3D9D3D9ProjTransform, sizeof(proj));
        double v[4][4], p[4][4];
        FromD3D(view, v); FromD3D(proj, p);
        Multiply(v, p, out);
        if (projection) memcpy(projection, p, sizeof(p));
        for (int r = 0; r < 4; ++r) for (int c = 0; c < 4; ++c) if (!_finite(out[r][c])) return false;
        return true;
    }

    // ---- casters ----
    struct SCasterContext
    {
        RwCamera* camera;
        RwV3d viewer;      // world camera position
        bool objects;
        std::unordered_set<RpAtomic*> drawn;   // an atomic is tied to every sector it touches
    };
    SCasterContext g_casters;

    // Same walk as NtlWorldSectorAtomicCallback (NtlPLRenderCallback.cpp), reduced to what casts:
    // characters, their equipment and (optionally) map objects. Culling is done against the light
    // camera only: the entity's own culling state belongs to the world camera (something behind
    // the player still casts into view). Vegetation, effects, water and decals are not atomics of
    // these classes and never get here; alpha-sorted atomics go through the alpha test of the
    // baked-shadow tool so foliage casts its cut-out and not its quad.
    RpWorldSector* CasterSectorCallback(RpWorldSector* sector, void* data)
    {
        SCasterContext* context = static_cast<SCasterContext*>(data);
        RwLLLink* cur = rwLinkListGetFirstLLLink(&sector->collAtomicsInWorldSector);
        RwLLLink* end = rwLinkListGetTerminator(&sector->collAtomicsInWorldSector);
        while (cur != end)
        {
            RpTie* tie = rwLLLinkGetData(cur, RpTie, lAtomicInWorldSector);
            RpAtomic* atomic = tie->apAtom;
            cur = rwLLLinkGetNext(cur);

            if (!atomic || !rwObjectTestFlags(atomic, rpATOMICRENDER) || !atomic->renderCallBack)
                continue;
            CNtlPLEntity* entity = reinterpret_cast<CNtlPLEntity*>(RpNtlAtomicGetData(atomic));
            if (!entity)
                continue;
            const ENtlPLEntityType type = entity->GetClassType();
            const bool character = type == PLENTITY_CHARACTER || type == PLENTITY_ITEM;
            if (!character && !(type == PLENTITY_OBJECT && context->objects))
                continue;
            if (!entity->IsVisible(0))   // user visibility only (hidden players, scripted hides)
                continue;
            if ((entity->GetCullFlags() & NTL_PLEFLAG_CULLED_PVS) && CNtlPLGlobal::m_UseTerrainPVSMode)
                continue;
            const RwUInt32 flags = RpNtlAtomicGetFlag(atomic);
            if (flags & NTL_NOT_VISIBLE)   // collision meshes
                continue;
            if (type == PLENTITY_CHARACTER)
            {
                if (static_cast<CNtlPLCharacter*>(entity)->GetColor()->alpha < 128)   // fading in / out, hidden skills
                    continue;
            }
            else if (type == PLENTITY_ITEM)
            {
                CNtlPLCharacter* owner = static_cast<CNtlPLItem*>(entity)->GetOwner();
                if (owner && (owner->GetColor()->alpha < 128 || !owner->IsVisible(0)))
                    continue;
            }
            else
            {
                CNtlPLObject* object = static_cast<CNtlPLObject*>(entity);
                if (object->GetWeightAlpha() < 0.5f && !(object->GetFlags() & NTL_PLEFLAG_OBJECT_FORCE_VISIBLE))
                    continue;   // distance fade: joins the map when it is half visible
                // Not drawn by the world camera beyond its authored view distance: no shadow without an object.
                const RwSphere* bounds = RpAtomicGetWorldBoundingSphere(atomic);
                RwV3d delta;
                RwV3dSub(&delta, &bounds->center, &context->viewer);
                if (RwV3dLength(&delta) - bounds->radius > object->GetVisibleCullingDistance())
                    continue;
                CNtlPLObject* indoor = CNtlPLWorldState::GetActiveMiniIndoor();
                if (indoor)
                {
                    if (indoor->GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE &&
                        object->GetObjectType() == EPL_OBJECT_TYPE_OUTDOOR_OBJECT)
                        continue;
                }
                else if (object->GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE)
                    continue;
            }
            if (RwCameraFrustumTestSphere(context->camera, RpAtomicGetWorldBoundingSphere(atomic)) == rwSPHEREOUTSIDE)
                continue;
            if (!context->drawn.insert(atomic).second)
                continue;

            const bool alphaTest = (flags & NTL_ALPHATEST) || (!character && (flags & NTL_ALPHA));
            if (alphaTest) BeginNtlAotmicAlphaTestStateShadow();
            if (flags & NTL_TWOSIDE) BeginNtlAtomicTwoSideState();
            atomic->renderCallBack(atomic);
            if (flags & NTL_TWOSIDE) EndNtlAtomicTwoSideState();
            if (alphaTest) EndNtlAtomicAlphaTestState();
            _rwD3D9LightsEnable(TRUE, rpATOMIC);   // as the world callback does after every atomic
        }
        return sector;
    }

    void Normalize(float v[3])
    {
        const float len = sqrtf(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]);
        if (len > 1e-6f) { v[0] /= len; v[1] /= len; v[2] /= len; }
    }
}

bool NtlDynamicShadowsActive() { return g_active; }
void NtlDynamicShadowsSetInGame(bool inGame) { g_inGame = inGame; }
bool NtlDynamicShadowsInGame() { return g_inGame; }
bool NtlDynamicShadowsCharacterStencil() { return g_characterStencil; }
void NtlDynamicShadowsApply() { CNtlDynamicShadows::Instance().Apply(); }

void CNtlDynamicShadows::SetOptions(const SNtlDynamicShadowOptions& options)
{
    g_options = options;
    g_options.level = options.level < 0 ? 0 : options.level > 3 ? 3 : options.level;
    g_options.strength = options.strength < 0 ? 0 : options.strength > 100 ? 100 : options.strength;
    g_options.distance = options.distance <= 0 ? 0 : options.distance < 15 ? 15 : options.distance > 200 ? 200 : options.distance;
}

const SNtlDynamicShadowOptions& CNtlDynamicShadows::GetOptions()
{
    return g_options;
}

CNtlDynamicShadows& CNtlDynamicShadows::Instance()
{
    static CNtlDynamicShadows instance;
    return instance;
}

CNtlDynamicShadows::CNtlDynamicShadows()
    : m_device(NULL), m_effect(NULL), m_state(NULL), m_mask(NULL), m_maskWidth(0), m_maskHeight(0),
      m_cascadeCount(0), m_mapSize(0), m_lightCamera(NULL), m_worldCamera(NULL), m_hasDirection(false),
      m_lastTick(0), m_fadeEnd(0.f), m_frameValid(false), m_applied(false), m_stencil(false), m_unavailable(false)
{
    ZeroMemory(m_cascade, sizeof(m_cascade));
    ZeroMemory(m_worldViewProj, sizeof(m_worldViewProj));
    m_direction[0] = 0.f; m_direction[1] = -1.f; m_direction[2] = 0.f;
}

// Process exit: the device and RenderWare are already gone (Destroy ran with the camera); never touch them here.
CNtlDynamicShadows::~CNtlDynamicShadows() {}

void CNtlDynamicShadows::ReleaseMaps()
{
    for (int i = 0; i < MAX_CASCADES; ++i)
    {
        SafeRelease(m_cascade[i].surface);
        SafeRelease(m_cascade[i].map);
    }
    m_cascadeCount = 0;
    m_mapSize = 0;
}

void CNtlDynamicShadows::ReleaseDevice()
{
    RwD3D9SetDepthOverride(NULL);
    ReleaseMaps();
    SafeRelease(m_mask);
    m_maskWidth = m_maskHeight = 0;
    SafeRelease(m_state);
    SafeRelease(m_effect);
    m_frameValid = m_applied = m_stencil = false;
    m_unavailable = false;   // try again on the restored device
    g_active = false;
    g_characterStencil = false;
}

void CNtlDynamicShadows::DestroyLightCamera()
{
    if (!m_lightCamera)
        return;
    RwFrame* frame = RwCameraGetFrame(m_lightCamera);
    if (frame)
    {
        RwCameraSetFrame(m_lightCamera, NULL);
        RwFrameDestroy(frame);
    }
    RwRaster* raster = RwCameraGetRaster(m_lightCamera);
    if (raster)
    {
        RwCameraSetRaster(m_lightCamera, NULL);
        RwRasterDestroy(raster);
    }
    RwCameraDestroy(m_lightCamera);
    m_lightCamera = NULL;
}

void CNtlDynamicShadows::Destroy()
{
    ReleaseDevice();
    DestroyLightCamera();
    m_device = NULL;
    m_worldCamera = NULL;
    m_hasDirection = false;
}

bool CNtlDynamicShadows::EnsureEffect(IDirect3DDevice9* device)
{
    if (m_effect && m_state)
        return true;
    SafeRelease(m_state); SafeRelease(m_effect);
    D3DCAPS9 caps = {};
    if (FAILED(device->GetDeviceCaps(&caps)) || caps.PixelShaderVersion < D3DPS_VERSION(3, 0) ||
        caps.VertexShaderVersion < D3DVS_VERSION(3, 0))
        return false;
    ID3DXBuffer* errors = NULL;
    HRESULT hr = D3DXCreateEffect(device, DYNAMIC_SHADOWS_SHADER_SOURCE, (UINT)(sizeof(DYNAMIC_SHADOWS_SHADER_SOURCE) - 1),
                                  NULL, NULL, 0, NULL, &m_effect, &errors);
    if (errors)
    {
        OutputDebugStringA((const char*)errors->GetBufferPointer());
        errors->Release();
    }
    if (FAILED(hr) || !m_effect) { SafeRelease(m_effect); return false; }
    const char* techniques[] = { "Mask", "Composite", "CompositeStencil" };
    for (UINT i = 0; i < sizeof(techniques) / sizeof(techniques[0]); ++i)
    {
        D3DXHANDLE t = m_effect->GetTechniqueByName(techniques[i]);
        if (!t || FAILED(m_effect->ValidateTechnique(t))) { SafeRelease(m_effect); return false; }
    }
    if (FAILED(device->CreateStateBlock(D3DSBT_ALL, &m_state))) { SafeRelease(m_effect); return false; }
    return true;
}

bool CNtlDynamicShadows::EnsureMaps(IDirect3DDevice9* device, int count, unsigned size)
{
    if (m_cascadeCount == count && m_mapSize == size)
        return true;
    ReleaseMaps();
    for (int i = 0; i < count; ++i)
    {
        if (FAILED(device->CreateTexture(size, size, 1, D3DUSAGE_DEPTHSTENCIL, kFormatINTZ, D3DPOOL_DEFAULT,
                &m_cascade[i].map, NULL)) || !m_cascade[i].map ||
            FAILED(m_cascade[i].map->GetSurfaceLevel(0, &m_cascade[i].surface)) || !m_cascade[i].surface)
        {
            ReleaseMaps();
            return false;
        }
    }
    m_cascadeCount = count;
    m_mapSize = size;
    return true;
}

bool CNtlDynamicShadows::EnsureLightCamera(unsigned size)
{
    if (m_lightCamera)
    {
        RwRaster* raster = RwCameraGetRaster(m_lightCamera);
        if (raster && (unsigned)RwRasterGetWidth(raster) == size && (unsigned)RwRasterGetHeight(raster) == size)
            return true;
        DestroyLightCamera();
    }
    // Throwaway colour target (the casters' pipelines need one; colour writes are masked off). 16 bit when possible.
    RwRaster* raster = RwRasterCreate((RwInt32)size, (RwInt32)size, 0, rwRASTERTYPECAMERATEXTURE | rwRASTERFORMAT565);
    if (!raster)
        raster = RwRasterCreate((RwInt32)size, (RwInt32)size, 0, rwRASTERTYPECAMERATEXTURE);
    if (!raster)
        return false;
    RwFrame* frame = RwFrameCreate();
    RwCamera* camera = frame ? RwCameraCreate() : NULL;
    if (!camera)
    {
        if (frame) RwFrameDestroy(frame);
        RwRasterDestroy(raster);
        return false;
    }
    RwCameraSetFrame(camera, frame);
    RwCameraSetRaster(camera, raster);
    RwCameraSetProjection(camera, rwPARALLEL);
    m_lightCamera = camera;
    return true;
}

bool CNtlDynamicShadows::EnsureMask(unsigned width, unsigned height)
{
    if (m_mask && m_maskWidth == width && m_maskHeight == height)
        return true;
    SafeRelease(m_mask);
    m_maskWidth = m_maskHeight = 0;
    if (FAILED(m_device->CreateTexture(width, height, 1, D3DUSAGE_RENDERTARGET, D3DFMT_A8R8G8B8, D3DPOOL_DEFAULT, &m_mask, NULL)) || !m_mask)
        return false;
    m_maskWidth = width; m_maskHeight = height;
    return true;
}

// Direction the light travels. Preference: the direction baked for the terrain sector under the
// focus point, so the dynamic shadows line up with the baked terrain / object shadows (same rule as
// the directional character decal); otherwise the zone's first directional light.
bool CNtlDynamicShadows::SunDirection(const float focus[3], float direction[3])
{
    CNtlPLVisualManager* scene = static_cast<CNtlPLVisualManager*>(GetSceneManager());
    CNtlPLWorldEntity* world = scene ? scene->GetWorld() : NULL;
    CNtlWorldFieldManager* fields = world ? world->GetWorldFieldMgr() : NULL;
    if (!fields)
        return false;

    bool found = false;
    float target[3] = { 0.f, -1.f, 0.f };
    if (fields->m_pSectors)
    {
        RwV3d query = { focus[0], focus[1], focus[2] };
        const RwInt32 sector = fields->GetSectorIdx(query);
        CNtlWorldShadow* baked = sector >= 0 ? fields->m_pSectors[sector].m_pNtlWorldShadow : NULL;
        if (baked && baked->m_pTexShadow)
        {
            float at[3] = { baked->m_matLight.at.x, baked->m_matLight.at.y, baked->m_matLight.at.z };
            const float len = sqrtf(at[0] * at[0] + at[1] * at[1] + at[2] * at[2]);
            if (len > 0.001f && at[1] / len < -0.15f)
            {
                target[0] = at[0] / len; target[1] = at[1] / len; target[2] = at[2] / len;
                found = true;
            }
        }
    }
    if (!found)
    {
        CNtlPLLight* lights = fields->GetNtlPLLight();
        RpLight* sun = lights ? lights->GetDirectionalLight(0) : NULL;
        RwFrame* frame = sun ? RpLightGetFrame(sun) : NULL;
        if (!frame)
            return false;
        const RwRGBAReal* color = RpLightGetColor(sun);
        if (color->red + color->green + color->blue <= 0.f)
            return false;
        const RwMatrix* ltm = RwFrameGetLTM(frame);
        target[0] = ltm->at.x; target[1] = ltm->at.y; target[2] = ltm->at.z;
        Normalize(target);
        found = true;
    }

    // Keep the sun above the horizon and not too low.
    if (target[1] > -kMinSunHeight)
    {
        float horizontal = sqrtf(target[0] * target[0] + target[2] * target[2]);
        if (horizontal < 1e-4f) { target[0] = 0.f; target[1] = -1.f; target[2] = 0.f; }
        else
        {
            const float scale = sqrtf(1.f - kMinSunHeight * kMinSunHeight) / horizontal;
            target[0] *= scale; target[2] *= scale; target[1] = -kMinSunHeight;
        }
    }

    // Ease towards a new direction (sector borders, time of day) instead of snapping the whole shadow field.
    const unsigned now = GetTickCount();
    float dt = m_lastTick ? (now - m_lastTick) * 0.001f : 0.f;
    m_lastTick = now;
    const float dot = m_direction[0] * target[0] + m_direction[1] * target[1] + m_direction[2] * target[2];
    if (!m_hasDirection || dot < 0.5f || dt > 1.f)
        memcpy(m_direction, target, sizeof(m_direction));
    else if (dot < 0.999999f)
    {
        float blend = dt * 3.f;
        blend = blend < 0.f ? 0.f : blend > 1.f ? 1.f : blend;
        for (int i = 0; i < 3; ++i) m_direction[i] += (target[i] - m_direction[i]) * blend;
        Normalize(m_direction);
    }
    m_hasDirection = true;
    memcpy(direction, m_direction, sizeof(m_direction));
    return true;
}

bool CNtlDynamicShadows::RenderCascade(int index, RwCamera* worldCamera, float distance, const float direction[3], bool objects)
{
    SCascade& cascade = m_cascade[index];
    RwFrame* worldFrame = RwCameraGetFrame(worldCamera);
    if (!worldFrame || !CNtlPLGlobal::m_pRpWorld)
        return false;
    const RwMatrix* ltm = RwFrameGetLTM(worldFrame);
    const RwV2d* window = RwCameraGetViewWindow(worldCamera);
    const float vx = window && window->x > 0.f ? window->x : 1.f;
    const float vy = window && window->y > 0.f ? window->y : 0.6f;

    // Smallest sphere around the view frustum from the eye to 'distance': its size does not change
    // when the camera turns, so the map keeps a constant texel size and can be snapped to texels.
    const float k = vx * vx + vy * vy;
    float centerDistance = distance * (1.f + k) * 0.5f;
    float radius;
    if (centerDistance > distance) { centerDistance = distance; radius = distance * sqrtf(k); }
    else radius = centerDistance;
    radius = ceilf(radius * 1.02f + 0.5f);

    // Light basis (RenderWare: right = up x at).
    RwV3d at = { direction[0], direction[1], direction[2] };
    RwV3d reference = { 0.f, 1.f, 0.f };
    if (fabsf(at.y) > 0.99f) { reference.x = 0.f; reference.y = 0.f; reference.z = 1.f; }
    RwV3d right, up;
    RwV3dCrossProduct(&right, &reference, &at);
    RwV3dNormalize(&right, &right);
    RwV3dCrossProduct(&up, &at, &right);
    RwV3dNormalize(&up, &up);

    RwV3d center;
    center.x = ltm->pos.x + ltm->at.x * centerDistance;
    center.y = ltm->pos.y + ltm->at.y * centerDistance;
    center.z = ltm->pos.z + ltm->at.z * centerDistance;
    // Snap the centre to whole texels along the light's right / up: no crawling edges when the camera moves.
    const float texel = 2.f * radius / (float)m_mapSize;
    const float cr = RwV3dDotProduct(&center, &right), cu = RwV3dDotProduct(&center, &up);
    const float dr = floorf(cr / texel + 0.5f) * texel - cr, du = floorf(cu / texel + 0.5f) * texel - cu;
    center.x += right.x * dr + up.x * du;
    center.y += right.y * dr + up.y * du;
    center.z += right.z * dr + up.z * du;

    const float nearClip = 1.f;
    const float back = radius + kCasterMargin + nearClip;
    RwFrame* frame = RwCameraGetFrame(m_lightCamera);
    RwMatrix* matrix = RwFrameGetMatrix(frame);
    *RwMatrixGetRight(matrix) = right;
    *RwMatrixGetUp(matrix) = up;
    *RwMatrixGetAt(matrix) = at;
    RwV3d* pos = RwMatrixGetPos(matrix);
    pos->x = center.x - at.x * back; pos->y = center.y - at.y * back; pos->z = center.z - at.z * back;
    RwMatrixUpdate(matrix);
    RwFrameUpdateObjects(frame);

    RwV2d viewWindow = { radius, radius };
    RwCameraSetViewWindow(m_lightCamera, &viewWindow);
    RwCameraSetNearClipPlane(m_lightCamera, nearClip);
    RwCameraSetFarClipPlane(m_lightCamera, back + radius);
    RwCameraSetFogDistance(m_lightCamera, back + radius);

    bool ok = false;
    RpWorldAddCamera(CNtlPLGlobal::m_pRpWorld, m_lightCamera);
    RwD3D9SetDepthOverride(cascade.surface);
    if (RwCameraBeginUpdate(m_lightCamera))
    {
        // The camera has no Z raster of its own, so RenderWare's clear skips depth: clear the map here.
        m_device->Clear(0, NULL, D3DCLEAR_ZBUFFER | D3DCLEAR_STENCIL, 0, 1.f, 0);

        double projection[4][4];
        ok = ReadViewProj(cascade.viewProj, &projection[0][0]);
        // Orthographic projection expected: x, y, z scales on the diagonal, w untouched.
        ok = ok && fabs(projection[0][0]) > 1e-9 && fabs(projection[1][1]) > 1e-9 && fabs(projection[2][2]) > 1e-9 &&
             fabs(projection[3][3] - 1.0) < 1e-6 && fabs(projection[2][3]) < 1e-9;
        if (ok)
        {
            cascade.halfWidth = 1.0 / fabs(projection[0][0]);
            cascade.halfHeight = 1.0 / fabs(projection[1][1]);
            cascade.range = 1.0 / fabs(projection[2][2]);

            // These states are put back to the Direct3D defaults, NOT to what RwD3D9GetRenderState
            // returns: RenderWare's cache starts every state it never set at 0xFFFFFFFF
            // (D3D9RenderStateCacheClear), and "restoring" that sent a NaN depth bias / slope bias
            // to the device for every later draw of the frame, GUI included. The rest of the client
            // also treats 0 as the resting depth bias (NtlPLRenderState.cpp, particle systems).
            RwD3D9SetRenderState(D3DRS_SLOPESCALEDEPTHBIAS, FloatBits(kSlopeBias));
            RwD3D9SetRenderState(D3DRS_DEPTHBIAS, FloatBits((float)(kCasterBiasMetres / cascade.range)));
            RwD3D9SetRenderState(D3DRS_COLORWRITEENABLE, 0);
            // No ink hull in the map: half the triangles and no fattened silhouette.
            const RwBool oldSkipEdge = CNtlPLCharacter::GetSkipEdge();
            CNtlPLCharacter::SetSkipEdge(TRUE);

            g_casters.camera = m_lightCamera;
            g_casters.viewer = ltm->pos;
            g_casters.objects = objects;
            g_casters.drawn.clear();
            RwCameraForAllSectorsInFrustum(m_lightCamera, CasterSectorCallback, &g_casters);

            CNtlPLCharacter::SetSkipEdge(oldSkipEdge);
            RwD3D9SetRenderState(D3DRS_COLORWRITEENABLE, 0x0000000F);
            RwD3D9SetRenderState(D3DRS_DEPTHBIAS, 0);
            RwD3D9SetRenderState(D3DRS_SLOPESCALEDEPTHBIAS, 0);
            // RenderWare defers render states until its next draw: push them to the device now, so
            // nothing drawn outside RenderWare's pipelines can inherit the caster pass.
            _rwD3D9RenderStateFlushCache();
            RwD3D9SetVertexShader(NULL);
            RwD3D9SetPixelShader(NULL);
        }
        RwCameraEndUpdate(m_lightCamera);
    }
    RwD3D9SetDepthOverride(NULL);
    RpWorldRemoveCamera(CNtlPLGlobal::m_pRpWorld, m_lightCamera);
    return ok;
}

void CNtlDynamicShadows::BeginFrame(IDirect3DDevice9* device, RwCamera* worldCamera)
{
    m_frameValid = m_applied = m_stencil = false;
    g_characterStencil = false;
    const SNtlDynamicShadowOptions& settings = g_options;
    int level = settings.level;
    if (level <= 0 || settings.strength <= 0 || !g_inGame)
    {
        // Off: give the memory back once and stay out of the frame.
        if (m_effect || m_cascadeCount || m_mask || m_lightCamera) { ReleaseDevice(); DestroyLightCamera(); }
        RwD3D9WorldDepthRelease(kWorldDepthUser);
        g_active = false;
        return;
    }
    g_active = false;   // set again by a successful Apply
    if (!device || !worldCamera || m_unavailable)
        return;
    if (!CNtlPLGlobal::m_pRpWorld || CNtlPLGlobal::m_RwCamera != worldCamera || !RwCameraGetFrame(worldCamera))
        return;
    m_device = device;

#if !defined(_WIN64)
    if (level > 2) level = 2;   // two 4096 cascades (~190 MB of video memory) only on the 64-bit client
#endif
    int count = level >= 2 ? 2 : 1;
    unsigned size = level >= 3 ? 4096 : 2048;
    float farDistance = level >= 3 ? 110.f : level == 2 ? 70.f : 40.f;
    if (settings.distance > 0) farDistance = (float)settings.distance;
    const float nearDistance = farDistance * (level >= 3 ? 0.22f : 0.23f);

    const RwMatrix* ltm = RwFrameGetLTM(RwCameraGetFrame(worldCamera));
    const float focus[3] = { ltm->pos.x + ltm->at.x * 10.f, ltm->pos.y + ltm->at.y * 10.f, ltm->pos.z + ltm->at.z * 10.f };
    float direction[3];
    if (!SunDirection(focus, direction))
        return;   // no sun here (not an error): the frame is the original one

    D3DCAPS9 caps = {};
    if (FAILED(device->GetDeviceCaps(&caps))) { m_unavailable = true; return; }
    while (size > 1024 && (caps.MaxTextureWidth < size || caps.MaxTextureHeight < size)) size /= 2;

    if (!RwD3D9WorldDepthRequest(kWorldDepthUser) || !EnsureEffect(device) || !EnsureMaps(device, count, size) || !EnsureLightCamera(size))
    {
        DBO_WARNING_MESSAGE("Dynamic shadows: unavailable (needs ps_3_0 and INTZ depth textures)");
        ReleaseDevice();
        RwD3D9WorldDepthRelease(kWorldDepthUser);
        m_unavailable = true;
        return;
    }

    bool ok = true;
    for (int i = 0; i < count && ok; ++i)
        ok = RenderCascade(i, worldCamera, count == 2 && i == 0 ? nearDistance : farDistance, direction, settings.objects);
    if (!ok)
        return;
    m_fadeEnd = farDistance;
    m_worldCamera = worldCamera;
    m_stencil = !settings.self;
    m_frameValid = true;
}

void CNtlDynamicShadows::WorldPassBegin(IDirect3DDevice9* device, RwCamera* worldCamera)
{
    if (!m_frameValid)
        return;
    if (worldCamera != m_worldCamera || device != m_device || !ReadViewProj(m_worldViewProj, NULL))
    {
        m_frameValid = false;
        return;
    }
    if (m_stencil)
    {
        // Characters write 1 while they draw; everything else leaves the cleared 0.
        device->Clear(0, NULL, D3DCLEAR_STENCIL, 0, 1.f, 0);
        g_characterStencil = true;
    }
}

void CNtlDynamicShadows::WorldPassEnd()
{
    g_characterStencil = false;
    m_frameValid = false;
}

bool CNtlDynamicShadows::DrawPass(const char* technique, unsigned width, unsigned height)
{
    struct Vertex { float x, y, z, u, v; };
    const Vertex quad[4] = { { -1.f, 1.f, 0.f, 0.f, 0.f }, { 1.f, 1.f, 0.f, 1.f, 0.f },
                             { -1.f, -1.f, 0.f, 0.f, 1.f }, { 1.f, -1.f, 0.f, 1.f, 1.f } };
    const float metrics[4] = { 1.f / width, 1.f / height, (float)width, (float)height };
    bool ok = SUCCEEDED(m_effect->SetVector("gRtMetrics", (const D3DXVECTOR4*)metrics)) &&
              SUCCEEDED(m_effect->SetTechnique(technique));
    UINT passes = 0;
    // The caller's state block restores everything, so the effect need not save state.
    if (!ok || FAILED(m_effect->Begin(&passes, 0))) return false;
    for (UINT pass = 0; pass < passes && ok; ++pass)
    {
        if (FAILED(m_effect->BeginPass(pass))) { ok = false; break; }
        m_device->SetFVF(D3DFVF_XYZ | D3DFVF_TEX1);
        ok = SUCCEEDED(m_device->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, quad, sizeof(Vertex)));
        m_effect->EndPass();
    }
    m_effect->End();
    return ok;
}

bool CNtlDynamicShadows::ApplyPasses(IDirect3DTexture9* depth, unsigned width, unsigned height)
{
    D3DSURFACE_DESC depthDesc = {};
    if (FAILED(depth->GetLevelDesc(0, &depthDesc)) || !depthDesc.Width || !depthDesc.Height)
        return false;
    if (width > depthDesc.Width) width = depthDesc.Width;
    if (height > depthDesc.Height) height = depthDesc.Height;
    if (!EnsureMask(width, height))
        return false;

    const SNtlDynamicShadowOptions& settings = g_options;
    const SCascade& first = m_cascade[0];

    // World camera clip -> light metric space of cascade 0 (metres; x, y across the map, z along the light).
    double inverse[4][4], toLight[4][4];
    if (!Invert(m_worldViewProj, inverse))
        return false;
    Multiply(inverse, first.viewProj, toLight);
    const double metric[3] = { first.halfWidth, first.halfHeight, first.range };
    for (int r = 0; r < 4; ++r)
        for (int c = 0; c < 3; ++c)
            toLight[r][c] *= metric[c];
    // Re-centre the metric space on the world camera: the shader then works with small numbers
    // (metres from the eye) instead of cancelling two large translations in single precision.
    const RwMatrix* ltm = RwFrameGetLTM(RwCameraGetFrame(m_worldCamera));
    double eye[3];
    for (int c = 0; c < 3; ++c)
        eye[c] = ((double)ltm->pos.x * first.viewProj[0][c] + (double)ltm->pos.y * first.viewProj[1][c] +
                  (double)ltm->pos.z * first.viewProj[2][c] + first.viewProj[3][c]) * metric[c];
    for (int r = 0; r < 4; ++r)
        for (int c = 0; c < 3; ++c)
            toLight[r][c] -= toLight[r][3] * eye[c];
    D3DXMATRIX toLightF;
    for (int r = 0; r < 4; ++r) for (int c = 0; c < 4; ++c) toLightF.m[r][c] = (float)toLight[r][c];
    const float camera[4] = { 0.f, 0.f, 0.f, 0.f };   // the eye is the origin of that space

    // Every cascade shares the light's orientation, so its clip space is the (eye-centred) metric
    // space of cascade 0 scaled and shifted per axis: clip_i = (P + eye) * scale + offset.
    float scale[MAX_CASCADES][4], offset[MAX_CASCADES][4];
    ZeroMemory(scale, sizeof(scale)); ZeroMemory(offset, sizeof(offset));
    const double halfTexel = 0.5 / (double)m_mapSize;
    for (int i = 0; i < m_cascadeCount; ++i)
    {
        const SCascade& cascade = m_cascade[i];
        const double size[3] = { cascade.halfWidth, cascade.halfHeight, cascade.range };
        double clipScale[3], clipOffset[3];
        for (int c = 0; c < 3; ++c)
        {
            const double ratio = metric[c] / size[c];          // cascade i units per cascade 0 unit
            clipScale[c] = ratio / metric[c];
            clipOffset[c] = cascade.viewProj[3][c] - first.viewProj[3][c] * ratio + eye[c] * clipScale[c];
        }
        scale[i][0] = (float)(0.5 * clipScale[0]);  offset[i][0] = (float)(0.5 * clipOffset[0] + 0.5 + halfTexel);
        scale[i][1] = (float)(-0.5 * clipScale[1]); offset[i][1] = (float)(-0.5 * clipOffset[1] + 0.5 + halfTexel);
        scale[i][2] = (float)clipScale[2];          offset[i][2] = (float)(clipOffset[2] - kReceiverBiasMetres / cascade.range);
        scale[i][3] = (float)(2.0 * cascade.halfWidth / (double)m_mapSize);   // metres per texel
    }
    if (m_cascadeCount < MAX_CASCADES)
    {
        memcpy(scale[1], scale[0], sizeof(scale[0]));
        memcpy(offset[1], offset[0], sizeof(offset[0]));
    }

    const float map[4] = { (float)m_mapSize, 1.f / (float)m_mapSize, (float)m_cascadeCount, settings.soft ? 1.f : 0.f };
    const float fadeStart = m_fadeEnd * 0.8f;
    const float fade[4] = { fadeStart, 1.f / (m_fadeEnd - fadeStart), kNormalOffsetBase, kNormalOffsetSlope };
    const float depthScale[2] = { (float)width / depthDesc.Width, (float)height / depthDesc.Height };
    // Cool, slightly blue shadow (anime cel shadow) instead of plain grey.
    const float strength = settings.strength * 0.01f;
    const float color[4] = { 1.f - strength * 0.62f, 1.f - strength * 0.58f, 1.f - strength * 0.48f, 1.f };

    // Bring the device in line with RenderWare's deferred render-state cache before capturing it.
    _rwD3D9RenderStateFlushCache();
    SSavedTargets saved(m_device, m_state);
    if (!saved.valid || !saved.target)
        return false;
    IDirect3DSurface9* maskSurface = NULL;
    bool ok = SUCCEEDED(m_mask->GetSurfaceLevel(0, &maskSurface)) && maskSurface;
    ok = ok && SUCCEEDED(m_effect->SetMatrix("gToLight", &toLightF));
    ok = ok && SUCCEEDED(m_effect->SetVector("gCamPos", (const D3DXVECTOR4*)camera));
    ok = ok && SUCCEEDED(m_effect->SetVectorArray("gCascadeScale", (const D3DXVECTOR4*)scale, MAX_CASCADES));
    ok = ok && SUCCEEDED(m_effect->SetVectorArray("gCascadeOffset", (const D3DXVECTOR4*)offset, MAX_CASCADES));
    ok = ok && SUCCEEDED(m_effect->SetVector("gMap", (const D3DXVECTOR4*)map));
    ok = ok && SUCCEEDED(m_effect->SetVector("gFade", (const D3DXVECTOR4*)fade));
    ok = ok && SUCCEEDED(m_effect->SetVector("gShadowColor", (const D3DXVECTOR4*)color));
    ok = ok && SUCCEEDED(m_effect->SetFloatArray("gDepthScale", depthScale, 2));
    ok = ok && SUCCEEDED(m_effect->SetTexture("depthTex", depth));
    ok = ok && SUCCEEDED(m_effect->SetTexture("shadowTex0", m_cascade[0].map));
    ok = ok && SUCCEEDED(m_effect->SetTexture("shadowTex1", m_cascade[m_cascadeCount > 1 ? 1 : 0].map));
    ok = ok && SUCCEEDED(m_effect->SetTexture("maskTex", m_mask));

    // Pass 1: shadow amount into the mask. The INTZ scene depth must not be bound while it is sampled.
    if (ok)
    {
        for (DWORD i = 0; i < 8; ++i) m_device->SetTexture(i, NULL);
        D3DVIEWPORT9 viewport = { 0, 0, width, height, 0.f, 1.f };
        ok = SUCCEEDED(m_device->SetDepthStencilSurface(NULL)) && SUCCEEDED(m_device->SetRenderTarget(0, maskSurface)) &&
             SUCCEEDED(m_device->SetViewport(&viewport)) && DrawPass("Mask", width, height);
    }
    // Pass 2: multiply into the world colour. The scene depth goes back as depth/stencil (not sampled
    // any more) so the stencil test can leave the characters out.
    if (ok)
    {
        for (DWORD i = 0; i < 8; ++i) m_device->SetTexture(i, NULL);
        D3DVIEWPORT9 viewport = { 0, 0, width, height, 0.f, 1.f };
        ok = SUCCEEDED(m_device->SetRenderTarget(0, saved.target)) && SUCCEEDED(m_device->SetDepthStencilSurface(saved.depth)) &&
             SUCCEEDED(m_device->SetViewport(&viewport)) &&
             DrawPass(m_stencil && saved.depth ? "CompositeStencil" : "Composite", width, height);
    }
    // Never keep the depth, the maps or the mask referenced by the effect.
    m_effect->SetTexture("depthTex", NULL); m_effect->SetTexture("shadowTex0", NULL);
    m_effect->SetTexture("shadowTex1", NULL); m_effect->SetTexture("maskTex", NULL);
    SafeRelease(maskSurface);
    ok = saved.Restore(m_device) && ok;
    return ok;
}

void CNtlDynamicShadows::Apply()
{
    if (!m_frameValid || m_applied || !m_device || !m_effect || !m_state || !m_worldCamera)
        return;
    if (RwCameraGetCurrentCamera() != m_worldCamera)   // some other view of the scene (render textures)
        return;
    m_applied = true;
    IDirect3DTexture9* depth = RwD3D9WorldDepthTexture();   // re-query every frame (reset-safe)
    RwRaster* raster = RwCameraGetRaster(m_worldCamera);
    if (!depth || !raster)
        return;
    // The world camera must render with the INTZ world depth (window-size Z raster): with SSAA 2x
    // it has its own Z buffer and there is nothing to sample. Not an error: skip the frame.
    {
        IDirect3DSurface9* bound = NULL;
        IDirect3DSurface9* level = NULL;
        const bool same = SUCCEEDED(m_device->GetDepthStencilSurface(&bound)) && bound &&
                          SUCCEEDED(depth->GetSurfaceLevel(0, &level)) && level == bound;
        SafeRelease(level);
        SafeRelease(bound);
        if (!same)
            return;
    }
    const RwInt32 renderWidth = RwRasterGetWidth(raster);
    const RwInt32 renderHeight = RwRasterGetHeight(raster);
    if (renderWidth <= 0 || renderHeight <= 0)
        return;
    if (ApplyPasses(depth, (unsigned)renderWidth, (unsigned)renderHeight))
        g_active = true;
    else
    {
        DBO_WARNING_MESSAGE("Dynamic shadows: draw failed; disabled until the device is restored");
        ReleaseDevice();
        m_unavailable = true;
    }
}
