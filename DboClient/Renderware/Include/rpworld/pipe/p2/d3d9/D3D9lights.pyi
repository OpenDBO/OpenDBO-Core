# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/D3D9lights.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/D3D9lights.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9lights.h                                                    *
# *
# Purpose : See D3D9lights.c                                                *
# *

# #ifndef D3D9LIGHTS_H  (preprocessor? i barely know her)
D3D9LIGHTS_H = True

#
# Includes

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from balight import *  # noqa: F403 (it is fine)

#
# Global Defines

#
# Global Types

# RWPUBLIC
#
# typedef for struct RpD3D9AttenuationParams
RpD3D9AttenuationParams = struct RpD3D9AttenuationParams
#
# \ingroup rplightd3d9
# \struct RpD3D9AttenuationParams
# This type represents the attenuation model of a spot or point light.
@dataclass  # was a struct
class RpD3D9AttenuationParams:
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
    _rpD3D9LightPluginAttach(void)

    # RWPUBLIC
    void: "extern" = None
    RpD3D9LightSetAttenuationParams(RpLight *light, const RpD3D9AttenuationParams *params)

    void: "extern" = None
    RpD3D9LightGetAttenuationParams(const RpLight *light, RpD3D9AttenuationParams *params)

    RwBool: "extern" = None
    _rwD3D9LightsOpen(void)

    RwBool: "extern" = None
    _rwD3D9LightsGlobalEnable(RpLightFlag flags)

    RwBool: "extern" = None
    _rwD3D9LightDirectionalEnable(RpLight *light)

    RwBool: "extern" = None
    _rwD3D9LightLocalEnable(RpLight *light)

    void: "extern" = None
    _rwD3D9LightsEnable(RwBool enable, RwUInt32 type)

    void: "extern" = None
    _rwD3D9LightsClose(void)

    # RWPUBLICEND

    AmbientSaturated: "RwRGBAReal" = None


    # RWPUBLIC

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* D3D9LIGHTS_H */
