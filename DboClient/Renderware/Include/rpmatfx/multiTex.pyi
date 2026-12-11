# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/multiTex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/multiTex.h` (176 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# multitex.h : Multitexturing (not all platforms)

# RWPUBLIC

# #ifndef RPMATFX_MULTITEX_H  (preprocessor? i barely know her)
RPMATFX_MULTITEX_H = True

# RWPUBLICEND

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from multiTexEffect import *  # noqa: F403 (it is fine)


#
# Defines
rpMAXMULTITEXTURES = 8


#
# Types

rpMultiTextureRegEntry = struct rpMultiTextureRegEntry
@dataclass  # was a struct
class rpMultiTextureRegEntry:
    self.platformID: "RwPlatformID" = None
    self.pluginID: "RwUInt32" = None
    self.materialOffset: "RwUInt32" = None
    self.extensionSize: "RwUInt32" = None

#
# RpMultiTexture          (opaque)
@dataclass  # was a struct
class RpMultiTexture:
    self.regEntry: "rpMultiTextureRegEntry" = None

    self.numTextures: "RwUInt32" = None
    self.textures = [None] * rpMAXMULTITEXTURES  # was RwTexture[rpMAXMULTITEXTURES]
    self.coordMap = [None] * rpMAXMULTITEXTURES  # was RwUInt8[rpMAXMULTITEXTURES]

    self.effect: "RpMTEffect" = None

    self.extension: "void" = None

# RWPUBLIC
#
# \ingroup rpmultitex
# \struct RpMultiTexture
# RpMultiTexture is an opaque type.
#
# \see RpMaterialCreateMultiTexture
# \see RpMaterialGetMultiTexture
# \see RpMultiTextureSetTexture
# \see RpMultiTextureGetTexture
# \see RpMultiTextureSetCoords
# \see RpMultiTextureGetCoords
# \see RpMultiTextureSetEffect
# \see RpMultiTextureGetEffect
RpMultiTexture = struct RpMultiTexture
# RWPUBLICEND

@dataclass  # was a struct
class _rpMultiTextureGlobals:
    self.effect: "rpMTEffectGlobals" = None



#
# Global variables
_rpMultiTextureModule: "RwModuleInfo" = None


#
# Macros
RPMULTITEXTUREGLOBAL = lambda var: None
(RWPLUGINOFFSET(rpMultiTextureGlobals, RwEngineInstance, \ _rpMultiTextureModule.globalsOffset).var)

#
# Functions

# RWPUBLIC

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # --- MultiTexture Functions ------------------------------------------------

    RwUInt32: "extern" = None
    RpMultiTextureGetNumTextures(const RpMultiTexture *multiTexture)

    extern RpMultiTexture *
    RpMultiTextureSetTexture(RpMultiTexture *multiTexture, RwUInt32 index, RwTexture *texture)

    extern RwTexture *
    RpMultiTextureGetTexture(const RpMultiTexture *multiTexture, RwUInt32 index)

    extern RpMultiTexture *
    RpMultiTextureSetCoords(RpMultiTexture *multiTexture, RwUInt32 index, RwUInt32 texCoordIndex)

    RwUInt32: "extern" = None
    RpMultiTextureGetCoords(const RpMultiTexture *multiTexture, RwUInt32 index)

    extern RpMultiTexture *
    RpMultiTextureSetEffect(RpMultiTexture *multiTexture, RpMTEffect *effect)

    extern RpMTEffect *
    RpMultiTextureGetEffect(const RpMultiTexture *multiTexture)


    # --- Material MultiTexture Functions ---------------------------------------

    extern RpMaterial *
    RpMaterialCreateMultiTexture(RpMaterial *material, RwPlatformID platformID, RwUInt32 numTextures)

    extern RpMaterial *
    RpMaterialDestroyMultiTexture(RpMaterial *material, RwPlatformID platformID)

    extern RpMultiTexture *
    RpMaterialGetMultiTexture(const RpMaterial *material, RwPlatformID platformID)

    RwBool: "extern" = None
    RpMaterialQueryMultiTexturePlatform(RwPlatformID platformID)

    # RWPUBLICEND

    RwBool: "extern" = None
    _rpMultiTexturePluginAttach(void)

    RwBool: "extern" = None
    _rpMaterialRegisterMultiTexturePlugin(RwPlatformID platformID, RwUInt32 pluginID, RwUInt32 extensionSize)

    RwBool: "extern" = None
    _rpMultiTexturePlatformPluginsAttach(void)

    # RWPUBLIC

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RPMATFX_MULTITEX_H */

# RWPUBLICEND
