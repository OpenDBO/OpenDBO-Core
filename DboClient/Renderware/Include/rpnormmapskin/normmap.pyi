# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpnormmapskin/normmap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpnormmapskin/normmap.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   normmap.h                                                  -*
# -                                                                         -*
# -  Purpose :   Normal Maps plugin internal API                            -*
# -                                                                         -*
# ===========================================================================

# #ifndef NORMMAP_H  (preprocessor? i barely know her)
NORMMAP_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

@dataclass  # was a struct
class NormalMapExt:
    self.normalMap: "RwTexture" = None
    self.envMap: "RwTexture" = None
    self.shininess: "RwReal" = None
    self.envmapFrame: "RwFrame" = None
    self.modulateEnvMap: "RwBool" = None
NormalMapExt = struct NormalMapExt

MATERIALGETNORMALMAP = lambda _material: None
((((_material)) + _rpNormMapMaterialExOffset))

CONSTMATERIALGETNORMALMAP = lambda _material: None
((((_material)) + _rpNormMapMaterialExOffset))

OBJECTGETNORMALMAP = lambda object, _offset: None
((((object)) + _offset))

CONSTOBJECTGETNORMALMAP = lambda object, _offset: None
((((object)) + _offset))

@dataclass  # was a struct
class ObjectNormalMapExt:
    self.enabled: "RwBool" = None
ObjectNormalMapExt = struct ObjectNormalMapExt

WORLDGETNORMALMAP = lambda _material: None
((((_material)) + _rpNormMapWorldExOffset))

CONSTWORLDGETNORMALMAP = lambda _material: None
((((_material)) + _rpNormMapWorldExOffset))

@dataclass  # was a struct
class NormalMapMatrixTransposed:
    RwReal right_x, up_x, at_x, pos_x
    RwReal right_y, up_y, at_y, pos_y
    RwReal right_z, up_z, at_z, pos_z
    RwReal right_w, up_w, at_w, pos_w
NormalMapMatrixTransposed = struct NormalMapMatrixTransposed

# ===========================================================================
# --- Private Variables -----------------------------------------------------*
# ===========================================================================

_rpNormMapMaterialExOffset: "RwInt32" = None
_rpNormMapWorldExOffset: "RwInt32" = None

_rpNormMapWorldSectorPipeline: "RxPipeline" = None

_rpNormMapMainLightActive: "RpLight" = None
_rpNormMapAmbientLightActive: "RpLight" = None

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void *
    _rpNormMapOpen(void *instance, RwInt32 offset, RwInt32 size)

    extern void *
    _rpNormMapClose(void *instance, RwInt32 offset, RwInt32 size)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* NORMMAP_H */
