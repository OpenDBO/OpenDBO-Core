# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobManager.cpp` (1762 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

# shared
from NtlWorld import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlFrameSkipScheduler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlAnimEventData import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlAnimEventData import *  # noqa: F403 (it is fine)

from NtlPLCharacter import *  # noqa: F403 (it is fine)

# framework
from NtlTimer import *  # noqa: F403 (it is fine)

# simulation
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSobFactory import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSobWorldItem import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobMascotProxy import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSobStatusAnimSyncManager import *  # noqa: F403 (it is fine)
from NtlSobCharPerfController import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr.h____.._Added_to_detect_the_attribute_of_the_item_for_the_drop_filter import *  # noqa: F403 (it is fine)
from NtlStorageManager.h_____.._To_obatin_the_values_in_the_menu_from_use_for_filter import *  # noqa: F403 (it is fine)


CNtlSobManager* CNtlSobManager.m_pInstance = 0

RwReal CNtlSobManager.m_fOptionOutRange = 150


def __init__(self):
    NTL_ASSERT(m_pInstance == None, "Simulaiton object manager instance is not NULL")
    m_pInstance = self
    m_bActive = True
    m_fOptiionRangeTick = 0.0

    m_pAnimSyncManager = NTL_NEW CNtlSobStatusAnimSyncManager

    m_pCharPerfCtrl = NTL_NEW CNtlSobCharPerfController
    m_pMoveFrameSkip = NTL_NEW CNtlFrameSkipScheduler

def __del__(self):
    NTL_DELETE(m_pMoveFrameSkip)
    NTL_DELETE(m_pCharPerfCtrl)
    NTL_DELETE(m_pAnimSyncManager)

    m_pInstance = 0

def SetOptionOutRange(self, fRange) -> None:
    m_fOptionOutRange = fRange

def GetOptionOutRange(self) -> "RwReal":
    return m_fOptionOutRange


def GetInstance(self) -> "CNtlSobManager":
    return m_pInstance

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobManager::Create")

    CNtlFSMStateBase.Terminate(False)

    LinkMsg(g_EventUpdateTick, 0, SLUPDATE_PRIORITY_SOB)

    LinkMsg(g_EventActionMapSkillUse)

    LinkMsg(g_EventSobTargetSelect)
    LinkMsg(g_EventSobTargetSelectRelease)  # required to remove the yellow effect from selected target
    LinkMsg(g_EventSobAttackMarkRelease)
    LinkMsg(g_EventSobTargetMarkSelect)
    LinkMsg(g_EventSobTargetMarkRelease)
    LinkMsg(g_EventSobGotFocus)
    LinkMsg(g_EventSobLostFocus)
    LinkMsg(g_EventSobAttackSelect)
    LinkMsg(g_EventSobCreate)
    LinkMsg(g_EventSobDelete)
    LinkMsg(g_EventSobSummonPetSpawnSync)
    LinkMsg(g_EventSobMove)
    LinkMsg(g_EventSobMoveSync)
    LinkMsg(g_EventSobMoveCollision)
    LinkMsg(g_EventSobMoveCollisionEnd)
    LinkMsg(g_EventSobChangeHeading)
    LinkMsg(g_EventSobSecondDestMove)
    LinkMsg(g_EventSobSplineMove)
    LinkMsg(g_EventSobAdjustMovePosition)
    LinkMsg(g_EventSobDash)
    LinkMsg(g_EventSobFollowMove)
    LinkMsg(g_EventSobMoveStop)
    LinkMsg(g_EventSobDirectionFloat)
    LinkMsg(g_EventSobAdjustMove)
    LinkMsg(g_EventSobStanding)
    LinkMsg(g_EventSobFightingMode)
    LinkMsg(g_EventSobAttack)
    LinkMsg(g_EventSobSpecialAttack)
    LinkMsg(g_EventSobSendAttackEnd)
    LinkMsg(g_EventSobAttacked)
    LinkMsg(g_EventSobPetBeginAttack)
    LinkMsg(g_EventSobHit)
    LinkMsg(g_EventSobAttackFollow)
    LinkMsg(g_EventSobJump)
    LinkMsg(g_EventSobJumpDirection)
    LinkMsg(g_EventSobJumpEnd)
    LinkMsg(g_EventSobSit)
    LinkMsg(g_EventSobPrivateShop)
    LinkMsg(g_EventPrivateShopState)
    LinkMsg(g_EventSobConvertClass)
    LinkMsg(g_EventSobChangeAdult)
    LinkMsg(g_EventCharTitleSelectNfy)
    LinkMsg(g_EventSobDirectPlay)
    LinkMsg(g_EventSobAnimPlay)
    LinkMsg(g_EventSobMascotEmotion)
    LinkMsg(g_EventShareTargetSelect)
    LinkMsg(g_EventShareTargetRelease)
    LinkMsg(g_EventTenkaichiMarking)
    LinkMsg(g_EventSobEventTitleEffect)
    LinkMsg(g_EventSobPushingNfy)
    LinkMsg(g_EventSobGuardCrush)
    LinkMsg(g_EventSobMovePatternSync)
    LinkMsg(g_EventSobAirJump)
    LinkMsg(g_EventSobAirAccel)

    LinkMsg(g_EventSobItemAdd)
    LinkMsg(g_EventSobItemDelete)
    LinkMsg(g_EventSobItemSort)
    LinkMsg(g_EventSobItemMove)
    LinkMsg(g_EventSobItemStackMove)
    LinkMsg(g_EventSobEquipChange)
    LinkMsg(g_EventSobItemUpdate)
    LinkMsg(g_EventSobItemUseAction)
    LinkMsg(g_EventSobItemCancel)
    LinkMsg(g_EventSobItemUseResFailed)
    LinkMsg(g_EventSobItemCasting)

    LinkMsg(g_EventChangeGuildName)
    LinkMsg(g_EventChangeGuildEmblem)

    LinkMsg(g_EventSobQuestItemAdd)
    LinkMsg(g_EventSobQuestItemDelete)
    LinkMsg(g_EventSobQuestItemMove)
    LinkMsg(g_EventSobQuestItemUpdate)

    LinkMsg(g_EventQuestMark)

    LinkMsg(g_EventSobSkillCancel)
    LinkMsg(g_EventSobSkillAffectingCancel)
    LinkMsg(g_EventSobSkillCasting)
    LinkMsg(g_EventSobSkillAction)
    LinkMsg(g_EventSobSkillActioned)
    LinkMsg(g_EventSobSkillResult)
    LinkMsg(g_EventSobSkillAdd)
    LinkMsg(g_EventSobSkillUpgrade)
    LinkMsg(g_EventSobSkillResetOne)
    LinkMsg(g_EventSobHTBSkillAdd)
    LinkMsg(g_EventSobHTBSkillAction)
    LinkMsg(g_EventSobSocialAction)
    LinkMsg(g_EventBotCaution_Nfy)
    LinkMsg(g_EventBotHelpMe_Nfy)

    LinkMsg(g_EventSobBuffAdd)
    LinkMsg(g_EventSobBuffDrop)
    LinkMsg(g_EventSobBuffRefreshAll)
    LinkMsg(g_EventSobBuffActivate)
    LinkMsg(g_EventSobBuffAutoRecover)

    LinkMsg(g_EventSobStateTransition)
    LinkMsg(g_EventSobServerUpdateState)
    LinkMsg(g_EventSobServerUpdateCondition)
    LinkMsg(g_EventSobServerUpdateAspect)
    LinkMsg(g_EventSobFainting)
    LinkMsg(g_EventSobUpdateLPStatusNfy)

    LinkMsg(g_EventSobGetState)
    LinkMsg(g_EventSobGetFightingMode)
    LinkMsg(g_EventSobGetAirMode)

    LinkMsg(g_EventShowPlayerName)
    LinkMsg(g_EventAnimEnd)
    LinkMsg(g_EventAnimHit)
    LinkMsg(g_EventAnimFootStep)
    LinkMsg(g_EventWeightTime)
    LinkMsg(g_EventAnimDirect)
    LinkMsg(g_EventSubWeaponActive)
    LinkMsg(g_EventSubWeaponDeActive)
    LinkMsg(g_EventSummon)
    LinkMsg(g_EventAlpha)
    LinkMsg(g_EventTriDoodads)
    LinkMsg(g_EventAnimTMQ)
    LinkMsg(g_EventExplosion)
    LinkMsg(g_EventAnimPostEffect)
    LinkMsg(g_EventAnimColorChange)
    LinkMsg(g_EventAnimStretch)
    LinkMsg(g_EventAnimTrigger)
    LinkMsg(g_EventAnimSkillCancel)

    LinkMsg(g_EventTObjectUpdateState)
    LinkMsg(g_EventCreateEventObject)
    LinkMsg(g_EventThreadLoadingComplete)
    LinkMsg(g_EventCreateWorld)
    LinkMsg(g_EventSobCondConfused)
    LinkMsg(g_EventSobCondTerror)
    LinkMsg(g_EventGambleAniStart)
    LinkMsg(g_EventChangeNickName)
    LinkMsg(g_EventChangeCharName)
    LinkMsg(g_EventTransform)
    LinkMsg(g_EventMobTransform)
    LinkMsg(g_EventTransformCandy)
    LinkMsg(g_EventTransformRollingAttack)
    LinkMsg(g_EventSobVehicleStart)
    LinkMsg(g_EventSobVehicleEngine)
    LinkMsg(g_EventSobVehicleStunt)
    LinkMsg(g_EventDynamicObjectUpdateState)
    LinkMsg(g_EventSobTransformSequela)

    LinkMsg(g_EventCinematicScale)

    # event handler function link
    m_mapEventFunc[g_EventSobCreate.Get_pEventId()] = CNtlSobManager.SobCreateEventHandler
    m_mapEventFunc[g_EventSobDelete.Get_pEventId()] = CNtlSobManager.SobDeleteEventHandler
    m_mapEventFunc[g_EventUpdateTick.Get_pEventId()] = CNtlSobManager.UpdateTickEventHandler

    # Events to pass to the Sob object
    m_mapEventFunc[g_EventSobTargetSelect.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobTargetSelectRelease.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAttackMarkRelease.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAttackSelect.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobTargetMarkSelect.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobTargetMarkRelease.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobGotFocus.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobLostFocus.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSummonPetSpawnSync.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobMoveSync.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobMoveCollision.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobMoveCollisionEnd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobChangeHeading.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSecondDestMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobDirectionFloat.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSplineMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAdjustMovePosition.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobDash.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobFollowMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobMoveStop.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAdjustMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemAdd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemDelete.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemSort.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemUpdate.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemStackMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobEquipChange.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemUseAction.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobQuestItemAdd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobQuestItemDelete.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobQuestItemMove.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobQuestItemUpdate.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemCancel.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemUseResFailed.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobItemCasting.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobStanding.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobFightingMode.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAttack.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSpecialAttack.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAttacked.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSendAttackEnd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobPetBeginAttack.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobHit.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAttackFollow.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobJump.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobJumpDirection.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobJumpEnd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSit.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobPrivateShop.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobConvertClass.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobChangeAdult.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventCharTitleSelectNfy.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobDirectPlay.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAnimPlay.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobMascotEmotion.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventActionMapSkillUse.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillCancel.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillAffectingCancel.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillCasting.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillAction.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillActioned.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillResult.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillAdd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillUpgrade.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSkillResetOne.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobSocialAction.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobHTBSkillAdd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobHTBSkillAction.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobBuffAdd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobBuffDrop.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobBuffAutoRecover.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobBuffRefreshAll.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobBuffActivate.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobStateTransition.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobServerUpdateState.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobServerUpdateCondition.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobServerUpdateAspect.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobFainting.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobUpdateLPStatusNfy.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobGetState.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobGetFightingMode.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobGetAirMode.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventQuestMark.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventTObjectUpdateState.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventDynamicObjectUpdateState.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventBotCaution_Nfy.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventBotHelpMe_Nfy.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventShareTargetSelect.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventTenkaichiMarking.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobEventTitleEffect.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventGambleAniStart.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobPushingNfy.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobGuardCrush.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobMovePatternSync.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventChangeGuildName.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventAnimHit.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventAnimEnd.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventWeightTime.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSubWeaponActive.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSubWeaponDeActive.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSummon.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventAnimColorChange.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventAnimStretch.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventAnimTrigger.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventAnimSkillCancel.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventTransform.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventMobTransform.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventTransformCandy.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventTransformRollingAttack.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobVehicleStart.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobVehicleEngine.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobVehicleStunt.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventDynamicObjectUpdateState.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobTransformSequela.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAirJump.Get_pEventId()] = CNtlSobManager.SobEventHandler
    m_mapEventFunc[g_EventSobAirAccel.Get_pEventId()] = CNtlSobManager.SobEventHandler

    m_mapEventFunc[g_EventCinematicScale.Get_pEventId()] = CNtlSobManager.SobEventHandler

    #////////////////////////////////////////////////////////////////////////
    #Instead of passing directly to the Sob object,

    m_mapEventFunc[g_EventAnimFootStep.Get_pEventId()] = CNtlSobManager.AnimFootStepEventHandler
    m_mapEventFunc[g_EventAnimDirect.Get_pEventId()] = CNtlSobManager.AnimDirectEventHandler
    m_mapEventFunc[g_EventAlpha.Get_pEventId()] = CNtlSobManager.AlphaBlendEventHandler
    m_mapEventFunc[g_EventTriDoodads.Get_pEventId()] = CNtlSobManager.TriggerObjectEventHandler
    m_mapEventFunc[g_EventAnimTMQ.Get_pEventId()] = CNtlSobManager.TMQEventHandler
    m_mapEventFunc[g_EventExplosion.Get_pEventId()] = CNtlSobManager.ExplosionHandler
    m_mapEventFunc[g_EventAnimPostEffect.Get_pEventId()] = CNtlSobManager.PostEffectEventHandler
    m_mapEventFunc[g_EventChangeGuildEmblem.Get_pEventId()] = CNtlSobManager.SobPlayerChangeGuildEmblemHandler
    m_mapEventFunc[g_EventPrivateShopState.Get_pEventId()] = CNtlSobManager.SobPrivateShopStateEventHandler
    m_mapEventFunc[g_EventShareTargetRelease.Get_pEventId()] = CNtlSobManager.SobShareTargetReleaseHandler
    m_mapEventFunc[g_EventShowPlayerName.Get_pEventId()] = CNtlSobManager.PlayerNameVisibleEventHandler
    m_mapEventFunc[g_EventCreateEventObject.Get_pEventId()] = CNtlSobManager.EventObjectEventHandler
    m_mapEventFunc[g_EventThreadLoadingComplete.Get_pEventId()] = CNtlSobManager.EventObjectThreadLoadCompleteEventHandler
    m_mapEventFunc[g_EventCreateWorld.Get_pEventId()] = CNtlSobManager.EventCreateWorldHandler
    m_mapEventFunc[g_EventSobCondConfused.Get_pEventId()] = CNtlSobManager.SobCondConfusedEventHandler
    m_mapEventFunc[g_EventSobCondTerror.Get_pEventId()] = CNtlSobManager.SobCondTerrorEventHandler

    m_mapEventFunc[g_EventChangeCharName.Get_pEventId()] = CNtlSobManager.ChangeCharName
    m_mapEventFunc[g_EventChangeNickName.Get_pEventId()] = CNtlSobManager.SobEventHandler

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobManager::Destroy")

    CNtlFSMStateBase.Terminate(True)

    m_mapEventFunc.clear()

    # event unlink
    UnLinkMsg(g_EventSobVehicleStunt)
    UnLinkMsg(g_EventSobVehicleEngine)
    UnLinkMsg(g_EventSobVehicleStart)
    UnLinkMsg(g_EventMobTransform)
    UnLinkMsg(g_EventCinematicScale)
    UnLinkMsg(g_EventTransform)
    UnLinkMsg(g_EventTransformCandy)
    UnLinkMsg(g_EventTransformRollingAttack)
    UnLinkMsg(g_EventSobTransformSequela)
    UnLinkMsg(g_EventUpdateTick)
    UnLinkMsg(g_EventActionMapSkillUse)
    UnLinkMsg(g_EventSobTargetSelect)
    UnLinkMsg(g_EventSobTargetSelectRelease)
    UnLinkMsg(g_EventSobAttackMarkRelease)
    UnLinkMsg(g_EventSobTargetMarkSelect)
    UnLinkMsg(g_EventSobTargetMarkRelease)
    UnLinkMsg(g_EventSobGotFocus)
    UnLinkMsg(g_EventSobLostFocus)
    UnLinkMsg(g_EventSobAttackSelect)
    UnLinkMsg(g_EventSobCreate)
    UnLinkMsg(g_EventSobDelete)
    UnLinkMsg(g_EventSobSummonPetSpawnSync)
    UnLinkMsg(g_EventSobMove)
    UnLinkMsg(g_EventSobMoveSync)
    UnLinkMsg(g_EventSobMoveCollision)
    UnLinkMsg(g_EventSobMoveCollisionEnd)
    UnLinkMsg(g_EventSobChangeHeading)
    UnLinkMsg(g_EventSobSecondDestMove)
    UnLinkMsg(g_EventSobSplineMove)
    UnLinkMsg(g_EventSobAdjustMovePosition)
    UnLinkMsg(g_EventSobDash)
    UnLinkMsg(g_EventSobFollowMove)
    UnLinkMsg(g_EventSobMoveStop)
    UnLinkMsg(g_EventSobDirectionFloat)
    UnLinkMsg(g_EventSobAdjustMove)
    UnLinkMsg(g_EventSobStanding)
    UnLinkMsg(g_EventSobFightingMode)
    UnLinkMsg(g_EventSobAttack)
    UnLinkMsg(g_EventSobSpecialAttack)
    UnLinkMsg(g_EventSobSendAttackEnd)
    UnLinkMsg(g_EventSobAttacked)
    UnLinkMsg(g_EventSobPetBeginAttack)
    UnLinkMsg(g_EventSobHit)
    UnLinkMsg(g_EventSobAttackFollow)
    UnLinkMsg(g_EventSobJump)
    UnLinkMsg(g_EventSobJumpDirection)
    UnLinkMsg(g_EventSobJumpEnd)
    UnLinkMsg(g_EventSobSit)
    UnLinkMsg(g_EventSobPrivateShop)
    UnLinkMsg(g_EventPrivateShopState)
    UnLinkMsg(g_EventSobConvertClass)
    UnLinkMsg(g_EventSobChangeAdult)
    UnLinkMsg(g_EventCharTitleSelectNfy)
    UnLinkMsg(g_EventSobDirectPlay)
    UnLinkMsg(g_EventSobAnimPlay)
    UnLinkMsg(g_EventSobMascotEmotion)
    UnLinkMsg(g_EventShareTargetSelect)
    UnLinkMsg(g_EventShareTargetRelease)
    UnLinkMsg(g_EventTenkaichiMarking)

    UnLinkMsg(g_EventSobEventTitleEffect)

    UnLinkMsg(g_EventSobPushingNfy)
    UnLinkMsg(g_EventSobGuardCrush)
    UnLinkMsg(g_EventSobMovePatternSync)
    UnLinkMsg(g_EventSobAirJump)
    UnLinkMsg(g_EventSobAirAccel)

    UnLinkMsg(g_EventSobItemAdd)
    UnLinkMsg(g_EventSobItemDelete)
    UnLinkMsg(g_EventSobItemSort)
    UnLinkMsg(g_EventSobItemMove)
    UnLinkMsg(g_EventSobItemStackMove)
    UnLinkMsg(g_EventSobEquipChange)
    UnLinkMsg(g_EventSobItemUpdate)
    UnLinkMsg(g_EventSobItemUseAction)
    UnLinkMsg(g_EventSobItemCancel)
    UnLinkMsg(g_EventSobItemUseResFailed)
    UnLinkMsg(g_EventSobItemCasting)

    UnLinkMsg(g_EventChangeGuildName)
    UnLinkMsg(g_EventChangeGuildEmblem)

    UnLinkMsg(g_EventSobQuestItemAdd)
    UnLinkMsg(g_EventSobQuestItemDelete)
    UnLinkMsg(g_EventSobQuestItemMove)
    UnLinkMsg(g_EventSobQuestItemUpdate)

    UnLinkMsg(g_EventQuestMark)

    UnLinkMsg(g_EventSobSkillCancel)
    UnLinkMsg(g_EventSobSkillAffectingCancel)
    UnLinkMsg(g_EventSobSkillCasting)
    UnLinkMsg(g_EventSobSkillAction)
    UnLinkMsg(g_EventSobSkillActioned)
    UnLinkMsg(g_EventSobSkillResult)
    UnLinkMsg(g_EventSobSkillAdd)
    UnLinkMsg(g_EventSobSkillUpgrade)
    UnLinkMsg(g_EventSobSkillResetOne)
    UnLinkMsg(g_EventSobHTBSkillAdd)
    UnLinkMsg(g_EventSobHTBSkillAction)
    UnLinkMsg(g_EventSobSocialAction)

    UnLinkMsg(g_EventSobBuffAdd)
    UnLinkMsg(g_EventSobBuffDrop)
    UnLinkMsg(g_EventSobBuffRefreshAll)
    UnLinkMsg(g_EventSobBuffActivate)
    UnLinkMsg(g_EventSobBuffAutoRecover)

    UnLinkMsg(g_EventSobStateTransition)
    UnLinkMsg(g_EventSobServerUpdateState)
    UnLinkMsg(g_EventSobServerUpdateCondition)
    UnLinkMsg(g_EventSobServerUpdateAspect)
    UnLinkMsg(g_EventSobFainting)
    UnLinkMsg(g_EventSobUpdateLPStatusNfy)

    UnLinkMsg(g_EventSobGetState)
    UnLinkMsg(g_EventSobGetFightingMode)
    UnLinkMsg(g_EventSobGetAirMode)

    UnLinkMsg(g_EventShowPlayerName)
    UnLinkMsg(g_EventAnimFootStep)
    UnLinkMsg(g_EventAnimHit)
    UnLinkMsg(g_EventAnimEnd)
    UnLinkMsg(g_EventWeightTime)
    UnLinkMsg(g_EventAnimDirect)
    UnLinkMsg(g_EventSubWeaponActive)
    UnLinkMsg(g_EventSubWeaponDeActive)
    UnLinkMsg(g_EventSummon)
    UnLinkMsg(g_EventAlpha)
    UnLinkMsg(g_EventTriDoodads)
    UnLinkMsg(g_EventAnimTMQ)
    UnLinkMsg(g_EventExplosion)
    UnLinkMsg(g_EventAnimPostEffect)
    UnLinkMsg(g_EventAnimColorChange)
    UnLinkMsg(g_EventAnimStretch)
    UnLinkMsg(g_EventAnimTrigger)
    UnLinkMsg(g_EventAnimSkillCancel)

    UnLinkMsg(g_EventTObjectUpdateState)
    UnLinkMsg(g_EventDynamicObjectUpdateState)

    UnLinkMsg(g_EventCreateEventObject)
    UnLinkMsg(g_EventThreadLoadingComplete)
    UnLinkMsg(g_EventCreateWorld)

    UnLinkMsg(g_EventBotCaution_Nfy)
    UnLinkMsg(g_EventBotHelpMe_Nfy)

    UnLinkMsg(g_EventSobCondConfused)
    UnLinkMsg(g_EventSobCondTerror)

    UnLinkMsg(g_EventGambleAniStart)

    UnLinkMsg(g_EventChangeNickName)
    UnLinkMsg(g_EventChangeCharName)
    UnLinkMsg(g_EventDynamicObjectUpdateState)

    RemoveAllObject()

    NTL_RETURNVOID()

def Reset(self) -> None:
    CNtlFSMStateBase.Terminate(True)

    RemoveAllObject()
    SetActive(True)

def SetActive(self, bActive) -> None:
    m_bActive = bActive

def GetActive(self) -> "RwBool":
    return m_bActive

def UpdateOptionRangeOut(self, fElapsed) -> None:
    m_fOptiionRangeTick += fElapsed

    if m_fOptiionRangeTick >= 0.2:
        fSobDist: "RwReal" = None
        RwV2d v2dCamPos, v2dSobPos, v2dSub
        out_it: "MapVisible.iterator" = None

        pCamPos = GetNtlGameCameraManager().GetCameraPos()

        v2dCamPos.x = pCamPos.x
        v2dCamPos.y = pCamPos.z

        arrClassId = [ SLCLASS_PLAYER, SLCLASS_NPC, SLCLASS_MONSTER, SLCLASS_PET ]

        for i in range(0, 4):
            uiClassId = arrClassId[i]
            pSobGroup = GetSobGroup(uiClassId)
            if pSobGroup:
                bRangeOut: "RwBool" = None
                vPos: "RwV3d" = None
                pSobObj: "CNtlSob" = None
                pSobProxy: "CNtlSobProxy" = None
                pSystemEffect: "CNtlSobProxySystemEffect" = None

                hSerialId: "SERIAL_HANDLE" = None

                it: "CNtlSobGroup.MapObject.iterator" = None
                itvisible: "MapVisible.iterator" = None

                mapObject = pSobGroup.GetObjects()

                for it in range(mapObject.begin(), mapObject.end()):
                    pSobObj = (*it).second
                    hSerialId = pSobObj.GetSerialID()
                    if CNtlSobFactory.IsClientCreateSerialId(hSerialId):
                        continue

                    # camera占쏙옙 占쏙옙占쏙옙 占신몌옙 check
                    vPos = pSobObj.GetPosition()
                    v2dSobPos.x = vPos.x
                    v2dSobPos.y = vPos.z

                    RwV2dSubMacro(v2dSub, v2dSobPos, v2dCamPos)
                    fSobDist = RwV2dLength(v2dSub)

                    bRangeOut = False
                    out_it = m_mapGroupVisible[E_SOB_GROUP_VISIBLE_FILTER_RANGE_OUT].find(hSerialId)
                    if out_it != m_mapGroupVisible[E_SOB_GROUP_VISIBLE_FILTER_RANGE_OUT].end():
                        bRangeOut = True

                    if fSobDist < m_fOptionOutRange:
                        if bRangeOut:
                            # Range Out List占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
                            RemoveOptionRangeOut(hSerialId)
                    else:
                        if not bRangeOut:
                            # Range Out List占쏙옙 占쌩곤옙占싼댐옙.
                            pSobProxy = pSobObj.GetSobProxy()
                            if pSobProxy == None:
                                continue

                            pSystemEffect = pSobProxy.AddVisualSystemEffectAlphaBlend(0.0, 1000000.0, True)

                            m_mapGroupVisible[E_SOB_GROUP_VISIBLE_FILTER_RANGE_OUT][hSerialId] = pSystemEffect

        m_fOptiionRangeTick = 0.0

def Update(self, fElapsed) -> None:
    if not m_bActive:
        return

    m_pCharPerfCtrl.Update(fElapsed)

    m_pAnimSyncManager.Update(fElapsed)

    m_pMoveFrameSkip.Update(CNtlTimer.GetFps())

    # slot item�� �ƴ� ���.
    fWeightElapsed: "RwReal" = None
    it: "MapObject.iterator" = None
    while True:  # was: for(it = m_mapUpdate.begin(); it != m_mapUpdate.end();)  TODO(snake): figure out what this loop does
        pSobObj = (*it).second

        uiFlags = pSobObj.GetFlags()

        if uiFlags & SLFLAG_UPDATE_PAUSE:
            it += 1
            continue

        fWeightElapsed = fElapsed
        if uiFlags & SLFLAG_WEIGHT_ELAPSED_TIME:
            fWeightElapsed = fElapsed*pSobObj.GetWeightElapsedTime()

        pSobObj.Update(fWeightElapsed)

        if pSobObj.IsFinish():
            RemoveObject(pSobObj.GetClassID(), pSobObj)
            pSobObj.Destroy()
            CNtlSobFactory.DeleteSobFactory(pSobObj)

            it = m_mapUpdate.erase(it)
        else:
            it += 1

    #  ��� �ּ� ó��
    #	UpdateOptionRangeOut(fElapsed);

    # elapsed control update
    GetNtlSobElapsedControlManager().Update(fElapsed)

    # remove queue 처占쏙옙.
    if m_listRemoveQueue.size() == 0:
        return

    the: "ListHandle.iterator" = None
    for the in range(m_listRemoveQueue.begin(), m_listRemoveQueue.end()):
        m_mapUpdate.erase( (*the) )
    m_listRemoveQueue.clear()

def CreateObject(self, uiClassId, hSerialId=INVALID_SLCLASS_ID*/) -> "CNtlSob":
    NTL_FUNCTION("CNtlSobManager::CreateObject")

    pObj = CNtlSobFactory.CreateSobFactroy(uiClassId)
    pObj.SetClassID(uiClassId)
    pObj.SetSerialID(hSerialId)

    if hSerialId == INVALID_SERIAL_ID:
        uiSerialId: "RwUInt32" = None
        if uiClassId != SLCLASS_TRIGGER_OBJECT:
            uiSerialId = CNtlSobFactory.AcquireSerailId()
        else:
            uiSerialId = CNtlSobFactory.AcquireTriggerSerialId()

        pObj.SetSerialID(uiSerialId)

    AddObject(uiClassId, pObj)

    NTL_RETURN(pObj)

def DeleteObject(self, pObj) -> None:
    NTL_FUNCTION("CNtlSobManager::DeleteObject")

    NTL_PRE(pObj)

    for i in range(0, E_SOB_GROUP_VISIBLE_FILTER_END):
        RemoveGroupVisible(i, pObj.GetSerialID())
    #DBO_WARNING_MESSAGE("delete obj class: " << pObj->GetClassID());
    it = m_mapUpdate.find(pObj.GetSerialID())
    if it != m_mapUpdate.end():
        m_mapUpdate.erase(it)

    uiClassId = pObj.GetClassID()
    RemoveObject(uiClassId, pObj)

    pObj.Destroy()

    CNtlSobFactory.DeleteSobFactory(pObj)

    NTL_RETURNVOID()

def DeleteObjectGroup(self, uiClassId) -> None:
    NTL_FUNCTION("CNtlSobManager::DeleteObjectGroup")

    pGroup = FindGroup(uiClassId)
    if pGroup == None:
        NTL_RETURNVOID()

    it: "CNtlSobGroup.MapObject.iterator" = None
    mapObject = pGroup.GetObjects()

    while mapObject.size() > 0:
        it = mapObject.begin()
        DeleteObject((*it).second)

    NTL_RETURNVOID()

def RemoveAllObject(self) -> None:
    # Not a slot item object.
    it: "MapObject.iterator" = None
    while True:  # was: for(it = m_mapObject.begin(); it != m_mapObject.end();)  TODO(snake): figure out what this loop does
        pObj = (*it).second
        pGroup = FindGroup(pObj.GetClassID())
        NTL_PRE(pGroup)
        pGroup.RemoveEntity(pObj)
        pObj.Destroy()
        it = m_mapObject.erase(it)
        CNtlSobFactory.DeleteSobFactory(pObj)

    # object group
    the: "MapObjectGroup.iterator" = None
    for the in range(m_mapGroup.begin(), m_mapGroup.end()):
        pGroup = (*the).second
        pGroup.Destroy()
        NTL_DELETE(pGroup)

    m_mapGroup.clear()
    m_mapObject.clear()
    m_mapUpdate.clear()

    m_listRemoveQueue.clear()

    m_mapTriggerNpc.clear()
    m_mapTriggerObject.clear()

def RemoveWorld(self) -> None:
    pSobProxy: "CNtlSobProxy" = None
    it: "MapObject.iterator" = None
    for it in range(m_mapObject.begin(), m_mapObject.end()):
        pObj = (*it).second
        pSobProxy = pObj.GetSobProxy()
        if pSobProxy:
            pSobProxy.RemoveWorld()

def FindEntity(self, uiClassId, hSerialId) -> "CNtlSob":
    it: "MapObject.iterator" = None
    it = m_mapObject.find(hSerialId)
    if it == m_mapObject.end():
        return None
    return (*it).second

def FindGroup(self, uiClassId) -> "CNtlSobGroup":
    it: "MapObjectGroup.iterator" = None
    it = m_mapGroup.find(uiClassId)
    if it == m_mapGroup.end():
        return None

    return (*it).second

def AddTriggerIdMapping(self, uiClassId, pObj) -> None:
    if not Logic_IsTriggerActive(pObj):
        return

    if uiClassId == SLCLASS_NPC:
        tblid = Logic_GetNPCTriggerId(pObj)
        if tblid != INVALID_TBLIDX:
            if not (pObj.GetSerialID() & MARK_CLIENT_SERIAL):
                m_mapTriggerNpc[tblid] = pObj.GetSerialID()

    elif uiClassId == SLCLASS_TRIGGER_OBJECT:
        tblid = Logic_GetTriggerObjectId(pObj)
        if tblid != INVALID_TBLIDX:
            m_mapTriggerObject[tblid] = pObj.GetSerialID()

def RemoveTriggerIdMapping(self, uiClassId, pObj) -> None:
    if uiClassId == SLCLASS_NPC:
        tblid = Logic_GetNPCTriggerId(pObj)
        if tblid != INVALID_TBLIDX:
            it = m_mapTriggerNpc.find(tblid)
            if it != m_mapTriggerNpc.end():
                m_mapTriggerNpc.erase(it)

    elif uiClassId == SLCLASS_TRIGGER_OBJECT:
        tblid = Logic_GetTriggerObjectId(pObj)
        if tblid != INVALID_TBLIDX:
            it = m_mapTriggerObject.find(tblid)
            if it != m_mapTriggerObject.end():
                m_mapTriggerObject.erase(it)

def AddObject(self, uiClassId, pObj) -> None:
    NTL_FUNCTION("CNtlSobManager::AddObject")
    if pObj == None:
        NTL_RETURNVOID()  # early exit if pObj is null

    hSerialId = pObj.GetSerialID()

    pFindSobObj = FindEntity(uiClassId, hSerialId)
    if pFindSobObj != None:
        NTL_RETURNVOID()  # already exists, skip

    it = m_mapObject.find(hSerialId)
    if it != m_mapObject.end():
        NTL_RETURNVOID()  # already in map, skip

    m_mapObject[hSerialId] = pObj
    if pObj.GetFlags() & SLFLAG_ADD_UPDATE:
        m_mapUpdate[hSerialId] = pObj


    pGroup = FindGroup(uiClassId)
    if pGroup == None:
        pGroup = NTL_NEW CNtlSobGroup
        pGroup.Create()
        m_mapGroup[uiClassId] = pGroup

    pGroup.AddEntity(pObj)

    NTL_RETURNVOID()

def RemoveObject(self, uiClassId, pObj) -> "CNtlSobManager.MapObject.iterator":
    NTL_FUNCTION("CNtlSobManager::RemoveObject")

    uiSerialId = pObj.GetSerialID()
    NTL_PRE(FindEntity(uiClassId, uiSerialId))

    # trigger id mapping remove
    RemoveTriggerIdMapping(uiClassId, pObj)

    pGroup = FindGroup(uiClassId)
    NTL_PRE(pGroup)
    pGroup.RemoveEntity(pObj)

    it: "MapObject.iterator" = None
    it = m_mapObject.find(uiSerialId)
    NTL_RETURN(m_mapObject.erase(it))


def AddUpdate(self, pSobObj) -> None:
    NTL_ASSERT(pSobObj.GetSerialID() != INVALID_SERIAL_ID, "CNtlSobManager::AddUpdate")
    m_mapUpdate[pSobObj.GetSerialID()] = pSobObj

def RemoveUpdateQueue(self, pSobObj) -> None:
    m_listRemoveQueue.push_back( pSobObj.GetSerialID() )

def RemoveOptionRangeOut(self, hSerialId) -> None:
    it: "MapVisible.iterator" = None
    it = m_mapGroupVisible[E_SOB_GROUP_VISIBLE_FILTER_RANGE_OUT].find( hSerialId )

    if it != m_mapGroupVisible[E_SOB_GROUP_VISIBLE_FILTER_RANGE_OUT].end():
        pSobObj = GetSobObject(hSerialId)

        if pSobObj:
            pSobProxy = pSobObj.GetSobProxy()
            pSystemEffect = ( (*it).second )
            pSobProxy.RemoveVisualSystemEffectAlpha(pSystemEffect)

        m_mapGroupVisible[E_SOB_GROUP_VISIBLE_FILTER_RANGE_OUT].erase(it)

def SetFlagSobGroup(self, uiClassID, bEnable, nFlag) -> None:
    pSobGroup = GetSobGroup(uiClassID)
    if not pSobGroup:
        return

    nOrgFlag = 0
    mapSobGroup = pSobGroup.GetObjects()
    for t in :iterator it = mapSobGroup.begin(); it != mapSobGroup.end(); it += 1:
        nOrgFlag = (*it).second.GetFlags()
        nOrgFlag = bEnable ? nOrgFlag | nFlag : nOrgFlag & ~nFlag
        (*it).second.SetFlags(nOrgFlag)

def AddGroupVisible(self, eFilter, hSerialId) -> None:
    it: "MapVisible.iterator" = None
    it = m_mapGroupVisible[eFilter].find( hSerialId )

    if it == m_mapGroupVisible[eFilter].end():
        pSobObj = GetSobObject( hSerialId )

        if pSobObj:
            pSystemEffect = pSobObj.GetSobProxy().AddVisualSystemEffectAlphaBlend( 0.0, 100000.0, True )
            m_mapGroupVisible[eFilter][hSerialId] = pSystemEffect

def RemoveGroupVisible(self, eFilter, hSerialId) -> None:
    it: "MapVisible.iterator" = None
    it = m_mapGroupVisible[eFilter].find( hSerialId )

    if it != m_mapGroupVisible[eFilter].end():
        pSobObj = GetSobObject(hSerialId)

        if pSobObj:
            pSystemEffect = ( (*it).second )

            pSobObj.GetSobProxy().RemoveVisualSystemEffectAlpha(pSystemEffect)

        m_mapGroupVisible[eFilter].erase(it)

def VisibleAllObject(self, eFilter, uiClassId, bVisible) -> None:
    if bVisible:
        pSobObj: "CNtlSob" = None
        pSobProxy: "CNtlSobProxy" = None
        pSystemEffect: "CNtlSobProxySystemEffect" = None

        it: "MapVisible.iterator" = None
        while True:  # was: for(it = m_mapGroupVisible[eFilter].begin(); it != m_mapGroupVisible[eFilter].end();)  TODO(snake): figure out what this loop does
            pSobObj = GetSobObject((*it).first)

            if pSobObj:
                if pSobObj.GetClassID() == uiClassId:
                    pSobProxy = pSobObj.GetSobProxy()
                    pSystemEffect = ( (*it).second )
                    pSobProxy.RemoveVisualSystemEffectAlpha(pSystemEffect)
                    it = m_mapGroupVisible[eFilter].erase(it)
                else:
                    it += 1
            else:
                it = m_mapGroupVisible[eFilter].erase(it)
    else:
        pSobGroup = GetSobGroup(uiClassId)
        if pSobGroup:
            pSobObj: "CNtlSob" = None
            pSobProxy: "CNtlSobProxy" = None
            pSystemEffect: "CNtlSobProxySystemEffect" = None

            hSerialId: "SERIAL_HANDLE" = None

            it: "CNtlSobGroup.MapObject.iterator" = None
            itvisible: "MapVisible.iterator" = None

            mapObject = pSobGroup.GetObjects()

            for it in range(mapObject.begin(), mapObject.end()):
                pSobObj = (*it).second
                hSerialId = pSobObj.GetSerialID()
                itvisible = m_mapGroupVisible[eFilter].find(hSerialId)
                if itvisible != m_mapGroupVisible[eFilter].end():
                    continue

                pSobProxy = pSobObj.GetSobProxy()
                if pSobProxy == None:
                    continue

                pSystemEffect = pSobProxy.AddVisualSystemEffectAlphaBlend(0.0, 100000.0, True)

                m_mapGroupVisible[eFilter][hSerialId] = pSystemEffect

def GetSobObject(self, hSerialId) -> "CNtlSob":
    if hSerialId == INVALID_SERIAL_ID:
        return None

    it: "MapObject.iterator" = None
    it = m_mapObject.find(hSerialId)

    if it == m_mapObject.end():
        return None
    return (*it).second

def GetSobGroup(self, uiClassId) -> "CNtlSobGroup":
    return FindGroup(uiClassId)

def GetSobObjectCount(self) -> "RwUInt32":
    return m_mapObject.size()

def GetSobObjectCount(self, uiClassId) -> "RwUInt32":
    pGroup = FindGroup(uiClassId)
    if pGroup == None:
        return 0

    return pGroup.GetCount()

def GetSobObjectUpdateCount(self) -> "RwUInt32":
    return m_mapUpdate.size()

#/ ���� ����� ���� ������ ���� �������� ã�Ƽ� ��ȯ�Ѵ�.
def GetSobNearWorldItem(self, vLoc) -> "CNtlSob":
    pGroup = FindGroup(SLCLASS_WORLD_ITEM)
    if pGroup == None:
        return None

    it: "CNtlSobGroup.MapObject.iterator" = None
    mapObject = pGroup.GetObjects()

    pSobObj = None
    pNearSobObj = None
    fMinLength = NTL_WORLD_ITEM_AUTOLOOTING_RANGE, fLength = 0.0

    for it in range(mapObject.begin(), mapObject.end()):
        pSobObj = CNtlSobWorldItem( (*it).second )
        pAttr = CNtlSobWorldItemAttr(pSobObj.GetSobAttr())  # Gets the rarity from CNtlSobWorldItemAttr

        # Always loot Money and DragonBalls
        if pAttr.IsMoney() or pAttr.IsDragonBall():
            # DBO_WARNING_MESSAGE(("Loot Money: " + std::to_string(pAttr->IsMoney())).c_str());
            if not pSobObj.IsEnableLoot() or pSobObj.IsLootSend():
                continue
            fLength = CNtlMath.GetLength(pSobObj.GetPosition(), vLoc)
            if fLength <= fMinLength:
                fMinLength = fLength
                pNearSobObj = pSobObj
            continue

        bLoot = True

        # Ensures it is an item
        if pAttr.IsItem():
            pItemTbl = pAttr.GetItemTbl()
            if not pItemTbl:
                continue

            # Checks the item type (byItemType) to determine if the item is a stone or a consumable
            match pItemTbl.byItem_Type:
                case ITEM_STONE_BLUE:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_BLUE)
                    break
                case ITEM_STONE_RED:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_RED)
                    break
                case ITEM_STONE_GREEN:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_GREEN)
                    break
                case ITEM_STONE_PURPLE:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_PURPLE)
                    break
                case ITEM_STONE_WHITE:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_WHITE)
                    break
                case ITEM_STONE_ADOWN:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_ADOWN)
                    break
                case ITEM_STONE_WDOWN:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_WDOWN)
                    break
                case ITEM_CONSUMABLE:
                    bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_CONSUMABLE)
                    break
                case _:
                    # Checks the rarity (Rank) of the item in question
                    match pAttr.GetRank():
                        case ITEM_RARITY_NORMAL:
                            bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_NORMAL)
                            break
                        case ITEM_RARITY_SUPERIOR:
                            bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_SUPERIOR)
                            break
                        case ITEM_RARITY_EXCELLENT:
                            bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_EXCELLENT)
                            break
                        case ITEM_RARITY_RARE:
                            bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_RARE)
                            break
                        case ITEM_RARITY_LEGENDARY:
                            bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_LEGENDARY)
                            break


            # Checks for mystery item to skip or continue
            if not pAttr.IsIdentified():
                bLoot = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_MYSTERYITEM)

            # If this item is filtered out; skip.
            if not bLoot:
                continue

            if not pSobObj.IsEnableLoot() or pSobObj.IsLootSend():
                continue

            fLength = CNtlMath.GetLength(pSobObj.GetPosition(), vLoc)
            if fLength <= fMinLength:
                fMinLength = fLength
                pNearSobObj = pSobObj

    if pNearSobObj:
        return pNearSobObj

    # Reset loot send state if nothing found
    if not mapObject.empty():
        for it in range(mapObject.begin(), mapObject.end()):
            pSobObj = CNtlSobWorldItem( (*it).second )
            pSobObj.SetLootSend(False)

    return None

def GetNpcTriggerSerialFromId(self, uiId) -> "SERIAL_HANDLE":
    it = m_mapTriggerNpc.find(uiId)
    if it == m_mapTriggerNpc.end():
        return INVALID_SERIAL_ID

    return (*it).second

def GetObjectTriggerSerialFromId(self, uiId) -> "SERIAL_HANDLE":
    it = m_mapTriggerObject.find(uiId)
    if it == m_mapTriggerObject.end():
        return INVALID_SERIAL_ID

    return (*it).second

def GameOptionShadowOnOff(self, bShadowOnOff) -> None:
    it: "MapObject.iterator" = None

    pSobObj = None
    pSobProxy = None

    CNtlSobCharDecorationProxy.m_bShadowRender = bShadowOnOff

    for it in range(m_mapObject.begin(), m_mapObject.end()):
        pSobObj = (*it).second

        pSobProxy = pSobObj.GetSobProxy()
        if pSobProxy:
            pSobProxy.EnableShadowRendering(bShadowOnOff)

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobManager::HandleEvents")

    it = m_mapEventFunc.find(pMsg.Id)
    if it != m_mapEventFunc.end():
        (self.*(*it).second)(pMsg)

    NTL_RETURNVOID()


def UpdateTickEventHandler(self, pMsg) -> None:
    fElapsed = *float(pMsg.pData)
    Update(fElapsed)

def SobCreateEventHandler(self, pMsg) -> None:
    pSobCreate = SNtlEventSobBaseCreate(pMsg.pData)
    #DBO_WARNING_MESSAGE("CNtlSobManager::SobCreateEventHandler: class=" << pSobCreate->uiClassId << " hSerialId=" << pSobCreate->hSerialId);
    pSobObj = CreateObject(pSobCreate.uiClassId, pSobCreate.hSerialId)
    pSobObj.Create()
    pSobCreate.pSobObj = void(pSobObj)
    pSobObj.HandleEvents(pMsg)
    pSobObj.PostCreate()

    # Head Name Color
    Logic_SetHeadNameColor(pSobObj)

    # Nick Name Color
    Logic_SetNickNameColor(pSobObj)

    # trigger id mapping add
    AddTriggerIdMapping(pSobObj.GetClassID(), pSobObj)

    # If included in a shared target, mark it.
    nSlot = Logic_isPartyShareTarget(pSobObj.GetSerialID())
    if nSlot > -1:
        CNtlSLEventGenerator.ShareTargetMarking(pSobObj.GetSerialID(), nSlot)

    # Tianhe First Ball title title effect
    # The avatar is handled by the lobby packet handler
    if pSobCreate.uiClassId == SLCLASS_PLAYER:
        pass  # TODO(snake): port the rest of this
        # by daneos
        # SNtlEventSobPlayerCreate* pData = (SNtlEventSobPlayerCreate*)pSobCreate;
        # if(pData->pPcBrief->sMarking.byCode != INVALID_MARKING_TYPE)
        # {
        # CNtlSLEventGenerator::TenkaichiMarking(pData->hSerialId, pData->pPcBrief->sMarking.byCode);
        # }
    elif pSobCreate.uiClassId == SLCLASS_AVATAR:
        pass  # TODO(snake): port the rest of this
        # by daneos
        #// The First Ball Mark
        #SNtlEventSobAvatarCreate* pData = (SNtlEventSobAvatarCreate*)pSobCreate;
        #RwUInt8 byCode = GetNtlSLGlobal()->GetAvatarInfo()->sCharPf.sMarking.byCode;
        #if(byCode != INVALID_MARKING_TYPE)
        #{
        #    CNtlSLEventGenerator::TenkaichiMarking(pData->hSerialId, byCode);
        #}

    m_pCharPerfCtrl.SobCreate( pSobObj )

def SobDeleteEventHandler(self, pMsg) -> None:
    pSobDelete = SNtlEventSobDelete(pMsg.pData)
    pSobObj = GetSobObject(pSobDelete.hSerialId)
    if pSobObj:
        m_pCharPerfCtrl.SobDelete( pSobObj )

        DeleteObject(pSobObj)

def SobPlayerChangeGuildEmblemHandler(self, pMsg) -> None:
    pEvent = SNtlEventChangleGuildEmblem( pMsg.pData )
    pSobPlayer = CNtlSobPlayer( GetSobObject(pEvent.hHandle) )
    if pSobPlayer:
        pSobCharProxy = CNtlSobCharProxy( pSobPlayer.GetSobProxy() )

        # �����߿� �������� ����Ǿ���
        pSobCharProxy.SetEmblemFactor(pEvent.byTypeA, pEvent.byTypeAColor, pEvent.byTypeB, pEvent.byTypeBColor, pEvent.byTypeC, pEvent.byTypeCColor)
        DBO_WARNING_MESSAGE("CNtlSobManager::SobPlayerChangeGuildEmblemHandler")
        Logic_SetHeadNameColor(pSobPlayer)

def SobPrivateShopStateEventHandler(self, pMsg) -> None:
    pSobPrivateShopState = SNtlEventPrivateShopState(pMsg.pData)

    pSobObj = None
    if pSobPrivateShopState.IsAvatarPrivateShop:
        pSobObj = GetNtlSLGlobal().GetSobAvatar()
    else:
        pSobObj = GetSobObject(pSobPrivateShopState.pPrivateShopData.hOwner)

    if pSobObj:
        pSobObj.HandleEvents(pMsg)

def PlayerNameVisibleEventHandler(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # SNtlEventShowPlayerName *pShowPlayerName = reinterpret_cast<SNtlEventShowPlayerName*>(pMsg.pData);
    # CNtlSob *pSobObj = GetSobObject(pShowPlayerName->hSerialId);
    #
    # if(pSobObj == NULL)
    # return;
    #
    # RwUInt32 uiClassID = pSobObj->GetClassID();
    # if(uiClassID != SLCLASS_NPC)
    # return;
    #
    # CNtlSLEventGenerator::SobProxyGUIUpdate(pShowPlayerName->hSerialId, NTL_PROXYSYSTEM_LP_VISIBLE, pShowPlayerName->bShow);

def AnimFootStepEventHandler(self, pMsg) -> None:
    pSobAnimFootStep = SNtlEventFootStep(pMsg.pData)
    pSobObj = GetSobObject(pSobAnimFootStep.uiSerialId)
    if pSobObj and not Logic_IsCondition(pSobObj, CHARCOND_FLAG_TRANSPARENT):

        pSobObj.HandleEvents(pMsg)

def AnimDirectEventHandler(self, pMsg) -> None:
    pSobAnimDirect = SNtlEventDirect(pMsg.pData)
    pDirect = SEventDirect(pSobAnimDirect.pData)
    if pDirect.eType == DIRECT_EVENT_TYPE_CAMERA_SHAKE:
        CNtlSLEventGenerator.CameraShake(pSobAnimDirect.uiSerialID, True)

def AlphaBlendEventHandler(self, pMsg) -> None:
    pSobAlpha = SNtlEventAlpha(pMsg.pData)
    pSobObj = GetSobObject(pSobAlpha.uiSerialId)
    if pSobObj:
        pAlphaData = pSobAlpha.pData
        if pAlphaData.eAlphaEventType == SEventAlpha.E_ALPHA_EVENT_CLUMP:
            pSobObj.GetSobProxy().AddVisualSystemEffectAlphaBlend(pAlphaData.nStartAlpha/255.0, pAlphaData.nDestAlpha/255.0, pAlphaData.fFadeTime, pAlphaData.fLifeTime, False)

def TriggerObjectEventHandler(self, pMsg) -> None:
    pTriggerObject = sNTL_EVENT_TRI_DOODADS(pMsg.pData)

    hTriggerObjOffset = Logic_GetCurrentWorldTriggerOffsetHandle()
    hSerialId: "SERIAL_HANDLE" = None

    vPos: "RwV3d" = None
    # create
    if pTriggerObject.FlgTriDoodads == 0:
        NumTriObj = pTriggerObject.vecDat.size()
        for i in range(0, NumTriObj):
            pPLEntity = CNtlPLEntity(pTriggerObject.vecDat[i])
            vPos = pPLEntity.GetPosition()

            uiWorldId = Logic_GetActiveWorldTableId()
            pObjectTbl = API_GetTableContainer().GetObjectTable(uiWorldId)

            pObjectTblData = None
            if pObjectTbl:
                pObjectTblData = sOBJECT_TBLDAT( pObjectTbl.FindData(pPLEntity.GetSID()) )

            if pObjectTblData:
                hSerialId = MakeTriggerObjectHandle(hTriggerObjOffset, pObjectTblData.dwSequence)
                CNtlSLEventGenerator.SobTriggerObject(SLCLASS_TRIGGER_OBJECT, hSerialId, pPLEntity.GetSID(), vPos, pPLEntity)

                # #ifndef NDEBUG  (preprocessor? i barely know her)
                # const RwChar *pName = pPLEntity->GetName();
                # if(pName)
                # {
                # NtlLogFilePrintArgs("CNtlSobTriggerObjectAttr::HandleEvents => trigger object create( sid id - %d , %s) ", pPLEntity->GetSID(), pName);
                # }
                # #endif
            else:
                pass  # TODO(snake): port the rest of this
                # #ifndef NDEBUG
                # hSerialId = INVALID_SERIAL_ID;
                # NtlLogFilePrintArgs("CNtlSobTriggerObjectAttr::HandleEvents => object table is null ( trigger object id - %d ) ", pPLEntity->GetSID());
                # #endif

    # delete
    elif pTriggerObject.FlgTriDoodads == 1:
        NumTriObj = pTriggerObject.vecDat.size()
        for i in range(0, NumTriObj):
            pPLEntity = CNtlPLEntity(pTriggerObject.vecDat[i])
            if pPLEntity:
                CNtlSLEventGenerator.SobDelete(pPLEntity.GetSerialID())

                # #ifndef NDEBUG
                # const RwChar *pName = pPLEntity->GetName();
                # if(pName)
                # {
                # NtlLogFilePrintArgs("CNtlSobTriggerObjectAttr::HandleEvents => trigger object delete( sid id - %d , %s ) ", pPLEntity->GetSID(), pName);
                # }
                # #endif

def EventObjectEventHandler(self, pMsg) -> None:
    if pMsg.Id == g_EventCreateEventObject:
        pData = SNtlPLEventEventObject(pMsg.pData)

        if pData.bCreate:  # Create
            CNtlSLEventGenerator.SobEventObjectCreate(SLCLASS_EVENT_OBJECT, INVALID_SERIAL_ID, pData.pData)
        else:  # Delete
            pPLEntity = CNtlPLEntity(pData.pData)
            if pPLEntity:
                CNtlSLEventGenerator.SobDelete(pPLEntity.GetSerialID())

def EventObjectThreadLoadCompleteEventHandler(self, pMsg) -> None:
    pThreadLoad = SNtlPlThreadLoadingComplete(pMsg.pData)
    pSobObj = GetSobObject(pThreadLoad.uiSerialID)

    if pSobObj:
        if pSobObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
            vDir = pSobObj.GetSobProxy().GetDirection()
            pSobObj.SetDirection(vDir)

# ���� ĳ���Ͱ� TMQ �������� Ȯ���ϰ�, TMQ ���¶�� ī�޶����� ī�޶� ���� �̺�Ʈ�� ������.
def TMQEventHandler(self, pMsg) -> None:
    if pMsg.Id == g_EventAnimTMQ:
        if not Logic_IsTMQBoarding(GetNtlSLGlobal().GetSobAvatar()):
            return

        pData = pMsg.pData
        if pData.bIn:
            CNtlSLEventGenerator.CameraTimeMachine(pData.uiSeiralID)
        else:
            pass  # TODO(snake): port the rest of this


def ExplosionHandler(self, pMsg) -> None:
    pData = pMsg.pData
    pEventExplosion = pData.pData

    CNtlSLEventGenerator.CameraExplosion( pData.uiSerialID, pEventExplosion.eType )

def PostEffectEventHandler(self, pMsg) -> None:
    pData = pMsg.pData

    # 占싣뤄옙 占쏙옙占실듸옙 클占쏙옙占쏙옙占쏙옙 占싱븝옙트占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # 占쌕몌옙 PC占쏙옙占쏙옙 占싱븝옙트占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
    pSob = GetSobObject(pData.uiSerialID)
    if pSob.GetClassID() == SLCLASS_AVATAR or pSob.GetClassID() == SLCLASS_NPC or pSob.GetClassID() == SLCLASS_MONSTER:
        pSob.HandleEvents(pMsg)


def EventCreateWorldHandler(self, pMsg) -> None:
    pData = pMsg.pData

    if pData.bCreate:  # ���尡 ���� �����ɶ�
        # 占싣뱄옙타占쏙옙 占쌩곤옙占싼댐옙.
        GetNtlSLGlobal().GetSobAvatar().GetSobProxy().AddWorld()
    else:  # ���尡 ���� �ɶ�
        RemoveWorld()

def SobShareTargetReleaseHandler(self, pMsg) -> None:
    pData = pMsg.pData
    pSob = GetSobObject(pData.hSerialId)
    if pSob:
        pSob.HandleEvents(pMsg)

    GetNtlSLGlobal().GetSobAvatar().SetTargetID(INVALID_SERIAL_ID)

def SobCondConfusedEventHandler(self, pMsg) -> None:
    pData = pMsg.pData
    pSob = GetSobObject(pData.hSubject)
    if pSob:
        # �ڱ� �ڽ��̰ų�, �ڽ��� ���� ��쿡�� ó���Ѵ�.
        if pSob.GetClassID() == SLCLASS_AVATAR or pSob.GetOwnerID() == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            pSob.HandleEvents(pMsg)

def SobCondTerrorEventHandler(self, pMsg) -> None:
    pData = pMsg.pData
    pSob = GetSobObject(pData.hSubject)
    if pSob:
        # �ڱ� �ڽ��̰ų�, �ڽ��� ���� ��쿡�� ó���Ѵ�.
        if pSob.GetClassID() == SLCLASS_AVATAR or pSob.GetOwnerID() == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            pSob.HandleEvents(pMsg)

def SobEventHandler(self, pMsg) -> None:
    # Pass the event to the Sob object without doing anything.
    pData = pMsg.pData
    pSob = GetSobObject(pData.hSerialId)
    if pSob:
        pSob.HandleEvents(pMsg)

def ChangeCharName(self, pMsg) -> None:
    pData = pMsg.pData

    # first we update avatar data (guild, party, friend, ..)
    pSob = CNtlSobPlayer(GetSobObject(Logic_GetAvatarHandle()))
    if pSob:
        pSob.HandleEvents(pMsg)

        if pSob.GetCharID() == pData.charid:
            return  #if we changed name from ourself, we dont need to execute bottom code

    # if we are not the person who executed the code..
    for t in :iterator it = m_mapObject.begin(); it != m_mapObject.end(); it += 1:
        pSob = it.second
        if pSob.GetClassID() == SLCLASS_PLAYER:
            pSobPlayer = CNtlSobPlayer(pSob)

            if pSobPlayer.GetCharID() == pData.charid:
                pSob.HandleEvents(pMsg)
                break

def ChangeNickName(self, pMsg) -> None:
    pData = pMsg.pData
    pSob = GetSobObject(pData.hSerialID)
    if pSob:
        pSob.HandleEvents( pMsg )

        # Nick Name Color
        Logic_SetNickNameColor(pSob)
