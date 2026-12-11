# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DTEditorGlobal.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DTEditorGlobal.cpp` (585 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)
from DTEditorDoc import *  # noqa: F403 (it is fine)
from DTEditorView import *  # noqa: F403 (it is fine)

from DTEditorGlobal import *  # noqa: F403 (it is fine)
from DTServer import *  # noqa: F403 (it is fine)

# shared
from NtlCharacter import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSoundMoodManager import *  # noqa: F403 (it is fine)


DT_GRID_LINE_X = 40
DT_GRID_LINE_Y = 40

DT_GRID_INTERVAL = 1.0

g_pActiveDTProp = None
g_EditModeType = EDIT_MODE_THIRD_CAMERA
g_vSplineCenter: "RwV3d" = None

g_nSelSx = -1
g_nSelEx = -1
g_nFocusIdx = -1


g_vGridCenter = [ 0.0, 0.0, 0.0]
g_iLineCx = DT_GRID_LINE_X
g_iLineCy = DT_GRID_LINE_Y
g_fGridInterval = DT_GRID_INTERVAL

g_pAxisXVertex = None
g_pAxisZVertex = None
g_pLineXVertex = None
g_pLineYVertex = None

g_bChangePointPos = True
g_bChangePointDir = True
g_bCameraMovePointClick = False

g_fSplineBoxSize = 0.05
g_bCustomDataRender = False


# veiwer control data

g_DTServer: "CDTServer" = None
g_uiSerialId = 0
g_hSelHandle = INVALID_SERIAL_ID
g_vSplineStandardPos = [0.0, 0.0, 0.0]

g_pActiveWorldTable = None
g_pActiveMonsterTable = None
g_pHTBSetTblData = None

g_byRace = RACE_HUMAN
g_byClass = PC_CLASS_STREET_FIGHTER
g_byGender = GENDER_MALE

# camera attribute

g_fFreeCameraSpeed = 0.1


def MakeLineAxisVertex(fLineCx, fLineCy) -> None:
    iIdx: "RwInt32" = None

    # x-axis
    iIdx = 0

    RwIm3DVertexSetPos(g_pAxisXVertex[iIdx], -(fLineCy/2)*g_fGridInterval, 0.05, 0.0)
    RwIm3DVertexSetNormal(g_pAxisXVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(g_pAxisXVertex[iIdx], 255, 0, 0, 100)
    g_pAxisXVertex[iIdx].u = 0.0
    g_pAxisXVertex[iIdx].v = 0.0

    iIdx = 1

    RwIm3DVertexSetPos(g_pAxisXVertex[iIdx], (fLineCy/2)*g_fGridInterval, 0.05, 0.0)
    RwIm3DVertexSetNormal(g_pAxisXVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(g_pAxisXVertex[iIdx], 255, 0, 0, 100)
    g_pAxisXVertex[iIdx].u = 0.0
    g_pAxisXVertex[iIdx].v = 0.0

    # z-axis
    iIdx = 0

    RwIm3DVertexSetPos(g_pAxisZVertex[iIdx], 0.0, 0.05, -(fLineCx/2)*g_fGridInterval)
    RwIm3DVertexSetNormal(g_pAxisZVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(g_pAxisZVertex[iIdx], 0, 0, 255, 100)
    g_pAxisZVertex[iIdx].u = 0.0
    g_pAxisZVertex[iIdx].v = 0.0

    iIdx = 1

    RwIm3DVertexSetPos(g_pAxisZVertex[iIdx], 0.0, 0.05, (fLineCx/2)*g_fGridInterval)
    RwIm3DVertexSetNormal(g_pAxisZVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(g_pAxisZVertex[iIdx], 0, 0, 255, 100)
    g_pAxisZVertex[iIdx].u = 0.0
    g_pAxisZVertex[iIdx].v = 0.0

def MakeGridLineXVertex() -> None:
    iIdx: "RwInt32" = None
    iHalfCx = g_iLineCx/2

    for i in range(0, iHalfCx):
        iIdx = i*2
        RwIm3DVertexSetPos(g_pLineXVertex[iIdx], -g_fGridInterval*(i+1), 0.05, g_fGridInterval*iHalfCx)
        RwIm3DVertexSetNormal(g_pLineXVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 0, 100)
        g_pLineXVertex[iIdx].u = 0.0
        g_pLineXVertex[iIdx].v = 0.0

        iIdx = i*2+1
        RwIm3DVertexSetPos(g_pLineXVertex[iIdx], -g_fGridInterval*(i+1), 0.05, -g_fGridInterval*iHalfCx)
        RwIm3DVertexSetNormal(g_pLineXVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 0, 100)
        g_pLineXVertex[iIdx].u = 0.0
        g_pLineXVertex[iIdx].v = 0.0


    for i in range(0, iHalfCx):
        iIdx = (iHalfCx+i)*2
        RwIm3DVertexSetPos(g_pLineXVertex[iIdx], g_fGridInterval*(i+1), 0.05, g_fGridInterval*iHalfCx)
        RwIm3DVertexSetNormal(g_pLineXVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 0, 100)
        g_pLineXVertex[iIdx].u = 0.0
        g_pLineXVertex[iIdx].v = 0.0

        iIdx = (iHalfCx+i)*2+1
        RwIm3DVertexSetPos(g_pLineXVertex[iIdx], g_fGridInterval*(i+1), 0.05, -g_fGridInterval*iHalfCx)
        RwIm3DVertexSetNormal(g_pLineXVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineXVertex[iIdx], 255, 255, 0, 100)
        g_pLineXVertex[iIdx].u = 0.0
        g_pLineXVertex[iIdx].v = 0.0


def MakeGridLineYVertex() -> None:
    iIdx: "RwInt32" = None
    iHalfCy = g_iLineCy/2

    for i in range(0, iHalfCy):
        iIdx = i*2
        RwIm3DVertexSetPos(g_pLineYVertex[iIdx], -g_fGridInterval*iHalfCy, 0.05, -g_fGridInterval*(i+1))
        RwIm3DVertexSetNormal(g_pLineYVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 0, 100)
        g_pLineYVertex[iIdx].u = 0.0
        g_pLineYVertex[iIdx].v = 0.0

        iIdx = i*2+1
        RwIm3DVertexSetPos(g_pLineYVertex[iIdx], g_fGridInterval*iHalfCy, 0.05, -g_fGridInterval*(i+1))
        RwIm3DVertexSetNormal(g_pLineYVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 0, 100)
        g_pLineYVertex[iIdx].u = 0.0
        g_pLineYVertex[iIdx].v = 0.0


    for i in range(0, iHalfCy):
        iIdx = (iHalfCy+i)*2
        RwIm3DVertexSetPos(g_pLineYVertex[iIdx], -g_fGridInterval*iHalfCy, 0.05, g_fGridInterval*(i+1))
        RwIm3DVertexSetNormal(g_pLineYVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 0, 100)
        g_pLineYVertex[iIdx].u = 0.0
        g_pLineYVertex[iIdx].v = 0.0

        iIdx = (iHalfCy+i)*2+1
        RwIm3DVertexSetPos(g_pLineYVertex[iIdx], g_fGridInterval*iHalfCy, 0.05, g_fGridInterval*(i+1))
        RwIm3DVertexSetNormal(g_pLineYVertex[iIdx], 0.0, 1.0, 0.0)
        RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 255, 100)
        if (i+1)%5 == 0:
            RwIm3DVertexSetRGBA(g_pLineYVertex[iIdx], 255, 255, 0, 100)
        g_pLineYVertex[iIdx].u = 0.0
        g_pLineYVertex[iIdx].v = 0.0


def CreateDTEditorGlobal() -> "RwBool":
    CNtlMath.MathRwV3dAssign(g_vSplineCenter, 0.0, 0.0, 0.0)

    g_pAxisXVertex = NTL_NEW RwIm3DVertex[2]
    g_pAxisZVertex = NTL_NEW RwIm3DVertex[2]
    g_pLineXVertex = NTL_NEW RwIm3DVertex[g_iLineCx*2]
    g_pLineYVertex = NTL_NEW RwIm3DVertex[g_iLineCy*2]

    MakeLineAxisVertex(g_iLineCx, g_iLineCy)
    MakeGridLineXVertex()
    MakeGridLineYVertex()

    Logic_EnableCharacterCollisionSlant(False)
    Logic_EnableCharacterSlipping(False)

    return True

def DestroyDTEditorGlobal() -> None:
    if g_pAxisXVertex:
        NTL_ARRAY_DELETE(g_pAxisXVertex)

    if g_pAxisZVertex:
        NTL_ARRAY_DELETE(g_pAxisZVertex)

    if g_pLineXVertex:
        NTL_ARRAY_DELETE(g_pLineXVertex)

    if g_pLineYVertex:
        NTL_ARRAY_DELETE(g_pLineYVertex)

def DTEditorUpdate(fElapsed) -> None:
    pEditorView = ( (AfxGetMainWnd()).GetActiveView() )
    pEditorView.Update(fElapsed)

def SetEditModeType(eMode) -> None:
    g_EditModeType = eMode

def GetEditModeType() -> "EEditModeType":
    return g_EditModeType

def SetActiveDTProp(pProp) -> None:
    g_pActiveDTProp = CNtlDTProp( pProp )

def GetActiveDTProp() -> "CNtlDTProp":
    return g_pActiveDTProp

def SetSplineEditPosition(vPos) -> None:
    g_vSplineCenter = vPos

def GetSplineEditPosition() -> "RwV3d":
    return g_vSplineCenter


def SetActiveSelectControlPoint(nSelSx, nSelEx) -> None:
    g_nSelSx = nSelSx
    g_nSelEx = nSelEx

def GetActiveSelectControlPoint(nSelSx, nSelEx) -> None:
    nSelSx = g_nSelSx
    nSelEx = g_nSelEx

def SetFocusControlPoint(nFocusIdx) -> None:
    g_nFocusIdx = nFocusIdx

def GetFocusControlPoint() -> "int":
    return g_nFocusIdx


def SetGridCenter(vCenter) -> None:
    g_vGridCenter = vCenter

def GetGridCenter() -> "RwV3d":
    return g_vGridCenter

def SetGridLineCx(iCx) -> None:
    g_iLineCx = iCx

    if g_pLineXVertex:
        NTL_ARRAY_DELETE(g_pLineXVertex)

    g_pLineXVertex = NTL_NEW RwIm3DVertex[g_iLineCx*2]

    MakeGridLineXVertex()

def GetGridLineCx() -> "RwInt32":
    return g_iLineCx

def SetGridLineCy(iCy) -> None:
    g_iLineCy = iCy

    if g_pLineYVertex:
        NTL_ARRAY_DELETE(g_pLineYVertex)

    g_pLineYVertex = NTL_NEW RwIm3DVertex[g_iLineCy*2]

    MakeGridLineYVertex()

def GetGridLineCy() -> "RwInt32":
    return g_iLineCy

def GetLineAxisXVertex() -> "RwIm3DVertex":
    return g_pAxisXVertex

def GetLineAxisZVertex() -> "RwIm3DVertex":
    return g_pAxisZVertex

def GetLineXVertex() -> "RwIm3DVertex":
    return g_pLineXVertex

def GetLineYVertex() -> "RwIm3DVertex":
    return g_pLineYVertex

def EnableChangePointPosition(bEnable) -> None:
    g_bChangePointPos = bEnable

def IsChangePointPosition() -> "RwBool":
    return g_bChangePointPos

def EnableChangePointDirection(bEnable) -> None:
    g_bChangePointDir = bEnable

def IsChangePointDirection() -> "RwBool":
    return g_bChangePointDir

def EnableCameraMovePointClick(bEnable) -> None:
    g_bCameraMovePointClick = bEnable

def IsCameraMovePointClick() -> "RwBool":
    return g_bCameraMovePointClick


def SetSplinePointBoxSize(fSize) -> None:
    g_fSplineBoxSize = fSize

def GetSplinePointBoxSize() -> "RwReal":
    return g_fSplineBoxSize

def EnableCustomDataRender(bEnable) -> None:
    g_bCustomDataRender = bEnable

def IsCustomDataRender() -> "RwBool":
    return g_bCustomDataRender



def AcquireSerialId() -> "RwUInt32":
    return g_uiSerialId += 1

def GetDTServer() -> "CDTServer":
    return &g_DTServer

def SetSelectTarget(hSerialId) -> None:
    g_hSelHandle = hSerialId

def GetSelectTarget() -> "SERIAL_HANDLE":
    return g_hSelHandle

def SetSplineStandardPosition(vPos) -> None:
    g_vSplineStandardPos = vPos

def GetSplineStandardPosition() -> "RwV3d":
    return g_vSplineStandardPos


def SetActiveWorldTableData(pWorldTblData) -> None:
    g_pActiveWorldTable = pWorldTblData
    GetNtlSoundMoodManager().Condition_EnterWorld(pWorldTblData)

def GetActiveWorldTableData() -> "sWORLD_TBLDAT":
    return g_pActiveWorldTable


def SetAvatarRace(byRace) -> None:
    g_byRace = byRace

def GetAvatarRace() -> "RwUInt8":
    return g_byRace

def SetAvatarClass(byClass) -> None:
    g_byClass = byClass

def GetAvatarClass() -> "RwUInt8":
    return g_byClass

def SetAvatarGender(byGender) -> None:
    g_byGender = byGender

def GetAvatarGender() -> "RwUInt8":
    return g_byGender

def SetActiveMonsterTableData(pMobTblData) -> None:
    g_pActiveMonsterTable = pMobTblData

def GetActiveMonsterTableData() -> "sMOB_TBLDAT":
    return g_pActiveMonsterTable

def SetActiveHTBTableData(pHTBSetTblData) -> None:
    g_pHTBSetTblData = pHTBSetTblData

def GetActiveHTBTableData() -> "sHTB_SET_TBLDAT":
    return g_pHTBSetTblData

# viewer rendering

def EditViewerRendering(fElapsed) -> None:
    pFrame = AfxGetMainWnd()
    pPane = pFrame.GetControlPane()

    if pPane == None:
        return

    pPane.Render(fElapsed)

#
def SetFreeCameraSpeed(fSpeed) -> None:
    g_fFreeCameraSpeed = fSpeed

def GetFreeCameraSpeed() -> "RwReal":
    return g_fFreeCameraSpeed
