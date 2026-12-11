# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamrenderopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamrenderopengl.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamrenderopengl.h
#
# Purpose:
#

# #if !defined( TEAMRENDEROPENGL_H )  (preprocessor? i barely know her)
TEAMRENDEROPENGL_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Extern variables
# =====================================================================


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    void: "extern" = None
    _rwOpenGLLightsEnable( const RwBool enableLighting )

    RwBool: "extern" = None
    _rwOpenGLLightsGlobalLightsEnable(const RpLightFlag lightFlags, const RwBool initDirectionalLights)

    void: "extern" = None
    _rwOpenGLLightsAddAmbientLight(const RpLight * const ambLight)

    void: "extern" = None
    _rwOpenGLLightsAddDirectionalLight(const RpLight * const dirLight)

    void: "extern" = None
    _rwOpenGLTeamLightingCB(void *object)

    extern const RpTeam *
    _rpTeamRender(const RpTeam *team)

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( TEAMRENDEROPENGL_H ) */
