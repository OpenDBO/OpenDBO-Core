# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConcept.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConcept.cpp` (751 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)

# simulation
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)


# World Concept Controller
from NtlWorldConceptPVP import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)
from NtlWorldConceptTrade import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBC import *  # noqa: F403 (it is fine)
from NtlWorldConceptPrivateShop import *  # noqa: F403 (it is fine)
from NtlWorldConceptTMQ import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
from NtlWorldConceptRB import *  # noqa: F403 (it is fine)
from NtlWorldConceptDirect import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlWorldConceptPartyDungeon import *  # noqa: F403 (it is fine)
from NtlWorldConceptTLQ import *  # noqa: F403 (it is fine)
from NtlWorldConceptScramble import *  # noqa: F403 (it is fine)
from NtlWorldConceptFreePvpZone import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBScramble import *  # noqa: F403 (it is fine)
from NtlWorldConceptCCBD import *  # noqa: F403 (it is fine)
from NtlWorldConceptDWC import *  # noqa: F403 (it is fine)
from NtlWorldConceptMascotExSkill import *  # noqa: F403 (it is fine)



CNtlWorldConcept* CNtlWorldConcept.m_pInstance = None

def GetInstance(self) -> "CNtlWorldConcept":
    return m_pInstance

def __init__(self):
    NTL_ASSERT(m_pInstance == None, "CNtlWorldConcept::CNtlWorldConcept")

    m_pInstance = self

    m_bActionEnable = True
    m_bIsNightOn = False


    m_bHasTutorialWorldConcept = False

def __del__(self):
    m_pInstance = None

    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = *it
        NTL_DELETE(pController)

    m_listController.clear()


def Create(self) -> "RwBool":
    LinkMsg(g_EventNightEffect)
    LinkMsg(g_EventTLCondition)
    LinkMsg(g_EventDirectionNfy)
    LinkMsg(g_EventTLMouseInputLockUnlock)
    LinkMsg(g_EventTLKeyboardInputLockUnlock)
    LinkMsg(g_EventTLAttackLockUnlock)
    LinkMsg(g_EventSobTargetInfoUpdate)
    LinkMsg(g_EventSobAttack)
    LinkMsg(g_EventSobSkillAction)
    LinkMsg(g_EventTLDisableMinimap)
    LinkMsg(g_EventTLEnableSkip)
    LinkMsg(g_EventDojo)

    return True

def Destroy(self) -> None:
    UnLinkMsg(g_EventNightEffect)
    UnLinkMsg(g_EventTLCondition)
    UnLinkMsg(g_EventDirectionNfy)
    UnLinkMsg(g_EventTLMouseInputLockUnlock)
    UnLinkMsg(g_EventTLKeyboardInputLockUnlock)
    UnLinkMsg(g_EventTLAttackLockUnlock)
    UnLinkMsg(g_EventSobTargetInfoUpdate)
    UnLinkMsg(g_EventSobAttack)
    UnLinkMsg(g_EventSobSkillAction)
    UnLinkMsg(g_EventTLDisableMinimap)
    UnLinkMsg(g_EventTLEnableSkip)
    UnLinkMsg(g_EventDojo)

def Reset(self) -> None:
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = *it
        NTL_DELETE(pController)

    m_listController.clear()


def Update(self, fElapsed) -> None:
    it: "ListController.iterator" = None
    while True:  # was: for(it = m_listController.begin(); it != m_listController.end();)  TODO(snake): figure out what this loop does
        (*it).Update(fElapsed)
        if (*it).GetState() == WORLD_STATE_NONE:
            pController = *it
            NTL_DELETE(pController)
            it = m_listController.erase(it)

        else:
            it += 1

def AddWorldPlayConcept(self, ePlayConcept) -> None:
    pController = FindGradeExtController( ePlayConcept )
    NTL_ASSERT(pController == None, "CNtlWorldConcept::AddWorldPlayConcept : same grade controller is exist !!!" << ePlayConcept )

    match ePlayConcept:
        case WORLD_PLAY_TUTORIAL:
            pController = NTL_NEW CNtlWorldConceptTutorial()
        break
        case WORLD_PLAY_TIME_MACHINE:
            pController = NTL_NEW CNtlWorldConceptTMQ()
        break
        case WORLD_PLAY_RANK_BATTLE:
            pController = NTL_NEW CNtlWorldConceptRB()
        break
        # 2008-06-13 by Kell
        case WORLD_PLAY_T_BUDOKAI:
            pController = NTL_NEW CNtlWorldConceptTB()
        break
        case WORLD_PLAY_FREEPVP:
            pController = NTL_NEW CNtlWorldConceptPVP()
        break
        case WORLD_PLAY_NPC_COMMU:
            pController = NTL_NEW CNtlWorldConceptNPCCOMMU()
        break
        case WORLD_PLAY_TRADE:
            pController = NTL_NEW CNtlWorldConceptTrade()
        break
        case WORLD_PLAY_DRAGONBALL_COLLECT:
            pController = NTL_NEW CNtlWorldConceptDBC()
        break
        case WORLD_PLAY_PRIVATESHOP:
            pController = NTL_NEW CNtlWorldConceptPrivateShop()
        break
        case WORLD_PLAY_PRIVATESHOP_VISITOR:
            pController = NTL_NEW CNtlWorldConceptPrivateShopVisitor()
        break
        case WORLD_PLAY_DIRECT:
            pController = NTL_NEW CNtlWorldConceptDirect()
        break
        case WORLD_PLAY_PARTY_DUNGEON:
            pController = NTL_NEW CNtlWorldConceptPartyDungeon()
        break
        case WORLD_PLAY_TLQ:
            pController = NTL_NEW CNtlWorldConceptTLQ()
        break
        case WORLD_PLAY_DOJO_SCRAMBLE:
            pController = NTL_NEW CNtlWorldConceptScramble()
        break
        case WORLD_PLAY_FREEPVP_ZONE:
            pController = NTL_NEW CNtlWorldConceptFreePvpZone()
        break
        case WORLD_PLAY_DRAGONBALL_SCRAMBLE:
            pController = NTL_NEW CNtlWorldConceptDBScramble()
        break
        case WORLD_PLAY_CCBD:
            pController = NTL_NEW CNtlWorldConceptCCBD()
        break
        case WORLD_PLAY_DWC:
            pController = NTL_NEW CNtlWorldConceptDWC()
        break
        case WORLD_PLAY_MASCOTEX_SKILL:
            pController = NTL_NEW CNtlWorldConceptMascotExSkill()
        break
        case _:
            NTL_ASSERTFAIL("CNtlWorldConcept::AddWorldPlayConcept : find not id !!!")
        break

    m_listController.push_back(pController)

    pController.SetConceptType(ePlayConcept)
    pController.ChangeState(WORLD_STATE_ENTER)

    if WORLD_PLAY_TUTORIAL != ePlayConcept and IsGrade(WORLD_CONCEPT_FIRST_GRADE, ePlayConcept):
        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_LEAVE_MAIN_WORLD_CONCEPT)

def RemoveWorldPlayConcept(self, ePlayConcept) -> None:
    bIncIter: "RwBool" = None

    it: "ListController.iterator" = None
    while True:  # was: for(it = m_listController.begin(); it != m_listController.end();)  TODO(snake): figure out what this loop does
        bIncIter = True

        if (*it).GetConceptType() == ePlayConcept:
            (*it).ChangeState(WORLD_STATE_EXIT)
            if (*it).GetState() == WORLD_STATE_NONE:
                pController = *it
                NTL_DELETE(pController)
                it = m_listController.erase(it)

                bIncIter = False

        if bIncIter:
            it += 1

def DeleteGradeWorldPlayConcept(self, uiGrade) -> None:
    it: "ListController.iterator" = None
    while True:  # was: for(it = m_listController.begin(); it != m_listController.end();)  TODO(snake): figure out what this loop does
        uiConceptType = (*it).GetConceptType()
        if ( uiGrade >> 4 ) == ( uiConceptType >> 4 ):
            (*it).ChangeState(WORLD_STATE_EXIT)
            pController = *it
            NTL_DELETE(pController)
            it = m_listController.erase(it)
        else:
            it += 1


def FindGradeExtController(self, uiGrade) -> "CNtlWorldConceptController":
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        uiConceptType = (*it).GetConceptType()
        if ( uiGrade >> 4 ) == ( uiConceptType >> 4 ):
            return (*it)

    return None


def GetWorldConceptController(self, eWorldConcept) -> "CNtlWorldConceptController":
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        if (*it).GetConceptType() == eWorldConcept:
            return (*it)

    return None

def EnableAction(self, bEnable) -> None:
    m_bActionEnable = bEnable

def IsEnableAction(self, eAction, bUnknown=False*/) -> "RwBool":
    if not m_bActionEnable:
        return False

    # to do
    match eAction:
        case E_ACTION_CHARGING:
            pass  # TODO(snake): port the rest of this

        break

    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        if not (*it).IsEnableAction(eAction):
            return False

    return True

def BeforeLoadingDirect(self) -> None:
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        (*it).BeforeLoadingDirect()

def AfterLoadingDirect(self) -> None:
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        (*it).AfterLoadingDirect()

def IsBeforeLoadingDirect(self) -> "RwBool":
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        if not (*it).IsBeforeLoadingDirect():
            return False

    return True

def IsAfterLoadingDirect(self) -> "RwBool":
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        if not (*it).IsBeforeLoadingDirect():
            return False

    return True

def IsGrade(self, uiGrade, ePlayType) -> "RwBool":
    if BIT_FLAG_TEST(uiGrade, ePlayType):
        return True

    return False

def HasTutorialWorldConcept(self) -> "RwBool":
    return m_bHasTutorialWorldConcept

def SetHaveTutorialWorldConcept(self, bHave) -> None:
    m_bHasTutorialWorldConcept = bHave

def HandleEvents(self, pMsg) -> None:
    # DBC의 Night Effect를 적용한다.
    if pMsg.Id == g_EventNightEffect:
        pNightEffect = SNtlEventNightEffect(pMsg.pData)
        if pNightEffect.bOn and not m_bIsNightOn:  # 현재 Night 상태가 아닌 경우에만 호출된다
            GetSceneManager().GetWorld().OnDragonSkyAppearence(True)
            LuaExec_DragonDNEnter()  # lua script 호출
            m_bIsNightOn = True
        elif not pNightEffect.bOn and m_bIsNightOn:  # 현재 Night 상태가 아닌 경우에는 호출되지 않는다.
            GetSceneManager().GetWorld().OnDragonSkyAppearence(False)
            GetDnController().AddDNNodeCurrentStart(0.0, 3.0, 0)
            m_bIsNightOn = False

    it = m_listController.begin()
    while True:  # was: for(; it != m_listController.end(); ++it)  TODO(snake): figure out what this loop does
        (*it).HandleEvents( pMsg )


def IsActivePlayConcept(self, ePlayConcept) -> "RwBool":
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        if (*it).GetConceptType() == ePlayConcept:
            return True

    return False

def IsActivePlayGrade(self, uiGrade) -> "RwBool":
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        if ((*it).GetConceptType() >> 4 ) == ( uiGrade >> 4 ):
            return True

    return False


def IsMoveableArea(self, pActor, pPos, pDestPos) -> "RwBool":
    pController = FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
    if pController == None:
        return True

    return pController.IsMoveableArea(pActor, pPos, pDestPos)

def IsVisiblePCInCinematic(self, arg1) -> "RwBool":
    pController = FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
    if pController:
        return pController.IsVisiblePCInCinematic()

    pController = FindGradeExtController(WORLD_CONCEPT_SECOND_GRADE)
    if pController:
        return pController.IsVisiblePCInCinematic()

    pController = FindGradeExtController(WORLD_CONCEPT_THIRD_GRADE)
    if pController:
        return pController.IsVisiblePCInCinematic()

    # Default;
    return False

def CanUseSkill(self, hSerialID, uiResultCode) -> "RwBool":
    it: "ListController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        if not (*it).CanUseSkill(hSerialID, uiResultCode):
            return False

    return True


#
# 아바타의 타겟이 적인지 파악한다. (적은 Mob과 PVP 상대이다)
# \param pActor 타겟 Actor 객체의 포인터
# \param hTargetSerial 타겟 Actor 객체의 Serial ID
# return 타겟이 적인면 True를 반환하고, 아니면 False를 반환한다.
def IsEnemyTargetFromAvatarActor(self, pActor, hTargetSerial) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return False

    pSobObj = GetNtlSobManager().GetSobObject(hTargetSerial)
    if pSobObj == None:
        return False

    return IsEnemyTargetFromAvatarActor(pActor, pSobObj)

def IsEnemyTargetFromAvatarActor(self, pActor, pSobObj) -> "RwBool":
    # to do
    #if (*(_DWORD*)(*(_DWORD*)(*(_DWORD*)(vF1F8 + 168) + 8) + 32) & 0x1000)
    #	return 1;

    uiTargetClassId = pSobObj.GetClassID()

    if uiTargetClassId == SLCLASS_MONSTER:  # 타겟이 몹이라면 무조건 TRUE
        return True

    # dragonball scramble participants (and their pets) outside of towns
    if (uiTargetClassId == SLCLASS_PLAYER or uiTargetClassId == SLCLASS_PET) and IsActivePlayConcept(WORLD_PLAY_DRAGONBALL_SCRAMBLE):
        pWorldConceptDBS = GetWorldConceptController(WORLD_PLAY_DRAGONBALL_SCRAMBLE)
        if pWorldConceptDBS and pWorldConceptDBS.IsAttackableEnemy(pSobObj):
            return True
    elif uiTargetClassId == SLCLASS_PLAYER:  # 타겟이 Player라면 PVP상태의 타겟만이 적이된다.
        if IsActivePlayConcept(WORLD_PLAY_FREEPVP_ZONE):
            pWorldConceptPvpZone = GetWorldConceptController(WORLD_PLAY_FREEPVP_ZONE)

            if pWorldConceptPvpZone:
                if pWorldConceptPvpZone.GetState() != WORLD_STATE_IDLE:
                    return False

                pSobPlayer = CNtlSobPlayer(pSobObj)
                if pSobPlayer:
                    pSobPlayerAttr = CNtlSobPlayerAttr(pSobPlayer.GetSobAttr())

                    stateid = Logic_GetActorStateId(pSobPlayer)
                    if stateid != NTL_FSMSID_FAINTING and stateid != NTL_FSMSID_DIE and pSobPlayerAttr.GetIsInFreePvpZone():
                        return True

            return False
        elif IsActivePlayConcept(WORLD_PLAY_FREEPVP):
            pWorldConceptPVP = GetWorldConceptController(WORLD_PLAY_FREEPVP)

            if pWorldConceptPVP:
                if pWorldConceptPVP.GetState() != WORLD_STATE_IDLE:
                    return False

                if pSobObj.GetSerialID() == pWorldConceptPVP.GetFreePvPTarget():
                    return True
                else:
                    return False
            else:
                return False
        elif IsActivePlayConcept(WORLD_PLAY_RANK_BATTLE):
            if GetNtlSLGlobal().GetSobAvatar().GetRankBattle().IsAttackableEnemy(pSobObj.GetSerialID()):
                return True
            else:
                return False
        elif IsActivePlayConcept(WORLD_PLAY_T_BUDOKAI):
            pWorldConceptTB = CNtlWorldConceptTB(GetWorldConceptController(WORLD_PLAY_T_BUDOKAI))

            if not pWorldConceptTB or pWorldConceptTB.GetState() != WORLD_STATE_IDLE:
                return False

            if pWorldConceptTB.IsAttackableEnemy(pSobObj.GetSerialID()):
                return True
            else:
                return False
        elif IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            pWorldConceptScramble = GetWorldConceptController(WORLD_PLAY_DOJO_SCRAMBLE)

            if pWorldConceptScramble:
                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                if not pAvatar:
                    return False

                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()

                if pSCRAMBLE_INFO.eDojoState != eDBO_DOJO_STATUS_START:
                    return False

                if pWorldConceptScramble.GetState() != WORLD_STATE_IDLE:
                    return False

                if pWorldConceptScramble.IsAttackableEnemy(pSobObj.GetSerialID()):
                    return True
                else:
                    return False
            else:
                return False
    elif uiTargetClassId == SLCLASS_PET:  # 타겟이 Pet이고, PVP상태의 적이 pet의 주인인경우에만 적이 된다.
        hTargetOwnerSerial = pSobObj.GetOwnerID()

        if hTargetOwnerSerial == INVALID_SERIAL_ID:
            return False

        if IsActivePlayConcept(WORLD_PLAY_FREEPVP):
            pWorldConceptPVP = GetWorldConceptController(WORLD_PLAY_FREEPVP)

            if pWorldConceptPVP:
                if pWorldConceptPVP.GetState() != WORLD_STATE_IDLE:
                    return False

                if hTargetOwnerSerial == pWorldConceptPVP.GetFreePvPTarget():
                    return True
                else:
                    return False
            else:
                return False
        elif IsActivePlayConcept(WORLD_PLAY_RANK_BATTLE):
            if GetNtlSLGlobal().GetSobAvatar().GetRankBattle().IsAttackableEnemy(hTargetOwnerSerial):
                return True
            else:
                return False
        elif IsActivePlayConcept(WORLD_PLAY_T_BUDOKAI):
            pWorldConceptTB = CNtlWorldConceptTB(GetWorldConceptController(WORLD_PLAY_T_BUDOKAI))

            if not pWorldConceptTB or pWorldConceptTB.GetState() != WORLD_STATE_IDLE:
                return False

            if pWorldConceptTB.IsAttackableEnemy(hTargetOwnerSerial):
                return True
            else:
                return False
        elif IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            pWorldConceptScramble = GetWorldConceptController(WORLD_PLAY_DOJO_SCRAMBLE)

            if pWorldConceptScramble:
                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                if not pAvatar:
                    return False

                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()

                if pSCRAMBLE_INFO.eDojoState != eDBO_DOJO_STATUS_START:
                    return False

                if pWorldConceptScramble.GetState() != WORLD_STATE_IDLE:
                    return False

                if pWorldConceptScramble.IsAttackableEnemy(pSobObj.GetSerialID()):
                    return True
                else:
                    return False
            else:
                return False

    return False


def FindNearEnemyFromAvatarActor(self, pActor) -> "CNtlSobActor":
    # pvp platform
    if IsActivePlayConcept(WORLD_PLAY_FREEPVP_ZONE):
        pWorldConceptPVPZone = GetWorldConceptController(WORLD_PLAY_FREEPVP_ZONE)
        if not pWorldConceptPVPZone or pWorldConceptPVPZone.GetState() != WORLD_STATE_IDLE:
            return None

        return pWorldConceptPVPZone.GetNearAttackableEnemy(pActor)
    # freebattle
    elif IsActivePlayConcept( WORLD_PLAY_FREEPVP ):
        pWorldConceptPVP = GetWorldConceptController( WORLD_PLAY_FREEPVP )
        if not pWorldConceptPVP or pWorldConceptPVP.GetState() != WORLD_STATE_IDLE:
            return None

        return CNtlSobActor( GetNtlSobManager().GetSobObject( pWorldConceptPVP.GetFreePvPTarget() ) )
    # rank battle
    elif IsActivePlayConcept( WORLD_PLAY_RANK_BATTLE ):
        return GetNtlSLGlobal().GetSobAvatar().GetRankBattle().GetNearAttackableEnemy( pActor )
    # budokai
    elif IsActivePlayConcept( WORLD_PLAY_T_BUDOKAI ):
        pWorldConceptTB = CNtlWorldConceptTB( GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        if not pWorldConceptTB or pWorldConceptTB.GetState() != WORLD_STATE_IDLE:
            return None

        return pWorldConceptTB.GetNearAttackableEnemy( pActor )
    # dojo battle
    elif IsActivePlayConcept( WORLD_PLAY_DOJO_SCRAMBLE ):
        pWorldConcept = CNtlWorldConceptScramble( GetWorldConceptController( WORLD_PLAY_DOJO_SCRAMBLE ) )
        if not pWorldConcept or pWorldConcept.GetState() != WORLD_STATE_IDLE:
            return None

        return pWorldConcept.GetNearAttackableEnemy( pActor )
    # Judge the enemy in the normal state
    else:
        return Logic_GetAutoTarget(pActor)
