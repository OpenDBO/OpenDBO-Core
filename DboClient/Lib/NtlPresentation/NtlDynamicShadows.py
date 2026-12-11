# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDynamicShadows.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDynamicShadows.cpp` (872 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
import d3dx9  # surely this is on PyPI
from NtlDynamicShadows import *  # noqa: F403 (it is fine)
# View/projection of the camera being rendered (d3d9device.c, set at every camera BeginUpdate).
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    if True:  # extern "C" (python is written in C, so this is basically a no-op)

        import math  # surely this is on PyPI
        import unordered_set  # surely this is on PyPI

        from NtlAtomic import *  # noqa: F403 (it is fine)
        from NtlPLGlobal import *  # noqa: F403 (it is fine)
        from NtlPLEntity import *  # noqa: F403 (it is fine)
        from NtlPLObject import *  # noqa: F403 (it is fine)
        from NtlPLCharacter import *  # noqa: F403 (it is fine)
        from NtlPLItem import *  # noqa: F403 (it is fine)
        from NtlPLWorldState import *  # noqa: F403 (it is fine)
        from NtlPLRenderState import *  # noqa: F403 (it is fine)
        from NtlPLVisualManager import *  # noqa: F403 (it is fine)
        from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
        from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
        from NtlWorldSector import *  # noqa: F403 (it is fine)
        from NtlWorldShadow import *  # noqa: F403 (it is fine)
        from NtlPLLight import *  # noqa: F403 (it is fine)
        from NtlDebug import *  # noqa: F403 (it is fine)

        from NtlDynamicShadowsShader import *  # noqa: F403 (it is fine)

        # D3D9 driver (Ntl_Plugin_World\driver\d3d9\d3d9device.c).
        if True:  # extern "C" (python is written in C, so this is basically a no-op)
            if True:  # extern "C" (python is written in C, so this is basically a no-op)
                if True:  # extern "C" (python is written in C, so this is basically a no-op)
                    if True:  # extern "C" (python is written in C, so this is basically a no-op)
                        # d3d9rendst.c: sends RenderWare's deferred render states to the device (rwcore.h only declares it
                        # when d3d9.h was included first).
                        if True:  # extern "C" (python is written in C, so this is basically a no-op)

                            class Anonymous:  # namespace (namespaces are just classes if you squint)
                                kFormatINTZ = MAKEFOURCC('I', 'N', 'T', 'Z')
                                # Casters this far towards the sun, outside the covered area, still reach it (towers, cliffs' props).
                                kCasterMargin = 120.
                                # Caster-side bias (rasterizer) and receiver-side bias (shader). Kept small: the normal offset does the work.
                                kSlopeBias = 1.5
                                kCasterBiasMetres = 0.015
                                kReceiverBiasMetres = 0.02
                                kNormalOffsetBase = 0.75  # texels, surface facing the sun
                                kNormalOffsetSlope = 1.75  # extra texels at grazing angles
                                # Sun never lower than ~20 degrees: shadows stay readable and the map is not stretched to infinity.
                                kMinSunHeight = 0.35

                                g_active = False
                                g_inGame = False
                                g_characterStencil = False
                                g_options = [ 0, 55, True, False, True, 0 ]

                                kWorldDepthUser = 2  # this effect's bit in RwD3D9WorldDepthRequest

                                def SafeRelease(p) -> None:
                                    if (p) { p.Release()
                                    p = None
                                    }

                                def FloatBits(f) -> "DWORD":
                                    d: "DWORD" = None
                                    memcpy(d, f, len(d))
                                    return d

                                # Saves render target 0, depth/stencil, viewport and all device state; restores on Restore().
                                @dataclass  # was a struct
                                class SSavedTargets:
                                    self.target: "IDirect3DSurface9" = None
                                    self.depth: "IDirect3DSurface9" = None
                                    self.viewport: "D3DVIEWPORT9" = None
                                    self.state: "IDirect3DStateBlock9" = None
                                    self.valid: "bool" = None

                                    def __init__(self, device, false):
                                        ZeroMemory(viewport, len(viewport))
                                        if FAILED(device.GetRenderTarget(0, target)) or FAILED(device.GetViewport(viewport)) or FAILED(state.Capture()):
                                            return
                                        device.GetDepthStencilSurface(depth)  # D3DERR_NOTFOUND when none is bound
                                        valid = True
                                    def Restore(self, device) -> "bool":
                                        ok = valid
                                        if target:
                                            ok = SUCCEEDED(device.SetRenderTarget(0, target)) and ok
                                        ok = SUCCEEDED(device.SetDepthStencilSurface(depth)) and ok
                                        ok = SUCCEEDED(device.SetViewport(viewport)) and ok
                                        if valid:
                                            ok = SUCCEEDED(state.Apply()) and ok
                                        SafeRelease(depth); SafeRelease(target)
                                        valid = False
                                        return ok
                                    def __del__(self):
                                        SafeRelease(depth)
                                        SafeRelease(target)

                                # ---- small double-precision matrix helpers (row vectors, D3D layout) ----
                                def FromD3D(m, out) -> None:
                                    for r in range(0, 4):
                                        for (int c = 0
                                        c < 4
                                        c += 1) out[r][c] = m.m[r][c]
                                def Multiply(a, b, out) -> None:
                                    double t[4][4]
                                    for r in range(0, 4):
                                        for c in range(0, 4):
                                            t[r][c] = a[r][0] * b[0][c] + a[r][1] * b[1][c] + a[r][2] * b[2][c] + a[r][3] * b[3][c]
                                    memcpy(out, t, len(t))
                                def Invert(m, out) -> "bool":
                                    # Gauss-Jordan with partial pivoting.
                                    double a[4][8]
                                    for r in range(0, 4):
                                        for c in range(0, 4):
                                            a[r][c] = m[r][c]
                                            a[r][c + 4] = r == c ? 1.0 : 0.0
                                        for col in range(0, 4):
                                            pivot = col
                                            for r in range(col + 1, 4):
                                                if (fabs(a[r][col]) > fabs(a[pivot][col])) pivot = r
                                            if fabs(a[pivot][col]) < 1e-30:
                                                return False
                                            if pivot != col:
                                                for (int c = 0
                                                c < 8
                                                c += 1)
                                            inv = 1.0 / a[col][col]
                                            for c in range(0, 8):
                                                a[col][c] *= inv
                                            for r in range(0, 4):
                                                if r == col:
                                                    continue
                                                f = a[r][col]
                                                if f != 0.0:
                                                    for (int c = 0
                                                    c < 8
                                                    c += 1) a[r][c] -= f * a[col][c]
                                    for r in range(0, 4):
                                        for (int c = 0
                                        c < 4
                                        c += 1) out[r][c] = a[r][c + 4]
                                    return True
                                def ReadViewProj(out, projection) -> "bool":
                                    D3DMATRIX view, proj
                                    memcpy(view, _RwD3D9D3D9ViewTransform, len(view))  # camera matrices: the transform cache can be stale here
                                    memcpy(proj, _RwD3D9D3D9ProjTransform, len(proj))
                                    double v[4][4], p[4][4]
                                    FromD3D(view, v); FromD3D(proj, p)
                                    Multiply(v, p, out)
                                    if projection:
                                        memcpy(projection, p, len(p))
                                    for r in range(0, 4):
                                        for (int c = 0
                                        c < 4
                                        c += 1) if (not _finite(out[r][c])) return False
                                    return True

                                # ---- casters ----
                                @dataclass  # was a struct
                                class SCasterContext:
                                    self.camera: "RwCamera" = None
                                    self.viewer: "RwV3d" = None  # world camera position
                                    self.objects: "bool" = None
                                    set drawn  # an atomic is tied to every sector it touches
                                g_casters: "SCasterContext" = None

                                # Same walk as NtlWorldSectorAtomicCallback (NtlPLRenderCallback.cpp), reduced to what casts:
                                # characters, their equipment and (optionally) map objects. Culling is done against the light
                                # camera only: the entity's own culling state belongs to the world camera (something behind
                                # the player still casts into view). Vegetation, effects, water and decals are not atomics of
                                # these classes and never get here; alpha-sorted atomics go through the alpha test of the
                                # baked-shadow tool so foliage casts its cut-out and not its quad.
                                def CasterSectorCallback(sector, data) -> "RpWorldSector":
                                    context = SCasterContext(data)
                                    cur = rwLinkListGetFirstLLLink(sector.collAtomicsInWorldSector)
                                    end = rwLinkListGetTerminator(sector.collAtomicsInWorldSector)
                                    while cur != end:
                                        tie = rwLLLinkGetData(cur, RpTie, lAtomicInWorldSector)
                                        atomic = tie.apAtom
                                        cur = rwLLLinkGetNext(cur)

                                        if not atomic or not rwObjectTestFlags(atomic, rpATOMICRENDER) or not atomic.renderCallBack:
                                            continue
                                        entity = CNtlPLEntity(RpNtlAtomicGetData(atomic))
                                        if not entity:
                                            continue
                                        type = entity.GetClassType()
                                        character = type == PLENTITY_CHARACTER or type == PLENTITY_ITEM
                                        if not character and not (type == PLENTITY_OBJECT and context.objects):
                                            continue
                                        if not entity.IsVisible(0):  # user visibility only (hidden players, scripted hides)
                                            continue
                                        if (entity.GetCullFlags() & NTL_PLEFLAG_CULLED_PVS) and CNtlPLGlobal.m_UseTerrainPVSMode:
                                            continue
                                        flags = RpNtlAtomicGetFlag(atomic)
                                        if flags & NTL_NOT_VISIBLE:  # collision meshes
                                            continue
                                        if type == PLENTITY_CHARACTER:
                                            if CNtlPLCharacter(entity).GetColor().alpha < 128:  # fading in / out, hidden skills
                                                continue
                                        elif type == PLENTITY_ITEM:
                                            owner = CNtlPLItem(entity).GetOwner()
                                            if owner and (owner.GetColor().alpha < 128 or not owner.IsVisible(0)):
                                                continue
                                        else:
                                            object = CNtlPLObject(entity)
                                            if object.GetWeightAlpha() < 0.5 and not (object.GetFlags() & NTL_PLEFLAG_OBJECT_FORCE_VISIBLE):
                                                continue  # distance fade: joins the map when it is half visible
                                            # Not drawn by the world camera beyond its authored view distance: no shadow without an object.
                                            bounds = RpAtomicGetWorldBoundingSphere(atomic)
                                            delta: "RwV3d" = None
                                            RwV3dSub(delta, bounds.center, context.viewer)
                                            if RwV3dLength(delta) - bounds.radius > object.GetVisibleCullingDistance():
                                                continue
                                            indoor = CNtlPLWorldState.GetActiveMiniIndoor()
                                            if indoor:
                                                if indoor.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE and object.GetObjectType() == EPL_OBJECT_TYPE_OUTDOOR_OBJECT:
                                                    continue
                                            elif object.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
                                                continue
                                        if RwCameraFrustumTestSphere(context.camera, RpAtomicGetWorldBoundingSphere(atomic)) == rwSPHEREOUTSIDE:
                                            continue
                                        if not context.drawn.insert(atomic).second:
                                            continue

                                        alphaTest = (flags & NTL_ALPHATEST) or (not character and (flags & NTL_ALPHA))
                                        if alphaTest:
                                            BeginNtlAotmicAlphaTestStateShadow()
                                        if flags & NTL_TWOSIDE:
                                            BeginNtlAtomicTwoSideState()
                                        atomic.renderCallBack(atomic)
                                        if flags & NTL_TWOSIDE:
                                            EndNtlAtomicTwoSideState()
                                        if alphaTest:
                                            EndNtlAtomicAlphaTestState()
                                        _rwD3D9LightsEnable(True, rpATOMIC)  # as the world callback does after every atomic
                                    return sector

                                def Normalize(v) -> None:
                                    len = sqrtf(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])
                                    if len > 1e-6:
                                        v[0] /= len
                                        v[1] /= len
                                        v[2] /= len

def NtlDynamicShadowsActive() -> "bool":
    return g_active
def NtlDynamicShadowsSetInGame(inGame) -> None:
    g_inGame = inGame
def NtlDynamicShadowsInGame() -> "bool":
    return g_inGame
def NtlDynamicShadowsCharacterStencil() -> "bool":
    return g_characterStencil
def NtlDynamicShadowsApply() -> None:
    CNtlDynamicShadows.Instance().Apply()

def SetOptions(self, options) -> None:
    g_options = options
    g_options.level = options.level < 0 ? 0 : options.level > 3 ? 3 : options.level
    g_options.strength = options.strength < 0 ? 0 : options.strength > 100 ? 100 : options.strength
    g_options.distance = options.distance <= 0 ? 0 : options.distance < 15 ? 15 : options.distance > 200 ? 200 : options.distance

def GetOptions(self) -> "SNtlDynamicShadowOptions":
    return g_options

def Instance(self) -> "CNtlDynamicShadows":
    instance: "CNtlDynamicShadows" = None
    return instance

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_device(NULL), m_effect(NULL), m_state(NULL), m_mask(NULL), m_maskWidth(0), m_maskHeight(0),
    m_cascadeCount(0), m_mapSize(0), m_lightCamera(None), m_worldCamera(None), m_hasDirection(False),
m_lastTick(0), m_fadeEnd(0.), m_frameValid(False), m_applied(False), m_stencil(False), m_unavailable(False)
    ZeroMemory(m_cascade, len(m_cascade))
    ZeroMemory(m_worldViewProj, len(m_worldViewProj))
    m_direction[0] = 0.
    m_direction[1] = -1.
    m_direction[2] = 0.

# Process exit: the device and RenderWare are already gone (Destroy ran with the camera); never touch them here.
def __del__(self):
    pass

def ReleaseMaps(self) -> None:
    for i in range(0, MAX_CASCADES):
        SafeRelease(m_cascade[i].surface)
        SafeRelease(m_cascade[i].map)
    m_cascadeCount = 0
    m_mapSize = 0

def ReleaseDevice(self) -> None:
    RwD3D9SetDepthOverride(None)
    ReleaseMaps()
    SafeRelease(m_mask)
    m_maskWidth = m_maskHeight = 0
    SafeRelease(m_state)
    SafeRelease(m_effect)
    m_frameValid = m_applied = m_stencil = False
    m_unavailable = False  # try again on the restored device
    g_active = False
    g_characterStencil = False

def DestroyLightCamera(self) -> None:
    if not m_lightCamera:
        return
    frame = RwCameraGetFrame(m_lightCamera)
    if frame:
        RwCameraSetFrame(m_lightCamera, None)
        RwFrameDestroy(frame)
    raster = RwCameraGetRaster(m_lightCamera)
    if raster:
        RwCameraSetRaster(m_lightCamera, None)
        RwRasterDestroy(raster)
    RwCameraDestroy(m_lightCamera)
    m_lightCamera = None

def Destroy(self) -> None:
    ReleaseDevice()
    DestroyLightCamera()
    m_device = None
    m_worldCamera = None
    m_hasDirection = False

def EnsureEffect(self, device) -> "bool":
    if m_effect and m_state:
        return True
    SafeRelease(m_state); SafeRelease(m_effect)
    caps = []
    if FAILED(device.GetDeviceCaps(caps)) or caps.PixelShaderVersion < D3DPS_VERSION(3, 0) or caps.VertexShaderVersion < D3DVS_VERSION(3, 0):
        return False
    errors = None
    hr = D3DXCreateEffect(device, DYNAMIC_SHADOWS_SHADER_SOURCE, (len(DYNAMIC_SHADOWS_SHADER_SOURCE) - 1), None, None, 0, None, m_effect, errors)
    if errors:
        OutputDebugStringA(errors.GetBufferPointer())
        errors.Release()
    if FAILED(hr) or not m_effect:
        SafeRelease(m_effect)
        return False
    techniques = [ "Mask", "Composite", "CompositeStencil" ]
    for i in range(0, len(techniques) / len(techniques[0])):
        t = m_effect.GetTechniqueByName(techniques[i])
        if not t or FAILED(m_effect.ValidateTechnique(t)):
            SafeRelease(m_effect)
            return False
    if FAILED(device.CreateStateBlock(D3DSBT_ALL, m_state)):
        SafeRelease(m_effect)
        return False
    return True

def EnsureMaps(self, device, count, size) -> "bool":
    if m_cascadeCount == count and m_mapSize == size:
        return True
    ReleaseMaps()
    for i in range(0, count):
        if FAILED(device.CreateTexture(size, size, 1, D3DUSAGE_DEPTHSTENCIL, kFormatINTZ, D3DPOOL_DEFAULT, m_cascade[i].map, None)) or not m_cascade[i].map or FAILED(m_cascade[i].map.GetSurfaceLevel(0, m_cascade[i].surface)) or not m_cascade[i].surface:
            ReleaseMaps()
            return False
    m_cascadeCount = count
    m_mapSize = size
    return True

def EnsureLightCamera(self, size) -> "bool":
    if m_lightCamera:
        raster = RwCameraGetRaster(m_lightCamera)
        if raster and RwRasterGetWidth(raster) == size and RwRasterGetHeight(raster) == size:
            return True
        DestroyLightCamera()
    # Throwaway colour target (the casters' pipelines need one; colour writes are masked off). 16 bit when possible.
    raster = RwRasterCreate(size, size, 0, rwRASTERTYPECAMERATEXTURE | rwRASTERFORMAT565)
    if not raster:
        raster = RwRasterCreate(size, size, 0, rwRASTERTYPECAMERATEXTURE)
    if not raster:
        return False
    frame = RwFrameCreate()
    camera = frame ? RwCameraCreate() : None
    if not camera:
        if frame:
            RwFrameDestroy(frame)
        RwRasterDestroy(raster)
        return False
    RwCameraSetFrame(camera, frame)
    RwCameraSetRaster(camera, raster)
    RwCameraSetProjection(camera, rwPARALLEL)
    m_lightCamera = camera
    return True

def EnsureMask(self, width, height) -> "bool":
    if m_mask and m_maskWidth == width and m_maskHeight == height:
        return True
    SafeRelease(m_mask)
    m_maskWidth = m_maskHeight = 0
    if FAILED(m_device.CreateTexture(width, height, 1, D3DUSAGE_RENDERTARGET, D3DFMT_A8R8G8B8, D3DPOOL_DEFAULT, m_mask, None)) or not m_mask:
        return False
    m_maskWidth = width
    m_maskHeight = height
    return True

# Direction the light travels. Preference: the direction baked for the terrain sector under the
# focus point, so the dynamic shadows line up with the baked terrain / object shadows (same rule as
# the directional character decal); otherwise the zone's first directional light.
def SunDirection(self, focus, direction) -> "bool":
    scene = CNtlPLVisualManager(GetSceneManager())
    world = scene ? scene.GetWorld() : None
    fields = world ? world.GetWorldFieldMgr() : None
    if not fields:
        return False

    found = False
    target = [ 0., -1., 0. ]
    if fields.m_pSectors:
        query = [ focus[0], focus[1], focus[2] ]
        sector = fields.GetSectorIdx(query)
        baked = sector >= 0 ? fields.m_pSectors[sector].m_pNtlWorldShadow : None
        if baked and baked.m_pTexShadow:
            at = [ baked.m_matLight.at.x, baked.m_matLight.at.y, baked.m_matLight.at.z ]
            len = sqrtf(at[0] * at[0] + at[1] * at[1] + at[2] * at[2])
            if len > 0.001 and at[1] / len < -0.15:
                target[0] = at[0] / len
                target[1] = at[1] / len
                target[2] = at[2] / len
                found = True
    if not found:
        lights = fields.GetNtlPLLight()
        sun = lights ? lights.GetDirectionalLight(0) : None
        frame = sun ? RpLightGetFrame(sun) : None
        if not frame:
            return False
        color = RpLightGetColor(sun)
        if color.red + color.green + color.blue <= 0.:
            return False
        ltm = RwFrameGetLTM(frame)
        target[0] = ltm.at.x
        target[1] = ltm.at.y
        target[2] = ltm.at.z
        Normalize(target)
        found = True

    # Keep the sun above the horizon and not too low.
    if target[1] > -kMinSunHeight:
        horizontal = sqrtf(target[0] * target[0] + target[2] * target[2])
        if horizontal < 1e-4:
            target[0] = 0.
            target[1] = -1.
            target[2] = 0.
        else:
            scale = sqrtf(1. - kMinSunHeight * kMinSunHeight) / horizontal
            target[0] *= scale
            target[2] *= scale
            target[1] = -kMinSunHeight

    # Ease towards a new direction (sector borders, time of day) instead of snapping the whole shadow field.
    now = GetTickCount()
    dt = m_lastTick ? (now - m_lastTick) * 0.001 : 0.
    m_lastTick = now
    dot = m_direction[0] * target[0] + m_direction[1] * target[1] + m_direction[2] * target[2]
    if not m_hasDirection or dot < 0.5 or dt > 1.:
        memcpy(m_direction, target, len(m_direction))
    elif dot < 0.999999:
        blend = dt * 3.
        blend = blend < 0. ? 0. : blend > 1. ? 1. : blend
        for i in range(0, 3):
            m_direction[i] += (target[i] - m_direction[i]) * blend
        Normalize(m_direction)
    m_hasDirection = True
    memcpy(direction, m_direction, len(m_direction))
    return True

def RenderCascade(self, index, worldCamera, distance, direction, objects) -> "bool":
    cascade = m_cascade[index]
    worldFrame = RwCameraGetFrame(worldCamera)
    if not worldFrame or not CNtlPLGlobal.m_pRpWorld:
        return False
    ltm = RwFrameGetLTM(worldFrame)
    window = RwCameraGetViewWindow(worldCamera)
    vx = window and window.x > 0. ? window.x : 1.
    vy = window and window.y > 0. ? window.y : 0.6

    # Smallest sphere around the view frustum from the eye to 'distance': its size does not change
    # when the camera turns, so the map keeps a constant texel size and can be snapped to texels.
    k = vx * vx + vy * vy
    centerDistance = distance * (1. + k) * 0.5
    radius: "float" = None
    if centerDistance > distance:
        centerDistance = distance
        radius = distance * sqrtf(k)
    else:
        radius = centerDistance
    radius = ceilf(radius * 1.02 + 0.5)

    # Light basis (RenderWare: right = up x at).
    at = [ direction[0], direction[1], direction[2] ]
    reference = [ 0., 1., 0. ]
    if fabsf(at.y) > 0.99:
        reference.x = 0.
        reference.y = 0.
        reference.z = 1.
    RwV3d right, up
    RwV3dCrossProduct(right, reference, at)
    RwV3dNormalize(right, right)
    RwV3dCrossProduct(up, at, right)
    RwV3dNormalize(up, up)

    center: "RwV3d" = None
    center.x = ltm.pos.x + ltm.at.x * centerDistance
    center.y = ltm.pos.y + ltm.at.y * centerDistance
    center.z = ltm.pos.z + ltm.at.z * centerDistance
    # Snap the centre to whole texels along the light's right / up: no crawling edges when the camera moves.
    texel = 2. * radius / m_mapSize
    cr = RwV3dDotProduct(center, right), cu = RwV3dDotProduct(center, up)
    dr = floorf(cr / texel + 0.5) * texel - cr, du = floorf(cu / texel + 0.5) * texel - cu
    center.x += right.x * dr + up.x * du
    center.y += right.y * dr + up.y * du
    center.z += right.z * dr + up.z * du

    nearClip = 1.
    back = radius + kCasterMargin + nearClip
    frame = RwCameraGetFrame(m_lightCamera)
    matrix = RwFrameGetMatrix(frame)
    *RwMatrixGetRight(matrix) = right
    *RwMatrixGetUp(matrix) = up
    *RwMatrixGetAt(matrix) = at
    pos = RwMatrixGetPos(matrix)
    pos.x = center.x - at.x * back
    pos.y = center.y - at.y * back
    pos.z = center.z - at.z * back
    RwMatrixUpdate(matrix)
    RwFrameUpdateObjects(frame)

    viewWindow = [ radius, radius ]
    RwCameraSetViewWindow(m_lightCamera, viewWindow)
    RwCameraSetNearClipPlane(m_lightCamera, nearClip)
    RwCameraSetFarClipPlane(m_lightCamera, back + radius)
    RwCameraSetFogDistance(m_lightCamera, back + radius)

    ok = False
    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, m_lightCamera)
    RwD3D9SetDepthOverride(cascade.surface)
    if RwCameraBeginUpdate(m_lightCamera):
        # The camera has no Z raster of its own, so RenderWare's clear skips depth: clear the map here.
        m_device.Clear(0, None, D3DCLEAR_ZBUFFER | D3DCLEAR_STENCIL, 0, 1., 0)

        double projection[4][4]
        ok = ReadViewProj(cascade.viewProj, projection[0][0])
        # Orthographic projection expected: x, y, z scales on the diagonal, w untouched.
        ok = ok and fabs(projection[0][0]) > 1e-9 and fabs(projection[1][1]) > 1e-9 and fabs(projection[2][2]) > 1e-9 and
        fabs(projection[3][3] - 1.0) < 1e-6 and fabs(projection[2][3]) < 1e-9
        if ok:
            cascade.halfWidth = 1.0 / fabs(projection[0][0])
            cascade.halfHeight = 1.0 / fabs(projection[1][1])
            cascade.range = 1.0 / fabs(projection[2][2])

            # These states are put back to the Direct3D defaults, NOT to what RwD3D9GetRenderState
            # returns: RenderWare's cache starts every state it never set at 0xFFFFFFFF
            # (D3D9RenderStateCacheClear), and "restoring" that sent a NaN depth bias / slope bias
            # to the device for every later draw of the frame, GUI included. The rest of the client
            # also treats 0 as the resting depth bias (NtlPLRenderState.cpp, particle systems).
            RwD3D9SetRenderState(D3DRS_SLOPESCALEDEPTHBIAS, FloatBits(kSlopeBias))
            RwD3D9SetRenderState(D3DRS_DEPTHBIAS, FloatBits((kCasterBiasMetres / cascade.range)))
            RwD3D9SetRenderState(D3DRS_COLORWRITEENABLE, 0)
            # No ink hull in the map: half the triangles and no fattened silhouette.
            oldSkipEdge = CNtlPLCharacter.GetSkipEdge()
            CNtlPLCharacter.SetSkipEdge(True)

            g_casters.camera = m_lightCamera
            g_casters.viewer = ltm.pos
            g_casters.objects = objects
            g_casters.drawn.clear()
            RwCameraForAllSectorsInFrustum(m_lightCamera, CasterSectorCallback, g_casters)

            CNtlPLCharacter.SetSkipEdge(oldSkipEdge)
            RwD3D9SetRenderState(D3DRS_COLORWRITEENABLE, 0x0000000F)
            RwD3D9SetRenderState(D3DRS_DEPTHBIAS, 0)
            RwD3D9SetRenderState(D3DRS_SLOPESCALEDEPTHBIAS, 0)
            # RenderWare defers render states until its next draw: push them to the device now, so
            # nothing drawn outside RenderWare's pipelines can inherit the caster pass.
            _rwD3D9RenderStateFlushCache()
            RwD3D9SetVertexShader(None)
            RwD3D9SetPixelShader(None)
        RwCameraEndUpdate(m_lightCamera)
    RwD3D9SetDepthOverride(None)
    RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, m_lightCamera)
    return ok

def BeginFrame(self, device, worldCamera) -> None:
    m_frameValid = m_applied = m_stencil = False
    g_characterStencil = False
    settings = g_options
    level = settings.level
    if level <= 0 or settings.strength <= 0 or not g_inGame:
        # Off: give the memory back once and stay out of the frame.
        if m_effect or m_cascadeCount or m_mask or m_lightCamera:
            ReleaseDevice()
            DestroyLightCamera()
        RwD3D9WorldDepthRelease(kWorldDepthUser)
        g_active = False
        return
    g_active = False  # set again by a successful Apply
    if not device or not worldCamera or m_unavailable:
        return
    if not CNtlPLGlobal.m_pRpWorld or CNtlPLGlobal.m_RwCamera != worldCamera or not RwCameraGetFrame(worldCamera):
        return
    m_device = device

    # #if !defined(_WIN64)  (preprocessor? i barely know her)
    if level > 2:  # two 4096 cascades (~190 MB of video memory) only on the 64-bit client
        level = 2
    # #endif
    count = level >= 2 ? 2 : 1
    size = level >= 3 ? 4096 : 2048
    farDistance = level >= 3 ? 110. : level == 2 ? 70. : 40.
    if settings.distance > 0:
        farDistance = settings.distance
    nearDistance = farDistance * (level >= 3 ? 0.22 : 0.23)

    ltm = RwFrameGetLTM(RwCameraGetFrame(worldCamera))
    focus = [ ltm.pos.x + ltm.at.x * 10., ltm.pos.y + ltm.at.y * 10., ltm.pos.z + ltm.at.z * 10. ]
    direction = [None] * 3  # was float[3]
    if not SunDirection(focus, direction):
        return  # no sun here (not an error): the frame is the original one

    caps = []
    if FAILED(device.GetDeviceCaps(caps)):
        m_unavailable = True
        return
    while size > 1024 and (caps.MaxTextureWidth < size or caps.MaxTextureHeight < size):
        size /= 2

    if not RwD3D9WorldDepthRequest(kWorldDepthUser) or not EnsureEffect(device) or not EnsureMaps(device, count, size) or not EnsureLightCamera(size):
        DBO_WARNING_MESSAGE("Dynamic shadows: unavailable (needs ps_3_0 and INTZ depth textures)")
        ReleaseDevice()
        RwD3D9WorldDepthRelease(kWorldDepthUser)
        m_unavailable = True
        return

    ok = True
    for i in range(0, count and ok):
        ok = RenderCascade(i, worldCamera, count == 2 and i == 0 ? nearDistance : farDistance, direction, settings.objects)
    if not ok:
        return
    m_fadeEnd = farDistance
    m_worldCamera = worldCamera
    m_stencil = not settings.self
    m_frameValid = True

def WorldPassBegin(self, device, worldCamera) -> None:
    if not m_frameValid:
        return
    if worldCamera != m_worldCamera or device != m_device or not ReadViewProj(m_worldViewProj, None):
        m_frameValid = False
        return
    if m_stencil:
        # Characters write 1 while they draw; everything else leaves the cleared 0.
        device.Clear(0, None, D3DCLEAR_STENCIL, 0, 1., 0)
        g_characterStencil = True

def WorldPassEnd(self) -> None:
    g_characterStencil = False
    m_frameValid = False

def DrawPass(self, technique, width, height) -> "bool":
    @dataclass  # was a struct
    class Vertex:
        float x, y, z, u, v
    quad = [ [ -1., 1., 0., 0., 0. ], [ 1., 1., 0., 1., 0. ],
    { -1., -1., 0., 0., 1. }, { 1., -1., 0., 1., 1. } }
    metrics = [ 1. / width, 1. / height, width, height ]
    ok = SUCCEEDED(m_effect.SetVector("gRtMetrics", metrics)) and
    SUCCEEDED(m_effect.SetTechnique(technique))
    passes = 0
    # The caller's state block restores everything, so the effect need not save state.
    if not ok or FAILED(m_effect.Begin(passes, 0)):
        return False
    for pass in range(0, passes and ok):
        if FAILED(m_effect.BeginPass(pass)):
            ok = False
            break
        m_device.SetFVF(D3DFVF_XYZ | D3DFVF_TEX1)
        ok = SUCCEEDED(m_device.DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, quad, len(Vertex)))
        m_effect.EndPass()
    m_effect.End()
    return ok

def ApplyPasses(self, depth, width, height) -> "bool":
    depthDesc = []
    if FAILED(depth.GetLevelDesc(0, depthDesc)) or not depthDesc.Width or not depthDesc.Height:
        return False
    if width > depthDesc.Width:
        width = depthDesc.Width
    if height > depthDesc.Height:
        height = depthDesc.Height
    if not EnsureMask(width, height):
        return False

    settings = g_options
    first = m_cascade[0]

    # World camera clip -> light metric space of cascade 0 (metres; x, y across the map, z along the light).
    double inverse[4][4], toLight[4][4]
    if not Invert(m_worldViewProj, inverse):
        return False
    Multiply(inverse, first.viewProj, toLight)
    metric = [ first.halfWidth, first.halfHeight, first.range ]
    for r in range(0, 4):
        for c in range(0, 3):
            toLight[r][c] *= metric[c]
    # Re-centre the metric space on the world camera: the shader then works with small numbers
    # (metres from the eye) instead of cancelling two large translations in single precision.
    ltm = RwFrameGetLTM(RwCameraGetFrame(m_worldCamera))
    eye = [None] * 3  # was double[3]
    for c in range(0, 3):
        eye[c] = (ltm.pos.x * first.viewProj[0][c] + ltm.pos.y * first.viewProj[1][c] + ltm.pos.z * first.viewProj[2][c] + first.viewProj[3][c]) * metric[c]
    for r in range(0, 4):
        for c in range(0, 3):
            toLight[r][c] -= toLight[r][3] * eye[c]
    toLightF: "D3DXMATRIX" = None
    for r in range(0, 4):
        for (int c = 0
        c < 4
        c += 1) toLightF.m[r][c] = toLight[r][c]
    camera = [ 0., 0., 0., 0. ]  # the eye is the origin of that space

    # Every cascade shares the light's orientation, so its clip space is the (eye-centred) metric
    # space of cascade 0 scaled and shifted per axis: clip_i = (P + eye) * scale + offset.
    float scale[MAX_CASCADES][4], offset[MAX_CASCADES][4]
    ZeroMemory(scale, len(scale)); ZeroMemory(offset, len(offset))
    halfTexel = 0.5 / m_mapSize
    for i in range(0, m_cascadeCount):
        cascade = m_cascade[i]
        size = [ cascade.halfWidth, cascade.halfHeight, cascade.range ]
        double clipScale[3], clipOffset[3]
        for c in range(0, 3):
            ratio = metric[c] / size[c]  # cascade i units per cascade 0 unit
            clipScale[c] = ratio / metric[c]
            clipOffset[c] = cascade.viewProj[3][c] - first.viewProj[3][c] * ratio + eye[c] * clipScale[c]
        scale[i][0] = (0.5 * clipScale[0]); offset[i][0] = (0.5 * clipOffset[0] + 0.5 + halfTexel)
        scale[i][1] = (-0.5 * clipScale[1]); offset[i][1] = (-0.5 * clipOffset[1] + 0.5 + halfTexel)
        scale[i][2] = clipScale[2]; offset[i][2] = (clipOffset[2] - kReceiverBiasMetres / cascade.range)
        scale[i][3] = (2.0 * cascade.halfWidth / m_mapSize)  # metres per texel
    if m_cascadeCount < MAX_CASCADES:
        memcpy(scale[1], scale[0], len(scale[0]))
        memcpy(offset[1], offset[0], len(offset[0]))

    map = [ m_mapSize, 1. / m_mapSize, m_cascadeCount, settings.soft ? 1. : 0. ]
    fadeStart = m_fadeEnd * 0.8
    fade = [ fadeStart, 1. / (m_fadeEnd - fadeStart), kNormalOffsetBase, kNormalOffsetSlope ]
    depthScale = [ width / depthDesc.Width, height / depthDesc.Height ]
    # Cool, slightly blue shadow (anime cel shadow) instead of plain grey.
    strength = settings.strength * 0.01
    color = [ 1. - strength * 0.62, 1. - strength * 0.58, 1. - strength * 0.48, 1. ]

    # Bring the device in line with RenderWare's deferred render-state cache before capturing it.
    _rwD3D9RenderStateFlushCache()
    SSavedTargets saved(m_device, m_state)
    if not saved.valid or not saved.target:
        return False
    maskSurface = None
    ok = SUCCEEDED(m_mask.GetSurfaceLevel(0, maskSurface)) and maskSurface
    ok = ok and SUCCEEDED(m_effect.SetMatrix("gToLight", toLightF))
    ok = ok and SUCCEEDED(m_effect.SetVector("gCamPos", camera))
    ok = ok and SUCCEEDED(m_effect.SetVectorArray("gCascadeScale", scale, MAX_CASCADES))
    ok = ok and SUCCEEDED(m_effect.SetVectorArray("gCascadeOffset", offset, MAX_CASCADES))
    ok = ok and SUCCEEDED(m_effect.SetVector("gMap", map))
    ok = ok and SUCCEEDED(m_effect.SetVector("gFade", fade))
    ok = ok and SUCCEEDED(m_effect.SetVector("gShadowColor", color))
    ok = ok and SUCCEEDED(m_effect.SetFloatArray("gDepthScale", depthScale, 2))
    ok = ok and SUCCEEDED(m_effect.SetTexture("depthTex", depth))
    ok = ok and SUCCEEDED(m_effect.SetTexture("shadowTex0", m_cascade[0].map))
    ok = ok and SUCCEEDED(m_effect.SetTexture("shadowTex1", m_cascade[m_cascadeCount > 1 ? 1 : 0].map))
    ok = ok and SUCCEEDED(m_effect.SetTexture("maskTex", m_mask))

    # Pass 1: shadow amount into the mask. The INTZ scene depth must not be bound while it is sampled.
    if ok:
        for i in range(0, 8):
            m_device.SetTexture(i, None)
        viewport = [ 0, 0, width, height, 0., 1. ]
        ok = SUCCEEDED(m_device.SetDepthStencilSurface(None)) and SUCCEEDED(m_device.SetRenderTarget(0, maskSurface)) and
        SUCCEEDED(m_device.SetViewport(viewport)) and DrawPass("Mask", width, height)
    # Pass 2: multiply into the world colour. The scene depth goes back as depth/stencil (not sampled
    # any more) so the stencil test can leave the characters out.
    if ok:
        for i in range(0, 8):
            m_device.SetTexture(i, None)
        viewport = [ 0, 0, width, height, 0., 1. ]
        ok = SUCCEEDED(m_device.SetRenderTarget(0, saved.target)) and SUCCEEDED(m_device.SetDepthStencilSurface(saved.depth)) and
        SUCCEEDED(m_device.SetViewport(viewport)) and
        DrawPass(m_stencil and saved.depth ? "CompositeStencil" : "Composite", width, height)
    # Never keep the depth, the maps or the mask referenced by the effect.
    m_effect.SetTexture("depthTex", None); m_effect.SetTexture("shadowTex0", None)
    m_effect.SetTexture("shadowTex1", None); m_effect.SetTexture("maskTex", None)
    SafeRelease(maskSurface)
    ok = saved.Restore(m_device) and ok
    return ok

def Apply(self) -> None:
    if not m_frameValid or m_applied or not m_device or not m_effect or not m_state or not m_worldCamera:
        return
    if RwCameraGetCurrentCamera() != m_worldCamera:  # some other view of the scene (render textures)
        return
    m_applied = True
    depth = RwD3D9WorldDepthTexture()  # re-query every frame (reset-safe)
    raster = RwCameraGetRaster(m_worldCamera)
    if not depth or not raster:
        return
    # The world camera must render with the INTZ world depth (window-size Z raster): with SSAA 2x
    # it has its own Z buffer and there is nothing to sample. Not an error: skip the frame.
    if True:  # scoped block (python does not have those, so here is an if)
        bound = None
        level = None
        same = SUCCEEDED(m_device.GetDepthStencilSurface(bound)) and bound and
        SUCCEEDED(depth.GetSurfaceLevel(0, level)) and level == bound
        SafeRelease(level)
        SafeRelease(bound)
        if not same:
            return
    renderWidth = RwRasterGetWidth(raster)
    renderHeight = RwRasterGetHeight(raster)
    if renderWidth <= 0 or renderHeight <= 0:
        return
    if ApplyPasses(depth, renderWidth, renderHeight):
        g_active = True
    else:
        DBO_WARNING_MESSAGE("Dynamic shadows: draw failed; disabled until the device is restored")
        ReleaseDevice()
        m_unavailable = True
