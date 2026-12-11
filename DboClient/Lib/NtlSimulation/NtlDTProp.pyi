# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlDTProp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlDTProp.h` (409 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDTProp.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 02
# Abstract		: direct property
#
# Desc         :
#

# #ifndef __NTL_DTPROP_H__  (preprocessor? i barely know her)
__NTL_DTPROP_H__ = True

import unordered_map  # surely this is on PyPI
from NtlSerializer import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////////////////////
# direct property define

DT_VER = 0.1
DT_FILE_EXT = "dsf"


#////////////////////////////////////////////////////////////////////////////////////////
# direct property class

DTPROP_SERIALIZE_NAME = 0
DTPROP_SERIALIZE_TRANSFORM = 1
DTPROP_SERIALIZE_END = 0xff

class CNtlDTProp:
    # protected:  (we are all consenting adults here)

    self.m_strName: "str" = None
    /** property key name */
    self.m_matTrans: "RwMatrix" = None
    /** transform matrix */
    self.m_fPitch: "RwReal" = None
    /** x-axis angle */
    self.m_fYaw: "RwReal" = None
    /** y-axis angle */
    self.m_fRoll: "RwReal" = None
    /** z-axis angle */
    self.m_vScale: "RwV3d" = None
    /** scale */
    self.m_vPos: "RwV3d" = None
    /** position */

    # protected:  (we are all consenting adults here)

    def CalcTransform(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self):
        pass

    def Load(self, s) -> "RwBool": ...
    def Save(self, s) -> "RwBool": ...

    def Update(self, fElapsed) -> "RwBool":
        return True

    def SetName(self, pName) -> None: ...
    def GetName(self) -> "RwChar": ...

    def SetData(self, pData) -> None:
        pass
    def GetData(self) -> None:
        return None


    #
    # transform

    def AddAngle(self, fPitch, fYaw, fRoll) -> None: ...
    def AddScale(self, fScale) -> None: ...
    def AddPosition(self, vAdd) -> None: ...
    def ResetTransform(self) -> None: ...

    def GetTransMatrix(self) -> "RwMatrix": ...

    #
    # point control

    def AddControlPoint(self) -> None:
        pass
    def RemoveControlPoint(self) -> None:
        pass

    def ChangeControlPointTime(self, iSx, iEx, fTime) -> None:
        pass
    def AddControlPointPosition(self, iSx, iEx, vAdd) -> None:
        pass
    def AddCurveRotate(self, iSx, iEx, fFront, fYaw) -> None:
        pass
    def GetSumPointTime(self, iSx, iEx) -> "RwReal":
        return 0.0

    def GetSplineControlPointWorldPosition(self, iIdx) -> "RwV3d": ...


    #
    # build
    def Build(self) -> None:
        pass


#////////////////////////////////////////////////////////////////////////////////////////
# direct spline property class


class EDTSplineShape(IntEnum):
    EDT_SPLINE_SHAPE_LINE = auto()
    EDT_SPLINE_SHAPE_CIRCLE = auto()
    EDT_SPLINE_SHAPE_HURRICANE = auto()


@dataclass  # was a struct
class SSplineCtrlPt:
    self.vPos: "RwV3d" = None
    self.vRot: "RwV3d" = None
    self.fTime: "RwReal" = None

@dataclass  # was a struct
class SSplineCurvePt:
    self.vPos: "RwV3d" = None
    self.qRot: "RtQuat" = None
    self.fTime: "RwReal" = None

@dataclass  # was a struct
class SSplineProp:
    self.eShape: "EDTSplineShape" = None
    /** line, circle, hurricane */
    self.fTime: "RwReal" = None
    /** spline 총 시간 */
    self.iCtrlNum: "RwInt32" = None
    /** control point num */
    self.iCurveSubDivision: "RwInt32" = None
    /** curve sub division num */
    self.fRadius: "RwReal" = None
    /** circle radius */
    self.iRotNum: "RwInt32" = None
    /** circle rotate num */
    self.fDist: "RwReal" = None
    /** circle 진행 방향 최종 거리 */

SPLINE_CUSTOM_SOUND_FILNE_LEN = 64

@dataclass  # was a struct
class SSplineCustomData:
    self.bSoundLoop: "RwBool" = None
    self.chSoundFile = [None] * SPLINE_CUSTOM_SOUND_FILNE_LEN  # was RwChar[SPLINE_CUSTOM_SOUND_FILNE_LEN]


DTPROP_SPLINE_SERIALIZE_SHAPE = 0
DTPROP_SPLINE_SERIALIZE_TIME = 1
DTPROP_SPLINE_SERIALIZE_CTRLNUM = 2
DTPROP_SPLINE_SERIALIZE_CURVESUB = 3
DTPROP_SPLINE_SERIALIZE_RADIUS = 4
DTPROP_SPLINE_SERIALIZE_ROTNUM = 5
DTPROP_SPLINE_SERIALIZE_DIST = 6
DTPROP_SPLINE_SERIALIZE_TOTCURVECNT = 7
DTPROP_SPLINE_SERIALIZE_CTRLDATA = 8
DTPROP_SPLINE_SERIALIZE_CURVEDATA = 9
DTPROP_SPLINE_SERIALIZE_STANDARDPOS_FLAG = 10
DTPROP_SPLINE_SERIALIZE_STANDARDPOS = 11
DTPROP_SPLINE_SERIALIZE_UNIFORMLERP = 12
DTPROP_SPLINE_SERIALIZE_UNIFORMSPEED = 13

DTPROP_SPLINE_SERIALIZE_CUSTOMDATA = 100

DTPROP_SPLINE_SERIALIZE_END = 0xff

class CNtlDTSpline(CNtlDTProp):
    # private:  (we are all consenting adults here)

    self.m_sProp: "SSplineProp" = None
    self.m_pCtrlPt: "SSplineCtrlPt" = None
    self.m_pCurvePt: "SSplineCurvePt" = None
    self.m_iTotCurveCnt: "RwInt32" = None

    self.m_bUseWorldPos: "RwBool" = None
    /** spline world stand world position 사용 유무 */
    self.m_bUniformLerp: "RwBool" = None
    self.m_fUniformSpeed: "RwReal" = None

    self.m_ppCustomData: "SSplineCustomData" = None

    # private:  (we are all consenting adults here)

    def Allocate(self, pProp) -> None: ...
    def DeAllocate(self) -> None: ...

    def InsertCustomData(self, iNewTotNum, iOldTotNum, iBeofreIdx, iAfterIdx) -> None: ...
    def RemoveCustomData(self, iNewTotNum, iOldTotNum) -> None: ...
    def RemoveCustomData(self, iNewTotNum, iOldTotNum, iBeofreIdx, iAfterIdx) -> None: ...

    def ReCalcTotTime(self) -> None: ...

    # line
    def BuildLinePoint(self) -> None: ...
    # circle
    def BuildCirclePoint(self) -> None: ...
    # Hurricane
    def BuildHurricanePoint(self) -> None: ...

    def BuildCurvePoint(self) -> None: ...
    def BuildCurveLineRotate(self) -> None: ...
    def BuildCurveRotate(self) -> None: ...
    def BuildCurveTime(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Load(self, s) -> "RwBool": ...
    def Save(self, s) -> "RwBool": ...

    def Update(self, fElapsed) -> "RwBool": ...

    def SetData(self, pData) -> None: ...
    def GetData(self) -> None: ...

    def Build(self) -> None: ...

    #
    # point control

    def SetCurveRotate(self, iSx, iEx, vAt) -> None: ...
    def SetCurveRotate(self, iSx, listAt) -> None: ...
    def SetCurvePointDirectRotate(self, iSx, iEx) -> None: ...
    def SetCurveRotateInterpolation(self, iSx, iEx) -> None: ...

    def InsertControlPoint(self, iIdx, pPos, pDir) -> None: ...
    def RemoveControlPoint(self) -> None: ...
    def RemoveControlPoint(self, iIdx) -> None: ...

    def ChangeControlPointTime(self, fSumTime) -> None: ...
    def ChangeControlPointTime(self, iSx, iEx, fTime) -> None: ...
    def SetControlPointPosition(self, iSx, iEx, vPos) -> None: ...
    def SetControlPointInterpolation(self, iSx, iEx) -> None: ...
    def AddControlPointPosition(self, iSx, iEx, vDelta) -> None: ...
    def AddCurveRotate(self, iSx, iEx, fFront, fYaw) -> None: ...
    def GetSumPointTime(self, iSx, iEx) -> "RwReal": ...

    # public:  (we are all consenting adults here)

    def GetSplineControlPointWorldPosition(self, iIdx) -> "RwV3d": ...
    def GetSplineControlPointRotate(self, iIdx) -> "RwV3d": ...
    def GetSplineControlPointRotate(self, iIdx, listRot) -> None: ...

    def GetTotCurveCount(self) -> "RwInt32": ...
    def GetSplineProp(self) -> "SSplineProp": ...
    def GetSplineControlPoint(self) -> "SSplineCtrlPt": ...
    def GetSplineCurvePoint(self) -> "SSplineCurvePt": ...
    def GetSplineCustomData(self, iCurvePointIdx) -> "SSplineCustomData": ...

    def SetEnableWorldPosition(self, bEnable) -> None: ...
    def IsUseWorldPosition(self) -> "RwBool": ...

    def SetEnableUniformLerp(self, bEnable) -> None: ...
    def IsUniformLerp(self) -> "RwBool": ...

    def SetUniformSpeed(self, fSpeed) -> None: ...
    def GetUniformSpeed(self) -> "RwReal": ...

    def SetSplineCustomSoundData(self, iCurvePointIdx, pFileName, bLoop) -> None: ...
    def ClearSplineCustomData(self, iCurvePointIdx) -> None: ...
    def GetValidSplineCustomDataCount(self) -> "RwInt32": ...

def GetData(self) -> None:
    return &m_sProp

def GetTotCurveCount(self) -> "RwInt32":
    return m_iTotCurveCnt


def GetSplineProp(self) -> "SSplineProp":
    return &m_sProp

def GetSplineControlPoint(self) -> "SSplineCtrlPt":
    return m_pCtrlPt

def GetSplineCurvePoint(self) -> "SSplineCurvePt":
    return m_pCurvePt

def GetSplineCustomData(self, iCurvePointIdx) -> "SSplineCustomData":
    if m_ppCustomData == None:
        return None

    if iCurvePointIdx < 0 or iCurvePointIdx >= m_iTotCurveCnt:
        return None

    return m_ppCustomData[iCurvePointIdx]

def SetEnableWorldPosition(self, bEnable) -> None:
    m_bUseWorldPos = bEnable

def IsUseWorldPosition(self) -> "RwBool":
    return m_bUseWorldPos

def SetEnableUniformLerp(self, bEnable) -> None:
    m_bUniformLerp = bEnable

def IsUniformLerp(self) -> "RwBool":
    return m_bUniformLerp

def SetUniformSpeed(self, fSpeed) -> None:
    m_fUniformSpeed = fSpeed

def GetUniformSpeed(self) -> "RwReal":
    return m_fUniformSpeed


#////////////////////////////////////////////////////////////////////////////////////////
# direct property container class


DTCONTAINER_SERIALIZE_VER = 0
DTCONTAINER_SERIALIZE_PROPKEY = 1
DTCONTAINER_SERIALIZE_PROPDATA = 2
DTCONTAINER_SERIALIZE_END = 0xff

HMapDTProp = dict

class CNtlDTContainer:
    # private:  (we are all consenting adults here)

    self.m_hmapDTProp: "HMapDTProp" = None



    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlDTContainer": ...

    def Create(self, pFileName) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Load(self, pFileName) -> "RwBool": ...
    def Save(self, pFileName) -> "RwBool": ...

    def CreateSplineProp(self, sProp) -> "CNtlDTProp": ...
    def DeleteProp(self, pProp) -> None: ...
    def RenameProp(self, pProp, pNewName) -> None: ...
    def Append(self, container) -> None: ...

    def Find(self, pName) -> "CNtlDTProp": ...

    def Gets(self) -> "HMapDTProp": ...


#////////////////////////////////////////////////////////////////////////////////////////
# direct property rendering class


DT_RENDER_MARK = True
DT_RENDER_MARK_NONE = 0x00
DT_RENDER_MARK_CONTROL_POINT = 0x01
DT_RENDER_MARK_CURVE_POINT = 0x02
DT_RENDER_MARK_CURVE_ROTATE = 0x04
DT_RENDER_MARK_ALL = 0x07


class CNtlDTRender:
    # private:  (we are all consenting adults here)

    self.m_byDTRenderMark: "RwUInt8" = None

    def SplineRender(self, pDTSpline, pWorldMatrix, nSx, nEx, fBoxSize) -> None: ...

    # public:  (we are all consenting adults here)

    def IncludeRenderMarkFlag(self, byMarkFlag) -> None: ...
    def ExcludeRenderMarkFlag(self, byMarkFlag) -> None: ...
    def GetRenderMarkFlags(self) -> "RwUInt8": ...

    def DTPropRender(self, pDTProp, pWorldMatrix, fBoxSize, nSx=-1, nEx=-1) -> None: ...
    def DTPropFocusPointRender(self, pDTProp, pWorldMatrix, nIdx, fBoxSize) -> None: ...
    def DTPropValidCustomDataRender(self, pDTProp, pWorldMatrix, fBoxSize) -> None: ...



# #endif
