# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d9/skinplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d9/skinplatform.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   skinplatform.h                                             -*
# -                                                                         -*
# -  Purpose :   D3D9 Patch pipeline extension                               -*
# -                                                                         -*
# ===========================================================================

# #ifndef SKINPLATFORM_H  (preprocessor? i barely know her)
SKINPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpskind3d9 D3D9
# \ingroup rpskin
#
# D3D9 skin pipeline extension.

#
# \defgroup rpskind3d9features Features
# \ingroup rpskind3d9
#
# D3D9 skin pipeline features.

#
# \defgroup rpskind3d9restrictions Restrictions
# \ingroup rpskind3d9
#
# D3D9 skin pipeline restrictions.

# RWPUBLICEND

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLIC

# ===========================================================================
# --- D3D9 Defines -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- D3D9 Global Types ------------------------------------------------------*
# ===========================================================================

#
# \ingroup rpskind3d9
# \ref RpSkinD3D9Pipeline rendering pipelines available within
# the \ref RpSkin plugin. Use \ref RpSkinGetD3D9Pipeline to
# retrieve the \ref RxPipeline's.
class RpSkinD3D9Pipeline(IntEnum):
    rpNASKIND3D9PIPELINE = 0
    rpSKIND3D9PIPELINEGENERIC = 1
    # <D3D9 generic skin rendering pipeline.
    rpSKIND3D9PIPELINEMATFX = 2
    # <D3D9 material effect skin rendering pipeline.
    rpSKIND3D9PIPELINETOON = 3
    # <D3D9 toon skin rendering pipeline.
    rpSKIND3D9PIPELINEMATFXTOON = 4
    # <D3D9 toon matfx skin rendering pipeline not supported
    rpSKIND3D9PIPELINEMAX = auto()
    rpSKIND3D9PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpSkinD3D9Pipeline = enum RpSkinD3D9Pipeline

# ===========================================================================
# --- D3D9 Plugin API Functions ----------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ---------------------------------------------------------------------------

    extern RxPipeline *
    RpSkinGetD3D9Pipeline( RpSkinD3D9Pipeline D3D9Pipeline )

    extern RxNodeDefinition *
    RxNodeDefinitionGetD3D9SkinAtomicAllInOne(void)

    # Vertex shader pipeline
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetBeginCallBack(RxPipelineNode *node, _rxD3D9VertexShaderBeginCallBack beginCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetLightingCallBack(RxPipelineNode *node, _rxD3D9VertexShaderLightingCallBack lightingCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetGetMaterialShaderCallBack(RxPipelineNode *node, _rxD3D9VertexShaderGetMaterialShaderCallBack getmaterialshaderCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetMeshRenderCallBack(RxPipelineNode *node, _rxD3D9VertexShaderMeshRenderCallBack meshRenderCallback)
    void: "extern" = None
    _rxD3D9SkinVertexShaderSetEndCallBack(RxPipelineNode *node, _rxD3D9VertexShaderEndCallBack endCallback)


    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* SKINPLATFORM_H */
