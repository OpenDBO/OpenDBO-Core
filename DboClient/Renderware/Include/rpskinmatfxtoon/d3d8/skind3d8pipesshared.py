# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/d3d8/skind3d8pipesshared.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/d3d8/skind3d8pipesshared.c` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d8  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d8 import *  # noqa: F403 (it is fine)

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

#
# _rxSkinD3D8AtomicAllInOnePipelineInit
RwBool: "static" = None
_rxSkinD3D8AtomicAllInOnePipelineInit(RxPipelineNode *node)
    instanceData: "_rxD3D8SkinInstanceNodeData" = None

    RWFUNCTION(RWSTRING("_rxSkinD3D8AtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    instanceData.renderCallback = _rxD3D8DefaultRenderCallback

    instanceData.lightingCallback = _rwD3D8AtomicDefaultLightingCallback

    RWRETURN(True)

#
# _rxNodeDefinitionGetD3D8SkinAtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Skin Atomic version of PowerPipe.
static RxNodeDefinition *
_rxNodeDefinitionGetD3D8SkinAtomicAllInOne(void)
    _SkinAtomicInstance_csl = "nodeD3D8SkinAtomicAllInOne.csl"

    nodeD3D8SkinAtomicAllInOneCSL = [ /* */
    _SkinAtomicInstance_csl, /* Name */
    { /* Nodemethods */
    _rwSkinD3D8AtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    _rxSkinD3D8AtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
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
len(_rxD3D8SkinInstanceNodeData),/* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(_rxNodeDefinitionGetD3D8SkinAtomicAllInOne): ...

def RWRETURN(nodeD3D8SkinAtomicAllInOneCSL): ...

RxPipeline *
_rpSkinD3D8CreatePlainPipe()
    d3dCaps: "D3DCAPS8" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinD3D8CreatePlainPipe"))

    d3dCaps = RwD3D8GetCaps()

    _rpSkinGlobals.platform.hardwareTL = ((d3dCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0)

    if _rpSkinGlobals.platform.hardwareTL and (d3dCaps.VertexShaderVersion & 0xFFFF) >= 0x0101:
        _rpSkinGlobals.platform.hardwareVS = True
    else:
        _rpSkinGlobals.platform.hardwareVS = False

    pipeline = RxPipelineCreate()

    if pipeline:
        lpipe: "RxLockedPipe" = None

        pipeline.pluginId = rwID_SKINPLUGIN
        pipeline.pluginData = rpSKINTYPEGENERIC

        if None != (lpipe = RxPipelineLock(pipeline)):
            lpipe = RxLockedPipeAddFragment(lpipe, None, _rxNodeDefinitionGetD3D8SkinAtomicAllInOne(), None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipeline == lpipe)

            RWRETURN(pipeline)
        else:
            RxPipelineDestroy(pipeline)
            pipeline = None

    RWRETURN(pipeline)
