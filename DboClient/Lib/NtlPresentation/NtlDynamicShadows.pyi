# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDynamicShadows.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDynamicShadows.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_DYNAMIC_SHADOWS_H  (preprocessor? i barely know her)
NTL_DYNAMIC_SHADOWS_H = True

# Pointers only: no Direct3D / RenderWare headers needed by the files that just query the state.
IDirect3DDevice9 = object  # forward declaration (python: "what is a forward declaration")
IDirect3DTexture9 = object  # forward declaration (python: "what is a forward declaration")
IDirect3DSurface9 = object  # forward declaration (python: "what is a forward declaration")
IDirect3DStateBlock9 = object  # forward declaration (python: "what is a forward declaration")
ID3DXEffect = object  # forward declaration (python: "what is a forward declaration")
RwCamera = object  # forward declaration (python: "what is a forward declaration")

# Dynamic sun shadows (graphic option DYNAMIC_SHADOWS, off by default).
#
#   1. Shadow maps. Before the world camera update, characters (with their equipment) and the map
#      objects near the camera are drawn from the sun into one or two orthographic cascades. The
#      casters go through their normal RenderWare pipelines (fixed function, rpskintoon on x86,
#      CPU-skinned geometry on x64, per-pixel toon...): nothing is re-implemented. Only the depth
#      matters, and it lands in an INTZ depth texture that the D3D9 driver binds in place of the
#      light camera's Z buffer (RwD3D9SetDepthOverride). The colour target is a throwaway.
#   2. Screen pass. Inside the world pass, after every opaque layer and before the sorted
#      transparent entities (water, effects, names), a ps_3_0 pass rebuilds each pixel's position
#      from the INTZ scene depth, compares it against the shadow maps and multiplies the colour.
#      The terrain and object pipelines are not touched: they only receive.
#
# Characters do not receive by default: while the world pass runs they mark stencil 1
# (CNtlPLCharacter::RenderCallBack) and the composite skips those pixels, so the toon shading is
# not striped by self-shadowing. Grass and plants are never casters.
#
# Needs ps_3_0 / vs_3_0 and INTZ depth textures, and the world camera rendering with the
# window-size depth (the INTZ world depth of the RW driver: not in MSAA mode nor with SSAA 2x).
# Does nothing without a sun, or when any resource fails to create (the frame then looks
# exactly like the option off).
@dataclass  # was a struct
class SNtlDynamicShadowOptions:
    self.level: "int" = None  # 0 off, 1 = one 2048 cascade, 2 = two 2048 cascades, 3 = two 4096 cascades
    self.strength: "int" = None  # 0..100: how dark the shadow is
    self.objects: "bool" = None  # map objects (buildings, trees, props) cast too; off = characters only
    self.self: "bool" = None  # characters receive the dynamic shadow as well (self-shadowing on toon shading)
    self.soft: "bool" = None  # slightly softened edge (4 bilinear taps) instead of the hard one
    self.distance: "int" = None  # metres covered from the camera; 0 = automatic for the level

class CNtlDynamicShadows:
    # public:  (we are all consenting adults here)
    def Instance(self) -> "CNtlDynamicShadows": ...

    # Graphic options (start-up and option apply). Takes effect on the next frame.
    def SetOptions(self, options) -> None: ...
    def GetOptions(self) -> "SNtlDynamicShadowOptions": ...

    # Outside any camera update, right before the world camera's BeginUpdate: renders the maps.
    def BeginFrame(self, device, worldCamera) -> None: ...
    # Right after the world camera's BeginUpdate succeeded.
    def WorldPassBegin(self, device, worldCamera) -> None: ...
    # Inside the world pass, before the transparent entities (called through NtlDynamicShadowsApply).
    def Apply(self) -> None: ...
    # Before the world camera's EndUpdate.
    def WorldPassEnd(self) -> None: ...

    # D3DPOOL_DEFAULT resources: before every device Reset and on shutdown.
    def ReleaseDevice(self) -> None: ...
    # ReleaseDevice + the RenderWare light camera; before RenderWare shuts down.
    def Destroy(self) -> None: ...

    # private:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def __init__(self, CNtlDynamicShadows): ...
    self.operator = (const CNtlDynamicShadows&)

    class AnonymousEnum5460(IntEnum):
        MAX_CASCADES = 2
    @dataclass  # was a struct
    class SCascade:
        self.map: "IDirect3DTexture9" = None  # INTZ, size x size
        self.surface: "IDirect3DSurface9" = None  # level 0 of map
        double viewProj[4][4]  # world -> light clip (row vectors), as RenderWare set it
        double halfWidth, halfHeight, range  # metres covered by clip x, y in [-1, 1] and z in [0, 1]

    def EnsureEffect(self, device) -> "bool": ...
    def EnsureMaps(self, device, count, size) -> "bool": ...
    def EnsureLightCamera(self, size) -> "bool": ...
    def EnsureMask(self, width, height) -> "bool": ...
    def ReleaseMaps(self) -> None: ...
    def DestroyLightCamera(self) -> None: ...
    def SunDirection(self, focus, direction) -> "bool": ...
    def RenderCascade(self, index, worldCamera, distance, direction, objects) -> "bool": ...
    def DrawPass(self, technique, width, height) -> "bool": ...
    def ApplyPasses(self, depth, width, height) -> "bool": ...

    self.m_device: "IDirect3DDevice9" = None
    self.m_effect: "ID3DXEffect" = None
    self.m_state: "IDirect3DStateBlock9" = None
    self.m_mask: "IDirect3DTexture9" = None
    self.m_maskHeight: "m_maskWidth," = None
    self.m_cascade = [None] * MAX_CASCADES  # was SCascade[MAX_CASCADES]
    self.m_cascadeCount: "int" = None
    self.m_mapSize: "unsigned" = None
    self.m_lightCamera: "RwCamera" = None  # parallel camera, colour raster only (depth comes from the cascade map)
    self.m_worldCamera: "RwCamera" = None  # world camera of the frame being drawn
    double m_worldViewProj[4][4]
    self.m_direction = [None] * 3  # was float[3]  # smoothed light direction (pointing away from the sun)
    self.m_hasDirection: "bool" = None
    self.m_lastTick: "unsigned" = None
    self.m_fadeEnd: "float" = None
    self.m_frameValid: "bool" = None  # maps rendered for this frame
    self.m_applied: "bool" = None  # screen pass done for this frame
    self.m_stencil: "bool" = None  # characters excluded through stencil this frame
    self.m_unavailable: "bool" = None  # a resource failed; retried after the next device release

# True while the dynamic shadows are really being drawn (last frame). The character blob shadow
# steps back then (NtlSobCharProxyDecoration.cpp); always false with the option off.
def NtlDynamicShadowsActive() -> "bool": ...
# True while the world pass wants character pixels marked with stencil 1.
def NtlDynamicShadowsCharacterStencil() -> "bool": ...
# Set by the game stage (CGameStage::Create / Destroy). Outside the game world (login, lobby,
# character select) the shadows never run, whatever the setting says.
def NtlDynamicShadowsSetInGame(inGame) -> None: ...
# The flag above.
def NtlDynamicShadowsInGame() -> "bool": ...
# Hook for CNtlPLVisualManager::Render: applies the screen pass once per frame, when armed.
def NtlDynamicShadowsApply() -> None: ...

# #endif
