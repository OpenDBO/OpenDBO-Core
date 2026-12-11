# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/d3d9/skinplatform.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/d3d9/skinplatform.c` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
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

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpskind3d9features
# \page skinvertexshader RpSkin Vertex shaders
#
# The skin plugin uses vertex shaders when the video card supports them and
# if the maximun number of bones used by the atomic fits in the available
# number of vertex shader constants.
#

#
# \ingroup rpskind3d9features
# \page skinassembler RpSkin Matrix-blending Code
#
# \note This section only applies if the RenderWare SDK has been
# built with available assembler code. This is the default case.
#
# The matrix-blending code in the skin plugin has been changed in RWD3D9 to utilize x86
# and SSE assembler in order to increase performance in the skinning calculations.
#

#
# \defgroup rpskinbonelimit Bone limit
# \ingroup rpskind3d9restrictions
#
# \par Bone limit
# \li If the skinning is performed on the CPU, the bone limit is 256.
# \li If the skinning is performed using a vertex shader,
# the bone limit depends on the available number of vertex shader constants
# supported by the video card, and the number of lights on the scene affecting the atomic.
#

#
# \ingroup rpskind3d9
# \ref RpSkinGetD3D9Pipeline
#
# Returns one of the \ref rpskin's internal platform specific pipelines.
#
# The \ref rpskin plugin must be attached before using this function.
#
# \param d3d9Pipeline Type of the requested pipeline.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
#
# \see RpSkinAtomicSetType
# \see RpSkinAtomicGetType
RxPipeline *
def RpSkinGetD3D9Pipeline(d3d9Pipeline):
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpSkinGetD3D9Pipeline"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(rpNASKIND3D9PIPELINE < d3d9Pipeline)
    RWASSERT(rpSKIND3D9PIPELINEMAX > d3d9Pipeline)

    pipeline = _rpSkinPipeline(d3d9Pipeline)

    RWRETURN(pipeline)

#
#
void
_rxD3D9SkinVertexShaderSetBeginCallBack(RxPipelineNode *node, _rxD3D9VertexShaderBeginCallBack beginCallback)
    instanceData: "_rxD3D9SkinInstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("_rxD3D9SkinVertexShaderSetBeginCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.vertexShaderNode.beginCallback = beginCallback

    RWRETURNVOID()

#
#
void
_rxD3D9SkinVertexShaderSetLightingCallBack(RxPipelineNode *node, _rxD3D9VertexShaderLightingCallBack lightingCallback)
    instanceData: "_rxD3D9SkinInstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("_rxD3D9SkinVertexShaderSetBeginCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.vertexShaderNode.lightingCallback = lightingCallback

    RWRETURNVOID()

#
#
void
_rxD3D9SkinVertexShaderSetGetMaterialShaderCallBack(RxPipelineNode *node, _rxD3D9VertexShaderGetMaterialShaderCallBack getmaterialshaderCallback)
    instanceData: "_rxD3D9SkinInstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("_rxD3D9SkinVertexShaderSetBeginCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.vertexShaderNode.getmaterialshaderCallback = getmaterialshaderCallback

    RWRETURNVOID()

#
#
void
_rxD3D9SkinVertexShaderSetMeshRenderCallBack(RxPipelineNode *node, _rxD3D9VertexShaderMeshRenderCallBack meshRenderCallback)
    instanceData: "_rxD3D9SkinInstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("_rxD3D9SkinVertexShaderSetBeginCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.vertexShaderNode.meshRenderCallback = meshRenderCallback

    RWRETURNVOID()

#
#
void
_rxD3D9SkinVertexShaderSetEndCallBack(RxPipelineNode *node, _rxD3D9VertexShaderEndCallBack endCallback)
    instanceData: "_rxD3D9SkinInstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("_rxD3D9SkinVertexShaderSetBeginCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.vertexShaderNode.endCallback = endCallback

    RWRETURNVOID()
