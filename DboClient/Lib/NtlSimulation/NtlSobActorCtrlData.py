# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActorCtrlData.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActorCtrlData.cpp` (724 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobActorCtrlData import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

def __init__(self):
    m_fTime = 0.0
    m_bSit = False
    m_byMoveFlag = NTL_MOVE_FLAG_INVALID
    m_bRegen = False
    m_bTerrainCorrect = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Reset(self) -> None:
    m_fTime = 0.0
    m_bSit = False
    m_byMoveFlag = NTL_MOVE_FLAG_INVALID
    m_bRegen = False
    m_bTerrainCorrect = False

def Dump(self, dump) -> None:
    CSobCtrlData.Dump(dump)

    dump << "Normal Ctrl Data (server status) : " << m_byMoveFlag << "\n"
    dump.Dump()
    dump << "Normal Ctrl Data (sit flag) : " << m_bSit << "\n"
    dump.Dump()
    dump << "Normal Ctrl Data (regen flag) : " << m_bRegen << "\n"
    dump.Dump()


def new(size) -> "void* CSobNormalCtrlData.operator":
    NTL_FUNCTION("CSobNormalCtrlData::operator new")

    NTL_RETURN(CSobCtrlDataStation.AllocCtrlData(SOB_CTRLDATA_NORMAL))

def delete(pObj) -> "void CSobNormalCtrlData.operator":
    NTL_FUNCTION("CSobNormalCtrlData::operator delete")

    CSobCtrlDataStation.FreeCtrlData(SOB_CTRLDATA_NORMAL, pObj)

    NTL_RETURNVOID()


def SetTime(self, fTime) -> None:
    m_fTime = fTime

def SetAddTime(self, fElapsed) -> None:
    m_fTime += fElapsed

def GetTime(self) -> "RwReal":
    return m_fTime


def SetSit(self, bSitDown) -> None:
    m_bSit = bSitDown

def GetSit(self) -> "RwBool":
    return m_bSit

def SetMoveFlag(self, byMoveFlag) -> None:
    m_byMoveFlag = byMoveFlag

def GetMoveFlag(self) -> "RwUInt8":
    return m_byMoveFlag

def SetRegen(self, bRegen) -> None:
    m_bRegen = bRegen

def GetRegen(self) -> "RwBool":
    return m_bRegen

def SetTerrainCorrect(self, bCorrect) -> None:
    m_bTerrainCorrect = bCorrect

def GetTerrainCorrect(self) -> "RwBool":
    return m_bTerrainCorrect


#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_eMoveType = EMOVE_TARGET_NONE
    m_uiMoveFlags = NTL_MOVE_NONE
    CNtlMath.MathRwV3dAssign(m_vDir, 0.0, 0.0, 1.0)
    CNtlMath.MathRwV3dAssign(m_vDest, 0.0, 0.0, 1.0)
    m_uiTime = 0
    m_uiTargetSerialId = INVALID_SERIAL_ID

    SetType(SOB_CTRLDATA_MOVE)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Reset(self) -> None:
    m_eMoveType = EMOVE_TARGET_NONE
    m_uiMoveFlags = NTL_MOVE_NONE
    CNtlMath.MathRwV3dAssign(m_vDir, 0.0, 0.0, 1.0)
    CNtlMath.MathRwV3dAssign(m_vDest, 0.0, 0.0, 1.0)
    m_uiTime = 0
    m_uiTargetSerialId = INVALID_SERIAL_ID

def Dump(self, dump) -> None:
    CSobCtrlData.Dump(dump)

    dump << "Move Ctrl Data (move type) : " << m_eMoveType << "\n"
    dump.Dump()
    dump << "Move Ctrl Data (move flags) : " << m_uiMoveFlags << "\n"
    dump.Dump()
    dump << "Move Ctrl Data (move target) : " << m_uiTargetSerialId << "\n"
    dump.Dump()


def new(size) -> "void* CSobMoveCtrlData.operator":
    NTL_FUNCTION("CSobMoveCtrlData::operator new")

    NTL_RETURN(CSobCtrlDataStation.AllocCtrlData(SOB_CTRLDATA_MOVE))

def delete(pObj) -> "void CSobMoveCtrlData.operator":
    NTL_FUNCTION("CSobMoveCtrlData::operator delete")

    CSobCtrlDataStation.FreeCtrlData(SOB_CTRLDATA_MOVE, pObj)

    NTL_RETURNVOID()

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_bAttackMode = False
    m_bCirtical = False
    SetType(SOB_CTRLDATA_ATTACK)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Reset(self) -> None:
    m_bAttackMode = False
    m_bCirtical = False

def Dump(self, dump) -> None:
    CSobCtrlData.Dump(dump)


def new(size) -> "void* CSobAttackCtrlData.operator":
    NTL_FUNCTION("CSobAttackCtrlData::operator new")

    NTL_RETURN(CSobCtrlDataStation.AllocCtrlData(SOB_CTRLDATA_ATTACK))

def delete(pObj) -> "void CSobAttackCtrlData.operator":
    NTL_FUNCTION("CSobAttackCtrlData::operator delete")

    CSobCtrlDataStation.FreeCtrlData(SOB_CTRLDATA_ATTACK, pObj)

    NTL_RETURNVOID()

def PushDamage(self, uiAttackerSerialId, uiDefenderSerialId, uiDamage, uiCurrentHP, uiCirtical, uiStatusSerialId) -> None:
    sInfo = [ uiAttackerSerialId, uiDefenderSerialId, uiDamage, uiCurrentHP, uiCirtical, uiStatusSerialId ]
    m_listDamage.push_back(sInfo)

def PopDamage(self) -> "SDamageInfo":
    if m_listDamage.size() == 0:
        return None

    it = m_listDamage.begin()
    m_sTempInfo = (*it)
    m_listDamage.erase(it)

    return &m_sTempInfo

def PeekDamage(self) -> "SDamageInfo":
    if m_listDamage.size() == 0:
        return None

    it = m_listDamage.begin()
    m_sTempInfo = (*it)

    return &m_sTempInfo

def SetAttackMode(self, bAttackMode) -> None:
    m_bAttackMode = bAttackMode

def GetAttackMode(self) -> "RwBool":
    return m_bAttackMode

def SetCritical(self, bCritical) -> None:
    m_bCirtical = bCritical

def GetCritical(self) -> "RwBool":
    return m_bCirtical


#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_uiAttackerSerialId = INVALID_SERIAL_ID
    m_uiDefenderSerialId = INVALID_SERIAL_ID
    m_uiDamage = 0
    m_uiCurrentHp = 0
    m_uiStatusSerialId = INVALID_SERIAL_ID

    SetType(SOB_CTRLDATA_HURT)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Reset(self) -> None:
    m_uiAttackerSerialId = INVALID_SERIAL_ID
    m_uiDefenderSerialId = INVALID_SERIAL_ID
    m_uiDamage = 0
    m_uiCurrentHp = 0

def Dump(self, dump) -> None:
    CSobCtrlData.Dump(dump)


def new(size) -> "void* CSobHurtCtrlData.operator":
    NTL_FUNCTION("CSobHurtCtrlData::operator new")

    NTL_RETURN(CSobCtrlDataStation.AllocCtrlData(SOB_CTRLDATA_HURT))

def delete(pObj) -> "void CSobHurtCtrlData.operator":
    NTL_FUNCTION("CSobHurtCtrlData::operator delete")

    CSobCtrlDataStation.FreeCtrlData(SOB_CTRLDATA_HURT, pObj)

    NTL_RETURNVOID()

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_eJumpState = CTRL_JUMP_NONE
    m_eJumpType = JUMP_STAND

    SetType(SOB_CTRLDATA_JUMP)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Reset(self) -> None:
    m_eJumpState = CTRL_JUMP_NONE
    m_eJumpType = JUMP_STAND


def Dump(self, dump) -> None:
    CSobCtrlData.Dump(dump)


def new(size) -> "void* CSobJumpCtrlData.operator":
    NTL_FUNCTION("CSobJumpCtrlData::operator new")

    NTL_RETURN(CSobCtrlDataStation.AllocCtrlData(SOB_CTRLDATA_JUMP))

def delete(pObj) -> "void CSobJumpCtrlData.operator":
    NTL_FUNCTION("CSobJumpCtrlData::operator delete")

    CSobCtrlDataStation.FreeCtrlData(SOB_CTRLDATA_JUMP, pObj)

    NTL_RETURNVOID()

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_uiSkillType = 0
    SetType(SOB_CTRLDATA_SKILL_CASTING)

def __del__(self):
    Reset()

def Reset(self) -> None:
    m_uiSkillType = 0
    m_uiTargetSerialId = INVALID_SERIAL_ID
    m_bFire = False
    m_bExplosion = False

    list.iterator it
    for it in range(m_listPLEntity.begin(), m_listPLEntity.end()):
        pPLEntity = (*it)
        GetSceneManager().DeleteEntity(pPLEntity)

    m_listPLEntity.clear()


def new(size) -> "void* CSobSkillCastingCtrlData.operator":
    NTL_FUNCTION("CSobSkillCastingCtrlData::operator new")

    NTL_RETURN(CSobCtrlDataStation.AllocCtrlData(SOB_CTRLDATA_SKILL_CASTING))

def delete(pObj) -> "void CSobSkillCastingCtrlData.operator":
    NTL_FUNCTION("CSobSkillCastingCtrlData::operator delete")

    CSobCtrlDataStation.FreeCtrlData(SOB_CTRLDATA_SKILL_CASTING, pObj)

    NTL_RETURNVOID()

def PushPLEntity(self, pPLEntity) -> None:
    m_listPLEntity.push_back(CNtlPLEntity(pPLEntity))

def SetSkillType(self, uiType) -> None:
    m_uiSkillType = uiType

def GetSkillType(self) -> "RwUInt32":
    return m_uiSkillType

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    SetType(SOB_CTRLDATA_SKILL_ACT)

def __del__(self):
    Reset()

def Reset(self) -> None:
    list.iterator it
    for it in range(m_listPLEntity.begin(), m_listPLEntity.end()):
        pPLEntity = (*it)
        GetSceneManager().DeleteEntity(pPLEntity)

    m_listPLEntity.clear()

def new(size) -> "void* CSobSkillActCtrlData.operator":
    NTL_FUNCTION("CSobSkillActCtrlData::operator new")

    NTL_RETURN(CSobCtrlDataStation.AllocCtrlData(SOB_CTRLDATA_SKILL_ACT))

def delete(pObj) -> "void CSobSkillActCtrlData.operator":
    NTL_FUNCTION("CSobSkillActCtrlData::operator delete")

    CSobCtrlDataStation.FreeCtrlData(SOB_CTRLDATA_SKILL_ACT, pObj)

    NTL_RETURNVOID()

def PushPLEntity(self, pPLEntity) -> None:
    m_listPLEntity.push_back(CNtlPLEntity(pPLEntity))

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

RwFreeList* CSobCtrlDataStation.m_pNormalFreeList = None
RwFreeList* CSobCtrlDataStation.m_pMoveFreeList = None
RwFreeList* CSobCtrlDataStation.m_pAttackFreeList = None
RwFreeList* CSobCtrlDataStation.m_pHurtFreeList = None
RwFreeList* CSobCtrlDataStation.m_pJumpFreeList = None
RwFreeList* CSobCtrlDataStation.m_pSkillCastingFreeList = None
RwFreeList* CSobCtrlDataStation.m_pSkillActFreeList = None


def AllocFreeList(self) -> "RwBool":
    NTL_FUNCTION("CSobCtrlDataStation::AllocFreeList")

    NTL_PRE(m_pMoveFreeList == None)

    iBlockSize = 30

    m_pNormalFreeList = RwFreeListCreate(len(CSobNormalCtrlData), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pNormalFreeList, "simulation control normal data failed to allocate free list")

    m_pMoveFreeList = RwFreeListCreate(len(CSobMoveCtrlData), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pMoveFreeList, "simulation control move data failed to allocate free list")

    m_pAttackFreeList = RwFreeListCreate(len(CSobAttackCtrlData), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pAttackFreeList, "simulation control attack data failed to allocate free list")

    m_pHurtFreeList = RwFreeListCreate(len(CSobHurtCtrlData), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pHurtFreeList, "simulation control hurt data failed to allocate free list")

    m_pJumpFreeList = RwFreeListCreate(len(CSobJumpCtrlData), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pJumpFreeList, "simulation control jump data failed to allocate free list")

    m_pSkillCastingFreeList = RwFreeListCreate(len(CSobSkillCastingCtrlData), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pSkillCastingFreeList, "simulation control skill casting data failed to allocate free list")

    m_pSkillActFreeList = RwFreeListCreate(len(CSobSkillActCtrlData), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pSkillActFreeList, "simulation control skill act data failed to allocate free list")

    NTL_RETURN(True)

def DeAllocFreeList(self) -> None:
    NTL_FUNCTION("CSobCtrlDataStation::DeAllocFreeList")

    if m_pNormalFreeList:
        RwFreeListDestroy(m_pNormalFreeList)
        m_pNormalFreeList = None

    if m_pMoveFreeList:
        RwFreeListDestroy(m_pMoveFreeList)
        m_pMoveFreeList = None

    if m_pAttackFreeList:
        RwFreeListDestroy(m_pAttackFreeList)
        m_pAttackFreeList = None

    if m_pHurtFreeList:
        RwFreeListDestroy(m_pHurtFreeList)
        m_pHurtFreeList = None

    if m_pJumpFreeList:
        RwFreeListDestroy(m_pJumpFreeList)
        m_pJumpFreeList = None

    if m_pSkillCastingFreeList:
        RwFreeListDestroy(m_pSkillCastingFreeList)
        m_pSkillCastingFreeList = None

    if m_pSkillActFreeList:
        RwFreeListDestroy(m_pSkillActFreeList)
        m_pSkillActFreeList = None

    NTL_RETURNVOID()


def AllocCtrlData(self, eType) -> None:
    NTL_FUNCTION("CSobCtrlDataStation::AllocCtrlData")

    match eType:
        case SOB_CTRLDATA_NORMAL:
            NTL_RETURN(RwFreeListAlloc(m_pNormalFreeList, rwMEMHINTDUR_GLOBAL))
        break
        case SOB_CTRLDATA_MOVE:
            NTL_RETURN(RwFreeListAlloc(m_pMoveFreeList, rwMEMHINTDUR_GLOBAL))
        break
        case SOB_CTRLDATA_ATTACK:
            NTL_RETURN(RwFreeListAlloc(m_pAttackFreeList, rwMEMHINTDUR_GLOBAL))
        break
        case SOB_CTRLDATA_HURT:
            NTL_RETURN(RwFreeListAlloc(m_pHurtFreeList, rwMEMHINTDUR_GLOBAL))
        break
        case SOB_CTRLDATA_JUMP:
            NTL_RETURN(RwFreeListAlloc(m_pJumpFreeList, rwMEMHINTDUR_GLOBAL))
        break
        case SOB_CTRLDATA_SKILL_CASTING:
            NTL_RETURN(RwFreeListAlloc(m_pSkillCastingFreeList, rwMEMHINTDUR_GLOBAL))
        break
        case SOB_CTRLDATA_SKILL_ACT:
            NTL_RETURN(RwFreeListAlloc(m_pSkillActFreeList, rwMEMHINTDUR_GLOBAL))
        break

    NTL_RETURN(None)

def FreeCtrlData(self, eType, pObj) -> None:
    NTL_FUNCTION("CSobCtrlDataStation::FreeCtrlData")
    NTL_PRE(pObj)

    match eType:
        case SOB_CTRLDATA_NORMAL:
            RwFreeListFree(m_pNormalFreeList, pObj)
        break
        case SOB_CTRLDATA_MOVE:
            RwFreeListFree(m_pMoveFreeList, pObj)
        break
        case SOB_CTRLDATA_ATTACK:
            RwFreeListFree(m_pAttackFreeList, pObj)
        break
        case SOB_CTRLDATA_HURT:
            RwFreeListFree(m_pHurtFreeList, pObj)
        break
        case SOB_CTRLDATA_JUMP:
            RwFreeListFree(m_pJumpFreeList, pObj)
        break
        case SOB_CTRLDATA_SKILL_CASTING:
            RwFreeListFree(m_pSkillCastingFreeList, pObj)
        break
        case SOB_CTRLDATA_SKILL_ACT:
            RwFreeListFree(m_pSkillActFreeList, pObj)
        break

    NTL_RETURNVOID()


def __init__(self):
    for i in range(0, MAX_SOB_CTRLDATA):
        m_pCtrlData[i] = None

def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CSobCtrlDataStation::Create")

    NTL_RETURN(True)

def Destroy(self) -> None:
    for i in range(0, MAX_SOB_CTRLDATA):
        NTL_DELETE( m_pCtrlData[i] )

def CreateCtrlData(self, eType) -> "RwBool":
    NTL_FUNCTION("CSobCtrlDataStation::CreateCtrlData")

    NTL_ASSERTE(m_pCtrlData[eType] == None)

    match eType:
        case SOB_CTRLDATA_NORMAL:
            m_pCtrlData[eType] = NTL_NEW CSobNormalCtrlData
        break
        case SOB_CTRLDATA_MOVE:
            m_pCtrlData[eType] = NTL_NEW CSobMoveCtrlData
        break
        case SOB_CTRLDATA_ATTACK:
            m_pCtrlData[eType] = NTL_NEW CSobAttackCtrlData
        break
        case SOB_CTRLDATA_HURT:
            m_pCtrlData[eType] = NTL_NEW CSobHurtCtrlData
        break
        case SOB_CTRLDATA_JUMP:
            m_pCtrlData[eType] = NTL_NEW CSobJumpCtrlData
        break
        case SOB_CTRLDATA_SKILL_CASTING:
            m_pCtrlData[eType] = NTL_NEW CSobSkillCastingCtrlData
        break
        case SOB_CTRLDATA_SKILL_ACT:
            m_pCtrlData[eType] = NTL_NEW CSobSkillActCtrlData
        break
        case _:
            NTL_RETURN(False)
        break

    NTL_RETURN(True)

def ResetCtrlDataAll(self) -> None:
    for i in range(0, MAX_SOB_CTRLDATA):
        if m_pCtrlData[i]:
            m_pCtrlData[i].Reset()

def ResetCtrlData(self, eType) -> None:
    if m_pCtrlData[eType]:
        m_pCtrlData[eType].Reset()

def GetCtrlData(self, eType) -> "CSobCtrlData":
    return m_pCtrlData[eType]

def Dump(self, dump) -> None:
    dump << "\n"
    dump.Dump()

    for i in range(0, MAX_SOB_CTRLDATA):
        if m_pCtrlData[i]:
            m_pCtrlData[i].Dump(dump)
