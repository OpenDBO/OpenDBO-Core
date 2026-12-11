# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/d3d8/patchd3d8skinmatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatch/d3d8/patchd3d8skinmatfx.c` (563 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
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

from rpskin import *  # noqa: F403 (it is fine)
from rpmatfx import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchmesh import *  # noqa: F403 (it is fine)
from patchmatfx import *  # noqa: F403 (it is fine)

from noded3d8patchatomicinstance import *  # noqa: F403 (it is fine)
from noded3d8patchskinatomicinstance import *  # noqa: F403 (it is fine)

from patchd3d8 import *  # noqa: F403 (it is fine)
from patchd3d8skinmatfx import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
#
# _rxD3D8PatchPipelineNodeInitFn
#
# Initializes the private data (refinement ON by default)
#
# Inputs :
# Outputs :
RwBool: "static" = None
def D3D8PatchPipelineNodeInitFn(self):
    RWFUNCTION(RWSTRING("D3D8PatchPipelineNodeInitFn"))

    if self:
        data = (self.privateData)

        data.patchOn = True
        data.numExtraUVs = 0
        data.numExtraRGBAs = 0
        data.renderCallback = _rxD3D8DefaultRenderCallback

        RWRETURN(True)

    RWRETURN(False)

#
# NodeDefinitionGetD3D8PatchAtomicInstance
#
# Returns a pointer to a node to instance a patch atomic in a form suitable for
# rendering by a D3D8 pipeline.
#
# The node has one output. Successful generation of meshes from patches are passed
# via this output.
#
# The input requirements of this node:
# RxClObjSpace3DVertices   - don't want
# RxClIndices              - don't want
# RxClMeshState            - don't want
# RxClRenderState          - don't want
# RxClD3D8VertexBufferInfo - don't want
#
# The characteristics of this node's outputs:
# RxClObjSpace3DVertices   - valid
# RxClIndices              - valid
# RxClMeshState            - valid
# RxClRenderState          - valid
# RxClD3D8VertexBufferInfo - valid
#
# Returns a pointer to node for patch faceting custom pipelines on success,
# or NULL otherwise
static RxNodeDefinition *
def NodeDefinitionGetD3D8PatchAtomicInstance():
    _PatchAtomic_csl = "PatchAtomic.csl"

    nodeD3D8PatchAtomic = [ /* */
    _PatchAtomic_csl, /* Name */
    { /* Nodemethods */
    _rwD3D8PatchAtomicAllInOneNodeNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D8PatchPipelineNodeInitFn, /* +pipelinenodeinit -= 1 */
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
len(RpNodePatchData), /* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(NodeDefinitionGetD3D8PatchAtomicInstance): ...

def RWRETURN(nodeD3D8PatchAtomic): ...

#
# _rxD3D8PatchMatFXPipelineNodeInitFn
#
# Initializes the private data (refinement ON by default)
#
# Inputs :
# Outputs :
RwBool: "static" = None
def D3D8PatchMatFXPipelineNodeInitFn(self):
    RWFUNCTION(RWSTRING("D3D8PatchMatFXPipelineNodeInitFn"))

    if self:
        data = (self.privateData)

        data.patchOn = True
        data.numExtraUVs = 0
        data.numExtraRGBAs = 0

        #
        # Use matfx render callback
        data.renderCallback = _rwD3D8AtomicMatFXRenderCallback

        RWRETURN(True)

    RWRETURN(False)


#
# NodeDefinitionGetD3D8PatchMatFXAtomicInstance
#
# Returns a pointer to a node to instance a matfx patch atomic in a form suitable for
# rendering by a D3D8 pipeline.
#
# The node has one output. Successful generation of meshes from patches are passed
# via this output.
#
# The input requirements of this node:
# RxClObjSpace3DVertices   - don't want
# RxClIndices              - don't want
# RxClMeshState            - don't want
# RxClRenderState          - don't want
# RxClD3D8VertexBufferInfo - don't want
#
# The characteristics of this node's outputs:
# RxClObjSpace3DVertices   - valid
# RxClIndices              - valid
# RxClMeshState            - valid
# RxClRenderState          - valid
# RxClD3D8VertexBufferInfo - valid
#
# Returns a pointer to node for matfx patch faceting custom pipelines on success,
# or NULL otherwise
static RxNodeDefinition *
def NodeDefinitionGetD3D8PatchMatFXAtomicInstance():
    _PatchAtomic_csl = "PatchMatFXAtomic.csl"

    nodeD3D8PatchAtomic = [ /* */
    _PatchAtomic_csl, /* Name */
    { /* Nodemethods */
    _rwD3D8PatchAtomicAllInOneNodeNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D8PatchMatFXPipelineNodeInitFn, /* +pipelinenodeinit -= 1 */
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
len(RpNodePatchData), /* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(NodeDefinitionGetD3D8PatchMatFXAtomicInstance): ...

def RWRETURN(nodeD3D8PatchAtomic): ...

#
# NodeDefinitionGetD3D8PatchSkinAtomicInstance
#
# Returns a pointer to a node to instance a skin patch atomic in a form suitable for
# rendering by a D3D8 pipeline.
#
# The node has one output. Successful generation of meshes from patches are passed
# via this output.
#
# The input requirements of this node:
# RxClObjSpace3DVertices   - don't want
# RxClIndices              - don't want
# RxClMeshState            - don't want
# RxClRenderState          - don't want
# RxClD3D8VertexBufferInfo - don't want
#
# The characteristics of this node's outputs:
# RxClObjSpace3DVertices   - valid
# RxClIndices              - valid
# RxClMeshState            - valid
# RxClRenderState          - valid
# RxClD3D8VertexBufferInfo - valid
#
# Returns a pointer to node for skin patch faceting custom pipelines on success,
# or NULL otherwise
static RxNodeDefinition *
def NodeDefinitionGetD3D8PatchSkinAtomicInstance():
    _PatchAtomic_csl = "PatchSkinAtomic.csl"

    nodeD3D8PatchAtomic = [ /* */
    _PatchAtomic_csl, /* Name */
    { /* Nodemethods */
    _rwD3D8PatchSkinAtomicAllInOneNodeNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D8PatchPipelineNodeInitFn, /* +pipelinenodeinit -= 1 */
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
len(RpNodePatchData), /* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(NodeDefinitionGetD3D8PatchSkinAtomicInstance): ...

def RWRETURN(nodeD3D8PatchAtomic): ...


#
# NodeDefinitionGetD3D8PatchSkinMatFXAtomicInstance
#
# Returns a pointer to a node to instance a skin patch matfx atomic in a form
# suitable for rendering by a D3D8 pipeline.
#
# The node has one output. Successful generation of meshes from patches are passed
# via this output.
#
# The input requirements of this node:
# RxClObjSpace3DVertices   - don't want
# RxClIndices              - don't want
# RxClMeshState            - don't want
# RxClRenderState          - don't want
# RxClD3D8VertexBufferInfo - don't want
#
# The characteristics of this node's outputs:
# RxClObjSpace3DVertices   - valid
# RxClIndices              - valid
# RxClMeshState            - valid
# RxClRenderState          - valid
# RxClD3D8VertexBufferInfo - valid
#
# Returns a pointer to node for skin patch matfx faceting custom pipelines on success,
# or NULL otherwise
static RxNodeDefinition *
def NodeDefinitionGetD3D8PatchSkinMatFXAtomicInstance():
    _PatchAtomic_csl = "PatchSkinMatFXAtomic.csl"

    nodeD3D8PatchAtomic = [ /* */
    _PatchAtomic_csl, /* Name */
    { /* Nodemethods */
    _rwD3D8PatchSkinAtomicAllInOneNodeNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D8PatchMatFXPipelineNodeInitFn, /* +pipelinenodeinit -= 1 */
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
len(RpNodePatchData), /* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(NodeDefinitionGetD3D8PatchSkinMatFXAtomicInstance): ...

def RWRETURN(nodeD3D8PatchAtomic): ...
#
# _rwD3D8PatchPipelineCreateGeneric
RxPipeline *
_rwD3D8PatchPipelineCreateGeneric(void)
    pipe: "RxPipeline" = None
    lpipe: "RxLockedPipe" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchPipelineCreateGeneric"))

    pipe = RxPipelineCreate()
    RWASSERT(None != pipe)

    pipe.pluginId = rwID_PATCHPLUGIN
    pipe.pluginData = rpPATCHTYPEGENERIC

    lpipe = RxPipelineLock(pipe)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeAddFragment(lpipe, None, NodeDefinitionGetD3D8PatchAtomicInstance(), None)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeUnlock(lpipe)

    RWASSERT(pipe == lpipe)

    RWRETURN(pipe)

#
# _rwD3D8PatchPipelineCreateMatFX
RxPipeline *
_rwD3D8PatchPipelineCreateMatFX(void)
    pipe: "RxPipeline" = None
    lpipe: "RxLockedPipe" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchPipelineCreateMatFX"))

    pipe = RxPipelineCreate()
    RWASSERT(None != pipe)

    pipe.pluginId = rwID_PATCHPLUGIN
    pipe.pluginData = rpPATCHTYPEMATFX

    lpipe = RxPipelineLock(pipe)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeAddFragment(lpipe, None, NodeDefinitionGetD3D8PatchMatFXAtomicInstance(), None)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeUnlock(lpipe)

    RWASSERT(pipe == lpipe)

    RWRETURN(pipe)

#
# _rwD3D8PatchPipelineCreateSkin
RxPipeline *
_rwD3D8PatchPipelineCreateSkin(void)
    pipe: "RxPipeline" = None
    lpipe: "RxLockedPipe" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchPipelineCreateSkin"))

    pipe = RxPipelineCreate()
    RWASSERT(None != pipe)

    pipe.pluginId = rwID_PATCHPLUGIN
    pipe.pluginData = rpPATCHTYPESKIN

    lpipe = RxPipelineLock(pipe)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeAddFragment(lpipe, None, NodeDefinitionGetD3D8PatchSkinAtomicInstance(), None)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeUnlock(lpipe)

    RWASSERT(pipe == lpipe)

    RWRETURN(pipe)

#
# _rwD3D8PatchPipelineCreateSkinMatFX
RxPipeline *
_rwD3D8PatchPipelineCreateSkinMatFX(void)
    pipe: "RxPipeline" = None
    lpipe: "RxLockedPipe" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchPipelineCreateSkinMatFX"))

    pipe = RxPipelineCreate()
    RWASSERT(None != pipe)

    pipe.pluginId = rwID_PATCHPLUGIN
    pipe.pluginData = rpPATCHTYPESKINMATFX

    lpipe = RxPipelineLock(pipe)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeAddFragment(lpipe, None, NodeDefinitionGetD3D8PatchSkinMatFXAtomicInstance(), None)
    RWASSERT(None != lpipe)

    lpipe = RxLockedPipeUnlock(lpipe)

    RWASSERT(pipe == lpipe)

    RWRETURN(pipe)

#
# _rpPatchPipelinesAttach
#
# Attach the correct patch pipeline to the atomic.
#
# Inputs :   atomic *   - Pointer to the atomic.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpPatchPipelinesAttach(RpAtomic *atomic, RpPatchType type)
    pipeline = None
    patchMesh: "RpPatchMesh" = None
    matfx: "RwBool" = None
    skinned: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesAttach"))
    RWASSERT(None != atomic)

    # Get the patch mesh.
    patchMesh = RpPatchAtomicGetPatchMesh(atomic)
    RWASSERT(None != patchMesh)

    # Is the patch mesh matfxed.
    matfx = (_rpPatchMeshSearchForEffect(patchMesh) != rpMATFXEFFECTNULL)

    # Get the skin.
    skinned = (RpPatchMeshGetSkin(patchMesh) != None)

    # Do we have a hint?
    if type == rpNAPATCHTYPE:
        if matfx:
            if skinned:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINESKINMATFX]
            else:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINEMATFX]
        else:
            if skinned:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINESKINNED]
            else:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINEGENERIC]
    else:
        # Ok we've been given a hint.
        match type:
            case rpPATCHTYPEGENERIC:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINEGENERIC]
            break

            case rpPATCHTYPESKIN:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINESKINNED]
            break

            case rpPATCHTYPEMATFX:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINEMATFX]
            break

            case rpPATCHTYPESKINMATFX:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINESKINMATFX]
            break

            case _:
                pipeline = _rpPatchGlobals.platform.pipelines[rpPATCHD3D8PIPELINEGENERIC]
            break

    RWASSERT(None != pipeline)

    atomic = RpAtomicSetPipeline(atomic, pipeline)
    RWASSERT(None != atomic)

    RWRETURN(atomic)
