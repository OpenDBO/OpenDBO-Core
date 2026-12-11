# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ShoreLinePGenerator.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/ShoreLinePGenerator.cpp` (633 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ShoreLinePGenerator import *  # noqa: F403 (it is fine)
from ShoreLineCP import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrushLine import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWe import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLShoreLineProp import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLShoreLine import *  # noqa: F403 (it is fine)


def __init__(self, _SSnapPos, _ESnapPos):
    CreateShoreLineCP(_SSnapPos, _ESnapPos)
    m_IsLeft = True
    m_pNtlWorldBrushLine = None

def __init__(self, StartPos):
    CreateShoreLineCP(StartPos)
    m_IsLeft = True
    m_pNtlWorldBrushLine = None

def __del__(self):
    # control points
    list.iterator The = m_listShoreLineCP.begin()
    while The != m_listShoreLineCP.end():
        pDel = (*The)
        NTL_DELETE(pDel)
        The += 1

    m_listShoreLineCP.clear()

    # brush
    if m_pNtlWorldBrushLine:
        NTL_DELETE(m_pNtlWorldBrushLine)

def CreateShoreLineCP(self, _SSnap, _ESnap) -> "VOID":
    pSCP = NTL_NEW CShoreLineCP(_SSnap)
    pECP = NTL_NEW CShoreLineCP(_SSnap)

    Nml = _ESnap - _SSnap
    RwV3dNormalize(Nml, Nml)

    pSCP.m_Nml = Nml
    pSCP.m_NmlFixed = True

    m_listShoreLineCP.push_back(pSCP)
    m_listShoreLineCP.push_back(pECP)

def CreateShoreLineCP(self, Pos) -> "VOID":
    pSCP = NTL_NEW CShoreLineCP(Pos)
    pECP = NTL_NEW CShoreLineCP(Pos)
    m_listShoreLineCP.push_back(pSCP)
    m_listShoreLineCP.push_back(pECP)

def GetSnapVert(self, _CurPos, SSnapVert, ESSnapVert) -> "RwBool":
    SortDist = RwRealMAXVAL
    PickOne = False
    pMgr = dGETMGR()
    CurFieldIdx = pMgr.GetFieldIdx(_CurPos)
    pFields = CNtlWorldField(pMgr.GetFields())
    int l, m
    SectorIdx: "int" = None
    SectorSPos: "RwV3d" = None
    SPos: "RwV3d" = None
    pNtlWorldSector: "CNtlWorldSector" = None
    vecIdxFields: "vector<RwInt32>" = None
    CurMinDist = RwRealMAXVAL

    pMgr.GetNeighborFields(CurFieldIdx, vecIdxFields)
    vecIdxFields.push_back(CurFieldIdx)


    # get the closest vert. for starting point
    for i in range(0, vecIdxFields.size()):
        if vecIdxFields[i] == -1:
            continue

        SPos = pFields[vecIdxFields[i]].GetSPos()

        while True:  # was: for(l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                SectorSPos.x = m
                SectorSPos.z = l
                SectorIdx = pMgr.GetSectorIdx(SectorSPos)
                pNtlWorldSector = pMgr.m_pSectors[SectorIdx]

                if not pNtlWorldSector.m_pNtlPLEntityShoreLine:
                    continue
                else:
                    pVB = CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).GetVB()
                    VNum = CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).GetVN()

                    for j in range(0, VNum):
                        CurDist = CNtlMath.MathRwV3dSquaredLength(&(_CurPos - pVB[j].objVertex))

                        if CurDist < CurMinDist:
                            CurMinDist = CurDist
                            SSnapVert = pVB[j].objVertex

    if CurMinDist > (RwRealMAXVAL - 1):
        return False

    CurMinDist = RwRealMAXVAL

    # get the next closest vert. for ending point
    for i in range(0, vecIdxFields.size()):
        if vecIdxFields[i] == -1:
            continue

        SPos = pFields[vecIdxFields[i]].GetSPos()

        while True:  # was: for(l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                SectorSPos.x = m
                SectorSPos.z = l
                SectorIdx = pMgr.GetSectorIdx(SectorSPos)
                pNtlWorldSector = pMgr.m_pSectors[SectorIdx]

                if not pNtlWorldSector.m_pNtlPLEntityShoreLine:
                    continue
                else:
                    pVB = CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).GetVB()
                    VNum = CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).GetVN()

                    for j in range(0, VNum):
                        CurDist = CNtlMath.MathRwV3dSquaredLength(&(_CurPos - pVB[j].objVertex))

                        if RwInt32(pVB[j].objVertex.x) == RwInt32(SSnapVert.x) and RwInt32(pVB[j].objVertex.y) == RwInt32(SSnapVert.y) and RwInt32(pVB[j].objVertex.z) == RwInt32(SSnapVert.z):
                            continue

                        if CurDist < CurMinDist:
                            CurMinDist = CurDist
                            ESSnapVert = pVB[j].objVertex

    if CurMinDist > (RwRealMAXVAL - 1):
        return False

    vecIdxFields.clear()

    return True

def SetHeight(self, _Value, _AddFlag=True*/) -> "VOID":
    if m_listShoreLineCP.size():
        list.iterator The = m_listShoreLineCP.begin()
        while The != m_listShoreLineCP.end():
            Pos = CShoreLineCP(*The).GetPosition()

            if _AddFlag:
                Pos.y += _Value
            else:
                Pos.y = _Value

            CShoreLineCP(*The).SetPosition(Pos)

            The += 1

def Update(self) -> "VOID":
    # height
    if m_listShoreLineCP.size():
        if dKEY(DIK_PGUP):
            SetHeight(dHEIGHT_MOVE_LEN)
        elif dKEY(DIK_PGDN):
            SetHeight(-dHEIGHT_MOVE_LEN)

    # append
    if m_listShoreLineCP.size():
        list.iterator TheEND = m_listShoreLineCP.end(); TheEND -= 1
        list.iterator TheBEG = m_listShoreLineCP.begin()

        PrevPos = CShoreLineCP(*TheBEG).m_pCPUIObj.GetPosition()
        CurrPos = PrevPos

        CurrPos.x = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.x
        CurrPos.z = dGET_COLLISION_INFO().RayIntersectionPt4Terrain.z

        if dGET_MOUSE().GetLBOnce():
            if dKEY(DIK_LSHIFT):
                RwV3d SSnapVert, ESSnapVert

                if GetSnapVert(CurrPos, SSnapVert, ESSnapVert):
                    Nml = ESSnapVert - SSnapVert
                    RwV3dNormalize(Nml, Nml)

                    CShoreLineCP(*TheEND).m_Nml = Nml
                    CShoreLineCP(*TheEND).m_NmlFixed = True
                    CShoreLineCP(*TheEND).m_pCPUIObj.SetPosition(SSnapVert)

                    pNew_SLCP = NTL_NEW CShoreLineCP(CurrPos)
                    m_listShoreLineCP.push_back(pNew_SLCP)
                else:
                    AfxMessageBox("There're no shoreline client meshes for snapping around here.", MB_OK)
            else:
                pNew_SLCP = NTL_NEW CShoreLineCP(CurrPos)
                m_listShoreLineCP.push_back(pNew_SLCP)
                CShoreLineCP(*TheEND).m_pCPUIObj.SetPosition(CurrPos)
        else:
            CShoreLineCP(*TheEND).m_pCPUIObj.SetPosition(CurrPos)

    # erase one at a time
    if m_listShoreLineCP.size() > 2:
        if dOKEY(DIK_SPACE):
            list.iterator The = m_listShoreLineCP.end()
            The -= 1

            pDel = (*The)
            NTL_DELETE(pDel)

            m_listShoreLineCP.erase(The)

    # change direction
    if dOKEY(DIK_TAB):
        m_IsLeft = not m_IsLeft

    # recalculate normal for the rest control points
    list.iterator The = m_listShoreLineCP.begin()
    list.iterator SThe, EThe
    while The != m_listShoreLineCP.end():
        SThe = The
        EThe = The
        EThe += 1

        if EThe == m_listShoreLineCP.end():
            break
        else:
            SPos = CShoreLineCP(*SThe).m_pCPUIObj.GetPosition()
            EPos = CShoreLineCP(*EThe).m_pCPUIObj.GetPosition()
            SFront = EPos - SPos; RwV3dNormalize(SFront, SFront)
            EFront = SPos - EPos; RwV3dNormalize(SFront, SFront)
            SLeft: "RwV3d" = None
            ELeft: "RwV3d" = None

            RwV3dCrossProduct(SLeft, CNtlPLGlobal.m_vYAxisV3, SFront)
            RwV3dCrossProduct(ELeft, CNtlPLGlobal.m_vYAxisV3, EFront)
            RwV3dNormalize(SLeft, SLeft)
            RwV3dNormalize(ELeft, ELeft)

            if m_IsLeft:
                if not CShoreLineCP(*SThe).m_NmlFixed:
                    CShoreLineCP(*SThe).m_Nml = SLeft
            else:
                if not CShoreLineCP(*SThe).m_NmlFixed:
                    CShoreLineCP(*SThe).m_Nml = SLeft * -1.0

        The += 1

def RenderLine(self, _Line) -> "VOID":
    pMgr = dGETMGR()

    # line
    list.iterator The = m_listShoreLineCP.begin()
    list.iterator SThe, EThe
    while The != m_listShoreLineCP.end():
        SThe = The
        EThe = The
        EThe += 1

        if EThe == m_listShoreLineCP.end():
            break
        else:
            if not m_pNtlWorldBrushLine:
                m_pNtlWorldBrushLine = NTL_NEW CNtlWorldBrush
                pController = NTL_NEW CNtlWB_Line<CNtlWorldFieldManager>(eNBT_LINE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
                m_pNtlWorldBrushLine.SetController(pController)

            pCurBrush = reinterpret_cast<CNtlWB_Line<CNtlWorldFieldManager>*>(m_pNtlWorldBrushLine.GetController())

            SPos = CNtlPLObject(CShoreLineCP(*SThe).m_pCPUIObj).GetPosition()
            EPos = CNtlPLObject(CShoreLineCP(*EThe).m_pCPUIObj).GetPosition()

            pCurBrush.SetPosS(SPos)
            pCurBrush.SetPosE(EPos)
            pCurBrush.Render()

        The += 1

    # normal
    The = m_listShoreLineCP.begin()
    EThe = m_listShoreLineCP.end(); EThe -= 1

    Size = 0.0
    pSLProp = CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE))

    while The != m_listShoreLineCP.end():
        if EThe == The:
            break

        pCP = (*The)

        if not m_pNtlWorldBrushLine:
            m_pNtlWorldBrushLine = NTL_NEW CNtlWorldBrush
            pController = NTL_NEW CNtlWB_Line<CNtlWorldFieldManager>(eNBT_LINE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
            m_pNtlWorldBrushLine.SetController(pController)

        pCurBrush = reinterpret_cast<CNtlWB_Line<CNtlWorldFieldManager>*>(m_pNtlWorldBrushLine.GetController())

        SPos = pCP.m_pCPUIObj.GetPosition()
        EPos = SPos

        RwV3dIncrementScaled(EPos, pCP.m_Nml, _Line)

        pCurBrush.SetPosS(SPos)
        pCurBrush.SetPosE(EPos)
        pCurBrush.Render()

        The += 1


def RenderGeom(self, _Size, _RGBA) -> "VOID":
    list.iterator The = m_listShoreLineCP.begin()
    list.iterator TheLast = m_listShoreLineCP.end(); TheLast -= 1
    list.iterator SThe, EThe

    while The != m_listShoreLineCP.end():
        SThe = The
        EThe = The
        EThe += 1

        if EThe == TheLast:
            break


        pCP = (*The)

        # define vertices and create geometries
        Pos0: "RwV3d" = None
        Pos1: "RwV3d" = None
        Pos2: "RwV3d" = None
        Pos3: "RwV3d" = None

        Pos2 = CShoreLineCP(*SThe).m_pCPUIObj.GetPosition()
        Pos3 = Pos2
        RwV3dIncrementScaled(Pos3, CShoreLineCP(*SThe).m_Nml, _Size)

        Pos0 = CShoreLineCP(*EThe).m_pCPUIObj.GetPosition()
        Pos1 = Pos0
        RwV3dIncrementScaled(Pos1, CShoreLineCP(*EThe).m_Nml, _Size)

        #
        # In case of the right
        #
        # 1----3
        # |  / |
        # | /  |
        # 0----2
        #
        # (1, 0, 3), (3, 0, 2)
        #
        #
        # In case of the left
        #
        # 0----2
        # |  / |
        # | /  |
        # 1----3
        #
        # (0, 1, 2), (2, 1, 3)
        #

        if m_IsLeft:
            RwIm3DVertexSetU(m_VB[0], 0.0)
            RwIm3DVertexSetV(m_VB[0], 1.0)
            RwIm3DVertexSetU(m_VB[1], 0.0)
            RwIm3DVertexSetV(m_VB[1], 0.0)
            RwIm3DVertexSetU(m_VB[2], 1.0)
            RwIm3DVertexSetV(m_VB[2], 1.0)
            RwIm3DVertexSetRGBA(m_VB[0], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[1], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[2], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetPos(m_VB[0], Pos0.x, Pos0.y, Pos0.z)
            RwIm3DVertexSetPos(m_VB[1], Pos1.x, Pos1.y, Pos1.z)
            RwIm3DVertexSetPos(m_VB[2], Pos2.x, Pos2.y, Pos2.z)

            RwIm3DVertexSetU(m_VB[3], 1.0)
            RwIm3DVertexSetV(m_VB[3], 1.0)
            RwIm3DVertexSetU(m_VB[4], 0.0)
            RwIm3DVertexSetV(m_VB[4], 0.0)
            RwIm3DVertexSetU(m_VB[5], 1.0)
            RwIm3DVertexSetV(m_VB[5], 0.0)
            RwIm3DVertexSetRGBA(m_VB[3], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[4], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[5], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetPos(m_VB[3], Pos2.x, Pos2.y, Pos2.z)
            RwIm3DVertexSetPos(m_VB[4], Pos1.x, Pos1.y, Pos1.z)
            RwIm3DVertexSetPos(m_VB[5], Pos3.x, Pos3.y, Pos3.z)
        else:
            RwIm3DVertexSetU(m_VB[0], 0.0)
            RwIm3DVertexSetV(m_VB[0], 0.0)
            RwIm3DVertexSetU(m_VB[1], 0.0)
            RwIm3DVertexSetV(m_VB[1], 1.0)
            RwIm3DVertexSetU(m_VB[2], 1.0)
            RwIm3DVertexSetV(m_VB[2], 0.0)
            RwIm3DVertexSetRGBA(m_VB[0], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[1], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[2], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetPos(m_VB[0], Pos1.x, Pos1.y, Pos1.z)
            RwIm3DVertexSetPos(m_VB[1], Pos0.x, Pos0.y, Pos0.z)
            RwIm3DVertexSetPos(m_VB[2], Pos3.x, Pos3.y, Pos3.z)

            RwIm3DVertexSetU(m_VB[3], 1.0)
            RwIm3DVertexSetV(m_VB[3], 0.0)
            RwIm3DVertexSetU(m_VB[4], 0.0)
            RwIm3DVertexSetV(m_VB[4], 1.0)
            RwIm3DVertexSetU(m_VB[5], 1.0)
            RwIm3DVertexSetV(m_VB[5], 1.0)
            RwIm3DVertexSetRGBA(m_VB[3], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[4], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetRGBA(m_VB[5], _RGBA.red, _RGBA.green, _RGBA.blue, 255)
            RwIm3DVertexSetPos(m_VB[3], Pos3.x, Pos3.y, Pos3.z)
            RwIm3DVertexSetPos(m_VB[4], Pos0.x, Pos0.y, Pos0.z)
            RwIm3DVertexSetPos(m_VB[5], Pos2.x, Pos2.y, Pos2.z)

        if RwIm3DTransform(m_VB, 6, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
            RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
            RwIm3DEnd()

        The += 1

def Render(self) -> "VOID":
    Size = 0.0
    pSLProp = CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE))
    pMgr = dGETMGR()
    list.iterator The = m_listShoreLineCP.begin()
    list.iterator TheLast = m_listShoreLineCP.end(); TheLast -= 1
    list.iterator SThe, EThe

    # verify valid script is selected
    if pSLProp.GetCurType() == eST_NOTHING:
        return

    BeginLightState(False)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

    # render UI
    RenderLine(Size)

    Clr = [255, 255, 255, 255]
    Clr.alpha = 255
    Clr.red -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)
    Clr.green -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)
    Clr.blue -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)

    # set size, textures
    match pSLProp.GetCurType():
        case eST_UV_SINGLE:
            RwD3D9SetTexture(pSLProp.GetUVSContainer().m_pTex, 0)
            RwD3D9SetTransform(D3DTS_TEXTURE0, pSLProp.GetUVSContainer().m_mTex)

            RenderGeom(pSLProp.GetUVSContainer().m_Size, Clr)
        break

        case eST_UV_DUAL:
            RwD3D9SetTexture(pSLProp.GetUVDContainer().m_pTex[0], 0)
            RwD3D9SetTransform(D3DTS_TEXTURE0, pSLProp.GetUVDContainer().m_mTex[0])
            RenderGeom(pSLProp.GetUVDContainer().m_Size, Clr)

            RwD3D9SetTexture(pSLProp.GetUVDContainer().m_pTex[1], 0)
            RwD3D9SetTransform(D3DTS_TEXTURE0, pSLProp.GetUVDContainer().m_mTex[1])
            RenderGeom(pSLProp.GetUVDContainer().m_Size, Clr)
        break

        case eST_SEQUENCE:
            mIdentity: "D3DXMATRIXA16" = None
            D3DXMatrixIdentity(mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)

            RwD3D9SetTexture(pSLProp.GetSeqContainer().m_ppTexPack[pSLProp.GetSeqContainer().m_FrameIdx], 0)
            RenderGeom(pSLProp.GetSeqContainer().m_Size, Clr)
        break

    # restore
    mIdentity: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
    RwD3D9SetTexture(None, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    EndLightState()
