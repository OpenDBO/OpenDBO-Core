# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d9/skind3d9pipesshared.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d9/skind3d9pipesshared.c` (219 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d9  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d9 import *  # noqa: F403 (it is fine)

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

#
# _rpD3D9SkinVertexShaderBeginCallBack
void
_rpD3D9SkinVertexShaderBeginCallBack(void *object, RwUInt32 type, _rpD3D9VertexShaderDescriptor *desc)
    geometry: "RpGeometry" = None
    geomFlags: "RwUInt32" = None
    fogEnable: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinVertexShaderBeginCallBack"))
    RWASSERT(type == rpATOMIC)

    # Initialize descriptor
    memset(desc, 0, len(_rpD3D9VertexShaderDescriptor))

    geometry = RpAtomicGetGeometry(object)

    geomFlags = RpGeometryGetFlags(geometry)

    desc.numTexCoords = RpGeometryGetNumTexCoordSets(geometry)

    if geomFlags & rxGEOMETRY_PRELIT:
        desc.prelit = 1

    if geomFlags & rxGEOMETRY_NORMALS:
        desc.normals = 1

        desc.normalizeNormals = 1

    if geomFlags & rxGEOMETRY_MODULATE:
        desc.modulateMaterial = 1

    RwRenderStateGet(rwRENDERSTATEFOGENABLE, fogEnable)
    if fogEnable:
        fogType: "RwFogType" = None

        RwRenderStateGet(rwRENDERSTATEFOGTYPE, fogType)

        match fogType:
            case rwFOGTYPELINEAR:
                desc.fogMode = rwD3D9VERTEXSHADERFOG_LINEAR
            break

            case rwFOGTYPEEXPONENTIAL:
                desc.fogMode = rwD3D9VERTEXSHADERFOG_EXP
            break

            case rwFOGTYPEEXPONENTIAL2:
                desc.fogMode = rwD3D9VERTEXSHADERFOG_EXP2
            break

    RWRETURNVOID()

#
# _rxSkinD3D9AtomicAllInOnePipelineInit
RwBool: "static" = None
_rxSkinD3D9AtomicAllInOnePipelineInit(RxPipelineNode *node)
    instanceData: "_rxD3D9SkinInstanceNodeData" = None

    RWFUNCTION(RWSTRING("_rxSkinD3D9AtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    instanceData.renderCallback = _rxD3D9DefaultRenderCallback
    instanceData.lightingCallback = _rwD3D9AtomicDefaultLightingCallback

    if _rpSkinGlobals.platform.hardwareVS:
        instanceData.vertexShaderNode.beginCallback = _rpD3D9SkinVertexShaderBeginCallBack
        instanceData.vertexShaderNode.lightingCallback = _rxD3D9VertexShaderDefaultLightingCallBack
        instanceData.vertexShaderNode.getmaterialshaderCallback = _rxD3D9VertexShaderDefaultGetMaterialShaderCallBack
        instanceData.vertexShaderNode.meshRenderCallback = _rxD3D9VertexShaderDefaultMeshRenderCallBack
        instanceData.vertexShaderNode.endCallback = _rxD3D9VertexShaderDefaultEndCallBack
    else:
        instanceData.vertexShaderNode.beginCallback = None
        instanceData.vertexShaderNode.lightingCallback = None
        instanceData.vertexShaderNode.getmaterialshaderCallback = None
        instanceData.vertexShaderNode.meshRenderCallback = None
        instanceData.vertexShaderNode.endCallback = None

    RWRETURN(True)

#
# RxNodeDefinitionGetD3D9SkinAtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Skin Atomic version of PowerPipe.
RxNodeDefinition *
def RxNodeDefinitionGetD3D9SkinAtomicAllInOne():
    _SkinAtomicInstance_csl = RWSTRING("nodeD3D9SkinAtomicAllInOne.csl")

    nodeD3D9SkinAtomicAllInOneCSL = [ /* */
    _SkinAtomicInstance_csl, /* Name */
    { /* Nodemethods */
    _rwSkinD3D9AtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    _rxSkinD3D9AtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
    None, /* +pipelineNodeTerm -= 1 */
    None, /* +pipelineNodeConfig -= 1 */
    None, /* +configMsgHandler -= 1 */
,
{ /* Io */
NUMCLUSTERSOFINTEREST, /* +NumClustersOfInterest -= 1 */
None, /* +ClustersOfInterest -= 1 */
None, /* +InputRequirements -= 1 */
NUMOUTPUTS, /* +NumOutputs -= 1 */
None /* +Outputs -= 1 */
,
len(_rxD3D9SkinInstanceNodeData),/* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(RxNodeDefinitionGetD3D9SkinAtomicAllInOne): ...

def RWRETURN(nodeD3D9SkinAtomicAllInOneCSL): ...

RxPipeline *
_rpSkinD3D9CreatePlainPipe()
    pipeline: "RxPipeline" = None
    d3dCaps: "D3DCAPS9" = None

    RWFUNCTION(RWSTRING("_rpSkinD3D9CreatePlainPipe"))

    d3dCaps = RwD3D9GetCaps()

    _rpSkinGlobals.platform.hardwareTL = (d3dCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0

    if _rpSkinGlobals.platform.hardwareTL and (d3dCaps.VertexShaderVersion & 0xFFFF) >= 0x0101 and (d3dCaps.PixelShaderVersion & 0xFFFF) >= 0x0101:
        /* We require pixel shaders to remove problems with crappy video cards */
        _rpSkinGlobals.platform.hardwareVS = True

        _rpSkinGlobals.platform.maxNumConstants = d3dCaps.MaxVertexShaderConst

        # Safe aprox. number of constants needed for something useful
        _rpSkinGlobals.platform.maxNumBones = (_rpSkinGlobals.platform.maxNumConstants - 12) / 3
    else:
        _rpSkinGlobals.platform.hardwareVS = False
        _rpSkinGlobals.platform.maxNumBones = 0
        _rpSkinGlobals.platform.maxNumConstants = 0

    pipeline = RxPipelineCreate()

    if pipeline:
        lpipe: "RxLockedPipe" = None

        pipeline.pluginId = rwID_SKINPLUGIN
        pipeline.pluginData = rpSKINTYPEGENERIC

        if None != (lpipe = RxPipelineLock(pipeline)):
            lpipe = RxLockedPipeAddFragment(lpipe, None, RxNodeDefinitionGetD3D9SkinAtomicAllInOne(), None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipeline == lpipe)

            RWRETURN(pipeline)
        else:
            RxPipelineDestroy(pipeline)
            pipeline = None

    RWRETURN(pipeline)
