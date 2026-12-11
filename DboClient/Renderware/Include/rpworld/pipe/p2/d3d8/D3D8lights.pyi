# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/D3D8lights.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/D3D8lights.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D8lights.h                                                    *
# *
# Purpose : See D3D8lights.c                                                *
# *

# #ifndef D3D8LIGHTS_H  (preprocessor? i barely know her)
D3D8LIGHTS_H = True

#
# Includes

import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from balight import *  # noqa: F403 (it is fine)

#
# Global Defines

#
# Global Types

# RWPUBLIC
#
# typedef for struct RpD3D8AttenuationParams
RpD3D8AttenuationParams = struct RpD3D8AttenuationParams
#
# \ingroup rplightd3d8
# \struct RpD3D8AttenuationParams
# This type represents the attenuation model of a spot or point light.
@dataclass  # was a struct
class RpD3D8AttenuationParams:
    self.constant: "RwReal" = None
    /**< Constant attenuation coefficient */
    self.linear: "RwReal" = None
    /**< Linear attenuation coefficient */
    self.quadratic: "RwReal" = None
    /**< Quadratic attenuation coefficient */
# RWPUBLICEND

#
# Function prototypes

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # RWPUBLICEND

    #
    # We don't expose the plugin attach.  It's called internally by the world
    # module.
    RwBool: "extern" = None
    _rpD3D8LightPluginAttach(void)

    # RWPUBLIC
    void: "extern" = None
    RpD3D8LightSetAttenuationParams(RpLight *light, const RpD3D8AttenuationParams *params)

    void: "extern" = None
    RpD3D8LightGetAttenuationParams(const RpLight *light, RpD3D8AttenuationParams *params)

    RwBool: "extern" = None
    _rwD3D8LightsOpen(void)

    RwBool: "extern" = None
    _rwD3D8LightsGlobalEnable(RpLightFlag flags)

    RwBool: "extern" = None
    _rwD3D8LightDirectionalEnable(RpLight *light)

    RwBool: "extern" = None
    _rwD3D8LightLocalEnable(RpLight *light)

    void: "extern" = None
    _rwD3D8LightsEnable(RwBool enable, RwUInt32 type)

    void: "extern" = None
    _rwD3D8LightsClose(void)

    # RWPUBLICEND

    AmbientSaturated: "RwRGBAReal" = None


    # RWPUBLIC

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* D3D8LIGHTS_H */
