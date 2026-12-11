# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkpatchmatfx/mipkcalc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtmipkpatchmatfx/mipkcalc.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K Calc header.

# #ifndef MIPKCALC_H  (preprocessor? i barely know her)
MIPKCALC_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

MipKInfo = struct MipKInfo
@dataclass  # was a struct
class MipKInfo:
    self.clump: "RpClump" = None
    self.world: "RpWorld" = None
    self.texture: "RwTexture" = None
    self.kSum: "RwReal" = None
    self.numCounts: "RwInt32" = None
    self.polyToPixelArea: "RwReal" = None
    def RwBool(self, material, texture): ...


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RpAtomic *
    MipKSumKValuesForAtomic(RpAtomic *atomic, void *pData)

    extern RpWorldSector *
    MipKSumKValuesForSector(RpWorldSector *sector, void *pData)

    void: "extern" = None
    MipKAddTriangle( RwTexCoords *texCoords, RwV3d *transformedCPs, RwUInt32 indexA, RwUInt32 indexB, RwUInt32 indexC, MipKInfo *kInfo )

    void: "extern" = None
    MipKAddQuad( RwTexCoords *texCoords, RwV3d *transformedCPs, RwUInt32 indexA, RwUInt32 indexB, RwUInt32 indexC, RwUInt32 indexD, MipKInfo *kInfo )

    RwBool: "extern" = None
    MipKProcessMaterial(const RpMaterial *material, const RwTexture *texture)

    RwBool: "extern" = None
    MipKProcessMaterialFX(const RpMaterial *material, const RwTexture *texture)

    extern const RpWorldSector *
    MipKSumKValuesForSectorProcess(const RpWorldSector *sector, void *pData)

    extern const RpAtomic *
    MipKSumKValuesForAtomicProcess(const RpAtomic *atomic, void *pData)

    extern const RpAtomic *
    MipKSumKValuesForPatchProcess(const RpAtomic *atomic, void *pData)

    # #ifdef __cplusplus
# #endif  /* __cplusplus */

# #endif /* MIPKCALC_H */
