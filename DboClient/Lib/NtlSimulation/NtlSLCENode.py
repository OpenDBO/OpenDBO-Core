# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLCENode.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLCENode.cpp` (821 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLCENode import *  # noqa: F403 (it is fine)

# shared
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)

# util
from NtlSerializer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)

# presentation
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSLTBCrowdManager import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


def m_Version(self, arg1) -> "sVERSTION": ...


def __init__(self):
    m_fTotalElapsedTime = 0.0
    m_vPos = ZeroAxis

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsedTime) -> "RwBool":
    m_fTotalElapsedTime += fElapsedTime

    return True

def Load(self, s) -> "RwBool":
    # 타입은 컨트롤러에서 판단을 위해서 로드하기 때문에, 여기서는 로드하지 않는다.
    s>>m_strName

    return True

def Save(self, s) -> "RwBool":
    s<<m_eType
    s<<m_strName

    return True

#////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_eType = CNtlSLCENode.E_CE_EFFECT
    m_pEffect = None

def Create(self) -> None:
    # 천하제일 무도회 예선전에서는 이펙트를 플레이 하지 않는다.
    pWORLD_INFO = Logic_GetActiveWorldInfo()
    if not pWORLD_INFO:
        DBO_FAIL("Not exist active world")
        return

    if pWORLD_INFO.sRuleInfo.byRuleType == GAMERULE_MINORMATCH:
        return

    DBO_ASSERT(not m_strEffectName.empty(), "[CENodeEffect] Not Load Data")
    if m_strEffectName.empty():
        return

    if m_pEffect:
        Destory()

    m_pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_strEffectName.c_str())
    SetPosition(m_vPos)

def Destory(self) -> None:
    if m_pEffect:
        GetSceneManager().DeleteEntity(m_pEffect)
        m_pEffect = None

def Update(self, fElapsedTime) -> "RwBool":
    CNtlSLCENode.Update(fElapsedTime)

    return True

def Load(self, s) -> "RwBool":
    CNtlSLCENode.Load(s)

    s>>m_strEffectName

    if m_pEffect:
        Destory()

    return True

def Save(self, s) -> "RwBool":
    CNtlSLCENode.Save(s)

    s<<m_strEffectName

    return True

def SetPosition(self, vPos) -> None:
    m_vPos = vPos

    if m_pEffect:
        m_pEffect.SetPosition(vPos)

#////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_eType = CNtlSLCENode.E_CE_SOUND
    m_bLoop = True
    m_hSoundHandle = INVALID_SOUND_HANDLE
    m_vOffsetPos = ZeroAxis

def Create(self) -> None:
    DBO_ASSERT(not m_strSoundFileName.empty(), "[CNtlSLCENodeSound] Not Load Data")
    if m_strSoundFileName.empty():
        return

    if m_hSoundHandle != INVALID_SOUND_HANDLE:
        Destory()

    m_hSoundHandle = Logic_PlayGUISound(m_strSoundFileName.c_str())

    SetPosition(m_vPos)

def Destory(self) -> None:
    if m_hSoundHandle != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hSoundHandle)
        m_hSoundHandle = INVALID_SOUND_HANDLE

def Update(self, fElapsedTime) -> "RwBool":
    CNtlSLCENode.Update(fElapsedTime)

    return True

def Load(self, s) -> "RwBool":
    CNtlSLCENode.Load(s)

    s>>m_strSoundFileName
    s>>m_bLoop
    s.Out(m_vPos, len(RwV3d))
    s>>m_byChannelGroup

    return True

def Save(self, s) -> "RwBool":
    CNtlSLCENode.Save(s)

    s<<m_strSoundFileName
    s<<m_bLoop
    s.In(m_vPos, len(RwV3d))
    s<<m_byChannelGroup

    return True

def SetPosition(self, vPos) -> None:
    m_vPos = vPos + m_vOffsetPos

    if m_hSoundHandle != INVALID_SOUND_HANDLE:
        GetSoundManager().SetSoundPosition(m_hSoundHandle, m_vPos.x, m_vPos.y, m_vPos.z)

#////////////////////////////////////////////////////////////////////////
#
# CNtlSLCENodeBalloon::CNtlSLCENodeBalloon()
# {
# m_eType      = E_CE_BALLOON;
# m_uiTableIdx = INVALID_TBLIDX;
# m_vStartRect = ZeroAxis;
# m_vEndRect = ZeroAxis;
# m_fInstanceTime = 0.0f;
# m_fLifeTime = 0.0f;
# }
#
# void CNtlSLCENodeBalloon::Create()
# {
#
# }
#
# void CNtlSLCENodeBalloon::Destory()
# {
# // 생성된 말풍선 모두 소멸
# CNtlPLEventGenerator::HideAllSpectatorBalloon();
# }
#
# RwBool CNtlSLCENodeBalloon::Update( RwReal fElapsedTime )
# {
# CNtlSLCENode::Update(fElapsedTime);
#
# if(m_fTotalElapsedTime >= m_fInstanceTime)
# {
# // 말풍선 생성 이벤트
# CreateBalloon();
#
# m_fTotalElapsedTime = 0.0f;
# }
#
# return TRUE;
# }
#
# RwBool CNtlSLCENodeBalloon::Load( CNtlSerializer& s )
# {
# CNtlSLCENode::Load(s);
#
# s.Out(&m_vStartRect, sizeof(RwV3d));
# s.Out(&m_vEndRect, sizeof(RwV3d));
# s<<m_fInstanceTime;
# s<<m_fLifeTime;
#
# return TRUE;
# }
#
# RwBool CNtlSLCENodeBalloon::Save( CNtlSerializer& s )
# {
# CNtlSLCENode::Save(s);
#
# s.In(&m_vStartRect, sizeof(RwV3d));
# s.In(&m_vEndRect, sizeof(RwV3d));
# s>>m_fInstanceTime;
# s>>m_fLifeTime;
#
# return TRUE;
# }
#
# void CNtlSLCENodeBalloon::SetPosition( const RwV3d& vPos )
# {
# m_vPos = vPos;
# }
#
# void CNtlSLCENodeBalloon::SetBallonRect( RwV3d& vStart, RwV3d& vEnd )
# {
# m_vStartRect = vStart;
# m_vEndRect = vEnd;
# }
#
# void CNtlSLCENodeBalloon::CreateBalloon()
# {
# if(m_vStartRect.x == 0 || m_vEndRect.x == 0)
# return;
#
# RwV3d vPos;
# vPos = NtlRandomNumber(m_vStartRect, m_vEndRect);
#
# CNtlPLEventGenerator::ShowSpectatorBalloon(vPos, L"Yankee Go Home", m_fLifeTime);
# }
#////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_eType = E_CE_JUDGE

    m_NarrationInfo.ePlayType = NARRATION_PLAY_RANDOM
    m_NarrationInfo.fElapsed = 0.
    m_NarrationInfo.fRemainTime = 0.
    m_NarrationInfo.byCurNarrationIndex = INVALID_BYTE

    m_MoveInfo.eMoveType = E_REF_MOVE_STOP
    m_MoveInfo.fMoveSpeed = 0.0
    m_MoveInfo.v3RefreePos = ZeroAxis
    m_MoveInfo.vTargetPos = ZeroAxis
    m_MoveInfo.vOrisinalPos = ZeroAxis
    m_MoveInfo.fAngleY = 0.
    m_MoveInfo.fDelayTime = 0.
    m_MoveInfo.bAnimStart = False
    m_MoveInfo.eAnimPlayType = ANIM_PLAY_TYPE_RANDOM

    m_pRefreeActor = None

def Create(self) -> None:
    m_pRefreeActor = GetNtlSLCrowdManager().GetRefreeActor()
    if m_pRefreeActor:
        m_pRefreeActor.EnableVisible(True)
        m_pRefreeActor.SetPosition(m_MoveInfo.v3RefreePos)
        m_pRefreeActor.SetAngleY(m_MoveInfo.fAngleY)

        m_MoveInfo.itCurAnimID = m_MoveInfo.vecAnimID.begin()
        m_MoveInfo.bAnimStart = False

        SetNextAnim()
        SetNextNarration()

        if m_MoveInfo.eMoveType == E_REF_MOVE_TARGET:
            CNtlSLEventGenerator.SobDestMove(m_pRefreeActor.GetSerialID(), 0, m_pRefreeActor.GetPosition(), m_MoveInfo.vTargetPos, 0)

def Destory(self) -> None:
    if m_pRefreeActor:
        m_pRefreeActor.EnableVisible(False)
        m_pRefreeActor = None

    m_MoveInfo.bAnimStart = False

    m_NarrationInfo.vecNarrationID.clear()
    m_MoveInfo.vecAnimID.clear()

def Update(self, fElapsedTime) -> "RwBool":
    CNtlSLCENode.Update(fElapsedTime)

    if not m_pRefreeActor:
        return False

    UpdateMove(fElapsedTime, m_MoveInfo.eMoveType)
    UpdateNarration(fElapsedTime)

    return True

def Load(self, s) -> "RwBool":
    CNtlSLCENode.Load(s)

    if m_Version.fCurrentWorkVerstion >= CENODE_VER_LASTEST:
        s.Out(m_NarrationInfo.ePlayType, len(m_NarrationInfo.ePlayType))

        uiNarrationIDCount: "RwUInt32" = None
        s>>uiNarrationIDCount

        for i in range(0, uiNarrationIDCount):
            uiNarrationIndex: "RwUInt32" = None

            s>>uiNarrationIndex
            m_NarrationInfo.vecNarrationID.push_back(uiNarrationIndex)


    if m_Version.fCurrentWorkVerstion > CENODE_VER_1_2:
        s.Out(m_MoveInfo.eAnimPlayType, len(m_MoveInfo.eAnimPlayType))
    else:
        bTemp: "RwBool" = None
        s>>bTemp

    if m_Version.fCurrentWorkVerstion >= CENODE_VER_1_2_1:
        uiAnimIDCount: "RwUInt32" = None
        s>>uiAnimIDCount

        for i in range(0, uiAnimIDCount):
            uiAnimID: "RwUInt32" = None

            s>>uiAnimID
            m_MoveInfo.vecAnimID.push_back(uiAnimID)
    elif m_Version.fCurrentWorkVerstion >= CENODE_VER_1_1:
        uiAnimID: "RwUInt32" = None
        s>>uiAnimID

    s.Out(m_MoveInfo.v3RefreePos, len(m_MoveInfo.v3RefreePos))

    if m_Version.fCurrentWorkVerstion > CENODE_VER_1_2:
        s>>m_MoveInfo.fAngleY

    if m_Version.fCurrentWorkVerstion >= CENODE_VER_1_1:
        s.Out(m_MoveInfo.eMoveType, len(m_MoveInfo.eMoveType))
        s>>m_MoveInfo.fMoveSpeed
        s.Out(m_MoveInfo.vTargetPos, len(m_MoveInfo.vTargetPos))

    if m_Version.fCurrentWorkVerstion == CENODE_VER_1_2_1:
        @dataclass  # was a struct
        class SRefreeBalloon:
            self.uiTableIdx: "RwUInt32" = None
            self.fLifeTime: "RwReal" = None
        m_listBalloon: "list" = None

        nSize: "RwInt32" = None

        s>>nSize
        for i in range(0, nSize):
            balloon: "SRefreeBalloon" = None
            s.Out(balloon, len(SRefreeBalloon))
            m_listBalloon.push_back(balloon)

    return True

def Save(self, s) -> "RwBool":
    CNtlSLCENode.Save(s)

    s.In(m_NarrationInfo.ePlayType, len(m_NarrationInfo.ePlayType))
    s<<m_NarrationInfo.vecNarrationID.size()
    for each(RwUInt32 uiNarrationIndex in m_NarrationInfo.vecNarrationID)
        s.In(uiNarrationIndex, len(uiNarrationIndex))

    s.In(m_MoveInfo.eAnimPlayType, len(m_MoveInfo.eAnimPlayType))
    s<<m_MoveInfo.vecAnimID.size()
    for each(RwUInt32 uiAnimID in m_MoveInfo.vecAnimID)
        s.In(uiAnimID, len(uiAnimID))

    s.In(m_MoveInfo.v3RefreePos, len(m_MoveInfo.v3RefreePos))
    s<<m_MoveInfo.fAngleY
    s<<m_MoveInfo.eMoveType
    s<<m_MoveInfo.fMoveSpeed
    s.In(m_MoveInfo.vTargetPos, len(m_MoveInfo.vTargetPos))

    return True

def SetNarrationPlayType(self, byNarrationPlayType) -> None:
    if byNarrationPlayType > NARRATION_PLAY_SEQUENCE:
        DBO_FAIL("Invalid Narration play type : " << byNarrationPlayType)
        return

    m_NarrationInfo.ePlayType = byNarrationPlayType

def SetAnimPlayType(self, byAnimType) -> None:
    if byAnimType > ANIM_PLAY_TYPE_LOOP:
        DBO_FAIL("Invalid animation play type : " << byAnimType)
        return

    m_MoveInfo.eAnimPlayType = byAnimType

def SetRefreePosition(self, vPos) -> None:
    m_MoveInfo.v3RefreePos = vPos
    m_MoveInfo.vOrisinalPos = vPos

    if m_pRefreeActor:
        m_pRefreeActor.SetPosition(m_MoveInfo.v3RefreePos)

def SetAngleY(self, fAngleY) -> None:
    m_MoveInfo.fAngleY = fAngleY

    if m_pRefreeActor:
        m_pRefreeActor.SetAngleY(m_MoveInfo.fAngleY)

def AppendNarrationIndex(self, uiNarrationIndex) -> None:
    m_NarrationInfo.vecNarrationID.push_back(uiNarrationIndex)

def GetCurNarrationIndex(self) -> "RwInt32":
    return 0xffffffff

def RemoveNarrationIndex(self, uiNarrationIndex) -> None:
    it = m_NarrationInfo.vecNarrationID.begin()
    while True:  # was: for(; it != m_NarrationInfo.vecNarrationID.end() ; ++it)  TODO(snake): figure out what this loop does
        if (*it) == uiNarrationIndex:
            m_NarrationInfo.vecNarrationID.erase(it)
            break

def RemoveAllNarrationIndex(self) -> None:
    m_NarrationInfo.vecNarrationID.clear()

def AppendAnimId(self, uiAnimID) -> None:
    m_MoveInfo.vecAnimID.push_back(uiAnimID)

def GetCurAnimId(self) -> "RwInt32":
    if m_pRefreeActor:
        pCharProxy = CNtlSobCharProxy( m_pRefreeActor.GetSobProxy() )
        return pCharProxy.GetBaseAnimationKey()

    return 0xffffffff

def IsExistAnimId(self, uiAnimID) -> "RwBool":
    for each( RwUInt32 uiID in m_MoveInfo.vecAnimID )
        if uiID == uiAnimID:
            return True

    return False

def SetMoveType(self, eType) -> None:
    m_MoveInfo.eMoveType = eType

    if m_MoveInfo.eMoveType == E_REF_MOVE_EDGE:
        m_MoveInfo.v3RefreePos = m_MoveInfo.vOrisinalPos

def RemoveAnimId(self, uiAnimID) -> None:
    it = m_MoveInfo.vecAnimID.begin()
    while True:  # was: for(; it != m_MoveInfo.vecAnimID.end() ; ++it)  TODO(snake): figure out what this loop does
        if (*it) == uiAnimID:
            m_MoveInfo.vecAnimID.erase(it)
            break

def RemoveAllAnimId(self) -> None:
    m_MoveInfo.vecAnimID.clear()

def SetNextAnim(self) -> "RwBool":
    if not m_pRefreeActor:
        return False

    if m_MoveInfo.vecAnimID.empty():
        return False

    pCharProxy = CNtlSobCharProxy( m_pRefreeActor.GetSobProxy() )
    if not pCharProxy:
        return False


    uiAnimID: "RwUInt32" = None

    match m_MoveInfo.eAnimPlayType:
        case ANIM_PLAY_TYPE_RANDOM:
            byIndex = NtlRandomNumber(0, m_MoveInfo.vecAnimID.size() - 1)
            uiAnimID = m_MoveInfo.vecAnimID[byIndex]
            break
        case ANIM_PLAY_TYPE_SEQUENCE:
            if m_MoveInfo.itCurAnimID == m_MoveInfo.vecAnimID.end():
                return False

            if m_MoveInfo.bAnimStart:
                m_MoveInfo += 1.itCurAnimID

            if m_MoveInfo.itCurAnimID == m_MoveInfo.vecAnimID.end():
                m_MoveInfo.bAnimStart = False
                return False

            uiAnimID = *m_MoveInfo.itCurAnimID
            break
        case ANIM_PLAY_TYPE_LOOP:
            if m_MoveInfo.bAnimStart:
                m_MoveInfo += 1.itCurAnimID

            if m_MoveInfo.itCurAnimID == m_MoveInfo.vecAnimID.end():
                m_MoveInfo.itCurAnimID = m_MoveInfo.vecAnimID.begin()

            uiAnimID = *m_MoveInfo.itCurAnimID
            break
        case _:
            DBO_FAIL("Invalid animation play type")
            return False

    #pCharProxy->SetBaseAnimation(uiAnimID, FALSE);
    CNtlSLEventGenerator.SobAnimPlay(m_pRefreeActor.GetSerialID(), uiAnimID, False, 0.0)
    m_MoveInfo.bAnimStart = True

    return True

def UpdateMove(self, fElapsedTime, eType) -> None:
    RwV3d vTargetPos, vTargetDir
    match eType:
        case E_REF_MOVE_STOP:
            return
        case E_REF_MOVE_EDGE:
            if m_MoveInfo.fDelayTime <= 2.:
                m_MoveInfo.fDelayTime += fElapsedTime
                return

            vTargetPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()

            if m_MoveInfo.vOrisinalPos.x == vTargetPos.x:
                m_MoveInfo.fDelayTime = 0.
                return

            vTargetPos.y = m_MoveInfo.v3RefreePos.y
            vTargetPos.z = m_MoveInfo.v3RefreePos.z
        break
        case E_REF_MOVE_TARGET:
            vTempPos = m_pRefreeActor.GetPosition()
        vTempPos.y += 1.5
        fWorldHeight: "RwReal" = None
        GetSceneManager().GetWorldHeight(vTempPos, fWorldHeight, None)
        vTempPos.y = fWorldHeight
        m_pRefreeActor.SetPosition(vTempPos)
        return

    vPos = m_MoveInfo.v3RefreePos
    vPos.y = vTargetPos.y = 0.0
    vTargetDir = vTargetPos - vPos
    RwV3dNormalize(vTargetDir, vTargetDir)

    fDist = CNtlMath.GetLength(vPos, vTargetPos)

    if fDist > 0.:
        fMoveDist = min(fDist, m_MoveInfo.fMoveSpeed * fElapsedTime)
        m_MoveInfo.v3RefreePos += vTargetDir * fMoveDist
        m_pRefreeActor.SetPosition(m_MoveInfo.v3RefreePos)

        if eType == E_REF_MOVE_EDGE:
            m_MoveInfo.vOrisinalPos = m_MoveInfo.v3RefreePos

def SetNextNarration(self) -> None:
    uiNarrationIndex: "RwUInt32" = None

    match m_NarrationInfo.ePlayType:
        case NARRATION_PLAY_RANDOM:
            m_NarrationInfo.byCurNarrationIndex = NtlRandomNumber(0, m_NarrationInfo.vecNarrationID.size() - 1)
            uiNarrationIndex = m_NarrationInfo.vecNarrationID[m_NarrationInfo.byCurNarrationIndex]
            break
        case NARRATION_PLAY_SEQUENCE:
            if m_NarrationInfo.byCurNarrationIndex != INVALID_BYTE:
                if (m_NarrationInfo.byCurNarrationIndex + 1) == m_NarrationInfo.vecNarrationID.size():
                    return

                m_NarrationInfo += 1.byCurNarrationIndex
            else:
                # 처음 시작할 때
                m_NarrationInfo.byCurNarrationIndex = 0

            uiNarrationIndex = m_NarrationInfo.vecNarrationID[m_NarrationInfo.byCurNarrationIndex]
            break
        case _:
            DBO_FAIL("Invalid narration play type")
            return

    pQuestNarrationTable = API_GetTableContainer().GetQuestNarrationTable()
    pQUEST_NARRATION_TBLDAT = sQUEST_NARRATION_TBLDAT( pQuestNarrationTable.FindData(uiNarrationIndex) )

    if not pQUEST_NARRATION_TBLDAT:
        DBO_FAIL("Not exist quest narration table data of index : " << uiNarrationIndex)
        m_pRefreeActor = None
        return

    m_NarrationInfo.fElapsed = 0.
    m_NarrationInfo.fRemainTime = (pQUEST_NARRATION_TBLDAT.byTime * pQUEST_NARRATION_TBLDAT.byNumber)


    CNtlSLEventGenerator.BroadMsgNfy_MiniNarration(uiNarrationIndex)

def UpdateNarration(self, fElapsedTime) -> None:
    # 미니 나레이션은 도중에 다른 미니 나레이션의 새치기로 연출 중단 이벤트를 받을 수 없을 수도 있다
    # 직접 Remain time을 체크하여 다음 내용을 플레이하자!!

    if not m_pRefreeActor:
        return

    if m_NarrationInfo.vecNarrationID.empty():
        return

    if m_NarrationInfo.byCurNarrationIndex != INVALID_BYTE:
        m_NarrationInfo.fElapsed += fElapsedTime
        if m_NarrationInfo.fElapsed < m_NarrationInfo.fRemainTime:
            return

    SetNextNarration()

def HandleEvents(self, pMsg) -> None:
    pSobAnimEnd = SNtlEventAnimEnd(pMsg.pData)

    if m_pRefreeActor and pSobAnimEnd.uiSerialId == m_pRefreeActor.GetSerialID():
        SetNextAnim()
