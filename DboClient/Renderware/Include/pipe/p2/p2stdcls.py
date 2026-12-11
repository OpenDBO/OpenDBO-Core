# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/p2stdcls.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/p2stdcls.c` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   p2stdcls.c                                                    *
# *
# Purpose :   Initialise the values of the global core cluster definitions  *
# *

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)
from p2core import *  # noqa: F403 (it is fine)
from p2stdcls import *  # noqa: F403 (it is fine)


#
# Globals (across program)

_DEFAULTSTRIDE = ((RwUInt32)0)
_DEFAULTATTRIBUTES = ((RwUInt32)0)
_ATTRIBUTESET = (None)

static RwChar _RxObjSpace3DVertices_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClObjSpace3DVertices =
{ /* Uses the RxObjSpace3DVertex type */
_RxObjSpace3DVertices_csl,
_DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RxCamSpace3DVertices_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClCamSpace3DVertices =
{ /* Uses the RxCamSpace3DVertex type */
_RxCamSpace3DVertices_csl,
_DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RxScrSpace2DVertices_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClScrSpace2DVertices =
{ /* Uses the RxScrSpace2DVertex type */
_RxScrSpace2DVertices_csl,
_DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RxInterpolants_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClInterpolants =
{ /* Uses the RxInterp type */
_RxInterpolants_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _MeshState_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClMeshState =
{ /* Uses the RxMeshStateVector type */
_MeshState_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RenderState_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClRenderState =
{ /* Uses the RxRenderStateVector type */
_RenderState_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _Indices_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClIndices =
{ /* Uses the RxVertexIndex type */
_Indices_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RxScatter_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClScatter =
{ /* Uses the RxScatter type */
_RxScatter_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RxUVs_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClUVs =
{ /* Uses the RxUV type */
_RxUVs_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RxVSteps_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClVSteps =
{ /* Uses the RxVStep type */
_RxVSteps_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _RGBAs_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClRGBAs =
{ /* Uses the RwRGBAReal type */
_RGBAs_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET

static RwChar _CamNorms_csl[] =
def RWSTRING(csl): ...

RxClusterDefinition RxClCamNorms =
{ /* Uses the RxCamNorm type */
_CamNorms_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET


# NOTE: this is currently not used in any nodes that ship with the SDK
static RwChar _RxTriPlanes_csl[] =
def RWSTRING(csl): ...
RxClusterDefinition RxClTriPlanes =
{ /* Uses the RxTriPlane type */
_RxTriPlanes_csl, _DEFAULTSTRIDE, _DEFAULTATTRIBUTES, _ATTRIBUTESET
