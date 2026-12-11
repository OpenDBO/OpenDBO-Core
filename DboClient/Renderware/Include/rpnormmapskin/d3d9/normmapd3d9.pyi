# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpnormmapskin/d3d9/normmapd3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpnormmapskin/d3d9/normmapd3d9.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   normmapd3d9.h                                              -*
# -                                                                         -*
# -  Purpose :   Normal Maps D3D9 plugin internal API                       -*
# -                                                                         -*
# ===========================================================================

# #ifndef NORMMAPD3D9_H  (preprocessor? i barely know her)
NORMMAPD3D9_H = True

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

@dataclass  # was a struct
class NormalMapPixelShaderConstants:
    self.colorDirLight: "RwV4d" = None
    self.colorAmbientLight: "RwV4d" = None
NormalMapPixelShaderConstants = struct NormalMapPixelShaderConstants

# ===========================================================================
# --- Private Variables -----------------------------------------------------*
# ===========================================================================

NormalMapPixelShader: "void" = None
NormalMapPrelitPixelShader: "void" = None
NormalMapEnvMapPixelShader: "void" = None
NormalMapEnvMapPrelitPixelShader: "void" = None

NormalMapNoTexturePixelShader: "void" = None
NormalMapPrelitNoTexturePixelShader: "void" = None
NormalMapEnvMapNoTexturePixelShader: "void" = None
NormalMapEnvMapPrelitNoTexturePixelShader: "void" = None

NormalMapEnvMapMetalPixelShader: "void" = None
NormalMapEnvMapMetalPrelitPixelShader: "void" = None

NormalMapMainLight: "RpLight" = None
NormalMapAmbientColor: "RwRGBAReal" = None

NormalMapEnvMapTexMat: "RwMatrix" = None

NormalMapSupported: "RwBool" = None

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    NormalMapCreatePipelines(void)

    extern RxPipeline *
    NormalMapCreateAtomicPipeline(void)

    extern RxPipeline *
    NormalMapCreateWorldSectorPipeline(void)

    void: "extern" = None
    NormalMapDestroyPipelines(void)

    # External utility functions
    RwBool: "extern" = None
    _rwD3D9TextureHasAlpha(const RwTexture *texture)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* NORMMAPD3D9_H */
