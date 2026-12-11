# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtskinsp/skinsplit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtskinsp/skinsplit.h` (288 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module       : skinsplit.h                                               *
# *
# Purpose      : Split mesh into smaller meshes with smaller bones         *
# *

# #ifndef SKINSPLIT_H  (preprocessor? i barely know her)
SKINSPLIT_H = True

#
# Includes

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rpskin  # surely this is on PyPI

#
# Defines

rtSKINSPLITMAXBONESTACK = 256

_rtSkinSplitBoneFlagSetIdx = lambda _flag, _id: None
((_flag).flag[(_id) >> 5] |= (1 << ((_id) & 31)))

_rtSkinSplitBoneFlagGetIdx = lambda _flag, _id: None
((_flag).flag[(_id) >> 5] & (1 << ((_id) & 31)))

_rtSkinSplitBoneFlagUnsetIdx = lambda _flag, _id: None
((_flag).flag[(_id) >> 5] &= ~(1 << ((_id) & 31)))

_rtSkinSplitBoneFlagClear = lambda _flag, _clr: None
MACRO_START \
{ \
(_flag).flag[0] = (_clr); \
(_flag).flag[1] = (_clr); \
(_flag).flag[2] = (_clr); \
(_flag).flag[3] = (_clr); \
(_flag).flag[4] = (_clr); \
(_flag).flag[5] = (_clr); \
(_flag).flag[6] = (_clr); \
(_flag).flag[7] = (_clr); \
\
MACRO_STOP

_rtSkinSplitBoneFlagCopy = lambda _dst, _src: None
MACRO_START \
{ \
(_dst).flag[0] = (_src).flag[0]; \
(_dst).flag[1] = (_src).flag[1]; \
(_dst).flag[2] = (_src).flag[2]; \
(_dst).flag[3] = (_src).flag[3]; \
(_dst).flag[4] = (_src).flag[4]; \
(_dst).flag[5] = (_src).flag[5]; \
(_dst).flag[6] = (_src).flag[6]; \
(_dst).flag[7] = (_src).flag[7]; \
\
MACRO_STOP

_rtSkinSplitBoneFlagOr = lambda _dst, _src1, _src2: None
MACRO_START \
{ \
(_dst).flag[0] = (_src1).flag[0] | (_src2).flag[0]; \
(_dst).flag[1] = (_src1).flag[1] | (_src2).flag[1]; \
(_dst).flag[2] = (_src1).flag[2] | (_src2).flag[2]; \
(_dst).flag[3] = (_src1).flag[3] | (_src2).flag[3]; \
(_dst).flag[4] = (_src1).flag[4] | (_src2).flag[4]; \
(_dst).flag[5] = (_src1).flag[5] | (_src2).flag[5]; \
(_dst).flag[6] = (_src1).flag[6] | (_src2).flag[6]; \
(_dst).flag[7] = (_src1).flag[7] | (_src2).flag[7]; \
\
MACRO_STOP

_rtSkinSplitBoneFlagAnd = lambda _dst, _src1, _src2: None
MACRO_START \
{ \
(_dst).flag[0] = (_src1).flag[0] & (_src2).flag[0]; \
(_dst).flag[1] = (_src1).flag[1] & (_src2).flag[1]; \
(_dst).flag[2] = (_src1).flag[2] & (_src2).flag[2]; \
(_dst).flag[3] = (_src1).flag[3] & (_src2).flag[3]; \
(_dst).flag[4] = (_src1).flag[4] & (_src2).flag[4]; \
(_dst).flag[5] = (_src1).flag[5] & (_src2).flag[5]; \
(_dst).flag[6] = (_src1).flag[6] & (_src2).flag[6]; \
(_dst).flag[7] = (_src1).flag[7] & (_src2).flag[7]; \
\
MACRO_STOP

_rtSkinSplitBoneFlagEmpty = lambda _flag: None
(((_flag).flag[0] == 0) and \ ((_flag).flag[1] == 0) and \ ((_flag).flag[2] == 0) and \ ((_flag).flag[3] == 0) and \ ((_flag).flag[4] == 0) and \ ((_flag).flag[5] == 0) and \ ((_flag).flag[6] == 0) and \ ((_flag).flag[7] == 0))

_rtSkinSplitBoneFlagBitCount = lambda _count, _flag: None
MACRO_START \
{ \
_i: "RwUInt32" = None
\
*(_count) = 0; \
for _i in range(0, 8):
    \
{ \
*(_count) += \
((_rtSkinSplitBitTable[((_flag).flag[_i] & 0x0000000F) ]) + \ (_rtSkinSplitBitTable[((_flag).flag[_i] & 0x000000F0) >> 4]) + \ (_rtSkinSplitBitTable[((_flag).flag[_i] & 0x00000F00) >> 8]) + \ (_rtSkinSplitBitTable[((_flag).flag[_i] & 0x0000F000) >> 12]) + \ (_rtSkinSplitBitTable[((_flag).flag[_i] & 0x000F0000) >> 16]) + \ (_rtSkinSplitBitTable[((_flag).flag[_i] & 0x00F00000) >> 20]) + \ (_rtSkinSplitBitTable[((_flag).flag[_i] & 0x0F000000) >> 24]) + \ (_rtSkinSplitBitTable[((_flag).flag[_i] & 0xF0000000) >> 28])); \
\
\
MACRO_STOP

#
# Global Types
rtSkinSplitBoneFlag = struct rtSkinSplitBoneFlag

@dataclass  # was a struct
class rtSkinSplitBoneFlag:
    self.flag = [None] * 8  # was RwUInt32[8]


rtSkinSplitMatTriList = struct rtSkinSplitMatTriList

@dataclass  # was a struct
class rtSkinSplitMatTriList:
    self.next: "rtSkinSplitMatTriList" = None

    self.numBones: "RwUInt32" = None
    self.boneRoot: "RwUInt32" = None

    self.boneFlag: "rtSkinSplitBoneFlag" = None
    self.boneLockFlag: "rtSkinSplitBoneFlag" = None
    self.boneFreeFlag: "rtSkinSplitBoneFlag" = None

    self.boneRemapIndex: "RwUInt32" = None

    self.numRLE: "RwUInt32" = None
    self.rleMap: "RwUInt32" = None

    self.mat: "RpMaterial" = None
    self.matIdx: "RwInt32" = None
    self.origMatIdx: "RwInt32" = None

    self.maxTris: "RwUInt32" = None
    self.numTris: "RwUInt32" = None
    self.triList: "RwUInt32" = None

rtSkinSplitGeomStat = struct rtSkinSplitGeomStat

@dataclass  # was a struct
class rtSkinSplitGeomStat:
    self.flag: "RwUInt32" = None

    self.atomic: "RpAtomic" = None
    self.geom: "RpGeometry" = None
    self.matList: "RpMaterialList" = None
    self.skin: "RpSkin" = None
    self.hierarchy: "RpHAnimHierarchy" = None
    self.skinBoneWeight: "RwMatrixWeights" = None
    self.skinBoneIndex: "RwUInt32" = None
    self.boneRemapIndex: "RwUInt32" = None
    self.rleMap: "RwUInt32" = None

    self.boneLimit: "RwUInt32" = None
    self.maxTriBones: "RwUInt32" = None

    self.numTris: "RwUInt32" = None
    self.numMats: "RwUInt32" = None
    self.numVerts: "RwUInt32" = None
    self.numBones: "RwUInt32" = None
    self.numMatTriLists: "RwUInt32" = None
    self.numWeights: "RwUInt32" = None

    self.meshBoneCount: "RwUInt32" = None
    self.boneMeshCount: "RwUInt32" = None
    self.boneVertCount: "RwUInt32" = None
    self.meshTriCount: "RwUInt32" = None
    self.boneBoneCount: "RwUInt32" = None
    self.boneBoneFlag: "rtSkinSplitBoneFlag" = None

    self.matTriListStack: "rtSkinSplitMatTriList" = None
    self.matTriListDone: "rtSkinSplitMatTriList" = None

    self.skinBoneRemapIndices: "RwUInt8" = None
    self.skinMeshBoneRLECount: "RwUInt8" = None
    self.skinMeshBoneRLE: "RwUInt8" = None

rtSkinSplitGlobalVars = struct rtSkinSplitGlobalVars

@dataclass  # was a struct
class rtSkinSplitGlobalVars:
    self.boneStack = [None] * rtSKINSPLITMAXBONESTACK  # was RwUInt32[rtSKINSPLITMAXBONESTACK]


#
# Global variables (across program)

extern __declspecrtSkinSplitGlobalVars rtSkinSplitGlobals

_rtSkinSplitBitTable = [None] * 16  # was RwUInt8[16]

#
# Function prototypes
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cpluscplus */

    RwBool: "extern" = None
    _rtSkinSplitTriClassify( rtSkinSplitGeomStat *geomStat, RpTriangle *tri, rtSkinSplitBoneFlag *boneFlag )

    extern rtSkinSplitMatTriList *
    _rtSkinSplitMatTriListPush( rtSkinSplitMatTriList *triListHead, rtSkinSplitMatTriList *triList )

    extern rtSkinSplitMatTriList *
    _rtSkinSplitMatTriListPop( rtSkinSplitMatTriList *triListHead, rtSkinSplitMatTriList **triListPtr )

    extern rtSkinSplitMatTriList *
    _rtSkinSplitMatTriListCreate( RwUInt32 count )

    RwBool: "extern" = None
    _rtSkinSplitMatTriListDestroy( rtSkinSplitMatTriList *matTriList )

    extern rtSkinSplitMatTriList *
    _rtSkinSplitMatTriListAddTriByMat( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList, RpMaterial *mat, RwUInt32 matIdx )

    extern rtSkinSplitMatTriList *
    _rtSkinSplitMatTriListGetBoneFlag( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList )

    extern rtSkinSplitMatTriList *
    _rtSkinSplitMatTriListSplit( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList, RwUInt32 boneLimit)

    extern rtSkinSplitGeomStat *
    _rtSkinSplitHierarchyGetChildFlag( rtSkinSplitGeomStat *geomStat, RpHAnimHierarchy *hierarchy, RwUInt32 currBone, RwUInt32 *subHierarchyCount, rtSkinSplitBoneFlag *subHierarchyFlag )

    extern rtSkinSplitGeomStat *
    _rtSkinSplitMatTriListGetBoneLockFlag( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList )

    extern rtSkinSplitGeomStat *
    _rtSkinSplitMatTriListRemapBoneIndex( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriListHead )

    extern rtSkinSplitGeomStat *
    _rtSkinSplitGeomGetStat( rtSkinSplitGeomStat *geomStat )


    RwInt32: "extern" = None
    _rtSkinSplitMeshSplitSimple( rtSkinSplitGeomStat *geomStat, rtSkinSplitMatTriList *matTriList, RwUInt32 boneLimit, rtSkinSplitBoneFlag *boneExcludeFlag )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* SKINSPLIT_H */
