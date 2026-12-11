# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SpawnManager.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/SpawnManager.cpp` (2916 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)

from ntlworldinterface import *  # noqa: F403 (it is fine)

from SpawnManager import *  # noqa: F403 (it is fine)
from SpawnContainer import *  # noqa: F403 (it is fine)

from NtlSLApi import *  # noqa: F403 (it is fine)

from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from MObTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)

from SpawnTreeNode import *  # noqa: F403 (it is fine)
from SpawnInstNode import *  # noqa: F403 (it is fine)
from SpawnParty import *  # noqa: F403 (it is fine)
from Spawn import *  # noqa: F403 (it is fine)

from PathHandler import *  # noqa: F403 (it is fine)

from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlPLWorldState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

from NtlPLEvent import *  # noqa: F403 (it is fine)

from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)

from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrushCircle import *  # noqa: F403 (it is fine)
from NtlWorldBrushRectangle import *  # noqa: F403 (it is fine)
from NtlWorldBrushFrustum import *  # noqa: F403 (it is fine)
from NtlWorldBrushLine import *  # noqa: F403 (it is fine)

from PaletteSpawn import *  # noqa: F403 (it is fine)
from PaletteSpawnBase import *  # noqa: F403 (it is fine)

from MiniMapManager import *  # noqa: F403 (it is fine)

using str
import string  # surely this is on PyPI

CSpawnManager* CSpawnManager.g_pSpawnManager = None

def GetSpawnInstance(arg0) -> "CSpawnManager":
    if CSpawnManager.g_pSpawnManager:
        return CSpawnManager.g_pSpawnManager
    else:
        CSpawnManager.g_pSpawnManager = NTL_NEW CSpawnManager

    return CSpawnManager.g_pSpawnManager

def DestroySpawnInstance(arg0) -> "VOID":
    if CSpawnManager.g_pSpawnManager:
        CSpawnManager.g_pSpawnManager.Destroy()
        NTL_DELETE(CSpawnManager.g_pSpawnManager)

def __init__(self):
    srand(time(None))

    m_pBrushNestCircle = None
    m_pSpawnContainer = None
    m_pBrushMultiSelector = None
    m_pBrushMultiSelectorFrustum = None
    m_pBrushMultiSelection = None
    m_pBrushNestCircle = None

    m_PathModeActive = False
    m_NavigatorModeActive = False
    m_pPathHandler = None

    m_bMouseMoveSnap = False

    m_bVisibleCircle = False
    m_bVisibleCircleScan = False

    memset(m_Fields7x7, -1, len(RwInt32) * 49)

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED_WITHOUT_DELAY, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED_WITHOUT_DELAY, 0)

    CSpawnMacroManager.LoadSpawnMacro()

def __del__(self):
    CSpawnMacroManager.SaveSpawnMacro()

    Destroy()

    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED_WITHOUT_DELAY)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED_WITHOUT_DELAY)

def SetNavigatorModeActive(self, _Flag=True*/) -> "VOID":
    if _Flag:
        m_NavigatorModeActive = True

        PopAllSpawnCaptured()

        dGET_SPAWN_MODE() = eSEM_IDLE

        if dGET_BRUSH_ENTITY():
            GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
            dGET_BRUSH_ENTITY() = None
    else:
        m_NavigatorModeActive = False

def SetPathModeActive(self, _Flag=True*/) -> "VOID":
    if _Flag:
        m_PathModeActive = True

        PopAllSpawnCaptured()

        dGET_SPAWN_MODE() = eSEM_IDLE

        if dGET_BRUSH_ENTITY():
            GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
            dGET_BRUSH_ENTITY() = None
    else:
        m_PathModeActive = False

def Create(self, _eSpawnType) -> "VOID":
    Destroy()

    pMgr = dGETMGR()
    ModelCode = [None] * 32  # was RwChar[32]
    string StrMdlCode, StrMdlCodeXXX
    pMobTbl = CMobTable(API_GetTableContainer().GetMobTable())
    pNpcTbl = CNPCTable(API_GetTableContainer().GetNpcTable())
    pTextMobTbl = CTextTable(API_GetTableContainer().GetTextAllTable().GetMobTbl())
    pTextNpcTbl = CTextTable(API_GetTableContainer().GetTextAllTable().GetNPCTbl())
    Iter: "CTable.TABLEIT" = None
    MdlIdx: "RwUInt32" = None
    pBotTblDat: "sBOT_TBLDAT" = None
    SortCode: "RwInt32" = None

    # Spawn party container
    CSpawnPartyContainer.Create()

    # Set current spawn type
    m_CurSpawnType = _eSpawnType

    # Load current spawn type container
    m_pSpawnContainer = NTL_NEW CSpawnContainer

    if m_CurSpawnType == eSPAWN_MOB:
        Iter = pMobTbl.Begin()
        while Iter != pMobTbl.End():
            MdlIdx = Iter.first
            pBotTblDat = sBOT_TBLDAT(Iter.second)

            sprintf_s(ModelCode, 32, "%d", MdlIdx)
            StrMdlCode = ModelCode
            ZeroMemory(ModelCode, 32)
            StrMdlCode._Copy_s(ModelCode, 32, 3)

            SortCode = RwInt32(atoi(ModelCode))

            Buff = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
            .WideCharToMultiByte(GetACP(), 0, pTextMobTbl.GetText(pBotTblDat.Name).c_str(), -1, Buff, NTL_MAX_DIR_PATH, None, None)
            Name = Buff
            StrMdl = pBotTblDat.szModel
            m_pSpawnContainer.InsertSpawnTree(SortCode, MdlIdx, pBotTblDat.byLevel, Name, StrMdl)

            Iter += 1
    elif m_CurSpawnType == eSPAWN_NPC:
        Iter = pNpcTbl.Begin()
        while Iter != pNpcTbl.End():
            MdlIdx = Iter.first
            pBotTblDat = sBOT_TBLDAT(Iter.second)

            sprintf_s(ModelCode, 32, "%d", MdlIdx)
            StrMdlCode = ModelCode
            ZeroMemory(ModelCode, 32)
            StrMdlCode._Copy_s(ModelCode, 32, 3)

            SortCode = RwInt32(atoi(ModelCode))

            Buff = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
            .WideCharToMultiByte(GetACP(), 0, pTextNpcTbl.GetText(pBotTblDat.Name).c_str(), -1, Buff, NTL_MAX_DIR_PATH, None, None)
            Name = Buff
            StrMdl = pBotTblDat.szModel
            m_pSpawnContainer.InsertSpawnTree(SortCode, MdlIdx, pBotTblDat.byLevel, Name, StrMdl)

            Iter += 1

    # Spawn Path Handler
    m_pPathHandler = NTL_NEW CPathHandler

def CreateEntitiesAtCurFields(self) -> "VOID":
    pMgr = dGETMGR()

    for i in range(0, 49):
        m_pSpawnContainer.CreateSpawnEntity(pMgr.m_Fields7x7[1][i], pMgr)
        m_pSpawnContainer.InsertSpawnLoadAtField(pMgr.m_Fields7x7[1][i], m_vecSpawnLoad)

    m_pPathHandler.CullPathList()

def DestroyEntitiesAtCurFields(self) -> "VOID":
    pMgr = dGETMGR()

    for i in range(0, 49):
        m_pSpawnContainer.DestroySpawnEntity(pMgr.m_Fields7x7[1][i])

    m_vecSpawnSelect.clear()
    m_vecSpawnLoad.clear()

    m_pPathHandler.OnDeleteDummyEntities()

def Destroy(self) -> "VOID":
    if m_pPathHandler:
        NTL_DELETE(m_pPathHandler)

    m_vecSpawnSelect.clear()
    m_vecSpawnLoad.clear()

    NTL_DELETE(m_pSpawnContainer)
    NTL_DELETE(m_pBrushMultiSelector)
    NTL_DELETE(m_pBrushMultiSelectorFrustum)
    NTL_DELETE(m_pBrushMultiSelection)
    NTL_DELETE(m_pBrushNestCircle)

    CSpawnPartyContainer.Destroy()

def GetTreeElement(self, Lvl, _MdlName, _ObjName) -> "CSpawnTreeElement":
    The = m_pSpawnContainer.STN_BEGIN()

    while The != m_pSpawnContainer.STN_END():
        pSpawnTreeNode = The.second
        for i in range(0, pSpawnTreeNode.m_vecSpawnTreeNode.size()):
            if pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlLvl == Lvl and not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlName.compare(_MdlName.c_str()) and not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_Name.compare(_ObjName.c_str()):
                return &pSpawnTreeNode.m_vecSpawnTreeNode[i]

        The += 1

    return None

def GetMdlCodeOfTreeItem(self, pName) -> "RwUInt32":
    Tmp = pName
    The = m_pSpawnContainer.STN_BEGIN()

    while The != m_pSpawnContainer.STN_END():
        pSpawnTreeNode = The.second
        for i in range(0, pSpawnTreeNode.m_vecSpawnTreeNode.size()):
            if not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_Name.compare(Tmp):
                return pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlGUID

        The += 1

    return 0xffffffff

def GetMdlNameOfTreeItem(self, pName, Lvl, _MdlName, _MdlGUID) -> "RwBool":
    Tmp = pName
    The = m_pSpawnContainer.STN_BEGIN()

    while The != m_pSpawnContainer.STN_END():
        pSpawnTreeNode = The.second
        for i in range(0, pSpawnTreeNode.m_vecSpawnTreeNode.size()):
            if pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlLvl == Lvl and not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_Name.compare(Tmp) and pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlGUID == _MdlGUID:
                _MdlName = pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlName
                return True

        The += 1

    return False

def GetSpawnIntersectionPos(self) -> "RwV3d":
    if m_bMouseMoveSnap:
        sWorldPickInfo: "SWorldPickInfo" = None
        ZeroMemory(sWorldPickInfo, len(SWorldPickInfo))
        sWorldPickInfo.bCharacterExclusion = True
        sWorldPickInfo.fMinDist = RwRealMAXVAL
        if GetSceneManager().PickWorld(dGET_MOUSE().GetCusPos().x, dGET_MOUSE().GetCusPos().y, sWorldPickInfo, 512.0, 512.0):
            return sWorldPickInfo.vPickPos
    return dGET_COLLISION_INFO().RayIntersectionPt4Terrain



def CreateEntity(self) -> "VOID":
    pMgr = dGETMGR()

    if dGET_BRUSH_ENTITY():
        if m_CurSpawnType == eSPAWN_NPC:
            itCnt = GetSpawnContainer().SIN_BEGIN()
            iSpawnCnt = 0
            while itCnt != GetSpawnContainer().SIN_END():
                iSpawnCnt += itCnt.second.GetSpawnCnt()
                itCnt += 1
            if DBO_NPC_MAX_PARTY_NUMBER < iSpawnCnt:
                AfxMessageBox("NPC MAX COUNT OVER!!")
                return

        vDist = GetSpawnIntersectionPos()

        CurSectorIdx = pMgr.GetSectorIdx(vDist)
        if CurSectorIdx != -1:
            ObjName: "string" = None
            MdlName: "string" = None
            Lvl: "BYTE" = None
            GetCurMdlInfo(ObjName, Lvl, MdlName)

            # create entity
            PLEntityCreateParam: "SPLCharacterCreateParam" = None
            PLEntityCreateParam.pPos = vDist
            PLEntityCreateParam.bPcFlag = False

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, dGET_BRUSH_ENTITY().GetName(), PLEntityCreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            CNtlPLCharacter(pNtlPLEntity).SetBaseScale(1.0)
            CNtlPLCharacter(pNtlPLEntity).SetAngleY(0.0)
            CNtlPLCharacter(pNtlPLEntity).SetPosition(vDist)

            pSpawn = m_pSpawnContainer.InsertSpawnInst(pNtlPLEntity, pMgr, m_CurSpawnType)
            m_vecSpawnLoad.push_back(pSpawn)
            pSpawn.SetSpawnMacro(GetCurSpawnMacro())
            pSpawn.SetSpawnName(ObjName)

            # register model GUID
            The = GetSpawnContainer().STN_BEGIN()
            while The != GetSpawnContainer().STN_END():
                pSpawnTreeNode = The.second
                for i in range(0, pSpawnTreeNode.m_vecSpawnTreeNode.size()):
                    if not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlName.compare(dGET_BRUSH_ENTITY().GetName()) and not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_Name.compare(ObjName) and pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlLvl == Lvl:
                        pSpawn.m_MdlGUID = pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlGUID
                        raise GotoError('NEXT_STEP')  # python does not do goto. we are sorry.

                The += 1

            NEXT_STEP:
                pass  # TODO(snake): port the rest of this

            # register the last spawn macro
            The1 = GetSpawnContainer().STN_BEGIN()
            while The1 != GetSpawnContainer().STN_END():
                pSpawnTreeNode = The1.second
                for i in range(0, pSpawnTreeNode.m_vecSpawnTreeNode.size()):
                    if not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlName.compare(dGET_BRUSH_ENTITY().GetName()) and not pSpawnTreeNode.m_vecSpawnTreeNode[i].m_Name.compare(ObjName) and pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlLvl == Lvl:
                        pSpawnTreeNode.m_vecSpawnTreeNode[i].m_LastMacroIdx = GetCurMacroIndicatorIdx()

                        # Make the spawn the first selected one
                        PopAllSpawnCaptured()
                        PushSpawnSelected(pSpawn)

                        return

                The1 += 1

def DeleteEntity(self) -> "VOID":
    pMgr = dGETMGR()
    vector<CSpawn*>.iterator The = m_vecSpawnSelect.begin()

    while The != m_vecSpawnSelect.end():
        # Remove loaded spawn
        for i in range(0, m_vecSpawnLoad.size()):
            if (*The) == m_vecSpawnLoad[i]:
                m_vecSpawnLoad.erase(m_vecSpawnLoad.begin() + i)
                if not m_vecSpawnLoad.size():
                    m_vecSpawnLoad.clear()
                    break

        # Remove spawn
        m_pSpawnContainer.DeleteSpawnInst((*The), pMgr)

        # Remove selected spawn
        The = m_vecSpawnSelect.erase(The)

    m_vecSpawnSelect.clear()

def WorldIntersectionSpawnCB(self, pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(pAtomic))

    if pPLEntity.GetClassType() != PLENTITY_CHARACTER:
        return pAtomic

    if pPLEntity.GetFlags() & NTL_PLEFLAG_NEST_MEMBER:
        return pAtomic

    pCollisionParam = sCOLLISION_PARAM(pData)
    pCollSphere = &pAtomic.worldBoundingSphere
    Dist: "RwReal" = None
    SubDist: "RwV3d" = None

    RwV3dSubMacro(SubDist, pIntersection.t.line.start, pCollSphere.center)
    Dist = RwV3dLength(SubDist)
    if Dist <= pCollisionParam._Dist:
        pCollisionParam._Dist = Dist
        pCollisionParam._pNtlPLEntity = pPLEntity

    return pAtomic

def HandleEvents(self, pMsg) -> None:
    pMgr = dGETMGR()

    if not pMgr:
        return

    if not pMgr.GetWorldReady():
        return

    if dGET_CUR_PALETTE() != ePM_SPAWN:
        CopyMemory(m_Fields7x7, pMgr.m_Fields7x7[1], len(RwInt32) * 49)
        return

    pFieldBlockIndices = pMgr.m_Fields7x7[1]
    SameFieldIdxFlag: "RwBool" = None
    vecFieldIndices: "vector<RwInt32>" = None
    vecFieldIndices.reserve(40)

    # find the fields to erase
    for i in range(0, 49):
        if m_Fields7x7[i] == -1:
            continue

        SameFieldIdxFlag = False

        for j in range(0, 49):
            if m_Fields7x7[i] == pFieldBlockIndices[j]:
                SameFieldIdxFlag = True
                break

        if not SameFieldIdxFlag:
            vecFieldIndices.push_back(m_Fields7x7[i])

    for i in range(0, vecFieldIndices.size()):
        m_pSpawnContainer.DeleteSpawnLoadAtField(vecFieldIndices[i], m_vecSpawnLoad)
        m_pSpawnContainer.DestroySpawnEntity(vecFieldIndices[i])

    vecFieldIndices.clear()

    # find the field to load
    for i in range(0, 36):
        if pFieldBlockIndices[i] == -1:
            continue

        SameFieldIdxFlag = False

        for j in range(0, 49):
            if pFieldBlockIndices[i] == m_Fields7x7[j]:
                SameFieldIdxFlag = True
                break

        if not SameFieldIdxFlag:
            vecFieldIndices.push_back(pFieldBlockIndices[i])

    for i in range(0, vecFieldIndices.size()):
        m_pSpawnContainer.CreateSpawnEntity(vecFieldIndices[i], pMgr)
        m_pSpawnContainer.InsertSpawnLoadAtField(vecFieldIndices[i], m_vecSpawnLoad)

    vecFieldIndices.clear()

    # Refresh current loaded field blocks
    CopyMemory(m_Fields7x7, pFieldBlockIndices, len(RwInt32) * 49)

    # cull path list
    m_pPathHandler.CullPathList()

def GetSpawnCapture(self, _PosObjMid) -> "RwBool":
    pMgr = dGETMGR()
    pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushMultiSelector.GetController())
    PosS = pCurBrush.GetPosS()
    PosE = pCurBrush.GetPosE()
    AllTrue = [False, False]

    if PosS.x > PosE.x:
        if _PosObjMid.x > PosE.x and _PosObjMid.x < PosS.x:
            AllTrue[0] = True
    else:
        if _PosObjMid.x < PosE.x and _PosObjMid.x > PosS.x:
            AllTrue[0] = True

    if PosS.z > PosE.z:
        if _PosObjMid.z > PosE.z and _PosObjMid.z < PosS.z:
            AllTrue[1] = True
    else:
        if _PosObjMid.z < PosE.z and _PosObjMid.z > PosS.z:
            AllTrue[1] = True

    if AllTrue[0] and AllTrue[1]:
        return True
    else:
        return False

    return False

def PopSpawnCaptured(self, _pSpawn) -> "VOID":
    vector<CSpawn*>.iterator The = m_vecSpawnSelect.begin()
    while The != m_vecSpawnSelect.end():
        if (*The) == _pSpawn:
            (*The).SetNestArrow(eSAT_NEST_DEFAULT)
            m_vecSpawnSelect.erase(The)
            if not m_vecSpawnSelect.size():
                m_vecSpawnSelect.clear()

            return

        The += 1

    return

def GetSpawnCaptured(self, _pSpawn) -> "RwBool":
    for i in range(0, m_vecSpawnSelect.size()):
        if m_vecSpawnSelect[i] == _pSpawn:
            return True

    return False

def PopAllSpawnCaptured(self) -> "VOID":
    vector<CSpawn*>.iterator The = m_vecSpawnSelect.begin()
    while The != m_vecSpawnSelect.end():
        (*The).SetNestArrow(eSAT_NEST_DEFAULT)
        The = m_vecSpawnSelect.erase(The)
    m_vecSpawnSelect.clear()

def PushSpawnSelected(self, _pSpawn) -> "VOID":
    _pSpawn.SetNestArrow(eSAT_NEST_SELECT)
    m_vecSpawnSelect.push_back(_pSpawn)

def InsertSpawnLoad(self, _pSpawn) -> "VOID":
    IsExisted = False
    vector<CSpawn*>.iterator The = m_vecSpawnLoad.begin()
    while The != m_vecSpawnLoad.end():
        if (*The) == _pSpawn:
            IsExisted = True
            break

        The += 1

    if not IsExisted:
        m_vecSpawnLoad.push_back(_pSpawn)

def DeleteSpawnLoad(self, _pSpawn) -> "VOID":
    vector<CSpawn*>.iterator The = m_vecSpawnLoad.begin()
    while The != m_vecSpawnLoad.end():
        if (*The) == _pSpawn:
            m_vecSpawnLoad.erase(The)
            if not m_vecSpawnLoad.size():
                m_vecSpawnLoad.clear()

def DestroySelectedSpawn(self) -> "VOID":
    pMgr = dGETMGR()

    # Destroy loaded spawns
    vector<CSpawn*>.iterator The = m_vecSpawnLoad.begin()
    while The != m_vecSpawnLoad.end():
        IsExisted = False

        for i in range(0, m_vecSpawnSelect.size()):
            if (*The) == m_vecSpawnSelect[i]:
                IsExisted = True
                break

        if IsExisted:
            The = m_vecSpawnLoad.erase(The)
            if not m_vecSpawnLoad.size():
                m_vecSpawnLoad.clear()
        else:
            The += 1

    # Destroy spawn instance
    for i in range(0, int(m_vecSpawnSelect.size())):
        GetSpawnContainer().DeleteSpawnInst(m_vecSpawnSelect[i], pMgr)

    # Destroy selected spawn
    m_vecSpawnSelect.clear()

def MoveSpawn(self) -> "VOID":
    pMgr = dGETMGR()
    DistX = dGET_MOUSE().GetXMovementWithRate(10.0)
    DistY = dGET_MOUSE().GetYMovementWithRate(10.0)
    pCameraFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
    pM = RwFrameGetMatrix(pCameraFrame)
    pRight = RwMatrixGetRight(pM)
    pUp = RwMatrixGetUp(pM)
    pAt = RwMatrixGetAt(pM)
    RwV3d vFront, vRight

    if not dKEY(DIK_Z):
        CNtlMath.MathRwV3dAssign(vFront, pAt.x, 0.0, pAt.z)
        CNtlMath.MathRwV3dAssign(vRight, pRight.x, 0.0, pRight.z)
        RwV3dNormalize(vFront, vFront)
        RwV3dNormalize(vRight, vRight)

        for i in range(0, int(m_vecSpawnSelect.size())):
            pNtlPLChr = CNtlPLCharacter(m_vecSpawnSelect[i].GetNtlPLEntity())
            PosCur = pNtlPLChr.GetPosition()

            TotalHeight = dGET_POSITIVE_VALUE(PosCur.y)
            TerrainHeight = dGET_POSITIVE_VALUE(pMgr.GetWorldSectorHeight(PosCur))
            DiffHeight = (TotalHeight - TerrainHeight)

            RwV3dIncrementScaled(PosCur, vFront, -DistY)
            RwV3dIncrementScaled(PosCur, vRight, -DistX)
            PosCur.y = pMgr.GetWorldSectorHeight(PosCur) + DiffHeight

            GetSpawnContainer().MoveSpawn(PosCur, m_vecSpawnSelect[i], pMgr, m_CurSpawnType)
    else:
        for i in range(0, int(m_vecSpawnSelect.size())):
            pNtlPLChr = CNtlPLCharacter(m_vecSpawnSelect[i].GetNtlPLEntity())
            PosCur = pNtlPLChr.GetPosition()
            PosCur.y -= DistY

            GetSpawnContainer().MoveSpawn(PosCur, m_vecSpawnSelect[i], pMgr, m_CurSpawnType)

def RotateSpawn(self) -> "VOID":
    pMgr = dGETMGR()
    DistX = dGET_MOUSE().GetXMovementWithRate(1.0)

    for i in range(0, int(m_vecSpawnSelect.size())):
        m_vecSpawnSelect[i].Rotate(DistX)

def DeleteSpawnLoadAtField(self, FieldIdx, _vecSpawnLoad) -> "VOID":
    m_pSpawnContainer.DeleteSpawnLoadAtField(FieldIdx, _vecSpawnLoad)

def InsertSpawnLoadAtField(self, FieldIdx, _vecSpawnLoad) -> "VOID":
    m_pSpawnContainer.InsertSpawnLoadAtField(FieldIdx, _vecSpawnLoad)

def GetPathIndex(self) -> "RwInt32":
    if m_vecSpawnSelect.size() != 1:
        return -1

    return m_vecSpawnSelect[0].GetPathIndex()

def SetPathIndex(self, _PathIndex) -> "VOID":
    pMgr = dGETMGR()

    # 	if(m_vecSpawnSelect.size() != 1)
    # 	{
    # 		return;
    # 	}

    for i in range(0, m_vecSpawnSelect.size()):
        m_vecSpawnSelect[i].SetPathIndex(_PathIndex)

def SetNestMemberCnt(self, _Cnt) -> "VOID":
    pMgr = dGETMGR()

    #if(m_vecSpawnSelect.size() != 1)
    #{
    #	return;
    #}

    for i in range(0, m_vecSpawnSelect.size()):
        if m_vecSpawnSelect[i].GetSpawnParty():
            continue
        m_vecSpawnSelect[i].SetNestMembers(_Cnt, pMgr)

def GetCurNestMemberCnt(self) -> "RwInt32":
    return m_vecSpawnSelect[0].GetNestMemberCnt()

def OnCreatePartyLeader(self) -> "VOID":
    if m_vecSpawnSelect.size() != 1:
        .AfxMessageBox("PARTY LEADER mode is only available only for one spawn selected.", MB_OK)
        return

    if /*m_vecSpawnSelect[0].GetNestRange() != 1 or */ m_vecSpawnSelect[0].GetNestMemberCnt() != 1:
        .AfxMessageBox("NEST RANGE & MEMBER COUNT have to be 1.", MB_OK)
        return

    if not m_vecSpawnSelect[0].GetSpawnParty():
        .AfxMessageBox("The selected spawn must have a PARTY.", MB_OK)
        return

    Ret = .AfxMessageBox("Create a LEADER for the current selected spawn?; NO will destroy the leader.", MB_YESNOCANCEL)
    pCurSpawn = m_vecSpawnSelect[0]

    if Ret == IDYES:
        pCurSpawn.SetPartyLeader(True)
        pCurSpawn.RefreshNameBox()
    elif Ret == IDNO:
        pCurSpawn.SetPartyLeader(False)
        pCurSpawn.RefreshNameBox()

def OnCreatePartyFollow(self) -> "VOID":
    if m_vecSpawnSelect.size() != 1:
        .AfxMessageBox("PARTY FOLLOW mode is only available for one spawn selected.", MB_OK)
        return

    if m_vecSpawnSelect[0].GetNestRange() != 1 or m_vecSpawnSelect[0].GetNestMemberCnt() != 1:
        .AfxMessageBox("NEST RANGE & MEMBER COUNT have to be 1.", MB_OK)
        return

    if not m_vecSpawnSelect[0].GetSpawnParty():
        .AfxMessageBox("The selected spawn must have a PARTY.", MB_OK)
        return

    if not m_vecSpawnSelect[0].GetSpawnParty().GetLeader():
        .AfxMessageBox("The selected spawn must have a LEADER.", MB_OK)
        return

    Ret = .AfxMessageBox("Create a FOLLOW for the current selected spawn?; NO will destroy the FOLLOW.", MB_YESNOCANCEL)
    pCurSpawn = m_vecSpawnSelect[0]

    if Ret == IDYES:
        pCurSpawn.SetPartyFollow(True)
        pCurSpawn.RefreshNameBox()
    elif Ret == IDNO:
        pCurSpawn.SetPartyFollow(False)
        pCurSpawn.RefreshNameBox()

def OnCreateParty(self) -> "VOID":
    if not m_vecSpawnSelect.size():
        .AfxMessageBox("Select spawns at least more than one.", MB_OK)
        return

    if m_vecSpawnSelect.size() > 5:
        .AfxMessageBox("Select spawns size error.(MAX:5)", MB_OK)
        return

    Ret = .AfxMessageBox("Create a PARTY for the current selected spawns?; NO will destroy the party.", MB_YESNOCANCEL)
    if Ret == IDYES:
        NewPartyUsedAtLeastOnce = False
        pSpawnParty = NTL_NEW CSpawnParty
        GetColorFlag = False
        RGBA: "RwRGBA" = None

        for i in range(0, m_vecSpawnSelect.size()):
            pCurSpawn = m_vecSpawnSelect[i]

            if pCurSpawn.GetNestMemberCnt() == 1/* and pCurSpawn.GetNestRange() == 1*/:
                NewPartyUsedAtLeastOnce = True
                pCurSpawn.CreateParty(pSpawnParty)

                if not GetColorFlag:
                    GetColorFlag = True
                    RGBA = CSpawnPartyContainer.GetNextPartyColor()
                    pSpawnParty.SetColor(RGBA)

                pCurSpawn.SetPartyColor(RGBA)
                pCurSpawn.RefreshNameBox()
            else:
                continue

        if not NewPartyUsedAtLeastOnce:
            NTL_DELETE(pSpawnParty)
    elif Ret == IDNO:
        for i in range(0, m_vecSpawnSelect.size()):
            pCurSpawn = m_vecSpawnSelect[i]

            if pCurSpawn.GetNestMemberCnt() == 1/* and pCurSpawn.GetNestRange() == 1*/:
                pCurSpawn.DestroyParty()

                RGBA = [255, 255, 255, 255]
                pCurSpawn.SetPartyColor(RGBA)
            else:
                continue

def SetSpawnMacroToCurSpawns(self, _SpawnMacro) -> "RwBool":
    if not m_vecSpawnSelect.size():
        return False

    for i in range(0, m_vecSpawnSelect.size()):
        m_vecSpawnSelect[i].SetSpawnMacro(_SpawnMacro)

    return True

def OnDeleteSpawn(self, _Pos) -> "VOID":
    pMgr = dGETMGR()

    # destroy loaded spawns if exists
    vector<CSpawn*>.iterator The = m_vecSpawnLoad.begin()
    while The != m_vecSpawnLoad.end():
        IsExisted = False
        pCurSpawn = CSpawn(*The)

        if RwInt32(pCurSpawn.m_T.x) == RwInt32(_Pos.x) and RwInt32(pCurSpawn.m_T.y) == RwInt32(_Pos.y) and RwInt32(pCurSpawn.m_T.z) == RwInt32(_Pos.z):

            IsExisted = True

        if IsExisted:
            The = m_vecSpawnLoad.erase(The)
            if not m_vecSpawnLoad.size():
                m_vecSpawnLoad.clear()

            break
        else:
            The += 1

    m_pSpawnContainer.DeleteSpawnInst(_Pos, pMgr)

def OnPortalTo(self, _Pos) -> "VOID":
    GetSceneManager().GetWorld().SetPortalPosition(_Pos)

def Update(self) -> "VOID":
    pMgr = dGETMGR()

    # update current loaded spawns
    for i in range(0, m_vecSpawnLoad.size()):
        m_vecSpawnLoad[i].Update()

    if m_PathModeActive or m_NavigatorModeActive:
        m_pPathHandler.Update()

        return

    if dOKEY(DIK_DELETE):
        DestroySelectedSpawn()

    match dGET_SPAWN_MODE():
        # selection mode; one or more files can be selected
        case eSEM_IDLE:
            # wanna move current captured doodads
            if dKEY(DIK_LSHIFT) and dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
                dGET_SPAWN_MODE() = eSEM_EDIT
                return

            # wanna rotate current captured doodads
            if dKEY(DIK_SPACE) and dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
                dGET_SPAWN_MODE() = eSEM_EDIT
                return

            if dKEY(DIK_SPACE):
                PopAllSpawnCaptured()
                return

            # wanna change m_NestRange or m_NestSpawnCnt
            if dGET_MOUSE().GetWheelMovement():
                dGET_SPAWN_MODE() = eSEM_EDIT
                return

            # wanna change m_NestRange or m_NestSpawnCnt
            if dGET_MOUSE().GetYMovementWithRate(10.0) and dKEY(DIK_LCONTROL):
                dGET_SPAWN_MODE() = eSEM_EDIT
                return

            if (dKEY(DIK_PGDN) or dKEY(DIK_PGDN)) and dKEY(DIK_LCONTROL):
                dGET_SPAWN_MODE() = eSEM_EDIT
                return

            # Push LControl -> SPAWN_MODE = eSEM_EDIT
            # if(dKEY(DIK_LCONTROL))
            # {
            # dGET_SPAWN_MODE() = eSEM_EDIT;
            # return;
            # }

            if dGET_MOUSE().GetLBUp():
                NTL_DELETE(m_pBrushMultiSelector)
                NTL_DELETE(m_pBrushMultiSelectorFrustum)
                return

            if dOKEY(DIK_P):
                OnCreateParty()

            if dOKEY(DIK_L):
                OnCreatePartyLeader()

            if dOKEY(DIK_F):
                OnCreatePartyFollow()

            if dGET_MOUSE().GetLBOnce() and dKEY(DIK_LCONTROL):
                pMgr = dGETMGR()

                # Find unit ray vector
                ScreenPos: "RwV2d" = None
                ScreenPos.x = dGET_MOUSE().GetPosClicked().x
                ScreenPos.y = dGET_MOUSE().GetPosClicked().y

                cameraRay: "RwLine" = None
                RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, cameraRay, ScreenPos)

                RwRayDir: "RwV3d" = None
                RwV3dSubMacro(RwRayDir, cameraRay.end, cameraRay.start)
                RwV3dNormalize(RwRayDir, RwRayDir)

                # Pick map objects
                Intersection: "RpIntersection" = None
                Intersection.t.line = cameraRay
                Intersection.type = rpINTERSECTLINE

                # Line 2 Sphere
                CollisionParam: "sCOLLISION_PARAM" = None
                RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, Intersection, WorldIntersectionSpawnCB, CollisionParam)
                if CollisionParam._pNtlPLEntity:
                    vDist = GetSpawnIntersectionPos()
                    # vDist.x = dGET_COLLISION_INFO()->RayIntersectionPt4Terrain.x;
                    # vDist.y = dGET_COLLISION_INFO()->RayIntersectionPt4Terrain.y;
                    # vDist.z = dGET_COLLISION_INFO()->RayIntersectionPt4Terrain.z;
                    PLEntityCreateParam: "SPLCharacterCreateParam" = None
                    PLEntityCreateParam.pPos = vDist
                    PLEntityCreateParam.bPcFlag = False

                    spawnTreeElement: "CSpawnTreeElement" = None
                    if not GetSpawnContainer().FindSpawnTree(GetSpawnContainer().GetSpawn(CollisionParam._pNtlPLEntity, pMgr).m_MdlGUID, spawnTreeElement):
                        AfxMessageBox("invalid index spawn data")
                    else:
                        GetSpawnInstance().SetCurMdlInfo(spawnTreeElement.m_Name, spawnTreeElement.m_MdlLvl, spawnTreeElement.m_MdlName)

                        pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, spawnTreeElement.m_MdlName.c_str(), PLEntityCreateParam)
                        DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

                        CNtlPLCharacter(pNtlPLEntity).SetBaseScale(1.0)
                        CNtlPLCharacter(pNtlPLEntity).SetAngleY(0.0)
                        CNtlPLCharacter(pNtlPLEntity).SetPosition(vDist)

                        if dGET_BRUSH_ENTITY():
                            GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
                            dGET_BRUSH_ENTITY() = None

                        dGET_BRUSH_ENTITY() = pNtlPLEntity
                        dGET_SPAWN_MODE() = eSEM_PLACE

                    return

            if dKEY(DIK_LALT) and dGET_MOUSE().GetLBOnce():
                # Find unit ray vector
                ScreenPos: "RwV2d" = None
                ScreenPos.x = dGET_MOUSE().GetPosClicked().x
                ScreenPos.y = dGET_MOUSE().GetPosClicked().y

                cameraRay: "RwLine" = None
                RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, cameraRay, ScreenPos)

                RwRayDir: "RwV3d" = None
                RwV3dSubMacro(RwRayDir, cameraRay.end, cameraRay.start)
                RwV3dNormalize(RwRayDir, RwRayDir)

                # Pick map objects
                Intersection: "RpIntersection" = None
                Intersection.t.line = cameraRay
                Intersection.type = rpINTERSECTLINE

                # Line 2 Sphere
                CollisionParam: "sCOLLISION_PARAM" = None
                RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, Intersection, WorldIntersectionSpawnCB, CollisionParam)
                if CollisionParam._pNtlPLEntity:
                    # one click multi selecting
                    pSpawn = m_pSpawnContainer.GetSpawn(CollisionParam._pNtlPLEntity, pMgr)
                    if GetSpawnCaptured(pSpawn):
                        PopSpawnCaptured(pSpawn)
                    else:
                        PushSpawnSelected(pSpawn)
            elif dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE) and not dKEY(DIK_LCONTROL):
                # first time selector create
                # 				if(!m_pBrushMultiSelector)
                # 				{
                # 					PopAllSpawnCaptured();
                #
                # 					if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
                # 					{
                # 						m_pBrushMultiSelector = NTL_NEW CNtlWorldBrush;
                #
                # 						CNtlWorldBrushController *pController = new CNtlWB_Rectangle<CNtlWorldFieldManager>(eNBT_RECTANGLE, pMgr, &CNtlWorldFieldManager::GetWorldSectorHeight);
                # 						m_pBrushMultiSelector->SetController(pController);
                #
                # 						CNtlWB_Rectangle<CNtlWorldFieldManager>* pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushMultiSelector->GetController());
                # 						pCurBrush->SetPosS(dGET_COLLISION_INFO()->RayIntersectionPt4Terrain);
                # 					}
                # 					else if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
                # 					{
                # 						m_pBrushMultiSelector = NTL_NEW CNtlWorldBrush;
                #
                # 						CNtlWorldBrushController *pController = new CNTLWB_Frustum<CNtlWorldFieldManager>(eNBT_FRUSTUM, pMgr);
                # 						m_pBrushMultiSelector->SetController(pController);
                #
                # 						RwV2d vPos;
                # 						vPos.x = static_cast<RwReal>(dGET_MOUSE()->GetCusPos().x);
                # 						vPos.y = static_cast<RwReal>(dGET_MOUSE()->GetCusPos().y);
                # 						CNTLWB_Frustum<CNtlWorldFieldManager>* pCurBrush = reinterpret_cast<CNTLWB_Frustum<CNtlWorldFieldManager>*>(m_pBrushMultiSelector->GetController());
                # 						pCurBrush->SetPosS(vPos);
                # 					}
                # 				}
                #
                # 				if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
                # 				{
                # 					CNtlWB_Rectangle<CNtlWorldFieldManager>* pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushMultiSelector->GetController());
                # 					pCurBrush->SetPosE(dGET_COLLISION_INFO()->RayIntersectionPt4Terrain);
                #
                # 					// loop current loaded spawns & check they are being inside rectangle
                # 					for(RwUInt32 i = 0; i < m_vecSpawnLoad.size(); ++i)
                # 					{
                # 						if(GetSpawnCapture(m_vecSpawnLoad[i]->m_T))
                # 						{
                # 							if(!GetSpawnCaptured(m_vecSpawnLoad[i]))
                # 							{
                # 								m_vecSpawnLoad[i]->SetNestArrow(eSAT_NEST_SELECT);
                # 								m_vecSpawnSelect.push_back(m_vecSpawnLoad[i]);
                # 							}
                # 						}
                # 						else
                # 						{
                # 							if(GetSpawnCaptured(m_vecSpawnLoad[i]))
                # 							{
                # 								PopSpawnCaptured(m_vecSpawnLoad[i]);
                # 							}
                # 						}
                # 					}
                # 				}
                # 				else if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
                # 				{
                # 					RwV2d vPos;
                # 					vPos.x = static_cast<RwReal>(dGET_MOUSE()->GetCusPos().x);
                # 					vPos.y = static_cast<RwReal>(dGET_MOUSE()->GetCusPos().y);
                # 					CNTLWB_Frustum<CNtlWorldFieldManager>* pCurBrush = reinterpret_cast<CNTLWB_Frustum<CNtlWorldFieldManager>*>(m_pBrushMultiSelector->GetController());
                # 					pCurBrush->SetPosE(vPos);
                #
                # 					pCurBrush->CalcFrustumData();
                # 					for(RwUInt32 i = 0; i < m_vecSpawnLoad.size(); ++i)
                # 					{
                # 						if(pCurBrush->FrustumTest(m_vecSpawnLoad[i]->m_T))
                # 						{
                # 							if(!GetSpawnCaptured(m_vecSpawnLoad[i]))
                # 							{
                # 								m_vecSpawnLoad[i]->SetNestArrow(eSAT_NEST_SELECT);
                # 								m_vecSpawnSelect.push_back(m_vecSpawnLoad[i]);
                # 							}
                # 						}
                # 						else
                # 						{
                # 							if(GetSpawnCaptured(m_vecSpawnLoad[i]))
                # 							{
                # 								PopSpawnCaptured(m_vecSpawnLoad[i]);
                # 							}
                # 						}
                # 					}
                # 				}

                if not m_pBrushMultiSelector:
                    PopAllSpawnCaptured()

                    m_pBrushMultiSelector = NTL_NEW CNtlWorldBrush

                    pController = CNtlWB_Rectangle<CNtlWorldFieldManager>(eNBT_RECTANGLE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
                    m_pBrushMultiSelector.SetController(pController)

                    pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushMultiSelector.GetController())
                    pCurBrush.SetPosS(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)
                if not m_pBrushMultiSelectorFrustum:
                    PopAllSpawnCaptured()

                    m_pBrushMultiSelectorFrustum = NTL_NEW CNtlWorldBrush

                    pController = CNTLWB_Frustum<CNtlWorldFieldManager>(eNBT_FRUSTUM, pMgr)
                    m_pBrushMultiSelectorFrustum.SetController(pController)

                    vPos: "RwV2d" = None
                    vPos.x = RwReal(dGET_MOUSE().GetCusPos().x)
                    vPos.y = RwReal(dGET_MOUSE().GetCusPos().y)
                    pCurBrush = reinterpret_cast<CNTLWB_Frustum<CNtlWorldFieldManager>*>(m_pBrushMultiSelectorFrustum.GetController())
                    pCurBrush.SetPosS(vPos)

                # set end point
                if GetSceneManager().GetActiveWorldType() == AW_RWWORLD or CNtlPLWorldState.GetActiveMiniIndoor():
                    vPos: "RwV2d" = None
                    vPos.x = RwReal(dGET_MOUSE().GetCusPos().x)
                    vPos.y = RwReal(dGET_MOUSE().GetCusPos().y)
                    pCurBrush = reinterpret_cast<CNTLWB_Frustum<CNtlWorldFieldManager>*>(m_pBrushMultiSelectorFrustum.GetController())
                    pCurBrush.SetPosE(vPos)

                    pCurBrush.CalcFrustumData()
                    for i in range(0, m_vecSpawnLoad.size()):
                        if pCurBrush.FrustumTest(m_vecSpawnLoad[i].m_T):
                            if not GetSpawnCaptured(m_vecSpawnLoad[i]):
                                m_vecSpawnLoad[i].SetNestArrow(eSAT_NEST_SELECT)
                                m_vecSpawnSelect.push_back(m_vecSpawnLoad[i])
                        else:
                            if GetSpawnCaptured(m_vecSpawnLoad[i]):
                                PopSpawnCaptured(m_vecSpawnLoad[i])
                elif GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
                    pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushMultiSelector.GetController())
                    pCurBrush.SetPosE(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

                    # loop current loaded spawns & check they are being inside rectangle
                    for i in range(0, m_vecSpawnLoad.size()):
                        if GetSpawnCapture(m_vecSpawnLoad[i].m_T):
                            if not GetSpawnCaptured(m_vecSpawnLoad[i]):
                                m_vecSpawnLoad[i].SetNestArrow(eSAT_NEST_SELECT)
                                m_vecSpawnSelect.push_back(m_vecSpawnLoad[i])
                        else:
                            if GetSpawnCaptured(m_vecSpawnLoad[i]):
                                PopSpawnCaptured(m_vecSpawnLoad[i])
        break

        # placing mode; can place one or more objects at the same time
        case eSEM_PLACE:
            if dOKEY(DIK_SPACE):
                if dGET_BRUSH_ENTITY():
                    GetSceneManager().DeleteEntity(dGET_BRUSH_ENTITY())
                    dGET_BRUSH_ENTITY() = None
                    dGET_SPAWN_MODE() = eSEM_IDLE
                    return

            if dGET_MOUSE().GetLBOnce():
                CreateEntity()

            # object moving with picking variation
            dGET_BRUSH_ENTITY().SetPosition(GetSpawnIntersectionPos())
        break

        # editing mode; for one or more objects
        case eSEM_EDIT:
            LControlPush = False

            if LControlPush:
                if not dKEY(DIK_LCONTROL):
                    for i in range(0, m_vecSpawnSelect.size()):
                        if not m_vecSpawnSelect[i].GetSpawnParty():
                            m_vecSpawnSelect[i].RefreshNestMembers(pMgr)

                    LControlPush = False

            # wanna stop editing mode
            if dGET_MOUSE().GetLBUp():
                dGET_SPAWN_MODE() = eSEM_IDLE

                for i in range(0, m_vecSpawnSelect.size()):
                    if not m_vecSpawnSelect[i].GetSpawnParty():
                        m_vecSpawnSelect[i].RefreshNestMembers(pMgr)

                LControlPush = False

                LControlPush = False

                return

            if dKEY(DIK_LSHIFT) and not dKEY(DIK_X) and dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
                MoveSpawn()

            if dKEY(DIK_LSHIFT) and dKEY(DIK_X) and dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
                RotateSpawn()

            DistY = dGET_MOUSE().GetYMovementWithRate(10.0)
            WheelMoveDist = RwInt32(dGET_MOUSE().GetWheelMovement())
            if /*m_vecSpawnSelect.size() == 1 and */dKEY(DIK_LCONTROL):
                for i in range(0, m_vecSpawnSelect.size()):
                    if WheelMoveDist:
                        #if(!m_vecSpawnSelect[i]->GetSpawnParty())
                        if True:  # scoped block (python does not have those, so here is an if)
                            if WheelMoveDist > 0:
                                m_vecSpawnSelect[i].GetNestRange() += 1
                            else:
                                m_vecSpawnSelect[i].GetNestRange() -= 1

                            CLAMP(m_vecSpawnSelect[i].GetNestRange(), 1, dGET_WORLD_PARAM().WorldSectorSize)
                    elif DistY:
                        #if(!m_vecSpawnSelect[i]->GetSpawnParty())
                        if True:  # scoped block (python does not have those, so here is an if)
                            if DistY >= 0.0:
                                m_vecSpawnSelect[i].GetNestRange() += 2
                            else:
                                m_vecSpawnSelect[i].GetNestRange() -= 2

                            CLAMP(m_vecSpawnSelect[i].GetNestRange(), 1, dGET_WORLD_PARAM().WorldSectorSize)
                    m_vecSpawnSelect[i].RefreshNameBox()
                LControlPush = True
            if dKEY(DIK_PGUP) and dKEY(DIK_LCONTROL):
                iRenge = -1
                for i in range(0, m_vecSpawnSelect.size()):
                    if iRenge == -1:
                        iRenge = m_vecSpawnSelect[i].GetNestRange()
                    elif m_vecSpawnSelect[i].GetNestRange() > iRenge:
                        iRenge = m_vecSpawnSelect[i].GetNestRange()
                for i in range(0, m_vecSpawnSelect.size()):
                    m_vecSpawnSelect[i].GetNestRange() = iRenge
                    m_vecSpawnSelect[i].RefreshNameBox()
                LControlPush = True
            if dKEY(DIK_PGDN) and dKEY(DIK_LCONTROL):
                iRenge = -1
                for i in range(0, m_vecSpawnSelect.size()):
                    if iRenge == -1:
                        iRenge = m_vecSpawnSelect[i].GetNestRange()
                    elif m_vecSpawnSelect[i].GetNestRange() < iRenge:
                        iRenge = m_vecSpawnSelect[i].GetNestRange()
                for i in range(0, m_vecSpawnSelect.size()):
                    m_vecSpawnSelect[i].GetNestRange() = iRenge
                    m_vecSpawnSelect[i].RefreshNameBox()
                LControlPush = True
        break

    # Update the first spawn obj.
    if m_vecSpawnSelect.size() >= 1:
        pNtlPLChr = CNtlPLCharacter(m_vecSpawnSelect[0].GetNtlPLEntity())
        Pos = pNtlPLChr.GetPosition()
        Rot = pNtlPLChr.GetAngleY()
        Macro = m_vecSpawnSelect[0].GetSpawnMacro()
        Front: "RwV3d" = None
        Matrix: "RwMatrix" = None

        RwMatrixRotate(Matrix, CNtlPLGlobal.m_vYAxisV3, Rot, rwCOMBINEREPLACE)
        RwV3dTransformVector(Front, CNtlPLGlobal.m_vZAxisV3, Matrix)
        RwV3dNormalize(Front, Front)

        dGETFRM().m_pSpawnPalette.m_pPaletteSpawnBase.Refresh(Pos, Front, Macro, m_vecSpawnSelect[0])

def NestUIDrawAllAtomicCB2(self, _pAtomic, _pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(_pAtomic))
    pSpawnManager = CSpawnManager(_pData)

    if pPLEntity.GetClassType() != PLENTITY_CHARACTER:
        pSpawnManager.m_sIsClumpNest._pNtlPLEntity = None

        return _pAtomic

    if pPLEntity.GetFlags() & NTL_PLEFLAG_NEST_MEMBER:
        pSpawnManager.m_sIsClumpNest._pNtlPLEntity = None

        return _pAtomic

    pSpawnManager.m_sIsClumpNest._pNtlPLEntity = pPLEntity

    pMgr = dGETMGR()
    pSpawn = None
    NestRange: "RwInt32" = None
    NestPos: "RwV3d" = None
    Color: "RwUInt32" = None

    if pSpawnManager.m_sIsClumpNest._pNtlPLEntity and pSpawnManager.m_sIsClumpNest._pNtlPLEntity != dGET_BRUSH_ENTITY():
        pSpawn = pSpawnManager.GetSpawnContainer().GetSpawn(pSpawnManager.m_sIsClumpNest._pNtlPLEntity, pMgr)
        NestPos = CNtlPLCharacter(pSpawnManager.m_sIsClumpNest._pNtlPLEntity).GetPosition()
        NestRange = RwInt32(pSpawn.GetSpawnMacro().m_WanderRange)
        Color = 0xFF0000FF

        for i in range(0, pSpawnManager.m_vecSpawnSelect.size()):
            if pSpawnManager.m_vecSpawnSelect.at(i) == pSpawn:
                NestRange = pSpawn.GetNestRange()
                Color = 0xFFFFFFFF
                break

        if pSpawnManager.IsVisibleCircle():
            pSpawnManager.RenderNestCircle(NestPos, NestRange, Color/*((pSpawn.m_MdlGUID * 10) | 0xFF000000)*/)

        if pSpawnManager.IsVisibleCircleScan() and pSpawn.GetSpawnType() == eSPAWN_MOB:
            pMobTbl = CMobTable(API_GetTableContainer().GetMobTable())
            pNpcTbl = CNPCTable(API_GetTableContainer().GetNpcTable())
            pTlbData = pMobTbl.FindData(pSpawn.m_MdlGUID)
            if pTlbData:
                Color = 0xFFFF0000
                NestRange = pTlbData.wScan_Range
                pSpawnManager.RenderNestCircle(NestPos, NestRange, Color/*((pSpawn.m_MdlGUID * 10) | 0xFF000000)*/)

    return _pAtomic

def NestUIDrawAllAtomicCB(self, _pAtomic, _pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(_pAtomic))
    pSpawnManager = CSpawnManager(_pData)

    if pPLEntity.GetClassType() != PLENTITY_CHARACTER:
        pSpawnManager.m_sIsClumpNest._pNtlPLEntity = None

        return _pAtomic

    if pPLEntity.GetFlags() & NTL_PLEFLAG_NEST_MEMBER:
        pSpawnManager.m_sIsClumpNest._pNtlPLEntity = None

        return _pAtomic

    #
    # 메인 캐릭터 포인터를 얻고 싶을때
    # CNtlSobAvatar *pSobAvatar = GetNtlSLGlobal()->GetSobAvatar()
    # CNtlSobProxy *pSobProxy = *pSobAvatar->GetSobProxy();
    # CNtlPLCharacter *pCharacter = (CNtlPLCharacter *)pSobProxy->GetPLMainEntity();

    pSpawnManager.m_sIsClumpNest._pNtlPLEntity = pPLEntity

    return _pAtomic

def NestUIDrawAllClumpCB(self, _pClump, _pData) -> "RpClump":
    pMgr = dGETMGR()
    pSpawnManager = CSpawnManager(_pData)

    RpClumpForAllAtomics(_pClump, NestUIDrawAllAtomicCB, _pData)

    pSpawn = None
    NestRange: "RwInt32" = None
    NestPos: "RwV3d" = None

    if pSpawnManager.m_sIsClumpNest._pNtlPLEntity and pSpawnManager.m_sIsClumpNest._pNtlPLEntity != dGET_BRUSH_ENTITY():
        pSpawn = pSpawnManager.GetSpawnContainer().GetSpawn(pSpawnManager.m_sIsClumpNest._pNtlPLEntity, pMgr)
        NestPos = CNtlPLCharacter(pSpawnManager.m_sIsClumpNest._pNtlPLEntity).GetPosition()
        NestRange = pSpawn.GetNestRange()
        pSpawnManager.RenderNestCircle(NestPos, NestRange)

    return _pClump

def GetSpawnCnt(self, _FieldIdx) -> "RwInt32":
    return m_pSpawnContainer.GetSpawnCnt(_FieldIdx)

def Save(self) -> "VOID":
    # Save dialog
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(False, "Save SPAWN files", "*.spn", OFN_HIDEREADONLY, "SPAWN Files (*.spn)|*.spn||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Spawn"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    # Create file and ready 2 save
    FileTitle = FileDlg.GetFileTitle().GetBuffer(0)
    FileExt = ".spn"

    FileTitle = FileTitle + FileExt

    strReq = "Save FileName : "
    strReq += FileTitle
    if AfxMessageBox(strReq.c_str(), MB_YESNO) == IDNO:
        .SetCurrentDirectory(dirBackup)
        return

    SaveIntoFile(FileTitle.c_str())
    .SetCurrentDirectory(dirBackup)

def SaveIntoFile(self, pFilemame) -> "VOID":
    pFile = None
    if .fopen_s(pFile, pFilemame, "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << pFilemame << ")")
        AfxMessageBox("Save Failed")
        return

    # Macro
    #CSpawnMacroManager::Save(pFile);

    # Spawn type
    fwrite(m_CurSpawnType, len(RwInt32), 1, pFile)

    # Spawn container
    m_pSpawnContainer.Save(pFile)

    .fclose(pFile)

def Load(self) -> "VOID":
    if AfxMessageBox("Current spawns will be ignored. Would you like to go on?", MB_YESNO) == IDNO:
        return

    pMgr = dGETMGR()

    # Load dialog
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "Load SPAWN files", "*.spn", OFN_HIDEREADONLY, "SPAWN Files (*.spn)|*.spn||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Spawn"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    # Load file and ready 2 load
    FileTitle = FileDlg.GetFileTitle().GetBuffer(0)
    FileExt = ".spn"

    FileTitle = FileTitle + FileExt

    LoadFromFile(FileTitle.c_str())
    .SetCurrentDirectory(dirBackup)

    # Refresh current fields
    Msg: "RWS.CMsg" = None
    HandleEvents(Msg)

    DestroyEntitiesAtCurFields()
    CreateEntitiesAtCurFields()

def LoadFromFile(self, pFilemame) -> "VOID":
    pFile = None

    if .fopen_s(pFile, pFilemame, "rb") != 0:
        DBO_TRACE(False, "file open failed. (" << pFilemame << ")")
        return

    Create(m_CurSpawnType)

    # Spawn type
    CurSpawnType: "RwInt32" = None
    fread(CurSpawnType, len(RwInt32), 1, pFile)

    if CurSpawnType != RwInt32(m_CurSpawnType):
        AfxMessageBox("The file was used for different spawn type.", MB_OK)
        return

    # Spawn container
    m_pSpawnContainer.Load(pFile, m_CurSpawnType, dGETMGR())

    # Refresh current fields
    # 	RWS::CMsg Msg;
    # 	HandleEvents(Msg);
    #
    # 	DestroyEntitiesAtCurFields();
    # 	CreateEntitiesAtCurFields();

    .fclose(pFile)

def SetGroupIdx4SpawnSelected(self, _GroupIdx) -> "VOID":
    for i in range(0, m_vecSpawnSelect.size()):
        m_vecSpawnSelect[i].SetGroupIdx(_GroupIdx)

def SetPlayScriptIdx4SpawnSelected(self, _PlayScriptIdx) -> "VOID":
    for i in range(0, m_vecSpawnSelect.size()):
        m_vecSpawnSelect[i].SetPlayScriptIdx(_PlayScriptIdx)

def SetPlayScriptSceneIdx4SpawnSelected(self, _PlayScriptSceneIdx) -> "VOID":
    for i in range(0, m_vecSpawnSelect.size()):
        m_vecSpawnSelect[i].SetPlayScriptSceneIdx(_PlayScriptSceneIdx)

def SetAIScriptIdx4SpawnSelected(self, _AIScriptIdx) -> "VOID":
    for i in range(0, m_vecSpawnSelect.size()):
        m_vecSpawnSelect[i].SetAIScriptIdx(_AIScriptIdx)

def SetAIScriptSceneIdx4SpawnSelected(self, _AIScriptSceneIdx) -> "VOID":
    for i in range(0, m_vecSpawnSelect.size()):
        m_vecSpawnSelect[i].SetAIScriptSceneIdx(_AIScriptSceneIdx)

def Export(self) -> "VOID":
    if AfxMessageBox("Would you like to create a spawn table?", MB_YESNO) == IDNO:
        return

    pMgr = dGETMGR()

    # Export dialog
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(False, "Export SPAWN table", "*.xml", OFN_HIDEREADONLY, "SPAWN table (*.xml)|*.xml||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Spawn"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    pFile = None
    FileTitle = FileDlg.GetFileTitle().GetBuffer(0)
    FileExt = ".xml"

    FileTitle = FileTitle + FileExt

    SpawnXML: "CSpawnXML" = None
    SpawnXML.CreateSpawnTbl(FileTitle, self)
    SpawnXML.DestroySpawnTbl()

    dGETFRM().m_pSpawnPalette.Refresh()

    .SetCurrentDirectory(dirBackup)

def CreateSpawnNode(self, pSpawn, _pMgr, _CurTblIdx) -> "VOID":
    USES_CONVERSION

    pTable_Data_KOR = None
    pFieldElem = [None] * 24  # was IXMLDOMElement[24]
    pFieldText = [None] * 24  # was IXMLDOMText[24]

    m_pXMLDocument.createElement(L"Table_Data_KOR", pTable_Data_KOR)

    Name = [0,]
    for i in range(0, 24):
        swprintf_s(Name, L"F%d", (i + 1))
        m_pXMLDocument.createElement(Name, pFieldElem[i])

    TblIdx = 0
    Tmp = [0,]

    # 1 : Tblidx
    sprintf_s(Tmp, 128, "%d", _CurTblIdx)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[0])

    # 2 : Spawn_Loc_X
    sprintf_s(Tmp, 128, "%.2f", pSpawn.m_T.x)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[1])

    # 3 : Spawn_Loc_Y
    sprintf_s(Tmp, 128, "%.2f", pSpawn.m_T.y)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[2])

    # 4 : Spawn_Loc_Z
    sprintf_s(Tmp, 128, "%.2f", pSpawn.m_T.z)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[3])

    # 5 : Mob_Tblidx
    sprintf_s(Tmp, 128, "%d", pSpawn.m_MdlGUID)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[4])

    # 6 : Spawn_Loc_Range
    sprintf_s(Tmp, 128, "%d", pSpawn.GetNestRange())
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[5])

    # 7 : Spawn_Quantity
    sprintf_s(Tmp, 128, "%d", pSpawn.GetNestMemberCnt())
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[6])

    # 8 : Spawn_Cool_Time
    sprintf_s(Tmp, 128, "%d", pSpawn.GetSpawnMacro().m_CoolTime)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[7])

    # 9 : Spawn_Move_Type
    sprintf_s(Tmp, 128, "%d", pSpawn.GetSpawnMacro().m_MoveType)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[8])

    Rot = pSpawn.m_R.y
    Front: "RwV3d" = None
    YRotMatrix: "RwMatrix" = None

    RwMatrixRotate(YRotMatrix, CNtlPLGlobal.m_vYAxisV3, Rot, rwCOMBINEREPLACE)
    RwV3dTransformVector(Front, CNtlPLGlobal.m_vZAxisV3, YRotMatrix)
    RwV3dNormalize(Front, Front)

    # 10 : Spawn_Dir_X
    sprintf_s(Tmp, 128, "%.2f", Front.x)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[9])

    # 11 : Spawn_Dir_Z
    sprintf_s(Tmp, 128, "%.2f", Front.z)
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[10])

    # 12 : Wander_Range
    sprintf_s(Tmp, 128, "%d", RwInt32(pSpawn.GetSpawnMacro().m_WanderRange))
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[11])

    # 13 : Move_Range
    sprintf_s(Tmp, 128, "%d", RwInt32(pSpawn.GetSpawnMacro().m_MoveRange))
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[12])

    # 14 : Move_Delay_Time
    sprintf_s(Tmp, 128, "%d", RwInt32(pSpawn.GetSpawnMacro().m_DelayTime))
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[13])

    # 15 : Path_Table_Index
    if pSpawn.GetPathIndex() == -999:
        m_pXMLDocument.createTextNode(L"@", pFieldText[14])
    else:
        sprintf_s(Tmp, 128, "%d", pSpawn.GetPathIndex())
        m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[14])

    pSpawnParty = pSpawn.GetSpawnParty()

    if pSpawnParty and pSpawnParty.GetLeader():
        vLeaderPos = pSpawnParty.GetLeader().m_T

        vFollowDist: "RwV3d" = None
        vFollowDist.x = RwReal(fabs(vLeaderPos.x - pSpawn.m_T.x))
        vFollowDist.y = 0.0
        vFollowDist.z = RwReal(fabs(vLeaderPos.z - pSpawn.m_T.z))
        pSpawn.SetFollowDist(vFollowDist)

        # 16 : Follow_Distance_Loc_X
        sprintf_s(Tmp, 128, "%.2f", pSpawn.GetFollowDist().x)
        m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[15])

        # 17 : Follow_Distance_Loc_Z
        sprintf_s(Tmp, 128, "%.2f", pSpawn.GetFollowDist().z)
        m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[16])
    else:
        # 16 : Follow_Distance_Loc_X
        m_pXMLDocument.createTextNode(L"@", pFieldText[15])

        # 17 : Follow_Distance_Loc_Z
        m_pXMLDocument.createTextNode(L"@", pFieldText[16])

    # 18 : Party_Index
    if pSpawnParty:
        sprintf_s(Tmp, 128, "%d", pSpawnParty.GetPartyIdx())
    else:
        sprintf_s(Tmp, 128, "@")
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[17])

    # 19 : Party_Leader_Able
    if pSpawnParty and pSpawn == pSpawnParty.GetLeader():
        sprintf_s(Tmp, 128, "1")
    else:
        sprintf_s(Tmp, 128, "0")
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[18])

    # 20 : Spawn_Group
    if not pSpawn.GetGroupIdx():
        sprintf_s(Tmp, 128, "@")
    else:
        sprintf_s(Tmp, 128, "%u", pSpawn.GetGroupIdx())
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[19])

    # 21 : PlayScript_Number
    if not pSpawn.GetPlayScriptIdx():
        sprintf_s(Tmp, 128, "@")
    else:
        sprintf_s(Tmp, 128, "%u", pSpawn.GetPlayScriptIdx())
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[20])

    # 22 : PlayScript_Scene_Number
    if not pSpawn.GetPlayScriptSceneIdx():
        sprintf_s(Tmp, 128, "@")
    else:
        sprintf_s(Tmp, 128, "%u", pSpawn.GetPlayScriptSceneIdx())
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[21])

    # 21 : AIScript_Number
    if not pSpawn.GetAIScriptIdx():
        sprintf_s(Tmp, 128, "@")
    else:
        sprintf_s(Tmp, 128, "%u", pSpawn.GetAIScriptIdx())
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[22])

    # 22 : AIScript_Scene_Number
    if not pSpawn.GetAIScriptSceneIdx():
        sprintf_s(Tmp, 128, "@")
    else:
        sprintf_s(Tmp, 128, "%u", pSpawn.GetAIScriptSceneIdx())
    m_pXMLDocument.createTextNode(A2W(Tmp), pFieldText[23])

    for i in range(0, 24):
        pFieldElem[i].appendChild(pFieldText[i], None)
        pTable_Data_KOR.appendChild(pFieldElem[i], None)

    m_pRootElem.appendChild(pTable_Data_KOR, None)

def CreateSpawnTbl(self, _PathName, _pMgr) -> "VOID":
    Create()

    pPI = None

    m_pXMLDocument.createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)
    m_pXMLDocument.appendChild(pPI, None)

    m_pXMLDocument.createElement(L"dataroot", m_pRootElem)
    m_pRootElem.setAttribute(L"xmlns:od", (_variant_t)"urn:schemas-microsoft-com:officedata")
    m_pRootElem.setAttribute(L"generated", (_variant_t)"2006-12-29T14:55:12")
    m_pXMLDocument.appendChild(m_pRootElem, None)

    pTable_Data_KOR = None
    pFieldElem = [None] * 24  # was IXMLDOMElement[24]
    pFieldText = [None] * 24  # was IXMLDOMText[24]

    # Dummy Node
    m_pXMLDocument.createElement(L"Table_Data_KOR", pTable_Data_KOR)

    Name = [0,]
    for i in range(0, 24):
        swprintf_s(Name, L"F%d", (i + 1))
        m_pXMLDocument.createElement(Name, pFieldElem[i])

    m_pXMLDocument.createTextNode(L"Tblidx", pFieldText[0])
    m_pXMLDocument.createTextNode(L"Spawn_Loc_X", pFieldText[1])
    m_pXMLDocument.createTextNode(L"Spawn_Loc_Y", pFieldText[2])
    m_pXMLDocument.createTextNode(L"Spawn_Loc_Z", pFieldText[3])
    m_pXMLDocument.createTextNode(L"Mob_Tblidx", pFieldText[4])
    m_pXMLDocument.createTextNode(L"Spawn_Loc_Range", pFieldText[5])
    m_pXMLDocument.createTextNode(L"Spawn_Quantity", pFieldText[6])
    m_pXMLDocument.createTextNode(L"Spawn_Cool_Time", pFieldText[7])
    m_pXMLDocument.createTextNode(L"Spawn_Move_Type", pFieldText[8])
    m_pXMLDocument.createTextNode(L"Spawn_Dir_X", pFieldText[9])
    m_pXMLDocument.createTextNode(L"Spawn_Dir_Z", pFieldText[10])
    m_pXMLDocument.createTextNode(L"Wander_Range", pFieldText[11])
    m_pXMLDocument.createTextNode(L"Move_Range", pFieldText[12])
    m_pXMLDocument.createTextNode(L"Move_Delay_Time", pFieldText[13])
    m_pXMLDocument.createTextNode(L"Path_Table_Index", pFieldText[14])
    m_pXMLDocument.createTextNode(L"Follow_Distance_Loc_X", pFieldText[15])
    m_pXMLDocument.createTextNode(L"Follow_Distance_Loc_Z", pFieldText[16])
    m_pXMLDocument.createTextNode(L"Party_Index", pFieldText[17])
    m_pXMLDocument.createTextNode(L"Party_Leader_Able", pFieldText[18])
    m_pXMLDocument.createTextNode(L"Spawn_Group", pFieldText[19])
    m_pXMLDocument.createTextNode(L"PlayScript_Number", pFieldText[20])
    m_pXMLDocument.createTextNode(L"PlayScript_Scene_Number", pFieldText[21])
    m_pXMLDocument.createTextNode(L"AIScript_Number", pFieldText[22])
    m_pXMLDocument.createTextNode(L"AIScript_Scene_Number", pFieldText[23])

    for i in range(0, 24):
        pFieldElem[i].appendChild(pFieldText[i], None)
        pTable_Data_KOR.appendChild(pFieldElem[i], None)

    m_pRootElem.appendChild(pTable_Data_KOR, None)

    # Data Node
    CurTblIdx = 0
    CurPartyCntIdx = 0
    TheInst = _pMgr.GetSpawnContainer().SIN_BEGIN()
    while TheInst != _pMgr.GetSpawnContainer().SIN_END():
        vector<CSpawn*>.iterator The = TheInst.second.BEGIN()
        while The != TheInst.second.END():
            CreateSpawnNode(*The, _pMgr, CurTblIdx += 1)
            The += 1

        TheInst += 1

    # Set indent
    pXSL = None
    CoCreateInstance(__uuidof(DOMDocument30), None, CLSCTX_INPROC_SERVER, __uuidof(IXMLDOMDocument), (void**)&pXSL)

    vBool: "VARIANT_BOOL" = None
    pXSL.put_async(VARIANT_FALSE)
    pXSL.load(L"indent.xsl", vBool)

    vObject: "VARIANT" = None
    VariantInit(vObject)
    vObject.vt = VT_DISPATCH
    vObject.pdispVal = m_pXMLDocument

    m_pXMLDocument.transformNodeToObject(pXSL, vObject)

    if pXSL:
        pXSL.Release()
        pXSL = None

    # Save
    if m_pXMLDocument.save(_PathName.c_str()) != S_OK:
        AfxMessageBox("Export Failed")

def DestroySpawnTbl(self) -> "VOID":
    pass  # TODO(snake): port the rest of this


def Render(self) -> "VOID":
    if dGET_CUR_PALETTE() != ePM_SPAWN:
        return

    for i in range(0, m_vecSpawnLoad.size()):
        pSpawn = m_vecSpawnLoad.at(i)
            pEntity = pSpawn.m_pNtlPLEntity

            pMgr = dGETMGR()
            NestRange: "RwInt32" = None
            NestPos: "RwV3d" = None
            Color: "RwUInt32" = None

            if pEntity and pEntity != dGET_BRUSH_ENTITY() and pEntity.IsVisible():
                NestPos = CNtlPLCharacter(pEntity).GetPosition()
                NestRange = RwInt32(pSpawn.GetSpawnMacro().m_WanderRange)
                Color = 0xFF0000FF

                for i in range(0, m_vecSpawnSelect.size()):
                    if m_vecSpawnSelect.at(i) == pSpawn:
                        NestRange = pSpawn.GetNestRange()
                        Color = 0xFFFFFFFF
                        break

                if IsVisibleCircle():
                    RenderNestCircle(NestPos, NestRange, Color/*((pSpawn.m_MdlGUID * 10) | 0xFF000000)*/)

                if IsVisibleCircleScan() and pSpawn.GetSpawnType() == eSPAWN_MOB:
                    pMobTbl = CMobTable(API_GetTableContainer().GetMobTable())
                    pNpcTbl = CNPCTable(API_GetTableContainer().GetNpcTable())
                    pTlbData = pMobTbl.FindData(pSpawn.m_MdlGUID)
                    if pTlbData:
                        Color = 0xFFFF0000
                        NestRange = pTlbData.wScan_Range
                        RenderNestCircle(NestPos, NestRange, Color/*((pSpawn.m_MdlGUID * 10) | 0xFF000000)*/)

    # Multi select rectangle brush
    # 	if(m_pBrushMultiSelector)
    # 	{
    # 		if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
    # 		{
    # 			CNtlWB_Rectangle<CNtlWorldFieldManager>* pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushMultiSelector->GetController());
    # 			pCurBrush->Render();
    # 		}
    # 		else if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    # 		{
    # 			CNTLWB_Frustum<CNtlWorldFieldManager>* pCurBrush = reinterpret_cast<CNTLWB_Frustum<CNtlWorldFieldManager>*>(m_pBrushMultiSelector->GetController());
    # 			pCurBrush->Render();
    # 		}
    # 	}

    if m_pBrushMultiSelectorFrustum and (GetSceneManager().GetActiveWorldType() == AW_RWWORLD or CNtlPLWorldState.GetActiveMiniIndoor()):
        pCurBrush = reinterpret_cast<CNTLWB_Frustum<CNtlWorldFieldManager>*>(m_pBrushMultiSelectorFrustum.GetController())
        pCurBrush.Render()
    elif m_pBrushMultiSelector and GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushMultiSelector.GetController())
        pCurBrush.Render()

    if m_pPathHandler:
        m_pPathHandler.Render()

def RenderText(self, _pCharset, LenWindowWidth, LenWindowHeight) -> "VOID":
    if dGET_CUR_PALETTE() == ePM_SPAWN and dGET_WORLD_PARAM().FlgObjInfoShow:
        Caption = [None] * 50  # was RwChar[50]

        for i in range(0, m_vecSpawnSelect.size()):
            v2dPoint: "RwV3d" = None
            v3dPoint = m_vecSpawnSelect[i].GetNtlPLEntity().GetPosition()

            pMatView = RwCameraGetViewMatrix(CNtlPLGlobal.m_RwCamera)
            RwV3dTransformPoints(v2dPoint, v3dPoint, 1, pMatView)
            v2dPoint.x = (v2dPoint.x / v2dPoint.z) * LenWindowWidth + 10.0
            v2dPoint.y = (v2dPoint.y / v2dPoint.z) * LenWindowHeight

            ClrFont: "RwRGBA" = None
            ClrFont.red = 255
            ClrFont.green = 0
            ClrFont.blue = 0

            GroupIdx = m_vecSpawnSelect[i].GetGroupIdx()
            PlayScriptIdx = m_vecSpawnSelect[i].GetPlayScriptIdx()
            PlayScriptSceneIdx = m_vecSpawnSelect[i].GetPlayScriptSceneIdx()

            if not GroupIdx:
                if PlayScriptIdx and PlayScriptSceneIdx:
                    RtCharsetSetColors(_pCharset, ClrFont, dGETAPP().m_BackgroundColor)
                    RsSprintf(Caption, RWSTRING("DN : %u, %u"), m_vecSpawnSelect[i].GetPlayScriptIdx(), m_vecSpawnSelect[i].GetPlayScriptSceneIdx())
                    RsCharsetPrint(_pCharset, Caption, v2dPoint.x, v2dPoint.y)
            elif GroupIdx:
                if PlayScriptIdx and PlayScriptSceneIdx:
                    RtCharsetSetColors(_pCharset, ClrFont, dGETAPP().m_BackgroundColor)
                    RsSprintf(Caption, RWSTRING("SG : %u, DN : %u, %u"), m_vecSpawnSelect[i].GetGroupIdx(), m_vecSpawnSelect[i].GetPlayScriptIdx(), m_vecSpawnSelect[i].GetPlayScriptSceneIdx())
                    RsCharsetPrint(_pCharset, Caption, v2dPoint.x, v2dPoint.y)
                else:
                    RtCharsetSetColors(_pCharset, ClrFont, dGETAPP().m_BackgroundColor)
                    RsSprintf(Caption, RWSTRING("SG : %u"), m_vecSpawnSelect[i].GetGroupIdx())
                    RsCharsetPrint(_pCharset, Caption, v2dPoint.x, v2dPoint.y)

def RenderNestLookatLine(self, _NestPos, _NestRot, NestScl, Color, _pBrushLine) -> "VOID":
    pMgr = dGETMGR()

    pController = CNtlWB_Line<CNtlWorldFieldManager>(eNBT_LINE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
    _pBrushLine.SetController(pController)

    pCurBrush = reinterpret_cast<CNtlWB_Line<CNtlWorldFieldManager>*>(_pBrushLine.GetController())

    vDst: "RwV3d" = None
    vDst.x = 0.0
    vDst.y = 0.0
    vDst.z = 1.0

    vScl: "RwV3d" = None
    vScl.x = NestScl
    vScl.y = 1.0
    vScl.z = NestScl

    mSRT: "RwMatrix" = None
    RwMatrixSetIdentity(mSRT)
    RwMatrixScale(mSRT, vScl, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(mSRT, YAxis, _NestRot.y, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(mSRT, _NestPos, rwCOMBINEPOSTCONCAT)
    RwV3dTransformPoints(vDst, vDst, 1, mSRT)

    pCurBrush.SetPosS(_NestPos)
    pCurBrush.SetPosE(vDst)
    pCurBrush.RenderEx()

    NTL_DELETE(m_pBrushNestCircle)

def RenderNestCircle(self, Pos, Radius, dwClr) -> "VOID":
    pMgr = dGETMGR()

    if not m_pBrushNestCircle:
        m_pBrushNestCircle = NTL_NEW CNtlWorldBrush

        pController = CNtlWB_Circle<CNtlWorldFieldManager>(eNBT_CIRCLE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
        m_pBrushNestCircle.SetController(pController)

    pCurBrush = reinterpret_cast<CNtlWB_Circle<CNtlWorldFieldManager>*>(m_pBrushNestCircle.GetController())

    Scale: "RwV3d" = None
    Scale.x = 1.0
    Scale.y = 1.0
    Scale.z = 1.0

    pCurBrush.SetColor(dwClr)
    pCurBrush.Render(Pos, RwReal(Radius), Scale, 50)
    pCurBrush.SetColor(0xFFFFFFFF)

def RenderMMProp(self, _MMProp, _FieldIdx) -> "RwBool":
    pMgr = dGETMGR()
    vecNeighborIndices: "vector<RwInt32>" = None

    pMgr.GetNeighborFields(_FieldIdx, vecNeighborIndices)
    vecNeighborIndices.push_back(_FieldIdx)

    # neighbors
    for i in range(0, vecNeighborIndices.size()):
        iFieldIdx = vecNeighborIndices.at(i)
        if iFieldIdx != -1:
            if _MMProp & dMM_PROP_MOB:
                RenderMMPropMob(iFieldIdx)
            if _MMProp & dMM_PROP_NPC:
                RenderMMPropNpc(iFieldIdx)
            if _MMProp & dMM_PROP_TRIGGER:
                RenderMMPropTrigger(iFieldIdx)


        # verify the field index is being in current world
        # 		if(vecNeighborIndices[i] >= 0 && vecNeighborIndices[i] <= (dGET_WORLD_PARAM()->WorldFieldNum * dGET_WORLD_PARAM()->WorldFieldNum - 1))
        # 		{
        # 			CSpawnContainer::SPAWN_INST_NODE_ITER The = m_pSpawnContainer->FindSpawnInst(vecNeighborIndices[i]);
        # 			if(The != m_pSpawnContainer->SIN_END())
        # 			{
        # 				vector<CSpawn*>::iterator TheInc = The->second->BEGIN();
        #
        # 				while(TheInc != The->second->END())
        # 				{
        # 					CSpawn* pSpawn = static_cast<CSpawn*>(*TheInc);
        # 					{
        # 						RwV3d					NestPos		= pSpawn->m_T;
        # 						RwV3d					NestRot		= pSpawn->m_R;
        # 						RwReal					NestScl		= pSpawn->m_S;
        # 						RwInt32					NestRange	= static_cast<RwInt32>(pSpawn->GetSpawnMacro().m_WanderRange);
        # 						RwUInt32				Color		= 0xFF0000FF;
        #
        # 						CMobTable*		pMobTbl = static_cast<CMobTable*>(API_GetTableContainer()->GetMobTable());
        # 						CNPCTable*		pNpcTbl = static_cast<CNPCTable*>(API_GetTableContainer()->GetNpcTable());
        # 						sMOB_TBLDAT*	pTlbData = (sMOB_TBLDAT*)pMobTbl->FindData(pSpawn->m_MdlGUID);
        # 						if(pTlbData)
        # 						{
        # 							RwInt32 CurLvl		= static_cast<RwInt32>(pTlbData->byLevel) % 10;
        # 							RwInt32 LvlArr[10]	= {0xFFFF0000, 0xFF00FF00, 0xFF0000FF, 0xFFFFFFFF, 0xFF000000, 0xFFFF5555, 0xFF55FF55, 0xFF5555FF, 0xAABBCCDD, 0xFF555555};
        #
        # 							Color		= LvlArr[CurLvl];
        # 							NestRange	= pTlbData->byScan_Range;
        # 							RenderNestCircle(NestPos, NestRange, Color/*((pSpawn->m_MdlGUID * 10) | 0xFF000000)*/);
        #
        # 							CNtlWorldBrush* pBrushLine = NTL_NEW CNtlWorldBrush;
        # 							RenderNestLookatLine(NestPos, NestRot, static_cast<RwReal>(NestRange), Color, pBrushLine);
        # 							NTL_DELETE(pBrushLine);
        # 						}
        # 					}
        #
        # 					++TheInc;
        # 				}
        # 			}
        # 		}

    vecNeighborIndices.clear()

    return True

def RenderMMPropMob(self, _FieldIdx) -> "RwBool":
    if m_CurSpawnType != eSPAWN_MOB:
        return False

    The = m_pSpawnContainer.FindSpawnInst(_FieldIdx)
    if The != m_pSpawnContainer.SIN_END():
        vector<CSpawn*>.iterator TheInc = The.second.BEGIN()

        BeginFogState(False)
        BeginLightState(False)

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        while TheInc != The.second.END():
            pSpawn = CSpawn(*TheInc)
                NestPos = pSpawn.m_T
                NestRot = pSpawn.m_R
                NestScl = pSpawn.m_S

                pMobTbl = CMobTable(API_GetTableContainer().GetMobTable())
                pNpcTbl = CNPCTable(API_GetTableContainer().GetNpcTable())
                pTlbData = pMobTbl.FindData(pSpawn.m_MdlGUID)
                if pTlbData:
                    CurLvl = RwInt32(pTlbData.byLevel) % 10
                    LvlArr = [0xFFFF0000, 0xFF00FF00, 0xFF0000FF, 0xFFFFFFFF, 0xFF000000, 0xFFFF5555, 0xFF55FF55, 0xFF5555FF, 0xAABBCCDD, 0xFF555555]

                    Color = LvlArr[CurLvl]
                    NestRange = pTlbData.wScan_Range + RwInt32(pSpawn.GetSpawnMacro().m_WanderRange)
                    RenderNestCircle(NestPos, NestRange, Color)

                    pBrushLine = NTL_NEW CNtlWorldBrush
                    RenderNestLookatLine(NestPos, NestRot, RwReal(NestRange), Color, pBrushLine)
                    NTL_DELETE(pBrushLine)

                    acTemp = [None] * 32  # was RwChar[32]
                    sprintf_s(acTemp, 32, "%d", pSpawn.GetNestMemberCnt())
                    CNtlWEApplication.GetInstance().RenderText(NestPos, acTemp, 256, 256, 255, 255, 255)
            TheInc += 1

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        EndFogState()
        EndLightState()
    return True

def RenderMMPropNpc(self, _FieldIdx) -> "RwBool":
    if m_CurSpawnType != eSPAWN_NPC:
        return False

    The = m_pSpawnContainer.FindSpawnInst(_FieldIdx)
    if The != m_pSpawnContainer.SIN_END():
        vector<CSpawn*>.iterator TheInc = The.second.BEGIN()

        BeginFogState(False)
        BeginLightState(False)

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        while TheInc != The.second.END():
            pSpawn = CSpawn(*TheInc)
                NestPos = pSpawn.m_T
                NestRot = pSpawn.m_R
                NestScl = pSpawn.m_S
                NestRange = RwInt32(pSpawn.GetSpawnMacro().m_WanderRange)

                pMobTbl = CMobTable(API_GetTableContainer().GetMobTable())
                pNpcTbl = CNPCTable(API_GetTableContainer().GetNpcTable())
                pTlbData = pNpcTbl.FindData(pSpawn.m_MdlGUID)
                if pTlbData:
                    Color = 0xFF0000FF
                    rgba: "RwRGBA" = None
                    rgba.alpha = 255
                    rgba.red = 0
                    rgba.green = 255
                    rgba.blue = 0

                    mat: "RwMatrix" = None
                    RwMatrixTranslate(mat, NestPos, rwCOMBINEREPLACE)

                    RenderGeometrySpherePlane(mat, rgba, 3.0)

                    pBrushLine = NTL_NEW CNtlWorldBrush
                    RenderNestLookatLine(NestPos, NestRot, 6.0, Color, pBrushLine)
                    NTL_DELETE(pBrushLine)
            TheInc += 1

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        EndFogState()
        EndLightState()
    return True

def RenderMMPropTrigger(self, _FieldIdx) -> "RwBool":
    pMgr = dGETMGR()

    pFields = CNtlWorldField(pMgr.GetFields())
    pField = &pFields[_FieldIdx]

    vPosS = pField.GetSPos()

    BeginFogState(False)
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    while True:  # was: for(RwInt32 z = (RwInt32)vPosS.z; z < (RwInt32)vPosS.z + dGET_WORLD_PARAM()->WorldFieldSize; z += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwInt32 x = (RwInt32)vPosS.x; x < (RwInt32)vPosS.x + dGET_WORLD_PARAM()->WorldFieldSize; x += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = RwReal(x)
            vPos.z = RwReal(z)

            iSectorIdx = pMgr.GetSectorIdx(vPos)
            if iSectorIdx != -1:
                pSector = &pMgr.m_pSectors[iSectorIdx]
                for i in range(0, pSector.m_vecNtlPLEntityOrnament.size()):
                    pEntity = pSector.m_vecNtlPLEntityOrnament.at(i)
                    if pEntity.GetFlags() & NTL_PLEFLAG_TRIGGER:
                        Color = 0xFF0000FF
                        rgba: "RwRGBA" = None
                        rgba.alpha = 255
                        rgba.red = 255
                        rgba.green = 0
                        rgba.blue = 0

                        vEntityPos = pEntity.GetPosition()
                        vEntityRotate = *pEntity.GetRotate()

                        mat: "RwMatrix" = None
                        RwMatrixTranslate(mat, vEntityPos, rwCOMBINEREPLACE)

                        RenderGeometrySpherePlane(mat, rgba, 3.0)

                        pBrushLine = NTL_NEW CNtlWorldBrush
                        RenderNestLookatLine(vEntityPos, vEntityRotate, 6.0, Color, pBrushLine)
                        NTL_DELETE(pBrushLine)

                        if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_TRIGGER_INFO):
                            acTriggerInfo = [None] * 256  # was RwChar[256]
                            sprintf_s(acTriggerInfo, 256, "%s(%u)", pEntity.GetName(), pEntity.GetSID())
                            CNtlWEApplication.GetInstance().RenderText(vEntityPos, acTriggerInfo, 256, 256, 255, 0, 0)
                            dGETAPP().RenderText(vEntityPos, acTriggerInfo, 255, 0, 0, True)



    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    EndFogState()
    EndLightState()

    return True

def ChangeSpawnModel(self, pSpawn, dwMdlGUID) -> "VOID":
    The = m_pSpawnContainer.STN_BEGIN()

    while The != m_pSpawnContainer.STN_END():
        pSpawnTreeNode = The.second
        for i in range(0, pSpawnTreeNode.m_vecSpawnTreeNode.size()):
            if pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlGUID == dwMdlGUID:
                PLEntityCreateParam: "SPLCharacterCreateParam" = None
                PLEntityCreateParam.pPos = pSpawn.m_T
                PLEntityCreateParam.bPcFlag = False

                pSpawn.DestroyEntity()

                pSpawn.m_MdlGUID = pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlGUID
                pSpawn.m_Name = pSpawnTreeNode.m_vecSpawnTreeNode[i].m_Name
                pSpawn.m_MdlName = pSpawnTreeNode.m_vecSpawnTreeNode[i].m_MdlName

                pSpawn.CreateEntity(dGETMGR())

        The += 1

def ChangeSpawnNestCount(self, pSpawn, iNestCount) -> "VOID":
    if not pSpawn.GetSpawnParty():
        pSpawn.SetNestMembers(iNestCount, dGETMGR())

def ChangeSpawnCoolTime(self, pSpawn, iCoolTime) -> "VOID":
    pSpawn.GetSpawnMacro().m_CoolTime = iCoolTime

def ChangeSpawnMoveType(self, pSpawn, iMoveType) -> "VOID":
    pSpawn.GetSpawnMacro().m_MoveType = iMoveType

def ChangeSpawnWanderRange(self, pSpawn, fWanderRange) -> "VOID":
    pSpawn.GetSpawnMacro().m_WanderRange = fWanderRange

def ChangeSpawnMoveRange(self, pSpawn, fMoveRange) -> "VOID":
    pSpawn.GetSpawnMacro().m_MoveRange = fMoveRange

def ChangeSpawnDelayTime(self, pSpawn, fDelayTime) -> "VOID":
    pSpawn.GetSpawnMacro().m_DelayTime = fDelayTime

def ChangeSpawnPathIndex(self, pSpawn, iPathIndex) -> "VOID":
    pSpawn.SetPathIndex(iPathIndex)

def ChangeSpawnGroupIndex(self, pSpawn, dwGroupIndex) -> "VOID":
    pSpawn.SetGroupIdx(dwGroupIndex)

def ChangeSpawnPlayScriptIndex(self, pSpawn, dwPlayScriptIndex) -> "VOID":
    pSpawn.SetPlayScriptIdx(dwPlayScriptIndex)

def ChangeSpawnPlayScriptSceneIndex(self, pSpawn, dwPlayScriptSceneIndex) -> "VOID":
    pSpawn.SetPlayScriptSceneIdx(dwPlayScriptSceneIndex)

def ChangeSpawnAIScriptIndex(self, pSpawn, dwAIScriptIndex) -> "VOID":
    pSpawn.SetAIScriptIdx(dwAIScriptIndex)

def ChangeSpawnAIScriptSceneIndex(self, pSpawn, dwAIScriptSceneIndex) -> "VOID":
    pSpawn.SetAIScriptSceneIdx(dwAIScriptSceneIndex)

def IsVisibleCircle(self) -> "RwBool":
    return m_bVisibleCircle

def IsVisibleCircleScan(self) -> "RwBool":
    return m_bVisibleCircleScan

def SetVisibleCircle(self, bVisible) -> None:
    m_bVisibleCircle = bVisible

def SetVisibleCircleScan(self, bVisible) -> None:
    m_bVisibleCircleScan = bVisible
