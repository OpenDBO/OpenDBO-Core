# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobTriggerObjectProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobTriggerObjectProxy.cpp` (962 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectProxy import *  # noqa: F403 (it is fine)

# shared
from ObjectTable import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

#// presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlShareTargetMark import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: FADE_RATIO( 255.f / 2.f )
        m_pPLObject = None
        m_pObjName = None
        m_pTargetMark = None
        m_pQuestMark = None
        m_pDojoSealEff = None
        m_pShareTargetMark = None

        m_fObjectWidth = 1.0
        m_fObjectHeight = 1.0
        m_fObjectDepth = 1.0

        m_byMainState = TOBJECT_STATE_NONE
        m_bySubState = 0
        m_bPlay = False
        m_fPlayTime = FLT_MAX

        m_sFadeInOutInfo.fCurAlpha = 255.0
        m_sFadeInOutInfo.fDestAlpha = 255.0
        m_sFadeInOutInfo.bShow = True

        m_fTLQTime = 0.
        m_fPIDTime = 0.

def __del__(self):
    DeletePLTargetMark()
    DeletePLObjectName()
    DeletePLQuestMark()
    DeleteDojoSealEffect()

    NTL_DELETE(m_pShareTargetMark)

def CreatePLObjectName(self) -> None:
    DeletePLObjectName()

    pSobTObj = CNtlSobTriggerObject( m_pSobObj )
    if None == pSobTObj:
        return
    pAttrTObj = CNtlSobTriggerObjectAttr( pSobTObj.GetSobAttr() )
    if None == pAttrTObj:
        return

    pBox = m_pPLObject.GetBoundingBox()
    if pBox == None:
        return

    pTriggerObjectAttr = CNtlSobTriggerObjectAttr( m_pSobObj.GetSobAttr() )
    if not pTriggerObjectAttr.IsNameCreate():
        return

    pName = pTriggerObjectAttr.GetName()

    m_pObjName = Helper_CreatePlayerName( None, NTL_OBJ_NAME_COLOR, pName )

    vPos = m_pPLObject.GetPosition()
    vPos.y += (pBox.sup.y - pBox.inf.y)+NTL_NAMEBOX_OFFSET

    m_pObjName.SetPosition(vPos)

def DeletePLObjectName(self) -> None:
    if m_pObjName:
        GetSceneManager().DeleteEntity(m_pObjName)
        m_pObjName = None

def CreatePLTargetMark(self) -> None:
    DeletePLTargetMark()

    pSobTObj = CNtlSobTriggerObject( m_pSobObj )
    if None == pSobTObj:
        return
    pAttrTObj = CNtlSobTriggerObjectAttr( pSobTObj.GetSobAttr() )
    if None == pAttrTObj:
        return

    # 공유 타겟이 설정되어 있으면 일반 타켓마크는 뜨지 않는다.
    if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
        CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_TARGET)
        return

    if None == m_pTargetMark:
        pBox = m_pPLObject.GetBoundingBox()
        if pBox == None:
            return

        vPos = m_pPLObject.GetPosition()
        vPos.y += (pBox.sup.y - pBox.inf.y) + NTL_NAMEBOX_OFFSET

        m_pTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_TARGET)
        m_pTargetMark.SetPosition(vPos)

def DeletePLTargetMark(self) -> None:
    if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
        m_pShareTargetMark.CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_NORMAL)
    elif m_pTargetMark:
        GetSceneManager().DeleteEntity(m_pTargetMark)
        m_pTargetMark = None


def CreatePLQuestMark(self, pKey) -> None:
    DeletePLQuestMark()

    pSobTObj = CNtlSobTriggerObject( m_pSobObj )
    if None == pSobTObj:
        return
    pAttrTObj = CNtlSobTriggerObjectAttr( pSobTObj.GetSobAttr() )
    if None == pAttrTObj:
        return

    pBox = m_pPLObject.GetBoundingBox()
    if pBox == None:
        return

    vPos = m_pPLObject.GetPosition()
    vPos.y += (pBox.sup.y - pBox.inf.y)+NTL_NAMEBOX_OFFSET

    m_pQuestMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey)
    m_pQuestMark.SetPosition(vPos)

def DeletePLQuestMark(self) -> None:
    if m_pQuestMark:
        GetSceneManager().DeleteEntity(m_pQuestMark)
        m_pQuestMark = None

def CreateDojoSealEffect(self, uiMainState) -> None:
    DeleteDojoSealEffect()

    strEffectName: "str" = None
    eDBOTeam = Logic_GetScrambleTeam(uiMainState)

    match eDBOTeam:
        case DBO_TEAM_NEUTRAILITY:
            strEffectName = NTL_VID_DOJO_SEAL_NO_TEAM
        break
        case DBO_TEAM_ENEMY:
            strEffectName = NTL_VID_DOJO_SEAL_ATTACK_TEAM
        break
        case DBO_TEAM_MY_TEAM:
            strEffectName = NTL_VID_DOJO_SEAL_DEFENCE_TEAM
        break

    if not strEffectName.empty():
        vPos = m_pPLObject.GetPosition()

        m_pDojoSealEff = GetSceneManager().CreateEntity( PLENTITY_EFFECT, strEffectName.c_str() )
        m_pDojoSealEff.SetPosition( vPos )

def DeleteDojoSealEffect(self) -> None:
    if m_pDojoSealEff:
        GetSceneManager().DeleteEntity(m_pDojoSealEff)
        m_pDojoSealEff = None

def Create(self, uiCompType) -> "RwBool":
    CNtlSobProxy.Create(uiCompType)

    return True

def Destroy(self, arg1) -> None:
    CNtlSobProxy.Destroy()


def Update(self, fElapsed) -> None:
    if m_pObjName:
        pBox = m_pPLObject.GetBoundingBox()
        vPos = m_pPLObject.GetPosition()
        vPos.y += (pBox.sup.y - pBox.inf.y)+NTL_NAMEBOX_OFFSET

        m_pObjName.SetPosition(vPos)

    if m_pPLObject.IsActiveUpdate() and m_bPlay:
        m_bPlay = False
        PlayAnimation(m_fPlayTime)

    UpdateFadeInOut( fElapsed )

    UpdateTLQObject( fElapsed )

    UpdatePIDObject( fElapsed )

    CNtlSobProxy.Update(fElapsed)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        SobCreateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobTargetSelect:
        SobTargetSelectEventHandler(pMsg)
    elif pMsg.Id == g_EventSobAttackSelect:
        SobAttackSelectEventHandler(pMsg)
    elif pMsg.Id == g_EventSobTargetSelectRelease:
        SobTargetSelectReleaseEventHandler(pMsg)
    elif pMsg.Id == g_EventSobGotFocus:
        m_pPLObject.SetAddColor( 40, 40, 40 )
    elif pMsg.Id == g_EventSobLostFocus:
        m_pPLObject.SetAddColor( 0, 0, 0 )
    elif pMsg.Id == g_EventQuestMark:
        SobQuestMark(pMsg)
    elif pMsg.Id == g_EventTObjectUpdateState:
        SobUpdateState(pMsg)
    elif pMsg.Id == g_EventAnimEnd:
        SobAnimEnd(pMsg)
    elif pMsg.Id == g_EventShareTargetSelect:
        SobShareTargetSelectHandler(pMsg)
    elif pMsg.Id == g_EventShareTargetRelease:
        SobShareTargetReleaseHandler(pMsg)

def SobCreateEventHandler(self, pMsg) -> None:
    pSobCreate = SNtlEventSobTriggerObjectCreate(pMsg.pData)
    m_pPLObject = CNtlPLObject( pSobCreate.pPLEntity )

    m_pPLObject.SetSerialID(m_pSobObj.GetSerialID())

    # 트리거 오브젝트의 경우 Visible 여부 및 Fading In/Out 여부를
    # 외부에서 제어한다 - 게임의 경우
    uiFlags = m_pPLObject.GetFlags()
    uiFlags |= NTL_PLEFLAG_OBJECT_FORCE_VISIBLE
    uiFlags &= ~NTL_PLEFLAG_FADE
    m_pPLObject.SetFlags( uiFlags )

    # width, height, depth
    pBox = m_pPLObject.GetBoundingBox()
    if pBox:
        m_fObjectWidth = pBox.sup.x - pBox.inf.x
        m_fObjectHeight = pBox.sup.y - pBox.inf.y
        m_fObjectDepth = pBox.sup.z - pBox.inf.z

    CreatePLObjectName()

    # 초기 상태를 처리한다
    pObjTbl = (m_pSobObj.GetSobAttr()).GetTriggerObjectTbl()
    InitState( pObjTbl.byDefMainState, pObjTbl.byDefSubState)

def SobTargetSelectEventHandler(self, pMsg) -> None:
    pSobTargetSelect = SNtlEventSobTargetSelect( pMsg.pData )
    if m_pSobObj.GetSerialID() == pSobTargetSelect.hSerialId:
        CreatePLTargetMark()

def SobAttackSelectEventHandler(self, pMsg) -> None:
    CreatePLTargetMark()

def SobTargetSelectReleaseEventHandler(self, pMsg) -> None:
    DeletePLTargetMark()

def SobQuestMark(self, pMsg) -> None:
    pQuestMark = SNtlEventQuestMark( pMsg.pData )
    if pQuestMark.byMarkType == EQuestMarkNew:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_NEW)
    elif pQuestMark.byMarkType == EQuestMarkProgress:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_PROGRESS)
    elif pQuestMark.byMarkType == EQuestMarkReward:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_REWARD)
    elif pQuestMark.byMarkType == EQuestMarkVisit:
        CreatePLQuestMark(NTL_VID_QUEST_MARK_VISIT)
    else:
        DeletePLQuestMark()

def SobUpdateState(self, pMsg) -> None:
    # 업데이트된 상태 처리를 수행한다
    pSobTObjUpdateState = SNtlEventTObjectUpdateState(pMsg.pData)
    UpdateState( pSobTObjUpdateState.byMainState, pSobTObjUpdateState.bySubState, pSobTObjUpdateState.uiStateTime )

def SobAnimEnd(self, pMsg) -> None:
    m_bPlay = True
    m_fPlayTime = 0.

def PlayAnimChain(self, byMainState, listAnim) -> None:
    if listAnim.empty():
        return

    m_byMainState = byMainState
    m_AnimChain = listAnim

    m_bPlay = True
    m_fPlayTime = 0.

def SetPosition(self, pPos) -> None:
    if m_pPLObject:
        m_pPLObject.SetPosition(pPos)

def SetDirection(self, pDir) -> None:
    if m_pPLObject:
        fAngle = CNtlMath.LineToAngleY(pDir)
        m_pPLObject.SetRotate( 0.0, fAngle, 0.0 )

def GetDirection(self) -> "RwV3d":
    if m_pPLObject:
        return m_pPLObject.GetDirection()

    return CNtlSobProxy.GetDirection()

def SetAngleY(self, fAngle) -> None:
    if m_pPLObject:
        m_pPLObject.SetRotate( 0.0, fAngle, 0.0 )

def EnableVisible(self, bEnable) -> None:
    Fade(bEnable)

def GetPLEntityWidth(self) -> "RwReal":
    return m_fObjectWidth


def GetPLEntityHeight(self) -> "RwReal":
    return m_fObjectHeight


def GetPLEntityDepth(self) -> "RwReal":
    return m_fObjectDepth

def EnableNameVisible(self, bVisible) -> None:
    if m_pObjName:
        m_pObjName.SetVisible(bVisible)

def SetNameColor(self, pwcName, color) -> None:
    if m_pObjName:
        m_pObjName.SetNameColor(pwcName, color)

def IsScouterObject(self) -> "RwBool":
    return (m_pSobObj).IsScouterObject()

def IsTLQObject(self) -> "RwBool":
    return (m_pSobObj).IsTLQObject()

def IsPIDObject(self) -> "RwBool":
    return (m_pSobObj).IsPIDObject()

def IsDojoSealObject(self) -> "RwBool":
    return (m_pSobObj).IsDojoSealObject()

def InitState(self, byMainState, bySubState) -> None:
    if byMainState >= DBO_MAX_OBJECT_STATE:
        return

    # Main state process

    # If it is a PID object, the control for the Visible will be set to the current avatar's party
    # The state is determined by the type of the party instance.
    if IsPIDObject():
        m_byMainState = byMainState

        UpdatePIDObject( PID_STAND_TIME + 1. )
    else:
        if m_byMainState != byMainState:
            m_byMainState = byMainState

            if IsDojoSealObject():
                CreateDojoSealEffect( m_byMainState )

            m_AnimChain.clear()

            pObjTbl = (m_pSobObj.GetSobAttr()).GetTriggerObjectTbl()

            i = 0

            while i < DBO_MAX_OBJECT_STATE_ANIMATION and pObjTbl.abyState[byMainState][i] != 255:
                m_AnimChain.push_back( pObjTbl.abyState[byMainState][i] )
                i += 1

            if not m_AnimChain.empty():
                # In the initial state, only the animation at the end of the animation chain is output.
                while m_AnimChain.size() != 1:
                    m_AnimChain.pop_front()

                m_bPlay = True
            else:
                DBO_WARNING_MESSAGE("Trigger object animation chain empty. " << m_pPLObject.GetName() << " m_byMainState: " << m_byMainState)

                m_bPlay = False

            m_fPlayTime = 0.

    # Sub state processing
    m_bySubState = bySubState

    # Whether the object is Show / Hide

    # If the object is a Scouter object, the control on the Visible is invisible regardless of CS interaction
    # will start
    if IsScouterObject():
        EnableVisible( False )
    # In case of TLQ object, the control for Visible is not related to CS
    # Visibility is determined by quest progress
    elif IsTLQObject():
        UpdateTLQObject( TLQ_STAND_TIME + 1. )
    else:
        if m_byMainState == TOBJECT_STATE_NONE:
            EnableVisible( True )
        else:
            if (m_bySubState & (1<<TOBJECT_SUBSTATE_SHOW)) == (1<<TOBJECT_SUBSTATE_SHOW):
                EnableVisible( True )
            elif (m_bySubState & (1<<TOBJECT_SUBSTATE_SHOW)) != (1<<TOBJECT_SUBSTATE_SHOW):
                EnableVisible( False )

    if (m_bySubState & (1<<TOBJECT_SUBSTATE_UNSELECT)) == (1<<TOBJECT_SUBSTATE_UNSELECT):
        DeletePLTargetMark()
        m_pPLObject.SetAddColor( 0, 0, 0 )

def UpdateState(self, byMainState, bySubState, uiStateTime) -> None:
    if byMainState >= DBO_MAX_OBJECT_STATE:
        return

    # 메인 상태 처리

    # PID object인 경우 Visible에 대한 컨트롤은 CS 연동 상태와는 무관하게 현재 아바타 소속 파티의
    # 파티 인스턴전 타입에 의해 상태가 결정된다
    if IsPIDObject():
        m_byMainState = byMainState

        # Animation chain은 초기화 상태로 유지되어야 한다
    else:
        # 상태가 변경되었을 경우만 메인상태를 업데이트한다
        if m_byMainState != byMainState:
            m_byMainState = byMainState

            if IsDojoSealObject():
                CreateDojoSealEffect( m_byMainState )

            m_AnimChain.clear()

            pObjTbl = (m_pSobObj.GetSobAttr()).GetTriggerObjectTbl()

            fProgTime = uiStateTime / 1000.
            fPlayTime = FLT_MAX
            i = 0

            while i < DBO_MAX_OBJECT_STATE_ANIMATION and pObjTbl.abyState[byMainState][i] != 255:
                fProgTime -= m_pPLObject.GetAnimPlayTime( pObjTbl.abyState[byMainState][i] )

                # 트리거 오브젝트의 상태 진행 시간에 따라 Animation을 skipping한다
                if fProgTime < 0.:
                    if FLT_MAX == fPlayTime:
                        # 이벤트를 건너 뛰는 경우가 발생하는 듯 하여 우선 아래 주석 코드 대신 처음 부터 시작 하도록 처리 했음.
                        fPlayTime = 0.  # fProgTime + m_pPLObject->GetAnimPlayTime( pObjTbl->abyState[byMainState][i] );

                    m_AnimChain.push_back( pObjTbl.abyState[byMainState][i] )

                i += 1

            # 서버에서 트리거 오브젝트의 상태 진행 시간이 모든 Animation 길게 내려온 경우
            # 맨 마지막 Animation을 출력하도록 한다
            if m_AnimChain.empty() and i > 0:
                fPlayTime = 0.
                m_AnimChain.push_back( pObjTbl.abyState[byMainState][i-1] )

            if FLT_MAX == fPlayTime:
                NTL_ASSERTFAIL( "Invalid play time." << m_pPLObject.GetName() << fPlayTime << "\n" )

                m_bPlay = False
                m_fPlayTime = 0.
            else:
                m_bPlay = True
                m_fPlayTime = fPlayTime

    # 보조 상태 처리
    m_bySubState = bySubState

    # 오브젝트 Show / Hide 여부

    # Scouter object인 경우 Visible에 대한 컨트롤은 CS 연동 상태와는 무관하게 처리된다
    # 즉, Visibility에 대해서는 CS간에 연동되는 상태와 동기를 맞추지 않는다
    if IsScouterObject():
        pass  # TODO(snake): port the rest of this
        # 아무 것도 하지 않는다
    # TLQ object인 경우 Visible에 대한 컨트롤은 CS 연동 상태와는 무관하게 처리된다
    # 즉, Visibility에 대해서는 CS간에 연동되는 상태와 동기를 맞추지 않는다
    elif IsTLQObject():
        pass  # TODO(snake): port the rest of this
        # 아무 것도 하지 않는다
    else:
        if (m_bySubState & (1<<TOBJECT_SUBSTATE_SHOW)) == (1<<TOBJECT_SUBSTATE_SHOW):
            EnableVisible( True )
        elif (m_bySubState & (1<<TOBJECT_SUBSTATE_SHOW)) != (1<<TOBJECT_SUBSTATE_SHOW):
            EnableVisible( False )

    if (m_bySubState & (1<<TOBJECT_SUBSTATE_UNSELECT)) == (1<<TOBJECT_SUBSTATE_UNSELECT):
        DeletePLTargetMark()
        m_pPLObject.SetAddColor( 0, 0, 0 )

def UpdateTLQObject(self, fElapsed) -> None:
    # Trigger objects are created before the avatar
    # Exception handling for avatars not yet created l
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if None == pAvatar:
        return

    pQAgency = pAvatar.GetQuestAgency()
    if None == pQAgency:
        return

    if IsTLQObject():
        m_fTLQTime -= fElapsed
        if m_fTLQTime > 0.:
            return
        m_fTLQTime = TLQ_STAND_TIME

        pObjTbl = ((m_pSobObj).GetSobAttr()).GetTriggerObjectTbl()

        bRet = False

        if pObjTbl.minQuestId != NTL_TS_T_ID_INVALID and pObjTbl.maxQuestId != NTL_TS_T_ID_INVALID:
            for tID in range(pObjTbl.minQuestId, pObjTbl.maxQuestId + 1):
                pCtrl = pQAgency.FindProgressTrigger( tID )

                if pCtrl:
                    bRet |= (not pCtrl.IsError() and not pCtrl.IsFailed() ? True : False)

        if bRet:
            EnableVisible( True )
        else:
            EnableVisible( False )

def UpdatePIDObject(self, fElapsed) -> None:
    # 트리거 오브젝트의 경우 아바타 보다 먼저 생성되므로
    # 아바타가 아직 생성되지 않은 경우에 대한 예외처리l
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if None == pAvatar:
        return

    pParty = pAvatar.GetParty()
    if None == pParty:
        return

    # Animation chain이 비어 있는 경우에 한해 새로운 Animation chain을 구성한다
    if IsPIDObject() and m_AnimChain.empty():
        byDngState: "RwUInt8" = None
        if pParty.GetLeaderHandle() != INVALID_SERIAL_ID:
            byDngState = pParty.GetPartyDungeonState()
        else:
            byDngState = PARTY_DUNGEON_STATE_NORMAL

        pObjTbl = (m_pSobObj.GetSobAttr()).GetTriggerObjectTbl()

        i = 0

        while i < DBO_MAX_OBJECT_STATE_ANIMATION and pObjTbl.abyState[byDngState][i] != 255:
            m_AnimChain.push_back( pObjTbl.abyState[byDngState][i] )
            i += 1

        # 초기 상태에서는 Animation chain의 맨 뒤 애니매이션만 출력한다.
        if not m_AnimChain.empty():
            while m_AnimChain.size() != 1:
                m_AnimChain.pop_front()

            m_bPlay = True
            m_fPlayTime = 0.
        else:
            NTL_ASSERTFAIL( "Trigger object animation chain empty." << m_pPLObject.GetName() << byDngState << "\n" )

            m_bPlay = False
            m_fPlayTime = 0.

def PlayAnimation(self, fPlayTime) -> None:
    if not m_AnimChain.empty() and m_pPLObject:
        iAniID = m_AnimChain.front()
        m_AnimChain.pop_front()

        # In the animation chain, only the last animation works as LOOP
        if not m_pPLObject.SetTriggerAnimation( iAniID, fPlayTime, m_AnimChain.empty() ? True : False ):
            pass  # TODO(snake): port the rest of this
            #DBO_WARNING_MESSAGE( "Trigger object animation play failed " << m_pPLObject->GetName() << iAniID << fPlayTime << "\n" );

def Fade(self, bFadeIn) -> None:
    if bFadeIn:
        m_sFadeInOutInfo.fDestAlpha = 255.0
    else:
        m_sFadeInOutInfo.fDestAlpha = 0.0

def UpdateFadeInOut(self, fElapsed) -> None:
    # 현재의 Alpha 값 판단
    m_sFadeInOutInfo.fCurAlpha = CNtlMath.Range( m_sFadeInOutInfo.fCurAlpha, 0.0, 255.0 )
    m_sFadeInOutInfo.fDestAlpha = CNtlMath.Range( m_sFadeInOutInfo.fDestAlpha, 0.0, 255.0 )

    if m_sFadeInOutInfo.fDestAlpha != m_sFadeInOutInfo.fCurAlpha:
        bFadeIn = (m_sFadeInOutInfo.fDestAlpha - m_sFadeInOutInfo.fCurAlpha > 0) ? True : False

        # 자식 오브젝트들에 대한 Alpha 결정
        fAlpha = m_sFadeInOutInfo.fCurAlpha + ( bFadeIn ? FADE_RATIO * fElapsed : -1 * FADE_RATIO * fElapsed )
        m_sFadeInOutInfo.fCurAlpha = CNtlMath.Range( fAlpha, 0.0, 255.0 )

    # 자식 오브젝트들에 대한 Visual 결정
    m_sFadeInOutInfo.bShow = (m_sFadeInOutInfo.fCurAlpha != 0.0) ? True : False

    # 자식 오브젝트들에 대한 Alpha 및 Visual 설정
    CNtlSobProxy.EnableVisible( m_sFadeInOutInfo.bShow )

    if m_pPLObject:
        m_pPLObject.SetVisible( m_sFadeInOutInfo.bShow )
        m_pPLObject.SetAlpha(m_sFadeInOutInfo.fCurAlpha )

    if m_pObjName:
        m_pObjName.SetVisible( m_sFadeInOutInfo.bShow )
        m_pObjName.SetAlpha(m_sFadeInOutInfo.fCurAlpha )

    if m_pTargetMark:
        m_pTargetMark.SetVisible( m_sFadeInOutInfo.bShow )

    if m_pQuestMark:
        m_pQuestMark.SetVisible( m_sFadeInOutInfo.bShow )

    if m_pDojoSealEff:
        m_pDojoSealEff.SetVisible( m_sFadeInOutInfo.bShow )

def SetAlpha(self, byAlpha) -> None:
    CNtlSobProxy.SetAlpha(byAlpha)

    if m_pPLObject:
        m_pPLObject.SetAlpha(byAlpha)

def CreateShareTargetMark(self, bySlot, type) -> None:
    if not m_pShareTargetMark:
        m_pShareTargetMark = NTL_NEW CNtlShareTargetMark(m_pSobObj)

    m_pShareTargetMark.CreateShareTargetMark(bySlot, type)

def DeleteShareTargetMark(self) -> None:
    if not m_pShareTargetMark:
        return

    m_pShareTargetMark.DeleteShareTargetMark()

def SobShareTargetSelectHandler(self, msg) -> None:
    pData = msg.pData
    if pData.hSerialId == m_pSobObj.GetSerialID():
        # 기존 타겟 마크를 삭제하기 전에 현재 상태를 저장해둔다
        bTargetMode = m_pTargetMark ? True : False

        DeletePLTargetMark()

        if bTargetMode:
            CreateShareTargetMark(pData.bySlot, CNtlShareTargetMark.SHARE_TARGET_TARGET)
        else:
            CreateShareTargetMark(pData.bySlot, CNtlShareTargetMark.SHARE_TARGET_NORMAL)

def SobShareTargetReleaseHandler(self, msg) -> None:
    pData = msg.pData
    if pData.hSerialId == m_pSobObj.GetSerialID():
        DeleteShareTargetMark()
