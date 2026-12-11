# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlTerrainShader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlTerrainShader.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_TERRAIN_SHADER_H  (preprocessor? i barely know her)
NTL_TERRAIN_SHADER_H = True

# SM3 terrain (graphic option TERRAIN_SHADER, off by default): draws a terrain sector with all of
# its splat layers, the baked sector shadow, the vertex colour, the day/night factor and the linear
# fog in one vs_3_0 / ps_3_0 pass instead of the fixed-function passes of
# _RpNtlWorldD3D9RenderCallback01. With the extra options off it reproduces the original image.
# Falls back to the original path when the device has no shader model 3, a shader cannot be
# created, clip planes are on, or the sector's data is not what the shader expects.

CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")
RxD3D9InstanceData = object  # forward declaration (python: "what is a forward declaration")
RxD3D9ResEntryHeader = object  # forward declaration (python: "what is a forward declaration")

# Graphic options, at start-up and on option apply.
#   filter    : trilinear + anisotropic sampling of the tiled terrain textures (mips built when missing).
#   rangeFog  : fog by true distance to the camera instead of depth (no fog shift when turning the camera).
#   lightPercent 0..100: soft sun shading from the zone's directional light and the terrain slope (0 = off).
#   macro     : low-frequency brightness variation that hides texture tiling.
def NtlSetTerrainShader(enabled, filter, rangeFog, lightPercent, macro) -> None: ...

# The TERRAIN_SHADER option. Check it before preparing the arguments of NtlTerrainShaderDraw.
def NtlTerrainShaderEnabled() -> "bool": ...

# TRUE when the sector was drawn; FALSE keeps the original fixed-function path for this draw.
# useShadow: the caller's decision to apply the baked sector shadow (texture present and allowed).
def NtlTerrainShaderDraw(sector, instance, header, useShadow) -> "RwBool": ...

# The sector's terrain textures / geometry are going away.
def NtlTerrainShaderSectorRelease(sector) -> None: ...

# Device shutdown (world pipeline destruction): releases shaders and cached textures.
def NtlTerrainShaderRelease() -> None: ...

# #endif
