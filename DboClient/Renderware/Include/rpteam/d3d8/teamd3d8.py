# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamd3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamd3d8.c` (181 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpteam import *  # noqa: F403 (it is fine)
from rpmatfx import *  # noqa: F403 (it is fine)

from team import *  # noqa: F403 (it is fine)
from teamstatic import *  # noqa: F403 (it is fine)
from teamskin import *  # noqa: F403 (it is fine)
from teammatfx import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
#
# \defgroup rpteamd3d8 D3D8
# \ingroup rpteam
#
# D3D8 platform specific documentation for RpTeam.

# \ingroup rpteamd3d8
# \page WarningD3D8ShadowsUseStencilBuffer D3D8 Shadows Use the Stencil Buffer
#
# The D3D8 implementation of RpTeam makes use of the stencil buffer to create
# shadows. For it to work properly, you must clear the stencil buffer to 0
# when you clear the main camera's raster. You can do this with this code:
#
# \verbatim
# #if (defined (D3D8_DRVMODEL_H))
# RwD3D8SetStencilClear(0);
#
# RwCameraClear(Camera, &BackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE | rwCAMERACLEARSTENCIL );
# #else
# RwCameraClear(Camera, &BackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE );
# #endif
# \endverbatim

#
# \ingroup rpteamd3d8
# \page d3d8compatibility D3D8 Compatibility Matrix
#
# Listed below are the supported D3D8 options for RpTeam.
#
# \verbatim
# SUPPORTED
# LIGHTING
# Ambient                    Yes
# Directional                Yes
# Other                       No
#
# SKINNING
# Maximum Weights              2
#
# MATERIAL EFFECTS
# Dual                    Soft/Hard
# Environmental           Soft/Hard
# Other
#
# GEOMETRY PROPERTIES
# Pre-light color             No
# Pre-light color alpha       No
# Material color             Yes
# Material color alpha       Yes
#
# FOG                        Yes
# \endverbatim
#

#
# \ingroup rpteamd3d8
# \page d3d8palettelimitations D3D8 Palettized Textures Limitations
#
# The D3D8 version of RpTeam does not support using two
# palettized textures in the same material effect for skinned objects.
#
# \see \ref rpmatfxd3d8overview
#

static RxPipeline *TeamD3D8Pipelines[TEAMD3D8PIPEID_MAX] =
    None, /* TEAMD3D8PIPEID_NAPIPE */
    None, /* TEAMD3D8PIPEID_STATIC */
    None, /* TEAMD3D8PIPEID_SKINNED */
    None, /* TEAMD3D8PIPEID_STATIC_MATFX */
    None, /* TEAMD3D8PIPEID_SKINNED_MATFX */
    None, /* TEAMD3D8PIPEID_STATIC_SHADOW */
    None, /* TEAMD3D8PIPEID_SKINNED_SHADOW */

#
# _rpTeamD3D8AddRenderPipeline
#
# Add a render pipeline to the render pipelines array.
#
# Inputs RxPipeline * - pipeline to be added
void
_rpTeamD3D8SetRenderPipeline(RxPipeline *pipe, TeamD3D8PipeId pipeId)
    RWFUNCTION(RWSTRING("_rpTeamD3D8SetRenderPipeline"))
    RWASSERT(pipeId > TEAMD3D8PIPEID_NAPIPE and pipeId < TEAMD3D8PIPEID_MAX)

    TeamD3D8Pipelines[pipeId] = pipe

    RWRETURNVOID()

#
# _rpTeamGetRenderPipelines
#
# Returns a pointer to the array of rendering pipelines.
#
# Inputs :
# Outputs: RxPipeline ** - Array of rendering pipelines.
RxPipeline **
_rpTeamGetRenderPipelines(void)
    pipelines: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpTeamGetRenderPipelines"))

    pipelines = TeamD3D8Pipelines

    RWRETURN(pipelines)

#
# _rpTeamInstancePipelinesDestroy
#
# Destroys the instance only pipelines.
#
# Inputs : void
# Outputs: void
void
_rpTeamInstancePipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpTeamInstancePipelinesDestroy"))

    RWRETURNVOID()

#
# _rpTeamInstancePipelinesCreate
#
# Destroys the instance only pipelines.
#
# Inputs : void
# Outputs: RxPipeline ** - Array of instance only pipelines.
RxPipeline **
_rpTeamInstancePipelinesCreate(void)
    RWFUNCTION(RWSTRING("_rpTeamInstancePipelinesCreate"))

    RWRETURN(None)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
