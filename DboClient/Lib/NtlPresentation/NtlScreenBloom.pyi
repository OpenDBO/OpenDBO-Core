# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlScreenBloom.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlScreenBloom.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_SCREEN_BLOOM_H  (preprocessor? i barely know her)
NTL_SCREEN_BLOOM_H = True

import d3dx9  # surely this is on PyPI

# Optional screen bloom (graphic option BLOOM, off by default; with it off this class is never entered).
# Runs on the world image right before the main camera composite, so the AA filter and the HUD come
# after it: the HUD never glows.
# Pipeline: threshold + 13-tap Karis downsample to half resolution, a chain of 13-tap downsamples,
# tent upsamples blended back up the chain, and a composite of world + bloom into a target supplied
# by the caller (same size as the world image), which then replaces the world image for the composite.
# The chain uses A16B16G16R16F when the adapter can filter and blend it (no banding); otherwise
# A8R8G8B8 with a compressed range.
# Apply() restores render target 0, the depth surface, the viewport and every other device state
# (state block), so RenderWare's cached bindings stay valid.
class CNtlScreenBloom:
    # public:  (we are all consenting adults here)
    class AnonymousEnum2499(IntEnum):
        MAX_LEVELS = 6

    def __init__(self): ...
    def __del__(self):
        Release()

    def Create(self, device) -> "bool": ...
    # D3DPOOL_DEFAULT resources: call before every device Reset and on shutdown.
    def Release(self) -> None: ...
    def Ready(self) -> "bool":
        return m_effect != None and m_state != None

    # Draws 'input' + bloom into 'output' (both width x height). strength 0..100, threshold 0..95
    # (percent of white where the glow starts). Returns false when a device call failed.
    def Apply(self, device, input, output, width, height, strength, threshold) -> "bool": ...

    # private:  (we are all consenting adults here)
    def ReleaseTargets(self) -> None: ...
    def EnsureTargets(self, device, width, height) -> "bool": ...
    def Bind(self, device, texture, width, height) -> "bool": ...
    def DrawPass(self, device, technique, targetW, targetH, sourceW, sourceH) -> "bool": ...
    def Run(self, device, input, output, width, height, strength, threshold) -> "bool": ...

    def __init__(self, CNtlScreenBloom): ...
    self.operator = (const CNtlScreenBloom&)

    self.m_effect: "ID3DXEffect" = None
    self.m_state: "IDirect3DStateBlock9" = None
    self.m_level = [None] * MAX_LEVELS  # was IDirect3DTexture9[MAX_LEVELS]  # level 0 = half resolution, each next one half of the previous
    UINT m_levelW[MAX_LEVELS], m_levelH[MAX_LEVELS]
    self.m_levels: "UINT" = None
    UINT m_width, m_height  # full-resolution size the chain was made for
    self.m_chainFormat: "D3DFORMAT" = None  # A16B16G16R16F or A8R8G8B8, chosen in Create()

# #endif
