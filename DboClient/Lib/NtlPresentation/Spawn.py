# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/Spawn.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/Spawn.cpp` (809 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from Spawn import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from SpawnParty import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLRandDistribution import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)


def __init__(self):
    m_NestRange = 1
    m_NestSpawnCnt = 1
    m_NestPathIndex = -999
    m_pSpawnParty = None
    m_pNtlPLEntity = None
    m_pNestArrowEntity = None
    m_pSelectedArrowEntity = None
    m_pSpawnParty = None
    m_pPlayerNameEntity = None
    m_MdlGUID = 0xffffffff
    m_VisibleFlag = True

    m_GroupIdx = 0

    m_PlayScriptIdx = 0
    m_PlayScriptSceneIdx = 0

    m_AIScriptIdx = 0
    m_AIScriptSceneIdx = 0

def __del__(self):
    if m_pSpawnParty:
        if not m_pSpawnParty.DeleteSpawn(self):
            NTL_DELETE(m_pSpawnParty)

    if m_pNtlPLEntity:
        GetSceneManager().DeleteEntity(m_pNtlPLEntity)
        m_pNtlPLEntity = None

    for i in range(0, m_vecNtlPLEntity.size()):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntity[i])
        m_vecNtlPLEntity[i] = None
    m_vecNtlPLEntity.clear()

    SetNestArrow(eSAT_NEST_DELETE)

    if m_pPlayerNameEntity:
        GetSceneManager().DeleteEntity(m_pPlayerNameEntity)
        m_pPlayerNameEntity = None

def SetNtlPLEntity(self, _NtlPLEntity) -> "VOID":
    pNtlPLChr = CNtlPLCharacter(_NtlPLEntity)

    m_MdlName = pNtlPLChr.GetName()
    m_S = pNtlPLChr.GetBaseScale()
    m_R.x = 0.0
    m_R.y = pNtlPLChr.GetAngleY()
    m_R.z = 0.0
    m_T = pNtlPLChr.GetPosition()
    m_pNtlPLEntity = CNtlPLEntity(_NtlPLEntity)
    #	m_MdlGUID		=

    SetNestArrow(eSAT_NEST_DEFAULT)

def Compare(self, _pNtlPLEntity) -> "RwBool":
    if m_pNtlPLEntity == _pNtlPLEntity:
        return True

    return False

def SetNestMembers(self, _Cnt, pMgr) -> "VOID":
    CLAMP(_Cnt, 1, 60)

    if _Cnt == m_NestSpawnCnt:
        return

    m_NestSpawnCnt = _Cnt
    RefreshNestMembers(pMgr)

def SetNestArrow(self, _eSpawnArrowType) -> "VOID":
    if _eSpawnArrowType == eSAT_NEST_DEFAULT:
        if m_pSelectedArrowEntity:
            GetSceneManager().DeleteEntity(m_pSelectedArrowEntity)
            m_pSelectedArrowEntity = None

        if m_pNestArrowEntity:
            GetSceneManager().DeleteEntity(m_pNestArrowEntity)
            m_pNestArrowEntity = None

        if m_pNtlPLEntity:
            ArrowPos: "RwV3d" = None
            PLEntityCreateParam: "SPLCharacterCreateParam" = None
            pNtlPLChr = CNtlPLCharacter(m_pNtlPLEntity)

            CNtlMath.MathRwV3dAssign(ArrowPos, m_T.x, m_T.y + pNtlPLChr.GetHeight() + 1.0, m_T.z)
            PLEntityCreateParam.pPos = ArrowPos
            PLEntityCreateParam.bPcFlag = False

            m_pNestArrowEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "SPAWN2_DUMMY", PLEntityCreateParam)
            DBO_ASSERT(m_pNestArrowEntity, "Entity create failed.")

            CNtlPLObject(m_pNestArrowEntity).SetFadeEnable(False)
    elif _eSpawnArrowType == eSAT_NEST_SELECT:
        if m_pSelectedArrowEntity:
            GetSceneManager().DeleteEntity(m_pSelectedArrowEntity)
            m_pSelectedArrowEntity = None

        if m_pNestArrowEntity:
            GetSceneManager().DeleteEntity(m_pNestArrowEntity)
            m_pNestArrowEntity = None

        if m_pNtlPLEntity:
            ArrowPos: "RwV3d" = None
            PLEntityCreateParam: "SPLCharacterCreateParam" = None
            pNtlPLChr = CNtlPLCharacter(m_pNtlPLEntity)

            CNtlMath.MathRwV3dAssign(ArrowPos, m_T.x, m_T.y + pNtlPLChr.GetHeight() + 1.0, m_T.z)
            PLEntityCreateParam.pPos = ArrowPos
            PLEntityCreateParam.bPcFlag = False
            m_pSelectedArrowEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "SPAWN_DUMMY", PLEntityCreateParam)
            DBO_ASSERT(m_pSelectedArrowEntity, "Entity create failed.")

            CNtlPLObject(m_pSelectedArrowEntity).SetFadeEnable(False)
    elif _eSpawnArrowType == eSAT_NEST_DELETE:
        if m_pSelectedArrowEntity:
            GetSceneManager().DeleteEntity(m_pSelectedArrowEntity)
            m_pSelectedArrowEntity = None

        if m_pNestArrowEntity:
            GetSceneManager().DeleteEntity(m_pNestArrowEntity)
            m_pNestArrowEntity = None

def Rotate(self, RotDelta) -> "VOID":
    pNtlPLChr = CNtlPLCharacter(m_pNtlPLEntity)
    pNtlPLChr.SetAngleDelta(RotDelta)

    for i in range(0, m_vecNtlPLEntity.size()):
        pNtlPLChr = CNtlPLCharacter(m_vecNtlPLEntity[i])
        pNtlPLChr.SetAngleDelta(RotDelta)

    m_R.y = pNtlPLChr.GetAngleY()

def Move(self, Pos, pMgr) -> "VOID":
    Delta = m_T - Pos

    m_T = Pos

    m_pNtlPLEntity.SetPosition(Pos)

    if m_pNestArrowEntity:
        m_pNestArrowEntity.SetPosition(Pos)

    if m_pSelectedArrowEntity:
        m_pSelectedArrowEntity.SetPosition(Pos)

    if m_vecNtlPLEntity.size():
        for i in range(0, m_vecNtlPLEntity.size()):
            pNtlPLChr = CNtlPLCharacter(m_vecNtlPLEntity[i])
            Old = pNtlPLChr.GetPosition()
            New = Old - Delta

            New.y = pMgr.GetWorldSectorHeight(New)
            m_vecNtlPLEntity[i].SetPosition(New)

    if m_pSpawnParty:
        m_pSpawnParty.RefreshFollowDist4AllMembers()

    if m_pPlayerNameEntity:
        m_pPlayerNameEntity.SetPosition(Pos)

def CreateEntity(self, pMgr) -> "VOID":
    pChrEntity = None

    SetNestArrow(eSAT_NEST_DEFAULT)

    PLEntityCreateParam: "SPLCharacterCreateParam" = None
    PLEntityCreateParam.pPos = m_T
    PLEntityCreateParam.bPcFlag = False

    pChrEntity = CNtlPLCharacter(GetSceneManager().CreateEntity(PLENTITY_CHARACTER, m_MdlName.c_str(), PLEntityCreateParam))
    DBO_ASSERT(pChrEntity, "Entity create failed.")

    pChrEntity.SetBaseScale(m_S)
    pChrEntity.SetAngleY(m_R.y)
    pChrEntity.SetPosition(m_T)
    SetNtlPLEntity(pChrEntity)

    RefreshNestMembers(pMgr)

    RefreshNameBox()

    if m_pSpawnParty:
        SetPartyColor(m_pSpawnParty.GetColor())

def DestroyEntity(self) -> "VOID":
    m_VisibleFlag = True

    SetNestArrow(eSAT_NEST_DELETE)

    if m_pNtlPLEntity:
        GetSceneManager().DeleteEntity(m_pNtlPLEntity)
        m_pNtlPLEntity = None

        for i in range(0, m_vecNtlPLEntity.size()):
            GetSceneManager().DeleteEntity(m_vecNtlPLEntity[i])
            m_vecNtlPLEntity[i] = None
        m_vecNtlPLEntity.clear()

    if m_pPlayerNameEntity:
        GetSceneManager().DeleteEntity(m_pPlayerNameEntity)
        m_pPlayerNameEntity = None

def RefreshNestMembers(self, pMgr) -> "VOID":
    if not m_pNtlPLEntity:
        return

    # Destroy all nest members
    pChrEntity = None

    for i in range(0, m_vecNtlPLEntity.size()):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntity[i])
        m_vecNtlPLEntity[i] = None
    m_vecNtlPLEntity.clear()

    for i in range(0, m_NestSpawnCnt - 1):
        PLEntityCreateParam: "SPLCharacterCreateParam" = None
        PLEntityCreateParam.pPos = m_T
        PLEntityCreateParam.bPcFlag = False

        pChrEntity = CNtlPLCharacter(GetSceneManager().CreateEntity(PLENTITY_CHARACTER, m_MdlName.c_str(), PLEntityCreateParam))
        DBO_ASSERT(pChrEntity, "Entity create failed.")

        pChrEntity.SetBaseScale(m_S)
        pChrEntity.SetAngleY(m_R.y)

        RwReal XDelta, ZDelta
        CNtlPLRandDistribution.GetRandInCircle(XDelta, ZDelta, m_NestRange)

        RandT = m_T
        RandT.x += XDelta
        RandT.z += ZDelta
        RandT.y = pMgr.GetWorldSectorHeight(RandT)
        pChrEntity.SetPosition(RandT)
        pChrEntity.SetFlags(pChrEntity.GetFlags() | NTL_PLEFLAG_NEST_MEMBER)

        m_vecNtlPLEntity.push_back(CNtlPLEntity(pChrEntity))

    RefreshNameBox()

def CreateParty(self, pSpawnParty) -> "VOID":
    if m_pSpawnParty:
        if not m_pSpawnParty.DeleteSpawn(self):
            NTL_DELETE(m_pSpawnParty)

    m_pSpawnParty = pSpawnParty
    m_pSpawnParty.InsertSpawn(self)

def DestroyParty(self) -> "VOID":
    if m_pSpawnParty:
        if not m_pSpawnParty.DeleteSpawn(self):
            NTL_DELETE(m_pSpawnParty)
            m_pSpawnParty = None

    m_pSpawnParty = None

    RefreshNameBox()

def SetPartyColor(self, RGBA) -> "VOID":
    CNtlPLCharacter(m_pNtlPLEntity).SetColor(RGBA.red, RGBA.green, RGBA.blue)

    for i in range(0, m_vecNtlPLEntity.size()):
        CNtlPLCharacter(m_vecNtlPLEntity[i]).SetColor(RGBA.red, RGBA.green, RGBA.blue)

def SetPartyLeader(self, IsLeader) -> "VOID":
    m_pSpawnParty.SetLeader(self, IsLeader)

def SetPartyFollow(self, IsFollow) -> "VOID":
    m_pSpawnParty.SetFollow(IsFollow)

def SetSpawnName(self, _Name) -> "VOID":
    m_Name = _Name

    RefreshNameBox()

def RefreshNameBox(self) -> "VOID":
    if not m_pNtlPLEntity:
        return

    if m_pPlayerNameEntity:
        GetSceneManager().DeleteEntity(m_pPlayerNameEntity)
        m_pPlayerNameEntity = None

    Text = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    RGBA = [255, 255, 255, 255]

    if m_pSpawnParty:
        if m_pSpawnParty.GetLeader():
            if m_pSpawnParty.GetLeader() == self and m_pSpawnParty.GetFollow():
                RGBA.red = 255
                RGBA.green = 0
                RGBA.blue = 0

                sprintf_s(Text, NTL_MAX_DIR_PATH, "<L>%s<F> - %d", m_Name.c_str(), m_NestRange)
            elif m_pSpawnParty.GetLeader() == self and not m_pSpawnParty.GetFollow():
                RGBA.red = 255
                RGBA.green = 0
                RGBA.blue = 0

                sprintf_s(Text, NTL_MAX_DIR_PATH, "<L>%s - %d", m_Name.c_str(), m_NestRange)
            elif m_pSpawnParty.GetLeader() != self and m_pSpawnParty.GetFollow():
                sprintf_s(Text, NTL_MAX_DIR_PATH, "<P>%s<F> - %d", m_Name.c_str(), m_NestRange)
            elif m_pSpawnParty.GetLeader() != self and not m_pSpawnParty.GetFollow():
                sprintf_s(Text, NTL_MAX_DIR_PATH, "<P>%s - %d", m_Name.c_str(), m_NestRange)
        else:
            sprintf_s(Text, NTL_MAX_DIR_PATH, "<P>%s - %d", m_Name.c_str(), m_NestRange)
    else:
        sprintf_s(Text, NTL_MAX_DIR_PATH, "%s - %d", m_Name.c_str(), m_NestRange)


    wszUnicode = [None] * NTL_MAX_DIR_PATH  # was WCHAR[NTL_MAX_DIR_PATH]
    memset(wszUnicode, 0, len(WCHAR) * (NTL_MAX_DIR_PATH))
    .MultiByteToWideChar(GetACP(), 0, Text, -1, wszUnicode, NTL_MAX_DIR_PATH)

    PLEntityCreateParam: "SPLPlayerNameCreateParam" = None
    PLEntityCreateParam.pName = wszUnicode
    PLEntityCreateParam.Color = RGB(RGBA.red, RGBA.green, RGBA.blue)
    PLEntityCreateParam.fCullDist = 300.0
    PLEntityCreateParam.pGuildName = None
    PLEntityCreateParam.pTitleName = None
    PLEntityCreateParam.ColorTitle = RGB(RGBA.red, RGBA.green, RGBA.blue)
    PLEntityCreateParam.pEmblemFactor = None
    PLEntityCreateParam.ColorGuild = RGB(RGBA.red, RGBA.green, RGBA.blue)

    m_pPlayerNameEntity = CNtlPLPlayerName(GetSceneManager().CreateEntity(PLENTITY_PLAYER_NAME, None, PLEntityCreateParam))
    DBO_ASSERT(m_pPlayerNameEntity, "Entity create failed.")

    vOffset: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vOffset, 0.0, CNtlPLCharacter(m_pNtlPLEntity).GetHeight() + 1.5, 0.0)
    Helper_AttachWorldPos(m_pNtlPLEntity, m_pPlayerNameEntity, vOffset)

def Save(self, _pFile) -> "VOID":
    # GUID
    fwrite(m_MdlGUID, len(DWORD), 1, _pFile)

    # Nest prop.
    fwrite(m_NestRange, len(RwInt32), 1, _pFile)
    fwrite(m_NestSpawnCnt, len(RwInt32), 1, _pFile)
    fwrite(m_NestPathIndex, len(RwInt32), 1, _pFile)

    # Party index.
    PartyIdx = -1
    if m_pSpawnParty:
        PartyIdx = m_pSpawnParty.GetPartyIdx()
    fwrite(PartyIdx, len(RwInt32), 1, _pFile)

    # Party leader
    IsLeader = False
    if m_pSpawnParty:
        if m_pSpawnParty.GetLeader() == self:
            IsLeader = True
    fwrite(IsLeader, len(RwBool), 1, _pFile)

    # Follow distance.
    fwrite(m_FollowDist, len(RwV3d), 1, _pFile)

    # Macro var.
    fwrite(m_SpawnMacro.m_CoolTime, len(RwInt32), 1, _pFile)
    fwrite(m_SpawnMacro.m_MoveType, len(RwInt32), 1, _pFile)
    fwrite(m_SpawnMacro.m_WanderRange, len(RwReal), 1, _pFile)
    fwrite(m_SpawnMacro.m_MoveRange, len(RwReal), 1, _pFile)
    fwrite(m_SpawnMacro.m_DelayTime, len(RwReal), 1, _pFile)

    # model name
    Len = m_MdlName.size()
    fwrite(Len, len(RwInt32), 1, _pFile)
    fwrite(m_MdlName.c_str(), len(RwChar) * Len, 1, _pFile)

    # display name
    Len = m_Name.size()
    fwrite(Len, len(RwInt32), 1, _pFile)
    fwrite(m_Name.c_str(), len(RwChar) * Len, 1, _pFile)

    # S, R, T
    fwrite(m_S, len(RwReal), 1, _pFile)
    fwrite(m_R, len(RwV3d), 1, _pFile)
    fwrite(m_T, len(RwV3d), 1, _pFile)

    # group indices
    fwrite(m_GroupIdx, len(DWORD), 1, _pFile)
    fwrite(m_PlayScriptIdx, len(DWORD), 1, _pFile)
    fwrite(m_PlayScriptSceneIdx, len(DWORD), 1, _pFile)

    # SPAWN FORMAT
    fwrite(m_AIScriptIdx, len(DWORD), 1, _pFile)
    fwrite(m_AIScriptSceneIdx, len(DWORD), 1, _pFile)

def Load(self, _pFile) -> "VOID":
    # GUID
    fread(m_MdlGUID, len(DWORD), 1, _pFile)

    # Nest prop.
    fread(m_NestRange, len(RwInt32), 1, _pFile)
    fread(m_NestSpawnCnt, len(RwInt32), 1, _pFile)
    fread(m_NestPathIndex, len(RwInt32), 1, _pFile)

    # Party index.
    PartyIdx = -1
    fread(PartyIdx, len(RwInt32), 1, _pFile)
    if PartyIdx != -1:
        m_pSpawnParty = CSpawnPartyContainer.GetSpawnParty(PartyIdx)
        m_pSpawnParty.InsertSpawn(self)
    else:
        m_pSpawnParty = None

    # Party leader; watch out for party follow
    IsLeader = False
    IsFollow = False
    fread(IsLeader, len(RwBool), 1, _pFile)
    if m_pSpawnParty:
        IsFollow = m_pSpawnParty.GetFollow()

        if IsLeader:
            m_pSpawnParty.SetLeader(self, IsLeader)

        m_pSpawnParty.SetFollow(IsFollow)

    # Follow distance.
    fread(m_FollowDist, len(RwV3d), 1, _pFile)

    # Macro var.
    fread(m_SpawnMacro.m_CoolTime, len(RwInt32), 1, _pFile)
    fread(m_SpawnMacro.m_MoveType, len(RwInt32), 1, _pFile)
    fread(m_SpawnMacro.m_WanderRange, len(RwReal), 1, _pFile)
    fread(m_SpawnMacro.m_MoveRange, len(RwReal), 1, _pFile)
    fread(m_SpawnMacro.m_DelayTime, len(RwReal), 1, _pFile)

    # temp max string
    TmpMaxString = [0,]

    # model name
    Len = 0
    fread(Len, len(RwInt32), 1, _pFile)
    fread(TmpMaxString, len(RwChar) * Len, 1, _pFile)
    m_MdlName = TmpMaxString

    # display name
    fread(Len, len(RwInt32), 1, _pFile)
    fread(TmpMaxString, len(RwChar) * Len, 1, _pFile)
    m_Name = TmpMaxString

    # S, R, T
    fread(m_S, len(RwReal), 1, _pFile)
    fread(m_R, len(RwV3d), 1, _pFile)
    fread(m_T, len(RwV3d), 1, _pFile)

    # group indices
    fread(m_GroupIdx, len(DWORD), 1, _pFile)
    fread(m_PlayScriptIdx, len(DWORD), 1, _pFile)
    fread(m_PlayScriptSceneIdx, len(DWORD), 1, _pFile)

    # SPAWN FORMAT
    fread(m_AIScriptIdx, len(DWORD), 1, _pFile)
    fread(m_AIScriptSceneIdx, len(DWORD), 1, _pFile)

def Update(self) -> "VOID":
    if not m_pNtlPLEntity or not CNtlPLGlobal.m_RwCamera:
        return

    EPos = m_pNtlPLEntity.GetPosition()
    CPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    Dist = RwV3dLength(&(EPos - CPos))

    if Dist > 300.0:
        SetVisible(False)
    else:
        SetVisible(True)

def SetVisible(self, IsVisble) -> "VOID":
    if m_VisibleFlag == IsVisble:
        return

    m_VisibleFlag = IsVisble

    if m_pNtlPLEntity:
        m_pNtlPLEntity.SetVisible(m_VisibleFlag)

    for i in range(0, m_vecNtlPLEntity.size()):
        m_vecNtlPLEntity[i].SetVisible(m_VisibleFlag)

    if m_pNestArrowEntity:
        m_pNestArrowEntity.SetVisible(m_VisibleFlag)

    if m_pSelectedArrowEntity:
        m_pSelectedArrowEntity.SetVisible(m_VisibleFlag)

    if m_pPlayerNameEntity:
        m_pPlayerNameEntity.SetVisible(m_VisibleFlag)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    iNestRange = 1
    iNestSpawnCnt = 1
    iNestPathIndex = -999

    dwMdlGUID = 0xffffffff

    iPartyIndex = -1
    bPartyLeader = False

    dwGroupIdx = 0
    dwPlayScriptIdx = 0
    dwPlayScriptSceneIdx = 0
    dwAIScriptIdx = 0
    dwAIScriptSceneIdx = 0

    uiMergeTemp = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Load(self, pFile) -> "RwBool":
    # GUID
    fread(dwMdlGUID, len(DWORD), 1, pFile)

    # Nest prop.
    fread(iNestRange, len(RwInt32), 1, pFile)
    fread(iNestSpawnCnt, len(RwInt32), 1, pFile)
    fread(iNestPathIndex, len(RwInt32), 1, pFile)

    # Party index.
    fread(iPartyIndex, len(RwInt32), 1, pFile)

    fread(bPartyLeader, len(RwBool), 1, pFile)

    # Follow distance.
    fread(vFollowDist, len(RwV3d), 1, pFile)

    # Macro var.
    fread(SpawnMacro.m_CoolTime, len(RwInt32), 1, pFile)
    fread(SpawnMacro.m_MoveType, len(RwInt32), 1, pFile)
    fread(SpawnMacro.m_WanderRange, len(RwReal), 1, pFile)
    fread(SpawnMacro.m_MoveRange, len(RwReal), 1, pFile)
    fread(SpawnMacro.m_DelayTime, len(RwReal), 1, pFile)

    acTemp = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    # model name
    fread(iLenModelName, len(RwInt32), 1, pFile)
    fread(acTemp, len(RwChar) * iLenModelName, 1, pFile)
    acTemp[iLenModelName] = '\0'
    strModelName = acTemp

    # display name
    fread(iLenDisplayName, len(RwInt32), 1, pFile)
    fread(acTemp, len(RwChar) * iLenDisplayName, 1, pFile)
    acTemp[iLenModelName] = '\0'
    strDisplayName = acTemp

    # S, R, T
    fread(fS, len(RwReal), 1, pFile)
    fread(vR, len(RwV3d), 1, pFile)
    fread(vT, len(RwV3d), 1, pFile)

    # group indices
    fread(dwGroupIdx, len(DWORD), 1, pFile)
    fread(dwPlayScriptIdx, len(DWORD), 1, pFile)
    fread(dwPlayScriptSceneIdx, len(DWORD), 1, pFile)

    # SPAWN FORMAT
    fread(dwAIScriptIdx, len(DWORD), 1, pFile)
    fread(dwAIScriptSceneIdx, len(DWORD), 1, pFile)

    return True

def Save(self, pFile) -> "RwBool":
    # GUID
    fwrite(dwMdlGUID, len(DWORD), 1, pFile)

    # Nest prop.
    fwrite(iNestRange, len(RwInt32), 1, pFile)
    fwrite(iNestSpawnCnt, len(RwInt32), 1, pFile)
    fwrite(iNestPathIndex, len(RwInt32), 1, pFile)

    # Party index.
    fwrite(iPartyIndex, len(RwInt32), 1, pFile)

    fwrite(bPartyLeader, len(RwBool), 1, pFile)

    # Follow distance.
    fwrite(vFollowDist, len(RwV3d), 1, pFile)

    # Macro var.
    fwrite(SpawnMacro.m_CoolTime, len(RwInt32), 1, pFile)
    fwrite(SpawnMacro.m_MoveType, len(RwInt32), 1, pFile)
    fwrite(SpawnMacro.m_WanderRange, len(RwReal), 1, pFile)
    fwrite(SpawnMacro.m_MoveRange, len(RwReal), 1, pFile)
    fwrite(SpawnMacro.m_DelayTime, len(RwReal), 1, pFile)

    # model name
    iLenModelName = strModelName.size()
    fwrite(iLenModelName, len(RwInt32), 1, pFile)
    fwrite(strModelName.c_str(), len(RwChar) * iLenModelName, 1, pFile)

    # display name
    iLenDisplayName = strModelName.size()
    fwrite(iLenDisplayName, len(RwInt32), 1, pFile)
    fwrite(strModelName.c_str(), len(RwChar) * iLenDisplayName, 1, pFile)

    # S, R, T
    fwrite(fS, len(RwReal), 1, pFile)
    fwrite(vR, len(RwV3d), 1, pFile)
    fwrite(vT, len(RwV3d), 1, pFile)

    # group indices
    fwrite(dwGroupIdx, len(DWORD), 1, pFile)
    fwrite(dwPlayScriptIdx, len(DWORD), 1, pFile)
    fwrite(dwPlayScriptSceneIdx, len(DWORD), 1, pFile)

    # SPAWN FORMAT
    fwrite(dwAIScriptIdx, len(DWORD), 1, pFile)
    fwrite(dwAIScriptSceneIdx, len(DWORD), 1, pFile)

    return True
