# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLEvent.h` (4834 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : NtlSLEvent.h
* Author : HyungSuk, Jang
* Copyright : (ÁÖ)NTL
* Date : 2005. 9. 01
* Abstract : Simulation layer event type
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/

# #ifndef __NTL_SLEVENT_H__  (preprocessor? i barely know her)
__NTL_SLEVENT_H__ = True

# #pragma warning(disable:4819) // add by peessi


from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLServerDeclear import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlTriggerDirectSync import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
from NtlFriend import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from DboTLDefine import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////
#
# game system message
#////////////////////////////////////////////

g_EventSysMsg: "RWS.CEventId" = None
g_EventSysStringMsg: "RWS.CEventId" = None
g_EventFormatSysMsg: "RWS.CEventId" = None
g_EventFormatSysStringMsg: "RWS.CEventId" = None

#////////////////////////////////////////////
#
# network
#////////////////////////////////////////////

g_EventNetSendError: "RWS.CEventId" = None  # network

g_EventNotifySendPacket: "RWS.CEventId" = None  # packet을 보낼때발생하는 이벤트(PacketTrace용)
g_EventNotifyReceivePacket: "RWS.CEventId" = None  # packet을 받을때발생하는 이벤트(PacketTrace용)

#////////////////////////////////////////////
#
# world change
#////////////////////////////////////////////

g_EventWorldChange: "RWS.CEventId" = None
g_EventCreateWorld: "RWS.CEventId" = None  # 월드가 Destroy되던가 Create될때

#////////////////////////////////////////////
#
# avatar/camera ÀÌµ¿ ¹× È¸Àü
#////////////////////////////////////////////

g_EventCameraSmoothingMove: "RWS.CEventId" = None  # camera smoothing move.
g_EventCameraShake: "RWS.CEventId" = None  # Áøµ¿ camera.
g_EventCameraDash: "RWS.CEventId" = None  # dash camera.
g_EventCameraNpc: "RWS.CEventId" = None  # npc click ¿¬Ãâ camera.
g_EventCameraDB: "RWS.CEventId" = None  # dragon ball ¿¬Ãâ camera.
g_EventCameraDTClear: "RWS.CEventId" = None  # camera direct node clear.
g_EventCameraDTSplineNode: "RWS.CEventId" = None  # camera direct spline node.
g_EventCameraFree: "RWS.CEventId" = None  # Free Camera
g_EventCameraTimeMachine: "RWS.CEventId" = None  # 타임머신 출발 연출 카메라 이벤트
g_EventCameraExplosion: "RWS.CEventId" = None  # Æø¹ß Ä«¸Þ¶ó ÀÌº¥Æ®
g_EventCameraTimeMachineArrive: "RWS.CEventId" = None  # 타이머신 도착 카메라 이벤트
g_EventCameraKnockDownMatrix: "RWS.CEventId" = None  # knockdown matrix camera ¿¬Ãâ.
g_EventCameraFPS: "RWS.CEventId" = None  # 1인칭 카메라
g_EventCameraBus: "RWS.CEventId" = None  # ¹ö½º Ä«¸Þ¶ó
g_EventCameraObserver: "RWS.CEventId" = None  # 천하제일 무도회 옵저버 카메라
g_EventCameraControlDelete: "RWS.CEventId" = None  # Ä«¸Þ¶ó »èÁ¦

#////////////////////////////////////////////
#
# action mapping

#////////////////////////////////////////////

g_EventActionMapHalt: "RWS.CEventId" = None  # action halt action mapping
g_EventActionMapJump: "RWS.CEventId" = None  # jump action mapping
g_EventActionMapAirJump: "RWS.CEventId" = None  # air jump action mapping
g_EventActionMapSitAndStand: "RWS.CEventId" = None  # sit and stand action mapping
g_EventActionMapSkillUse: "RWS.CEventId" = None  # skill »ç¿ë.
g_EventActionMapHTBUse: "RWS.CEventId" = None  # htb »ç¿ë.
g_EventActionMapItemUse: "RWS.CEventId" = None  # item »ç¿ë.
g_EventActionMapSocialUse: "RWS.CEventId" = None  # social action »ç¿ë.
g_EventActionMapPrivateShopOpen: "RWS.CEventId" = None  # private shop Open;
g_EventActionMapCharging: "RWS.CEventId" = None  # charging »ç¿ë.
g_EventActionMapBlocking: "RWS.CEventId" = None  # blocking »ç¿ë.
g_EventActionMapAutoFollow: "RWS.CEventId" = None  # auto follow »ç¿ë.
g_EventActionMapDice: "RWS.CEventId" = None  # ¾×¼Ç ÁÖ»çÀ§ »ç¿ë
g_EventScreenShot: "RWS.CEventId" = None  # 스크린샷을 찍은후에 발생하는 이벤트

g_EventSkillSelectMode: "RWS.CEventId" = None

# 액션 스킬 아이콘을 이용한 액션 (AvatarController에서 한번 걸러져서 이벤트를 보낸다)
g_EventActionFuncBasicAttack: "RWS.CEventId" = None  #/< 기본 공격 아이콘
g_EventActionFuncAssist: "RWS.CEventId" = None  #/< 어시스트 아이콘
g_EventActionFuncGetItem: "RWS.CEventId" = None  #/< 아이템 습득 아이콘
g_EventActionFuncSitAndStand: "RWS.CEventId" = None  #/< 앉기 아이콘


g_EventESCinNarrationMode: "RWS.CEventId" = None

#////////////////////////////////////////////
#
# simulation object event
#////////////////////////////////////////////

#--------------------
# simulation ±âº» event
#--------------------

g_EventSobShowNfy: "RWS.CEventId" = None

#--------------------
# input에 관한 event
#--------------------

# mouse로 terrain을 click 했을 경우 발생되는 event이다.
g_EventTerrainClick: "RWS.CEventId" = None

# avatar를 keyboard 이동시킬때 발생하는 event.
g_EventKeyboardMove: "RWS.CEventId" = None

# avatar를 keyboard 이동을 멈출 때 발생하는 event.
g_EventKeyboardMoveStop: "RWS.CEventId" = None

# avatar¸¦ mouse dash move ÀÌµ¿.
g_EventMouseDashMove: "RWS.CEventId" = None

# avatar¸¦ keyboard dash move ÀÌµ¿.
g_EventKeyboardDashMove: "RWS.CEventId" = None

g_EventAirDashMove: "RWS.CEventId" = None
g_EventAirAccelMove: "RWS.CEventId" = None
g_EventAvatarAirUpDown: "RWS.CEventId" = None  #/< tw: fly up/down key held or released

# avatar를 heading을 바꿀때 발생하는 event.
g_EventInputChangeHeading: "RWS.CEventId" = None

# mouse로 simulation object를 click 했을 경우 발생되는 event이다.
g_EventSobTargetSelect: "RWS.CEventId" = None

# mouse로 simulation object를 click 해제 event이다.
g_EventSobTargetSelectRelease: "RWS.CEventId" = None

# mouse로 simulation object를 attack mark release 해제 event이다.
g_EventSobAttackMarkRelease: "RWS.CEventId" = None

# mouse로 simulation object를 double click 했을 경우 발생되는 event이다.
g_EventSobAttackSelect: "RWS.CEventId" = None

g_EventSobTargetMarkSelect: "RWS.CEventId" = None  #/< 타겟 마킹할 오브젝트를 선택할때 (메가 도동파 스킬)

g_EventSobTargetMarkRelease: "RWS.CEventId" = None  #/< 타겟 마킹할 오브젝트를 릴리즈

# mouse로 simulation object에 mouse focus가 들어왔을 경우.
g_EventSobGotFocus: "RWS.CEventId" = None

# mouse로 simulation object에 mouse focus가 해제 되었을 경우.
g_EventSobLostFocus: "RWS.CEventId" = None

g_EventCommuTargetSelect: "RWS.CEventId" = None  # 커뮤니티 Target을 선택할때의 이벤트
g_EventCommuTargetRelease: "RWS.CEventId" = None  # 커뮤니티 Target을 해제할때의 이벤트


#/ 선공몹이 날 눈치챘을때 발생하는 이벤트
g_EventBotCaution_Nfy: "RWS.CEventId" = None

#/ 몹이 주위 동료에게 도움을 청할때 발생하는 이벤트
g_EventBotHelpMe_Nfy: "RWS.CEventId" = None

#/ 공유 타겟 마크를 지정하는 이벤트
g_EventShareTargetSelect: "RWS.CEventId" = None

# 공유 타겟 마크를 없애는 이벤트
g_EventShareTargetRelease: "RWS.CEventId" = None

g_EventTenkaichiMarking: "RWS.CEventId" = None

g_EventSobEventTitleEffect: "RWS.CEventId" = None

g_EventAvatarTargetStateChange: "RWS.CEventId" = None

g_EventAvatarReset: "RWS.CEventId" = None

#-----------------------------
# create/delete에 관한 함수.
#-----------------------------

# simulatin object »ý¼º event.
g_EventSobCreate: "RWS.CEventId" = None

# simulation object ¼Ò¸ê event.
g_EventSobDelete: "RWS.CEventId" = None

#
g_EventSobSummonPetSpawnSync: "RWS.CEventId" = None

#--------------------------------
# 펫 생성에 관련된 이벤트
#--------------------------------
g_EventSobPetSkillInfo: "RWS.CEventId" = None  # 펫 스킬에 대한 정보

#-----------------------------
# server 동기 객체의 이동에 관한 함수.
#-----------------------------
g_EventSobMove: "RWS.CEventId" = None  # simulation object move event
g_EventSobMoveSync: "RWS.CEventId" = None  # 움직임 동기화 이벤트
g_EventSobMoveCollision: "RWS.CEventId" = None  # tw: another player's move is blocked by an object
g_EventSobMoveCollisionEnd: "RWS.CEventId" = None  # tw: another player's move is no longer blocked
g_EventSobChangeHeading: "RWS.CEventId" = None  # tw: another player turned (GU_CHAR_CHANGE_HEADING)
g_EventSobSecondDestMove: "RWS.CEventId" = None  # simulation object second dest move event
g_EventSobSplineMove: "RWS.CEventId" = None  # simulation object spline move event
g_EventSobAdjustMovePosition: "RWS.CEventId" = None  # simulation object adjust move position event
g_EventSobDash: "RWS.CEventId" = None  # simulation object dash event
g_EventSobMoveStop: "RWS.CEventId" = None  # simulation object move stop event
g_EventSobDirectionFloat: "RWS.CEventId" = None  # simulation object direction float
g_EventSobFollowMove: "RWS.CEventId" = None  # simulation object follow move
g_EventSobAdjustMove: "RWS.CEventId" = None  # simulation object adjust move event
g_EventSobPushingNfy: "RWS.CEventId" = None  #/< 회전 공격을 받아서 슬라이딩 되는 이벤트
g_EventSobGuardCrush: "RWS.CEventId" = None  # simulation object guard crush를 당한다.
g_EventSobMovePatternSync: "RWS.CEventId" = None  # 현재 monster만 사용하고 있슴.
g_EventSobAirJump: "RWS.CEventId" = None
g_EventSobAirAccel: "RWS.CEventId" = None

#-----------------------------
# item 장착과 해제에 관한 event.
#-----------------------------

# simulation item add event
g_EventSobItemAdd: "RWS.CEventId" = None

# simulation item delete event
g_EventSobItemDelete: "RWS.CEventId" = None

# tw: inventory/bank sort, the item takes its new position and stack in its container
g_EventSobItemSort: "RWS.CEventId" = None

# simulation avater item move event
g_EventSobItemMove: "RWS.CEventId" = None

# simulation avatar item update event
g_EventSobItemUpdate: "RWS.CEventId" = None

# simulation avater item stack move event
g_EventSobItemStackMove: "RWS.CEventId" = None

# simulation avatar item durability update
g_EventSobItemDurUpdate: "RWS.CEventId" = None

# simulation player equipment model change
g_EventSobEquipChange: "RWS.CEventId" = None

# simulation avatar equip item durability down
g_EventSobEquipItemDurDown: "RWS.CEventId" = None

# simulation avatar item use action event
g_EventSobItemUseAction: "RWS.CEventId" = None

# simulation avatar item Upgrade action event
g_EventSobItemUpgrade: "RWS.CEventId" = None

#
g_EventSobItemChangeOptionSet: "RWS.CEventId" = None

#
g_EventSobItemChangeBattleAttribute: "RWS.CEventId" = None

# simulation avatar item Upgrade All ( by cheat )
g_EventSobEquippedItemUpgradeAll: "RWS.CEventId" = None

# simulation avatar item cancel event
g_EventSobItemCancel: "RWS.CEventId" = None

# ItemUseRes 가 실패로 날라왔을 때 발동되는 이벤트
g_EventSobItemUseResFailed: "RWS.CEventId" = None

# simulation avatar item casting event
g_EventSobItemCasting: "RWS.CEventId" = None

# simulation avatar item in out check time event. ex) avatar create, item add, item delete
g_EventSobCheckItemInOut: "RWS.CEventId" = None

# update item restriction
g_EventSobItemRestrictionUpdate: "RWS.CEventId" = None

g_EventItemSocketInsertBead: "RWS.CEventId" = None
g_EventItemSocketDestroyBead: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# Dynamic Object °ü·Ã ÀÌº¥Æ®
#////////////////////////////////////////////////////////////////////////
g_EventDynamicObjectUpdateState: "RWS.CEventId" = None
g_EventHoipoiMixRecipeRegNfy: "RWS.CEventId" = None
g_EventHoipoiMixItemRecipeInfo: "RWS.CEventId" = None  #/< 아이템 레시피 정보
g_EventHoipoiMixItemMakeExpNfy: "RWS.CEventId" = None  #/< 아이템 만들기 경험치 증가 알림
g_EventHoipoiMixInfoUpdate: "RWS.CEventId" = None  #/< 호이포이믹스 인포 업데이트


# º¯½Å ÀÌº¥Æ®
g_EventTransform: "RWS.CEventId" = None
g_EventMobTransform: "RWS.CEventId" = None  #/< 몹이 변신할때의 이벤트
g_EventTransformCandy: "RWS.CEventId" = None  #/< 사탕으로 변신하는 이벤트
g_EventTransformRollingAttack: "RWS.CEventId" = None  #/< rolling attack ball transformation
g_EventSobTransformSequela: "RWS.CEventId" = None  #/< 변신 휴유증

# 컨디션 이벤트
g_EventAfterEffectRemainTimeNfy: "RWS.CEventId" = None
g_EventSobCondTerror: "RWS.CEventId" = None
g_EventSobCondConfused: "RWS.CEventId" = None
g_EventSobCondHindingKi: "RWS.CEventId" = None

g_EventCinematicScale: "RWS.CEventId" = None

#-----------------------------
# Party Select
#-----------------------------
g_EventPartySelectStateInit: "RWS.CEventId" = None
g_EventPartySelectState: "RWS.CEventId" = None
#-----------------------------
# CC Battle Dungeon
#-----------------------------
g_EventBattleDungeonStateUpdate: "RWS.CEventId" = None
g_EventBattleDungeonStageClear: "RWS.CEventId" = None
g_EventBattleDungeonLimitTime: "RWS.CEventId" = None
g_EventBattleDungeonFail: "RWS.CEventId" = None
g_EventBattleDungeonRewardFinish: "RWS.CEventId" = None



#-----------------------------
# QuickSlot에 관련된 event
#-----------------------------
g_EventSobDeleteQuickSlotIcon: "RWS.CEventId" = None

#-----------------------------
# Warehouse
#-----------------------------

g_EventSobWarehouseUpdate: "RWS.CEventId" = None

g_EventSobWarehouseItemCreate: "RWS.CEventId" = None

g_EventSobWarehouseItemAdd: "RWS.CEventId" = None

g_EventSobWarehouseItemDelete: "RWS.CEventId" = None

g_EventSobWarehouseItemMove: "RWS.CEventId" = None

g_EventSobWarehouseItemStackMove: "RWS.CEventId" = None

#-----------------------------
# quest item 장착과 해제에 관한 event.
#-----------------------------

g_EventSobQuestItemAdd: "RWS.CEventId" = None

g_EventSobQuestItemDelete: "RWS.CEventId" = None

g_EventSobQuestItemMove: "RWS.CEventId" = None

g_EventSobQuestItemUpdate: "RWS.CEventId" = None


#-----------------------------
# server 동기에 대한 action들에 관한 event.
#-----------------------------

# simulation object °¡ knockdown¿¡¼­ stand·Î º¯ÇÒ ¶§ º¸³»´Â ÀÌº¥Æ®.
g_EventSobStanding: "RWS.CEventId" = None

# simulation object fighting mode
g_EventSobFightingMode: "RWS.CEventId" = None

# simulation object attack event(target에 공격을 시작시키는 이벤트)
g_EventSobAttack: "RWS.CEventId" = None

g_EventSobSpecialAttack: "RWS.CEventId" = None

g_EventSobBattleNotification: "RWS.CEventId" = None

# simulation object attacked event(공격시작은 반대로 공격당했을때 의미 -> g_EventSobAttack의 반대 이벤트)
g_EventSobAttacked: "RWS.CEventId" = None

# simulation object attack event(target에 공격을 시작시키는 이벤트)
g_EventSobPetBeginAttack: "RWS.CEventId" = None

# simulation object hit event(attack이 시작된후 target에게 damage를 전달해 주는 event)
g_EventSobHit: "RWS.CEventId" = None

# simulation object attack follow event
g_EventSobAttackFollow: "RWS.CEventId" = None

# simulation object attack mode event
g_EventSobAttackMode: "RWS.CEventId" = None

g_EventSobSendAttackEnd: "RWS.CEventId" = None  #/< 어택모드 종료를 서버에 알리는 이벤트

# simulation object jump event
g_EventSobJump: "RWS.CEventId" = None

# simulation object jump event
g_EventSobJumpDirection: "RWS.CEventId" = None

# simulation object jump end event
g_EventSobJumpEnd: "RWS.CEventId" = None

# simulation object sit event
g_EventSobSit: "RWS.CEventId" = None

# simulation object private shop event
g_EventSobPrivateShop: "RWS.CEventId" = None

# simulation player convert class
g_EventSobConvertClass: "RWS.CEventId" = None  #/< 전직 이벤트
g_EventSobChangeAdult: "RWS.CEventId" = None  #/< 모델을 바꾸는 이벤트 (성인 <-> 어린이)

g_EventCharTitleSelectNfy: "RWS.CEventId" = None

g_EventEnableAir: "RWS.CEventId" = None
g_EventSetAp: "RWS.CEventId" = None

# simulation object direct play
g_EventSobDirectPlay: "RWS.CEventId" = None

g_EventSobAnimPlay: "RWS.CEventId" = None
g_EventSobMascotEmotion: "RWS.CEventId" = None

g_EventSobProxyGUIUpdate: "RWS.CEventId" = None


#-----------------------------
# cooling event.
#-----------------------------

g_EventSobCooling: "RWS.CEventId" = None

#-----------------------------
# skill event.
#-----------------------------

# simulaion object skill cancel event
g_EventSobSkillCancel: "RWS.CEventId" = None

# simulaion object skill affectinn cancel event
g_EventSobSkillAffectingCancel: "RWS.CEventId" = None

# simulation object skill casting event
g_EventSobSkillCasting: "RWS.CEventId" = None

# simulation object skill act event
g_EventSobSkillAction: "RWS.CEventId" = None

# simulation object skill acted event    g_EventSobSkillActiondÀÇ ¹Ý´ë
g_EventSobSkillActioned: "RWS.CEventId" = None
g_EventSobSkillResult: "RWS.CEventId" = None  # tw: the skill results of a skill action, sent to its user

# simulation object skill add
g_EventSobSkillAdd: "RWS.CEventId" = None

# simulation object skill update
g_EventSobSkillUpgrade: "RWS.CEventId" = None

# simulation object skill reset one
g_EventSobSkillResetOne: "RWS.CEventId" = None

# simulation object HTBSkill Add
g_EventSobHTBSkillAdd: "RWS.CEventId" = None

# simulation object HTBSkill Action
g_EventSobHTBSkillAction: "RWS.CEventId" = None

# simulation object Social Action
g_EventSobSocialAction: "RWS.CEventId" = None

# simulation object Social Action Cooling
g_EventSobSocialActionCooling: "RWS.CEventId" = None

# simulation object skill rpbonus setup result
g_EventRpBonusSetupRes: "RWS.CEventId" = None

# skill, htb init
g_EventSkillInit: "RWS.CEventId" = None

# passive effect applying
g_EventSetSkillPassiveEffect: "RWS.CEventId" = None

g_EventSkillInfoText: "RWS.CEventId" = None

#-----------------------------
# buff event.
#-----------------------------

# simulation object buff add
g_EventSobBuffAdd: "RWS.CEventId" = None

# simulation object buff drop
g_EventSobBuffDrop: "RWS.CEventId" = None

# simulation object buff refresh all
g_EventSobBuffRefreshAll: "RWS.CEventId" = None

# simulation object buff activation
g_EventSobBuffActivate: "RWS.CEventId" = None

g_EventSobBuffAutoRecover: "RWS.CEventId" = None

g_EventSobFakeBuffAdd: "RWS.CEventId" = None

g_EventSobFakeBuffDrop: "RWS.CEventId" = None

g_EventSobFakeBuffRefreshAll: "RWS.CEventId" = None

g_EventSobFakeBuffActivate: "RWS.CEventId" = None

#-----------------------------
# state event
#_____________________________

# simulation state transition event
g_EventSobStateTransition: "RWS.CEventId" = None
g_EventSobServerUpdateState: "RWS.CEventId" = None
g_EventSobServerUpdateCondition: "RWS.CEventId" = None
g_EventSobServerUpdateAspect: "RWS.CEventId" = None
g_EventSobFainting: "RWS.CEventId" = None
g_EventSobUpdateLPStatusNfy: "RWS.CEventId" = None  #/< Sob이 빈사 상태에 빠졋을때의 이벤트

#-----------------------------
# party event
#_____________________________

g_EventPartyUpdate: "RWS.CEventId" = None

g_EventPartyCreate: "RWS.CEventId" = None

g_EventPartyLeave: "RWS.CEventId" = None

g_EventPartyMemberAdd: "RWS.CEventId" = None

g_EventPartyMemberDel: "RWS.CEventId" = None

g_EventPartyLeaderChange: "RWS.CEventId" = None

g_EventPartyUpdateValue: "RWS.CEventId" = None

g_EventPartyMemberLocation: "RWS.CEventId" = None

g_EventPartyShareTargetRes: "RWS.CEventId" = None  #/< 공유 타겟 선택에 대한 서버 응답
g_EventPartyShareTargetNfy: "RWS.CEventId" = None  #/< 공유 타겟 선택에 대한 서버 알림

#-----------------------------
# Guild event
#_____________________________

g_EventSLGuild: "RWS.CEventId" = None
g_EventNotifyGuild: "RWS.CEventId" = None
g_EventChangeGuildName: "RWS.CEventId" = None
g_EventChangeGuildEmblem: "RWS.CEventId" = None

g_EventGuildWarehouse: "RWS.CEventId" = None
g_EventGuildWarehouseNotify: "RWS.CEventId" = None

g_EventGuildWarehouseItemInfo: "RWS.CEventId" = None
g_EventGuildWarehouseItemMove: "RWS.CEventId" = None
g_EventGuildWarehouseItemStackMove: "RWS.CEventId" = None

#-----------------------------
# Dojo event
#_____________________________

g_EventDojo: "RWS.CEventId" = None
g_EventDojoNotify: "RWS.CEventId" = None
g_EventDojoState: "RWS.CEventId" = None
g_EventDojoStateNotify: "RWS.CEventId" = None

g_EventScrambleDefaultInfo: "RWS.CEventId" = None
g_EventScrambleDefaultInfoNotify: "RWS.CEventId" = None

#-----------------------------
# HTB RP
#-----------------------------

g_EventHTBRPStock: "RWS.CEventId" = None  # HTB RP Stock ¼±ÅÃ GUI
g_EventHTBRPResult: "RWS.CEventId" = None


#-----------------------------
# Friend List Event
#_____________________________
g_EventFriendAdd_Res: "RWS.CEventId" = None
g_EventFriendDel_Res: "RWS.CEventId" = None
g_EventFriendMove_Res: "RWS.CEventId" = None
g_EventFriendList_Info: "RWS.CEventId" = None
g_EventBlackListAdd_Res: "RWS.CEventId" = None
g_EventBlackListDel_Res: "RWS.CEventId" = None
g_EventFriendInfo: "RWS.CEventId" = None
g_EventFriendInfoChange: "RWS.CEventId" = None
g_EventFriendInfoNotify: "RWS.CEventId" = None  #/< UI를 업데이트 하기 위한 이벤트 (데이터->UI)


#-----------------------------
# OtherParam Event
#_____________________________

g_EventHelpHint: "RWS.CEventId" = None
g_EventRegisterQuestPosMark: "RWS.CEventId" = None
g_EventUnregisterQuestPosMark: "RWS.CEventId" = None
g_EventShowQuestPosMark: "RWS.CEventId" = None
g_EventBind: "RWS.CEventId" = None
g_EventBindNotify: "RWS.CEventId" = None

#-----------------------------
# PrivateShop Event
#_____________________________

g_EventPrivateShopState: "RWS.CEventId" = None
g_EventPrivateShopStateVisitor: "RWS.CEventId" = None
g_EventPrivateShopItem: "RWS.CEventId" = None
g_EventPrivateShopItemDataInfo: "RWS.CEventId" = None
g_EventPrivateShopItemSelect: "RWS.CEventId" = None
g_EventPrivateShopItemBuying: "RWS.CEventId" = None
g_EventPrivateShopItemState: "RWS.CEventId" = None
g_EventPrivateShopNameTag: "RWS.CEventId" = None

#-----------------------------
# TMQ
#_____________________________
g_EventTMQEnterRes: "RWS.CEventId" = None
g_EventTMQ: "RWS.CEventId" = None
g_EventTMQNotify: "RWS.CEventId" = None
g_EventDirectionNfy: "RWS.CEventId" = None

#-----------------------------
# UD
#_____________________________
g_EventUDEnterRes: "RWS.CEventId" = None

#-----------------------------
# Broad message
#_____________________________

g_EventBroadMsgBegNfy: "RWS.CEventId" = None
g_EventBroadMsgEndNfy: "RWS.CEventId" = None

#-----------------------------
# RankBattle
#_____________________________

g_EventRBBoardInfo: "RWS.CEventId" = None  # 랭크배틀 게시판 갱신
g_EventRBJoin: "RWS.CEventId" = None  # ·©Å©¹èÆ² ½ÅÃ»°ü·Ã.

#extern RWS::CEventId g_EventRBBoardUpdate;	// 랭크배틀 게시판 갱신
#extern RWS::CEventId g_EventRBRoomInfo;		// 방의 상세 정보
#extern RWS::CEventId g_EventRBRoom;			// ·©Å©¹èÆ² ½ÅÃ» Ãë¼Ò
#extern RWS::CEventId g_EventRBMatch;			// 랭크배틀 준비 시작 취소

g_EventRBBattleStateUpdate: "RWS.CEventId" = None  # 랭크배틀 경기장 상태정보
g_EventRBBattleTeamInfo: "RWS.CEventId" = None  # ÆÀ Á¤º¸ ¾Ë¸²
g_EventRBBattlePlayerState: "RWS.CEventId" = None  # 플레이어 상태
g_EventRBBattleKillScoreUpdate: "RWS.CEventId" = None  # 킬 스코어 업데이트
g_EventRBBattleStageFinish: "RWS.CEventId" = None  # 스테이지 마침
g_EventRBBattleMatchFinish: "RWS.CEventId" = None  # °æ±â ¸¶Ä§
g_EventRBBattleEnd: "RWS.CEventId" = None  # RBBattle 월드 나가기 직전
g_EventRBForcedEnd: "RWS.CEventId" = None  # 서버쪽에서의 랭크배틀 강제종료

g_EventRBTotalScoreUpdate: "RWS.CEventId" = None  # 개인 전적 업데이트

#-----------------------------
# MailSystem
#_____________________________
g_EventMailStart: "RWS.CEventId" = None
g_EventMailLoadInfo: "RWS.CEventId" = None
g_EventMailLoadData: "RWS.CEventId" = None
g_EventMailSend: "RWS.CEventId" = None
g_EventMailRead: "RWS.CEventId" = None
g_EventMailDel: "RWS.CEventId" = None
g_EventMailReturn: "RWS.CEventId" = None
g_EventMailItemReceive: "RWS.CEventId" = None
g_EventMailReload: "RWS.CEventId" = None
g_EventMailReloadNfy: "RWS.CEventId" = None
g_EventMailLoad: "RWS.CEventId" = None
g_EventMailLock: "RWS.CEventId" = None
g_EventMailCloseNfy: "RWS.CEventId" = None
g_EventMailSystemNfy: "RWS.CEventId" = None
g_EventMailMultiDelRes: "RWS.CEventId" = None

#-----------------------------
# Char
#_____________________________
g_EventCharAway: "RWS.CEventId" = None


#-----------------------------
# Auction House
#_____________________________
g_EventAuctionHouseListRes: "RWS.CEventId" = None
g_EventAuctionHouseListData: "RWS.CEventId" = None
g_EventAuctionHouseSellRes: "RWS.CEventId" = None
g_EventAuctionHouseSellCancelRes: "RWS.CEventId" = None
g_EventAuctionHouseBuyRes: "RWS.CEventId" = None
#-----------------------------
# ActionMap
#_____________________________
g_EventActionMapLoadInfo: "RWS.CEventId" = None
g_EventActionMapUpdateRes: "RWS.CEventId" = None
g_EventActionMapClientNotify: "RWS.CEventId" = None

#_____________________________
# Portal System
#_____________________________
g_EventPortalInfoRes: "RWS.CEventId" = None  #/< 포탈 정보를 받을때
g_EventPortalAddReq: "RWS.CEventId" = None
g_EventPortalAddRes: "RWS.CEventId" = None  #/< 포탈을 등록 추가했을 때의 응답
g_EventPortalRes: "RWS.CEventId" = None  #/< 포탈을 이동요청 했을 때의 응답

#_____________________________
# Popo Icon String Notify
#_____________________________
g_EventPopoNotify: "RWS.CEventId" = None

#_____________________________
# ¹ö½º ¹× Å»°Í °ü·Ã ÀÌº¥Æ®
#_____________________________
g_EventSobOnBus: "RWS.CEventId" = None
g_EventSobOnVehicle: "RWS.CEventId" = None

g_EventSobVehicleStart: "RWS.CEventId" = None
g_EventSobRideOnOffVehicle: "RWS.CEventId" = None
g_EventSobVehicleEngine: "RWS.CEventId" = None
g_EventSobVehicleStunt: "RWS.CEventId" = None

g_EventBusMove: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# Client 와 TS 간의 연동 메시지들
#////////////////////////////////////////////////////////////////////////

# TS => Client

g_EventReloadTS: "RWS.CEventId" = None

g_EventRegQuest_Nfy: "RWS.CEventId" = None

g_EventUnregQuest_Nfy: "RWS.CEventId" = None

g_EventShowQuestWindow: "RWS.CEventId" = None

g_EventShowQuestWindow_Nfy: "RWS.CEventId" = None

g_EventUpdateQuestState_Nfy: "RWS.CEventId" = None

g_EventUpdateQuestProgressInfo_Nfy: "RWS.CEventId" = None

g_EventGiveUpQuest: "RWS.CEventId" = None

g_EventShowIndicator: "RWS.CEventId" = None

g_EventHideIndicator: "RWS.CEventId" = None

g_EventShowIndicator_Nfy: "RWS.CEventId" = None

g_EventDoQuest: "RWS.CEventId" = None

g_EventQuestProposalDialog_Req: "RWS.CEventId" = None
g_EventQuestProposalDialog_Res: "RWS.CEventId" = None

g_EventQuestUserSelectDialog_Req: "RWS.CEventId" = None
g_EventQuestUserSelectDialog_Res: "RWS.CEventId" = None

g_EventQuestRewardDialog_Req: "RWS.CEventId" = None
g_EventQuestRewardDialog_Res: "RWS.CEventId" = None

g_EventQuestNarrationDialog_Req: "RWS.CEventId" = None
g_EventQuestNarrationDialog_Res: "RWS.CEventId" = None

g_EventQuestNPCDialog_Req: "RWS.CEventId" = None
g_EventQuestNPCDialog_Res: "RWS.CEventId" = None

g_EventQuestShare_Nfy: "RWS.CEventId" = None

g_EventQuestAcceptProposal_Nfy: "RWS.CEventId" = None
g_EventQuestAcceptReward_Nfy: "RWS.CEventId" = None
g_EventQuestAcceptGiveUp_Nfy: "RWS.CEventId" = None

g_EventQuestObjDialog_Req: "RWS.CEventId" = None
g_EventQuestObjDialog_Res: "RWS.CEventId" = None

g_EventShowTutorialNfy: "RWS.CEventId" = None  # Æ©Åä¸®¾ó °ü·Ã ¾Ë¸² ÀÌº¥Æ®

g_EventTSRemovingTMQQuest_Nfy: "RWS.CEventId" = None  # TMQ Äù½ºÆ® Á¦°Å ¾Ë¸²

g_EventTSPCDialog_Nfy: "RWS.CEventId" = None

g_EventTSMudosaTeleport_Req: "RWS.CEventId" = None  # 무도사 텔레포트

g_EventTSMudosaTeleport_Res: "RWS.CEventId" = None

g_EventQuestNarrationUserSelectDialog_Req: "RWS.CEventId" = None

g_EventQuestNarrationUserSelectDialog_Res: "RWS.CEventId" = None

g_EventTSFinished: "RWS.CEventId" = None

g_EventTSSkipContainer: "RWS.CEventId" = None


# Client => TS

g_EventTSItemUse: "RWS.CEventId" = None  # 아이템 사용
g_EventTSItemGet: "RWS.CEventId" = None  # 아이템 획득
g_EventTSItemEquip: "RWS.CEventId" = None  # 아이템 장착
g_EventTSScoutUse: "RWS.CEventId" = None  # 스카우터 사용
g_EventTSSkillUse: "RWS.CEventId" = None  # ½ºÅ³ »ç¿ë
g_EventTSRankBattle: "RWS.CEventId" = None  # ·©Å©¹èÆ²
g_EventTSColTriggerObject: "RWS.CEventId" = None  # 트리거 오브젝트 충돌
g_EventTSBindStone: "RWS.CEventId" = None  # 바인드 스톤에 바인드 시
g_EventTSSearchQuest: "RWS.CEventId" = None  # 스카우터에서 퀘스트 찾기 시
g_EventTSItemUpgrade: "RWS.CEventId" = None  # 아이템 업그래이드 시
g_EventTSTeleport: "RWS.CEventId" = None  # 텔레포트 시
g_EventTSBudokai: "RWS.CEventId" = None  # 천하제일 무도회
g_EventTSSlotMachine: "RWS.CEventId" = None  # ½½·Ô ¸Ó½Å
g_EventTSHoipoiMix: "RWS.CEventId" = None  # 호이포이 믹스
g_EventTSPrivateShop: "RWS.CEventId" = None  # °³ÀÎ»óÁ¡
g_EventTSFreeBattle: "RWS.CEventId" = None  # 전투
g_EventTSItemIdentity: "RWS.CEventId" = None  # 아이템 인증
g_EventTSUseMail: "RWS.CEventId" = None  # 메일 사용
g_EventTSParty: "RWS.CEventId" = None  # 파티

g_EventTSClickSideIcon: "RWS.CEventId" = None
g_EventTSLevelCheck: "RWS.CEventId" = None
g_EventTSQuest: "RWS.CEventId" = None
g_EventTSDialogOpen: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# Server 와 TS 간의 연동 메시지들
#////////////////////////////////////////////////////////////////////////



#////////////////////////////////////////////////////////////////////////
#
# trigger direct system message
#////////////////////////////////////////////////////////////////////////

g_EventQuestDirectForward: "RWS.CEventId" = None
g_EventQuestDirectEcho: "RWS.CEventId" = None
g_EventQuestMark: "RWS.CEventId" = None


#////////////////////////////////////////////////////////////////////////
#
# trigger object
#////////////////////////////////////////////////////////////////////////

g_EventTObjectUpdateState: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
#
# DragonBall Collection
#////////////////////////////////////////////////////////////////////////
g_EventNightEffect: "RWS.CEventId" = None  # 용신 등장시 화면이 어두워지는 효과
g_EventDBCNarration: "RWS.CEventId" = None  # 용신 나레이션용 이벤트
g_EventDBCNarrationEnd: "RWS.CEventId" = None  # ¿ë½Å ³ª·¹ÀÌ¼Ç Á¾·á ÀÌº¥Æ®
g_EventDBCCheck_Res: "RWS.CEventId" = None  # Check 응답 패킷
g_EventDBCReward_Res: "RWS.CEventId" = None  # 보상 응답 패킷
g_EventDBCCollect_Nfy: "RWS.CEventId" = None  # 서버에서 일방적으로 끝낼때 패킷
g_EventDBCShedule_Info: "RWS.CEventId" = None  # DBC의 스케쥴 정보 패킷
g_EventDBCScatter: "RWS.CEventId" = None  # 드래곤볼이 흩어지는 연출 시작을 알리는 이벤트

#////////////////////////////////////////////
#
# simulation information update
#////////////////////////////////////////////

#-----------------------------
# simulation object attack mode event
#-----------------------------

g_EventSobInfoUpdate: "RWS.CEventId" = None
g_EventSobNpcCommunity: "RWS.CEventId" = None
g_EventSobTriggerObjCommunity: "RWS.CEventId" = None
g_EventSobPrivateShopCommunity: "RWS.CEventId" = None
g_EventSobDynamicObjCommunity: "RWS.CEventId" = None
g_EventSobTargetInfoUpdate: "RWS.CEventId" = None
g_EventSobTargetChanged: "RWS.CEventId" = None
g_EventSobPickWorldItem: "RWS.CEventId" = None
g_EventSobCastingDirect: "RWS.CEventId" = None
g_EventSobRevivalNotify: "RWS.CEventId" = None
g_EventNPCCommuExit: "RWS.CEventId" = None  # 커뮤니티 상태를 빠져나오는 이벤트


#////////////////////////////////////////////
#
# 정보 얻어오기.
#////////////////////////////////////////////

g_EventSobGetState: "RWS.CEventId" = None

g_EventSobGetFightingMode: "RWS.CEventId" = None

g_EventSobGetAirMode: "RWS.CEventId" = None

#////////////////////////////////////////////
#
# 트리거 오브젝트 스카우터 연출 관련
#////////////////////////////////////////////

g_EventScouter: "RWS.CEventId" = None  # 스카우터 이벤트

#////////////////////////////////////////////
#
# PopoStone World Load Ready Event
#////////////////////////////////////////////

g_EventCharReady: "RWS.CEventId" = None  # 월드 로드가 끝난 시점에 발생

#////////////////////////////////////////////
#
# SideIcon : HintIcon Register
#////////////////////////////////////////////

g_EventRegSideHintIcon: "RWS.CEventId" = None

#////////////////////////////////////////////
#
# World concept
#////////////////////////////////////////////

g_EventChangeWorldConceptState: "RWS.CEventId" = None

g_EventTMQCleintState: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# UI
#////////////////////////////////////////////////////////////////////////
g_EventToolTip: "RWS.CEventId" = None
g_EventUIConfigReload: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# Operate object
#////////////////////////////////////////////////////////////////////////
g_EventOperateObjectTimeBar: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# KnockDown Notify -> client wakeup gui
#////////////////////////////////////////////////////////////////////////
g_EventKnockDownNfy: "RWS.CEventId" = None
g_EventKnockDownWakeUpNfy: "RWS.CEventId" = None

g_EventBlockingNfy: "RWS.CEventId" = None
g_EventChargingNfy: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# Tutorial
#////////////////////////////////////////////////////////////////////////

# Actions
g_EventTLDefaultSkin: "RWS.CEventId" = None

g_EventTLGuideMsg_ShowHide: "RWS.CEventId" = None
g_EventTLGuideMsg_ChangeColor: "RWS.CEventId" = None

g_EventTLGuideIMG_ShowHide: "RWS.CEventId" = None

g_EventTLGuideIMGOk_ShowHide: "RWS.CEventId" = None

g_EventTLUIIndicator_ShowHide: "RWS.CEventId" = None

g_EventTLMouseInputLockUnlock: "RWS.CEventId" = None

g_EventTLKeyboardInputLockUnlock: "RWS.CEventId" = None

g_EventTLActionMapBackup: "RWS.CEventId" = None

g_EventTLActionMapRestore: "RWS.CEventId" = None

g_EventTLExcuteQuest: "RWS.CEventId" = None

g_EventTLAttackLockUnlock: "RWS.CEventId" = None

g_EventTLPlayCamera: "RWS.CEventId" = None

g_EventTLMinimap: "RWS.CEventId" = None

g_EventTLNotifyLockUnlock: "RWS.CEventId" = None

# Condition
g_EventTLCondition: "RWS.CEventId" = None
g_EventTLDisableMinimap: "RWS.CEventId" = None
g_EventTLDisableDialogMoveOption: "RWS.CEventId" = None
g_EventTLEnableSkip: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# Tenkaichi Budokai
g_EventMinorMatchStateUpdate: "RWS.CEventId" = None
g_EventMinorMatchTeamInfo: "RWS.CEventId" = None
g_EventMinorMatchPlayerState: "RWS.CEventId" = None
g_EventMinorMatchUpdateScore: "RWS.CEventId" = None
g_EventMinorMatchTeamScore: "RWS.CEventId" = None
g_EventMinorMatchSelection: "RWS.CEventId" = None
g_EventMinorMatchStageFinish: "RWS.CEventId" = None
g_EventMinorMatchMatchFinish: "RWS.CEventId" = None
g_EventMajorMatchStateUpdate: "RWS.CEventId" = None
g_EventMajorMatchTeamInfo: "RWS.CEventId" = None
g_EventMajorMatchPlayerState: "RWS.CEventId" = None
g_EventMajorMatchUpdateScore: "RWS.CEventId" = None
g_EventMajorMatchStageFinish: "RWS.CEventId" = None
g_EventMajorMatchMatchFinish: "RWS.CEventId" = None
g_EventFinalMatchStateUpdate: "RWS.CEventId" = None
g_EventFinalMatchTeamInfo: "RWS.CEventId" = None
g_EventFinalMatchPlayerState: "RWS.CEventId" = None
g_EventFinalMatchUpdateScore: "RWS.CEventId" = None
g_EventFinalMatchStageFinish: "RWS.CEventId" = None
g_EventFinalMatchMatchFinish: "RWS.CEventId" = None
g_EventAwardInfo: "RWS.CEventId" = None

g_EventBudokaiNoticeNfy: "RWS.CEventId" = None  #/< 천하제일무도회 공지
g_EventBudokaiStateInfoNfy: "RWS.CEventId" = None  #/< 천하제일 무도회의 현재 상태를 전송
g_EventBudokaiUpdateStateNfy: "RWS.CEventId" = None  #/< 천하제일 무도회 Main State update
g_EventBudokaiUpdateMatchStateNfy: "RWS.CEventId" = None  #/< 천하제일 무도회 Match State Update
g_EventBudokaiJoinIndividualRes: "RWS.CEventId" = None  #/< °³ÀÎ µî·Ï
g_EventBudokaiLeaveIndividualRes: "RWS.CEventId" = None  #/< °³ÀÎ Ãë¼Ò
g_EventBudokaiJoinTeamInfoRes: "RWS.CEventId" = None  #/< 팀 포인트
g_EventBudokaiJoinTeamRes: "RWS.CEventId" = None  #/< ÆÀ µî·Ï
g_EventBudokaiJoinTeamNfy: "RWS.CEventId" = None  #/< ÆÀ µî·Ï ¾Ë¸²
g_EventBudokaiLeaveTeamRes: "RWS.CEventId" = None  #/< ÆÀ µî·Ï Ãë¼Ò
g_EventBudokaiLeaveTeamNfy: "RWS.CEventId" = None  #/< ÆÀ µî·Ï Ãë¼Ò ¾Ë¸²
g_EventBudokaiLeaveTeamMemberRes: "RWS.CEventId" = None  #/< ÆÀ ¸â¹ö Ãë¼Ò
g_EventBudokaiLeaveTeamMemberNfy: "RWS.CEventId" = None  #/< ÆÀ ¸â¹ö Ãë¼Ò ¾Ë¸²
g_EventBudokaiJoinInfoRes: "RWS.CEventId" = None  #/< ÆÀ µî·Ï Á¤º¸
g_EventBudokaiMudosaInfoRes: "RWS.CEventId" = None  #/< 무도사 텔레포트 정보
g_EventBudokaiJoinStateNfy: "RWS.CEventId" = None  #/< 천하제일 무도회 참가상태
g_EventBudokaiJoinStateRes: "RWS.CEventId" = None  #/< 참가 상태 정보 결과

g_EventBudokaiProgressMessageNfy: "RWS.CEventId" = None  #/< 천하제일 무도회 진행 상태 메시지 출력

# Cinematic Command
g_EventCinematicGuiCommand: "RWS.CEventId" = None  #/< 시네마틱 커맨드

# Dialog Moveable Option
g_EventDialogMove: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
g_EventGambleAniStart: "RWS.CEventId" = None
g_EventGambleAniEnd: "RWS.CEventId" = None


#/////////////////////////////////////////////////////////////////////////////////////////
# game server change

g_EventGameServerChangeOut: "RWS.CEventId" = None
g_EventGameServerChangeIn: "RWS.CEventId" = None
g_EventGameServerChannelChanged: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# game chat option
g_EventGameChatOption: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////

#/////////////////////////////////////////////////////////////////////////////////////////
# Naming
g_EventChangeCharName: "RWS.CEventId" = None

g_EventChangeNickName: "RWS.CEventId" = None  #/< 별명 바꾸기

#/////////////////////////////////////////////////////////////////////////////////////////
# Change Class Authority Changed
g_EventChangeClassAuthorityChangedNfy: "RWS.CEventId" = None  #/< 아바타 생성뒤에도 날라온다.

#/////////////////////////////////////////////////////////////////////////////////////////
# BattleAttribute refresh ( 타겟팅된 상대의 대한 정보 )
g_EventCharRefreshBattleAttributeModifier: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# RankPoint reset notify
g_EventCharRankPointResetNfy: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# QuickSlot °ü·Ã Option Event
g_EventQuickSlotGuiMode: "RWS.CEventId" = None  #/< Äü½½·Ô È®Àå ¿É¼Ç
g_EventQuickSlotLockMode: "RWS.CEventId" = None  #/< Äü½½·Ô ¶ô ¸ðµå

#////////////////////////////////////////////////////////////////////////
# Mob °ü·Ã Event
g_EventMobDie: "RWS.CEventId" = None  #/< Mob Die

g_EventSobCreateDropItemInfo: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# Simulation layer Events Data Structer

#////////////////////////////////////////////
#
# system message


@dataclass  # was a struct
class SNtlEventSysMsg:  # system message event data structer.
    self.hSerialId: "SERIAL_HANDLE" = None  # target serial id
    self.strMsg: "str" = None
    self.bServerMsg: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSysStringMsg:
    enum TYPE { TYPE_MSGBOX = 0x01,
    TYPE_LOBBY_MSGBOX = 0x02,
    TYPE_CHAT_WARN = 0x04,
    TIMEFIXED_NOTIFY = 0x08,
    ACTION_NOTIFY = 0x10,
    TYPE_CHAT_NOTICE = 0x20,
    TYPE_LOG = 0x40,
    TYPE_CONSOLE = 0x80 }  # must be same as alarm message type

    self.eType: "RwUInt32" = None
    self.szMessage: "WCHAR" = None

@dataclass  # was a struct
class SNtlEventFormatSysMsg:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.strMsg: "str" = None
    self.bServerMsg: "RwBool" = None
    self.args: "va_list" = None

@dataclass  # was a struct
class SNtlEventFormatSysStringMsg:
    self.szMessage: "WCHAR" = None
    self.args: "va_list" = None

@dataclass  # was a struct
class SNtlEventNetSendError:
    self.pNetSender: "void" = None

#////////////////////////////////////////////
#
# world change

@dataclass  # was a struct
class SNtlEventWorldChange:
    self.bWorldChange: "RwBool" = None

@dataclass  # was a struct
class SNtlEventCreateWorld:
    self.bCreate: "RwBool" = None  #/< CreateWorld = TURE, DestroyWorld = FALSE

#////////////////////////////////////////////
#
# avatar/camera ÀÌµ¿ ¹× È¸Àü

@dataclass  # was a struct
class SNtlEventCameraSmoothingMove:
    self.bEnable: "RwBool" = None

@dataclass  # was a struct
class SNtlEventCameraShake:  # camera shake event data structer.
    self.pActor: "void" = None
    self.bLowShakeFlag: "RwBool" = None

@dataclass  # was a struct
class SNtlEventCameraDash:  # camera dash event data structer.
    self.pActor: "void" = None
    self.fDashSpeed: "RwReal" = None  # dash speed
    self.vDest: "RwV3d" = None  # dash dest

@dataclass  # was a struct
class SNtlEventCameraNpc:  # camera npc click ¿¬Ãâ event data structer.
    self.pActor: "void" = None

@dataclass  # was a struct
class SNtlEventCameraDB:
    self.pActor: "void" = None

@dataclass  # was a struct
class SNtlEventCameraTimeMachine:
    self.pObject: "void" = None  #/< 타임머신 오브젝트의 포인터

@dataclass  # was a struct
class SNtlEventCameraExplosion:
    self.pObject: "void" = None  #/< 폭발되는 객체의 포인터
    self.uiExplosionId: "int" = None  #/< 폭발 아이디 "ENtlPLExplosionEventType" 에 해당

@dataclass  # was a struct
class SNtlEventCameraTimeMachineArrive:
    self.bStart: "RwBool" = None  #/< TRUE : 시작, FALSE : 종료
    self.pObject: "void" = None  #/< 타이머신 오브젝트 객체의 포인터

@dataclass  # was a struct
class SNtlEventCameraKnockDownMatrix:  # camera knockdown matrix ¿¬Ãâ event data structer.
    self.pActor: "void" = None
    self.fLifeTime: "RwReal" = None


@dataclass  # was a struct
class SNtlEventCameraDTSplineNode:
    self.fDelayTime: "RwReal" = None
    self.vStartPos: "RwV3d" = None
    self.vEndPos: "RwV3d" = None
    self.vLookAtPos: "RwV3d" = None
    self.byDirectLookAtType: "RwUInt8" = None
    self.chKey = [None] * NTL_MAX_DIRECT_NAME  # was RwChar[NTL_MAX_DIRECT_NAME]

@dataclass  # was a struct
class SNtlEventCameraControlDelete:
    self.byControllerType: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventCameraControlBus:
    self.pActor: "CNtlSobActor" = None

#/ 옵저버 카메라 타입
class EObserverCameraType(IntEnum):
    E_OBSERVER_TYPE_STATIC = auto()  #/< 정적 카메라 위치
    E_OBSERVER_TYPE_NODE = auto()  #/< DTEditor에서 만든 데이터

@dataclass  # was a struct
class SNtlEventCameraObserver:
    self.eType: "EObserverCameraType" = None  #/< Å¸ÀÔ
    self.nIndex: "RwInt32" = None  #/< ÀÎµ¦½º

#////////////////////////////////////////////
#
# action mapping

#////////////////////////////////////////////
#
# simulation object event

#/ Sob에 보내는 이벤트들의 상위 구조체
@dataclass  # was a struct
class SNtlEventSob:
    self.hSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventActionMapJump:
    self.uiMoveFlags: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventActionMapAirJump:
    self.uiMoveFlags: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobShowNfy:
    self.hSerialId: "SERIAL_HANDLE" = None
    self.bShow: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTerrainClick:  # terrain click event data structer.
    self.vPickPos: "RwV3d" = None
    self.bServerSend: "RwBool" = None

@dataclass  # was a struct
class SNtlEventKeyboardMove:  # avater keyboard move event data structer.
    self.byMoveFlags: "RwUInt8" = None
    self.bAvatarAngleChange: "RwBool" = None
    self.fAvatarAngleY: "RwReal" = None

@dataclass  # was a struct
class SNtlEventKeyboardDashMove:
    self.uiMoveFlags: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventMouseDashMove:
    self.fLimitDist: "RwReal" = None
    self.vPickPos: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventAirDashMove:
    self.bMouse: "RwBool" = None
    self.vPickPos: "RwV3d" = None
    self.uiMoveFlags: "RwUInt32" = None
    self.bUpdateMove: "RwBool" = None

@dataclass  # was a struct
class SNtlEventAirAccelMove:
    self.byMoveDirection: "BYTE" = None
    self.bUpdateMove: "RwBool" = None

# tw: fly up/down key
class eAVATAR_AIR_UPDOWN(IntEnum):
    AVATAR_AIR_UPDOWN_NONE = auto()  # key released
    AVATAR_AIR_UPDOWN_UP = auto()
    AVATAR_AIR_UPDOWN_DOWN = auto()

@dataclass  # was a struct
class SNtlEventAvatarAirUpDown:
    self.byUpDown: "RwUInt8" = None  # eAVATAR_AIR_UPDOWN

@dataclass  # was a struct
class SNtlEventInputChangeHading:  # avater heading hading
    self.bSuccess: "RwBool" = None  # change headingÀ» Ã³¸®ÇÏ¿´´Â°¡?
    self.bSoothing: "RwBool" = None
    self.fDeltaAngleY: "RwReal" = None  # left/right

    self.bSetAngleX: "bool" = None
    self.fDeltaAngleX: "RwReal" = None  # up/down

@dataclass  # was a struct
class SNtlEventSobTargetSelect(SNtlEventSob):
    self.bSuccess: "RwBool" = None
    self.bFollow: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobTargetSelectRelease(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobAttackMarkRelease(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobAttackSelect(SNtlEventSob):
    self.pSobActor: "void" = None

@dataclass  # was a struct
class SNtlEventSobTargetMarkSelect(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobTargetMarkRelease(SNtlEventSob):
    pass  # TODO(snake): port the rest of this



@dataclass  # was a struct
class SNtlEventSobGotFocus(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobLostFocus(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobBaseCreate(SNtlEventSob):
    self.uiClassId: "RwUInt32" = None
    self.pSobObj: "void" = None

@dataclass  # was a struct
class SNtlEventSobCharCreate(SNtlEventSobBaseCreate):
    self.pCharState: "sCHARSTATE" = None

@dataclass  # was a struct
class SNtlEventSobAvatarCreate(SNtlEventSobCharCreate):
    self.bUIAvatarCreate: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobPlayerCreate(SNtlEventSobCharCreate):  # simulation player object create
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.pPcBrief: "sPC_BRIEF" = None
    self.bIsClientCreate: "RwBool" = None  # 서버가 아닌 클라이언트 자체에서 생성했는지 유무 (ex.시네마틱)

@dataclass  # was a struct
class SNtlEventSobMonsterCreate(SNtlEventSobCharCreate):  # simulation monster object create
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.pMobBrief: "sMOB_BRIEF" = None
    self.bIsClientCreate: "RwBool" = None  # 서버가 아닌 클라이언트 자체에서 생성했는지 유무 (ex.시네마틱)

@dataclass  # was a struct
class SNtlEventSobNpcCreate(SNtlEventSobCharCreate):  # simulation npc object create
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.pNpcBrief: "sNPC_BRIEF" = None
    self.bCreateName: "RwBool" = None
    self.bIsClientCreate: "RwBool" = None  # 서버가 아닌 클라이언트 자체에서 생성했는지 유무 (ex.시네마틱)

@dataclass  # was a struct
class SNtlEventSobVehicleCreate(SNtlEventSobCharCreate):  # simulation vehicle object create
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.uiVehicleTblIdx: "RwUInt32" = None
    # g_EventSobCreate 이벤트의 구조체인 경우는 Vehicle 테이블 인덱스
    # g_EventSobVehicleEngine 이벤트의 구조체인 경우는 Sob Item 핸들
    self.bForChild: "RwBool" = None
    self.bOwnerAvatar: "RwBool" = None

class UPetData:
    self.pPetData: "void" = None
    self.pPetBrief: "sSUMMON_PET_BRIEF" = None
    self.pPetProfile: "sSUMMON_PET_PROFILE" = None

@dataclass  # was a struct
class SNtlEventSobPetCreate(SNtlEventSobCharCreate):  # simulation pet object create
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None

    self.bOwnerAvatar: "RwBool" = None
    self.uPetBrief: "UPetData" = None

# Remove custom mascot create event - use existing character system

@dataclass  # was a struct
class SNtlEventSobPetSkillInfo:  # Pet Skill info
    self.bySkillCount: "BYTE" = None
    self.aSkillInfo = [None] * NTL_MAX_NPC_HAVE_SKILL  # was sSKILL_INFO_PET[NTL_MAX_NPC_HAVE_SKILL]

@dataclass  # was a struct
class SNtlEventSobWorldItemCreate(SNtlEventSobBaseCreate):
    self.vLoc: "RwV3d" = None
    self.eObjType: "RwInt32" = None
    self.pBrief: "void" = None
    self.pState: "void" = None
    self.pItemOptionSet: "void" = None

@dataclass  # was a struct
class SNtlEventSobDropItemInfoCreate(SNtlEventSobBaseCreate):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventSobItemCreate(SNtlEventSobBaseCreate):
    self.pParentSobObj: "void" = None
    self.uiItemTblId: "RwUInt32" = None
    self.sOptionSet: "sITEM_OPTION_SET" = None
    self.byPlace: "RwUInt8" = None
    self.bySlotIdx: "RwUInt8" = None
    self.byStackCount: "RwUInt8" = None
    self.byRank: "RwUInt8" = None
    self.byGrade: "RwUInt8" = None
    self.byDur: "RwUInt8" = None
    self.bNeedToIdentify: "RwBool" = None
    self.bCreateItemModel: "RwBool" = None
    self.byBattleAttribute: "RwBool" = None
    self.byRestrictState: "RwUInt8" = None
    self.wszMaker: "WCHAR" = None
    self.byDurationType: "RwUInt8" = None
    self.StartTime: "DBOTIME" = None
    self.EndTime: "DBOTIME" = None

@dataclass  # was a struct
class SNtlEventSobQuestItemCreate(SNtlEventSobBaseCreate):
    self.uiQuestItemTblId: "RwUInt32" = None
    self.bySlotIdx: "RwUInt8" = None
    self.byStackCount: "RwUInt8" = None

class eNtlEventSobWarehouseUpdateType(IntEnum):
    NESWUT_RECIEVE_DATA = auto()  #/< 서버로 부터 창고 데이터를 받았다
    NESWUT_WAREHOUSE_START = auto()  #/< Ã¢°í¸¦ ¿¬´Ù
    NESWUT_BUY_SLOT = auto()  #/< 창고를 구입한다
    NESWUT_ADD_ZENNY = auto()  #/< 창고에 제니를 넣는다
    NESWUT_SUB_ZENNY = auto()  #/< Ã¢°í¿¡¼­ Á¦´Ï¸¦ »«´Ù
    NESWUT_CLOSE = auto()  #/< 창고를 닫는다

@dataclass  # was a struct
class SNtlEventSobWarehouseUpdate:
    self.uiMessageType: "RwUInt32" = None
    self.uiSerial: "RwUInt32" = None
    self.uiValue: "RwUInt32" = None
    self.iValue2: "RwInt32" = None

@dataclass  # was a struct
class SNtlEventSobWarehouseItemCreate:
    self.byItemCount: "RwUInt8" = None  #/< 유효 아이템 갯수
    self.pData: "void" = None  #/< 실제 데이터

@dataclass  # was a struct
class SNtlEventSobStatusCreate(SNtlEventSobBaseCreate):
    self.bDamage: "RwBool" = None
    self.uiCurrHp: "RwUInt32" = None
    self.uiDamage: "RwUInt32" = None
    self.uiFillHp: "RwUInt32" = None
    self.uiFillMp: "RwUInt32" = None
    self.uiFillCp: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobTriggerObjectCreate(SNtlEventSobBaseCreate):
    self.uiTriggerObjectTblid: "RwUInt32" = None
    self.vLoc: "RwV3d" = None
    self.pPLEntity: "void" = None

@dataclass  # was a struct
class SNtlEventSobDynamicObjectCreate(SNtlEventSobBaseCreate):
    self.byType: "RwUInt8" = None
    self.uiTableIndexForType: "RwUInt32" = None
    self.vLoc: "RwV3d" = None
    self.byState: "RwUInt8" = None
    self.hOwner: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobEventObjectCreate(SNtlEventSobBaseCreate):
    self.pPlEntity: "void" = None

@dataclass  # was a struct
class SNtlEventSobProjectileCreate(SNtlEventSobBaseCreate):
    self.hOwnerSerialId: "SERIAL_HANDLE" = None
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.uiBehavior: "RwUInt32" = None
    self.byShotType: "RwUInt8" = None
    self.fSpeed: "RwReal" = None
    self.bLeftHand: "RwBool" = None
    self.bCreateHitStuffEffect: "RwBool" = None
    self.chBoneName = [None] * NTL_MAX_BONE_NAME  # was RwChar[NTL_MAX_BONE_NAME]
    self.chEffName = [None] * NTL_MAX_EFFECT_NAME  # was RwChar[NTL_MAX_EFFECT_NAME]
    self.fTargetHeight: "RwReal" = None
    self.pProjExtData: "void" = None
    self.fWeightElapsedValue: "RwReal" = None

@dataclass  # was a struct
class CNtlEventSobSkillCreate(SNtlEventSobBaseCreate):
    self.uiOwnerID: "RwUInt32" = None
    self.uiSkillTblId: "RwUInt32" = None
    self.bySlodIdx: "RwUInt8" = None
    self.byRPBonusType: "RwUInt8" = None
    self.bRPBonusAutoMode: "RwBool" = None
    self.iExp: "RwInt32" = None
    self.uiRemainTime: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobHTBSkillCreate(SNtlEventSobBaseCreate):
    self.uiOwnerID: "RwUInt32" = None
    self.uiHTBSkillTblId: "RwUInt32" = None
    self.bySlotIdx: "RwUInt8" = None
    self.uiRemainTime: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobActionSkillCreate(SNtlEventSobBaseCreate):
    self.uiActionSkillTblId: "RwUInt32" = None
    self.bySlotIdx: "RwUInt8" = None

@dataclass  # was a struct
class CNtlEventSobBuffCreate(SNtlEventSobBaseCreate):
    self.byBuffIndex: "BYTE" = None
    self.byBuffType: "BYTE" = None
    self.uiTblId: "RwUInt32" = None
    self.uiRemainTime: "RwUInt32" = None
    self.uiKeepTime: "RwUInt32" = None
    self.aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]
    self.bActive: "bool" = None


# simulation object delete
@dataclass  # was a struct
class SNtlEventSobDelete:
    self.hSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobSummonPetSpawnSync(SNtlEventSob):
    self.hPetSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobMove(SNtlEventSob):
    self.bMouseMove: "RwBool" = None  # mouse move or keyboard move
    self.vCurrLoc: "RwV3d" = None
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.byMoveFlags: "RwUInt8" = None
    self.byFormFlag: "RwUInt8" = None  # °È±â, ¶Ù±â, ¼ö¿µ.
    self.uiTimeStamp: "RwUInt32" = None
    self.byPathNodeNum: "RwUInt8" = None
    self.pPathNode: "RwV3d" = None

#/ 이동 싱크 이벤트 구조체
@dataclass  # was a struct
class SNtlEventSobMoveSync(SNtlEventSob):
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.dwTimeStamp: "DWORD" = None
    self.byMoveFlag: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobMoveCollision(SNtlEventSob):
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.vDirForced: "RwV3d" = None  #/< direction the blocked character keeps moving in
    self.fForcedSpeed: "RwReal" = None  #/< rate of its move speed while blocked

@dataclass  # was a struct
class SNtlEventSobMoveCollisionEnd(SNtlEventSob):
    self.vLoc: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobChangeHeading(SNtlEventSob):
    self.vDir: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobSecondDestMove(SNtlEventSob):
    self.byFormFlag: "RwUInt8" = None  # °È±â, ¶Ù±â, ¼ö¿µ.
    self.vCurrLoc: "RwV3d" = None
    self.vLoc: "RwV3d" = None
    self.vSecondDest: "RwV3d" = None
    self.uiTimeStamp: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobDirectionFloat(SNtlEventSob):
    self.byMoveFlags: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobSplineMove(SNtlEventSob):
    self.bGroundCheck: "RwBool" = None
    self.bRunMove: "RwBool" = None
    self.pSplineName: "RwChar" = None
    self.vStartPos: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobAdjustMovePosition(SNtlEventSob):
    self.vAdjustPos: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobDash(SNtlEventSob):
    self.vDest: "RwV3d" = None
    self.byMoveFlags: "RwUInt8" = None
    self.uiTimeStamp: "RwUInt32" = None


@dataclass  # was a struct
class SNtlEventSobFollowMove(SNtlEventSob):
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.byFormFlag: "RwUInt8" = None
    self.vCurrLoc: "RwV3d" = None
    self.fFollowRange: "RwReal" = None
    self.byReason: "RwUInt8" = None
    self.uiTimeStamp: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobMoveStop(SNtlEventSob):
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobAdjustMove(SNtlEventSob):
    self.vDest: "RwV3d" = None
    self.vHeading: "RwV3d" = None


@dataclass  # was a struct
class SNtlEventSobItemAdd(SNtlEventSob):
    self.hItemSerialId: "SERIAL_HANDLE" = None
    self.uiItemTblId: "RwUInt32" = None
    self.sOptionSet: "sITEM_OPTION_SET" = None
    self.byPlace: "RwUInt8" = None
    self.bySlotIdx: "RwUInt8" = None
    self.byStackCount: "RwUInt8" = None
    self.byRank: "RwUInt8" = None
    self.byGrade: "RwUInt8" = None
    self.byDur: "RwUInt8" = None
    self.byMaxDur: "RwUInt8" = None
    self.bNeedToIdentify: "RwBool" = None
    self.byBattleAttribute: "RwUInt8" = None
    self.byRestrictState: "RwUInt8" = None
    self.wszMaker: "WCHAR" = None
    self.byDurationType: "RwUInt8" = None
    self.StartTime: "DBOTIME" = None
    self.EndTime: "DBOTIME" = None

@dataclass  # was a struct
class SNtlEventSobItemDelete(SNtlEventSob):
    self.hItemSerialId: "SERIAL_HANDLE" = None
    self.byPlace: "RwUInt8" = None
    self.bySlotIdx: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobItemSort(SNtlEventSob):
    self.hItemSerialId: "SERIAL_HANDLE" = None
    self.byPlace: "RwUInt8" = None
    self.bySlotIdx: "RwUInt8" = None  # new position in the container
    self.byStackCount: "RwUInt8" = None
    self.bLast: "RwBool" = None  # last item of the container

@dataclass  # was a struct
class SNtlEventItemSocketInsertBead(SNtlEventSob):
    self.bSuccess: "RwBool" = None
    self.byItemPlace: "RwUInt8" = None
    self.byItemPos: "RwUInt8" = None
    self.byRestrictState: "RwUInt8" = None
    self.byDurationType: "RwUInt8" = None
    self.nUseStartTime: "DBOTIME" = None
    self.nUseEndTime: "DBOTIME" = None
    self.pRandomOption: "sITEM_RANDOM_OPTION" = None
    self.byBeadPlace: "RwUInt8" = None
    self.byBeadPos: "RwUInt8" = None
    self.byBeadRemainStack: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventItemSocketDestroyBead(SNtlEventSob):
    self.byPlace: "RwUInt8" = None
    self.byPos: "RwUInt8" = None
    self.byRestrictState: "RwUInt8" = None
    self.byDurationType: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobItemUpdate(SNtlEventSob):
    self.hItemSerialId: "SERIAL_HANDLE" = None
    self.uiItemTblId: "RwUInt32" = None
    self.sOptionSet: "sITEM_OPTION_SET" = None
    self.byPlace: "RwUInt8" = None
    self.bySlotIdx: "RwUInt8" = None
    self.byStackCount: "RwUInt8" = None
    self.byRank: "RwUInt8" = None
    self.byGrade: "RwUInt8" = None
    self.byDur: "RwUInt8" = None
    self.byMaxDur: "RwUInt8" = None
    self.bNeedToIdentify: "RwBool" = None
    self.byBattleAttribute: "RwUInt8" = None
    self.byRestrictState: "RwUInt8" = None
    self.wszMaker: "WCHAR" = None
    self.byDurationType: "RwUInt8" = None
    self.StartTime: "DBOTIME" = None
    self.EndTime: "DBOTIME" = None

@dataclass  # was a struct
class SNtlEventSobItemDurUpdate(SNtlEventSob):
    self.byDur: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobItemMove(SNtlEventSob):
    self.hSrcSerial: "SERIAL_HANDLE" = None
    self.bySrcPlace: "RwUInt8" = None
    self.bySrcSlotIdx: "RwUInt8" = None
    self.hDestSerial: "SERIAL_HANDLE" = None
    self.byDestPlace: "RwUInt8" = None
    self.byDestSlotIdx: "RwUInt8" = None
    self.byBattleAttribute: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobItemStackMove(SNtlEventSob):
    self.hSrcSerial: "SERIAL_HANDLE" = None
    self.bySrcPlace: "RwUInt8" = None
    self.bySrcSlotIdx: "RwUInt8" = None
    self.bySrcStackCount: "RwUInt8" = None
    self.hDestSerial: "SERIAL_HANDLE" = None
    self.byDestPlace: "RwUInt8" = None
    self.byDestSlotIdx: "RwUInt8" = None
    self.byDestStackCount: "RwUInt8" = None
    self.byBattleAttribute: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobEquipChange(SNtlEventSob):
    self.bySlotIdx: "RwUInt8" = None
    self.uiTblId: "RwUInt32" = None
    self.byGrade: "RwUInt8" = None
    self.byBattleAttribute: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobItemUseAction(SNtlEventSob):
    self.uiItemTableIdx: "RwUInt32" = None
    self.ucSkillResultCount: "RwUInt8" = None
    self.pSkillResult: "sSKILL_RESULT" = None

@dataclass  # was a struct
class SNtlEventSobItemUpgrade:
    self.byItemGrade: "BYTE" = None
    self.byItemPlace: "BYTE" = None
    self.byItemPos: "BYTE" = None
    self.byStonePlace: "BYTE" = None
    self.byStonePos: "BYTE" = None
    self.byStoneStack: "BYTE" = None
    self.byCorePlace: "BYTE" = None
    self.byCorePos: "BYTE" = None
    self.byCoreStack: "BYTE" = None
    self.bItemDestroy: "bool" = None

@dataclass  # was a struct
class SNtlEventSobItemChangeOptionSet:
    self.pOptionSet: "void" = None
    self.byItemPlace: "BYTE" = None
    self.byItemPos: "BYTE" = None
    self.byKitPlace: "BYTE" = None
    self.byKitPos: "BYTE" = None
    self.byKitRemainStack: "BYTE" = None

@dataclass  # was a struct
class SNtlEventSobItemChangeBattleAttribute:
    self.byBattleAttribute: "BYTE" = None
    self.byItemPlace: "BYTE" = None
    self.byItemPos: "BYTE" = None

@dataclass  # was a struct
class SNtlEventSobEquippedItemUpgradeAll:
    self.byCount: "RwUInt8" = None  # Equip Index¿Í µ¿ÀÏ
    self.abyUpgradeValue: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobQuestItemAdd(SNtlEventSob):
    self.uiQuestItemTblId: "RwUInt32" = None
    self.bySlotIdx: "RwUInt8" = None
    self.byStackCount: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobQuestItemDelete(SNtlEventSob):
    self.bySlotIdx: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobQuestItemMove(SNtlEventSob):
    self.bySrcSlotIdx: "RwUInt8" = None
    self.uiSrcTblIdx: "RwUInt32" = None
    self.byDestSlotIdx: "RwUInt8" = None
    self.uiDestTblIdx: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobQuestItemUpdate(SNtlEventSob):
    self.bySlotIdx: "RwUInt8" = None
    self.byCount: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobItemCancel(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobItemCasting(SNtlEventSob):
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.uiItemTblId: "RwUInt32" = None
    self.fCurrCastingTime: "RwReal" = None
    self.fMaxCastingTime: "RwReal" = None

@dataclass  # was a struct
class SNtlEventSobDeleteQuickSlotIcon(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventPartySelectStateInit:
    self.bySelectState: "BYTE" = None
    self.dwParam: "DWORD" = None
    self.bLastStage: "bool" = None

@dataclass  # was a struct
class SNtlEventPartySelectState:
    self.hTarget: "HOBJECT" = None
    self.bySelectState: "BYTE" = None

@dataclass  # was a struct
class SNtlEventBattleDungeonStateUpdate:
    self.byStage: "BYTE" = None
    self.titleTblidx: "TBLIDX" = None
    self.subTitleTblidx: "TBLIDX" = None
    self.dwLimitTime: "DWORD" = None

@dataclass  # was a struct
class SNtlEventBattleDungeonLimitTime:
    self.dwLimitTime: "DWORD" = None
    self.bStart: "bool" = None


@dataclass  # was a struct
class SNtlEventSobItemRestrictionUpdate(SNtlEventSob):
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None
    self.byRestrictState: "BYTE" = None

@dataclass  # was a struct
class SNtlEventSobStanding(SNtlEventSob):
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None


@dataclass  # was a struct
class SNtlEventSobFightingMode(SNtlEventSob):
    self.bFightingMode: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobAttack(SNtlEventSob):
    self.hAttackerSerialId: "SERIAL_HANDLE" = None
    self.hDefenderSerialId: "SERIAL_HANDLE" = None
    self.byAttRes: "RwUInt8" = None
    self.bChainAtt: "RwBool" = None
    self.byAttSeq: "RwUInt8" = None
    self.byBlocking: "RwUInt8" = None
    self.uiDamage: "RwUInt32" = None
    self.uiAbsorbedDamage: "RwUInt32" = None
    self.uiReflectedDamage: "RwUInt32" = None
    self.lpEpRecovered: "sDBO_LP_EP_RECOVERED" = None
    self.vPushDir: "RwV3d" = None
    self.uiSyncEventId: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobSpecialAttack(SNtlEventSob):
    self.hAttackerSerialId: "SERIAL_HANDLE" = None
    self.hDefenderSerialId: "SERIAL_HANDLE" = None
    self.byAttackType: "BYTE" = None
    self.bySourceType: "BYTE" = None
    self.sourceTblidx: "TBLIDX" = None
    self.byAttackResult: "BYTE" = None
    self.uiDamage: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobAttacked(SNtlEventSob):
    self.hAttackerSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobPetBeginAttack(SNtlEventSob):
    self.hDefenderSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobHit(SNtlEventSob):
    self.sHitStuff: "SHitStuff" = None

@dataclass  # was a struct
class SNtlEventSobAttackFollow(SNtlEventSob):
    self.hDefenderSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobAttackMode(SNtlEventSob):
    self.bAttackMode: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobJump(SNtlEventSob):
    self.byMoveDirection: "RwUInt8" = None
    self.vDir: "RwV3d" = None
    self.vJumpDir: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobJumpDirection(SNtlEventSob):
    self.vJumpDir: "RwV3d" = None
    self.uiTimeStamp: "RwUInt32" = None


@dataclass  # was a struct
class SNtlEventSobJumpEnd(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventSobAirJump(SNtlEventSob):
    self.byMoveDirection: "RwUInt8" = None
    self.vDir: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobAirAccel(SNtlEventSob):
    self.byMoveFlag: "RwUInt8" = None
    self.byMoveDirection: "RwUInt8" = None
    self.vLoc: "RwV3d" = None
    self.vDir: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobSit(SNtlEventSob):
    self.bSitDown: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobPrivateShop(SNtlEventSob):
    self.wcShopName = [None] * NTL_MAX_PRIVATESHOP_NAME  # was WCHAR[NTL_MAX_PRIVATESHOP_NAME]
    self.bIsOwnerEmpty: "RwBool" = None
    self.byShopState: "RwUInt8" = None

#/ 전직 이벤트 구조체
@dataclass  # was a struct
class SNtlEventSobConvertClass(SNtlEventSob):
    self.byClass: "RwUInt8" = None

#/ 모델 체인지 이벤트 구조체
@dataclass  # was a struct
class SNtlEventSobChangeAdult(SNtlEventSob):
    self.bAdult: "RwBool" = None  #/ True면 성인, False면 어린이로 바꾼다.

@dataclass  # was a struct
class SDboEventCharTitleSelectNfy(SNtlEventSob):
    self.uiTitle: "TBLIDX" = None

@dataclass  # was a struct
class SNtlEventEnableAir:
    self.bFlag: "bool" = None

@dataclass  # was a struct
class SNtlEventSetAp:
    self.nAp: "int" = None
    self.nMaxAp: "int" = None

@dataclass  # was a struct
class SNtlEventSobDirectPlay(SNtlEventSob):
    self.byDirectType: "RwUInt8" = None
    self.uiTblId: "RwUInt32" = None
    self.bTimeLoop: "RwBool" = None
    self.fLoopTime: "RwReal" = None

@dataclass  # was a struct
class SNtlEventSobAnimPlay(SNtlEventSob):
    self.uiAnimId: "RwUInt32" = None
    self.bTimeLoop: "RwBool" = None
    self.fLoopTime: "RwReal" = None

@dataclass  # was a struct
class SNtlEventSobMascotEmotion(SNtlEventSob):  #/< hSerialId = the mascot
    self.byEmotion: "RwUInt8" = None  #/< eMASCOT_EMOTION
    self.skillTblidx: "TBLIDX" = None  #/< mascot skill of a MASCOT_EMOTION_SKILL, else INVALID_TBLIDX


@dataclass  # was a struct
class SNtlEventSobProxyGUIUpdate(SNtlEventSob):
    self.uiUpdateFlags: "RwUInt32" = None
    self.bShow: "RwBool" = None


@dataclass  # was a struct
class SNtlEventSobCooling(SNtlEventSob):
    self.bStartOrEnd: "RwBool" = None
    /** True : start , False : end */

@dataclass  # was a struct
class SNtlEventActionMapSkillUse(SNtlEventSob):
    self.bExistTarget: "RwBool" = None
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.hSkillSerialId: "SERIAL_HANDLE" = None
    self.fFollowRange: "RwReal" = None
    self.bySkillSlotIdx: "RwUInt8" = None
    self.byRpBonusType: "RwUInt8" = None
    self.skillTblidx: "TBLIDX" = None

@dataclass  # was a struct
class SNtlEventActionMapHTBUse(SNtlEventSob):
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.hSkillSerialId: "SERIAL_HANDLE" = None
    self.fFollowRange: "RwReal" = None
    self.bySkillSlotIdx: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventActionMapItemUse(SNtlEventSob):
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.byPlace: "RwUInt8" = None
    self.byPos: "RwUInt8" = None
    self.hRefObject: "SERIAL_HANDLE" = None
    self.byKeyPlace: "RwUInt8" = None
    self.byKeyPos: "RwUInt8" = None
    self.byCastingTime: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventActionMapSocialUse:
    self.uiTblId: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventActionMapCharging:
    self.bStartOrEnd: "RwBool" = None  # TRUE : start , FALSE : end

@dataclass  # was a struct
class SNtlEventActionMapBlocking:
    self.bStartOrEnd: "RwBool" = None  # TRUE : start , FALSE : end


@dataclass  # was a struct
class SNtlEventActionMapAutoFollow:
    self.hTargetSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobSkillCancel(SNtlEventSob):
    self.wReason: "RwUInt16" = None

@dataclass  # was a struct
class SNtlEventSobSkillAffectingCancel(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventSobSkillCasting(SNtlEventSob):
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.uiSkillTblId: "RwUInt32" = None
    self.fCurrCastingTime: "RwReal" = None
    self.fMaxCastingTime: "RwReal" = None

@dataclass  # was a struct
class SNtlEventSobSkillAction(SNtlEventSob):
    self.wResultCode: "RwUInt16" = None
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.uiSkillTblId: "RwUInt32" = None
    self.byRpBonusType: "RwUInt8" = None
    self.byResultCount: "RwUInt8" = None
    /** skill result count */
    self.pSkillAct: "sSKILL_RESULT" = None
    self.uiSyncEventId: "RwUInt32" = None
    self.vFinalLoc: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventSobSkillActioned(SNtlEventSob):
    self.hAttackerSerialId: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventSobSkillResult(SNtlEventSob):
    self.byResultCount: "RwUInt8" = None
    self.pSkillResult: "sSKILL_RESULT" = None

@dataclass  # was a struct
class SNtlEventSobSkillAdd(SNtlEventSob):
    self.bySkillSlotIdx: "RwUInt8" = None
    self.uiSkillTblId: "RwUInt32" = None


@dataclass  # was a struct
class SNtlEventSobSkillUpgrade(SNtlEventSob):
    self.bySkillSlotIdx: "RwUInt8" = None
    self.uiUpgradeSkillTblId: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobSkillResetOne(SNtlEventSob):
    self.preSkillTblidx: "TBLIDX" = None
    self.resetSkillTblidx: "TBLIDX" = None
    self.skillIndex: "BYTE" = None

@dataclass  # was a struct
class SNtlEventSobSocialAction(SNtlEventSob):
    self.uiTblIdx: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobSocialActionCooling:
    self.uiTblIdx: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSetSkillPassiveEffect:
    self.uiSkillTblidx: "RwUInt32" = None
    self.bySkillSlotIdx: "RwUInt8" = None
    self.pPassiveEffectData: "sDBO_UPDATED_SKILL_DATA" = None

@dataclass  # was a struct
class SNtlEventSobSkillInfoText:
    self.byMsgType: "BYTE" = None
    self.uiColor: "int" = None
    self.wchMsg: "WCHAR" = None

@dataclass  # was a struct
class SNtlEventSobHTBSkillAdd(SNtlEventSob):
    self.byHTBSkillSlotIdx: "RwUInt8" = None
    self.uiHTBSkillTblId: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobHTBSkillAction(SNtlEventSob):
    self.pCharState: "sCHARSTATE" = None

@dataclass  # was a struct
class SNtlEventSobBuffAdd(SNtlEventSob):
    self.byBuffIndex: "BYTE" = None
    self.byBuffType: "BYTE" = None
    self.uiTblId: "RwUInt32" = None
    self.uiRemainTime: "RwUInt32" = None
    self.uiKeepTime: "RwUInt32" = None
    self.aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]
    self.bActive: "bool" = None

@dataclass  # was a struct
class SNtlEventSobBuffDrop(SNtlEventSob):
    self.byBuffIndex: "BYTE" = None
    self.byBuffType: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobBuffRefreshAll(SNtlEventSob):
    self.byCount: "RwUInt8" = None
    self.pBuffInfo: "sBUFF_INFO" = None

@dataclass  # was a struct
class SNtlEventSobBuffActivate(SNtlEventSob):
    self.pBuffInfo: "sBUFF_INFO" = None

@dataclass  # was a struct
class SNtlEventSobBuffAutoRecover(SNtlEventSob):
    self.byBuffIndex: "BYTE" = None
    self.dwRemainTime: "DWORD" = None
    self.dwRemainValue: "DWORD" = None

SNtlEventFakeBuffAdd = SNtlEventSobBuffAdd
SNtlEventFakeBuffDrop = SNtlEventSobBuffDrop
SNtlEventFakeBuffRefreshAll = SNtlEventSobBuffRefreshAll


@dataclass  # was a struct
class SNtlEventSobStateTransition(SNtlEventSob):
    self.uiTransState: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobServerUpdateState(SNtlEventSob):
    self.pState: "sCHARSTATE" = None

@dataclass  # was a struct
class SNtlEventSobServerUpdateCondition(SNtlEventSob):
    self.dwCondition: "QWORD" = None

@dataclass  # was a struct
class SNtlEventSobServerUpdateAspect(SNtlEventSob):
    self.sApectState: "sASPECTSTATE" = None

@dataclass  # was a struct
class SNtlEventSobFainting(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventSobUpdateLPStatusNfy(SNtlEventSob):
    self.bEmergency: "RwBool" = None  # TRUE : 빈사 상태, FALSE : 일반 상태

@dataclass  # was a struct
class SNtlEventNightEffect:
    self.bOn: "RwBool" = None

#////////////////////////////////////////////
#
# simulation information update


# AIUT => AvatarInfoUpdateType

class EEventAvatarInfoUpdateType(IntEnum):
    EVENT_AIUT_ATTR = 0x0001
    EVENT_AIUT_ATTR_LEVELUP = 0x0002
    EVENT_AIUT_ITEM = 0x0004
    EVENT_AIUT_QUESTITEM = 0x0008
    EVENT_AIUT_SKILL = 0x0010
    /** avatar가 최초 생성시 스킬이 왕창 새로이 생성된다 */ = auto()
    EVENT_AIUT_SKILL_LEARN = 0x0020
    /** 스킬 배우기 */ = auto()
    EVENT_AIUT_SKILL_LEVELUP = 0x0040
    /** ½ºÅ³ level up*/ = auto()
    EVENT_AIUT_SKILL_SP = 0x0080
    /** ½ºÅ³ SP */ = auto()
    EVENT_AIUT_SKILL_COOLING_START = 0x0100
    /** ½ºÅ³ cooling start = > uiParam1 : icon serial*/
    EVENT_AIUT_SKILL_COOLING_END = 0x0200
    /** ½ºÅ³ cooling end = > uiParam1 : icon serial*/
    EVENT_AIUT_BUFF = 0x0400
    EVENT_AIUT_DIE = 0x0800
    EVENT_AIUT_ZENNY = 0x1000
    EVENT_AIUT_HTBSKILL_LEARN = 0x2000
    /** HTB 배우기 **/ = auto()
    EVENT_AIUT_WAREHOUSE = 0x4000
    /** 아이템을 제외한 창고 내부에서의 변화 **/ = auto()
    EVENT_AIUT_SKILL_RPBONUS = 0x8000
    /** RPTypeº¯È­ **/ = auto()
    EVENT_AIUT_SKILL_UI_INIT = 0x00010000
    /** 스킬 UI 초기화(서버이동) **/ = auto()
    EVENT_AIUT_SKILL_INIT = 0x00020000
    /** ½ºÅ³ HTB ÃÊ±âÈ­(SP ¹ÝÈ¯) **/ = auto()
    EVENT_AIUT_POINT_HONOR = 0x00040000
    /** 명예 포인트 */ = auto()
    EVENT_AIUT_POINT_MUDOSA = 0x00080000
    /** 무도사 포인트 */ = auto()
    EVENT_AIUT_NETPY = 0x00100000  #/< PC방용 NetPy 포인트
    EVENT_AIUT_SKILL_RESET_ONE = 0x00200000
    EVENT_AIUT_SKILL_CHECK_UPGRADABLE = 0x00400000

@dataclass  # was a struct
class SNtlEventSobInfoUpdate(SNtlEventSob):
    self.uiUpdateType: "RwUInt32" = None
    self.uiParam1: "RwUInt32" = None


@dataclass  # was a struct
class SNtlEventSobNpcCommunity(SNtlEventSob):
    self.bShow: "RwBool" = None
    self.uiTriggerId: "RwUInt32" = None
    self.byInputType: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobTriggerObjCommunity(SNtlEventSob):
    self.bShow: "RwBool" = None
    self.uiTriggerId: "RwUInt32" = None
    self.byInputType: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobPrivateShopCommunity(SNtlEventSob):
    self.bOwnerEmpty: "RwBool" = None
    self.byShopState: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobDynamicObjCommunity(SNtlEventSob):
    self.bShow: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobTargetInfoUpdate(SNtlEventSob):
    self.bShow: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobTargetChanged(SNtlEventSob):
    self.hTarget: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobPickWorldItem(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventSobCastingDirect:
    self.pActor: "CNtlSobActor" = None
    self.bSkillOrItemCasting: "RwBool" = None  # TRUE : skill, FALSE : item
    self.bStartOrEnd: "RwBool" = None  # TRUE : start, FALSE : end

class ePartyMesssageType(IntEnum):  #/< 파티 메세지(SNtlEventPartyUpdate, SNtlEventPartyUpdateValue이 같은 것을 쓴다)
    PMT_PARTY_CREATE = auto()  #/< 파티 생성
    PMT_PARTY_LEAVE = auto()  #/< 파티 탈퇴
    PMT_PARTY_MEMBER_ADD = auto()  #/< 파티원 추가
    PMT_PARTY_MEMBER_DEL = auto()  #/< 파티원 탈퇴
    PMT_PARTY_LEADER_CHANGE = auto()  #/< 파티장 변경

    PMT_ZENNY_DIVISION = auto()  #/< 제니 분배 방식이 변경 되었다
    PMT_ITEM_DIVISION = auto()  #/< 아이템 분배 방식이 변경 되었다

    PMT_LP = auto()  #/< LP 업데이트
    PMT_EP = auto()  #/< EP 업데이트
    PMT_LEVEL = auto()  #/< Level 업데이트
    PMT_CLASS = auto()  #/< Å¬·¡½º º¯°æ

    PMT_MEMBER_LOCATION = auto()  #/< 맴버 위치

    PMT_PARTY_DUNGEON_STATE = auto()  #/< 파티 던전 상태
    PMT_PARTY_DUNGEON_INITIALIZE = auto()  #/< 파티 초기화

@dataclass  # was a struct
class SNtlEventPartyUpdate:  #/< 시뮬레이션용 파티 메세지
    self.iMessage: "RwInt32" = None  #/< 파티 메세지
    self.hSerialId: "SERIAL_HANDLE" = None  #/< 해당 맴버의 시리얼
    self.uiValue: "RwUInt32" = None  #/< ¸Þ¼¼Áö¿¡ µû¸¥ ¼öÄ¡
    self.iValue2: "RwInt32" = None  #/< ¸Þ¼¼Áö¿¡ µû¸¥ ¼öÄ¡

@dataclass  # was a struct
class SNtlEventPartyUpdateValue:  #/< 클라이언트용 파티 메세지
    self.iValueType: "RwInt32" = None  #/< PartyUpdateValue Type
    self.hSerial: "SERIAL_HANDLE" = None  #/< 해당 맴버의 시리얼
    self.uiValue: "RwUInt32" = None  #/< ¸Þ¼¼Áö¿¡ µû¸¥ ¼öÄ¡
    self.iValue2: "RwInt32" = None  #/< ¸Þ¼¼Áö¿¡ µû¸¥ ¼öÄ¡

@dataclass  # was a struct
class SNtlEventPartyMemberLocation:
    self.uiSerial: "RwUInt32" = None  #/< ¸É¹ö ½Ã¸®¾ó
    self.uiWorldID: "RwUInt32" = None  #/< 월드 아이디
    self.uiWorldTbl: "RwUInt32" = None  #/< 월드 테이블 아이디
    self.vCurLoc: "RwV3d" = None  #/< 위치

@dataclass  # was a struct
class SNtlEventPartyCreate:
    self.pcName: "WCHAR" = None  #/< 파티 이름

@dataclass  # was a struct
class SNtlEventPartyAdd:
    self.hSerial: "SERIAL_HANDLE" = None
    self.pcName: "WCHAR" = None
    self.byRace: "RwUInt8" = None
    self.byClass: "RwUInt8" = None
    self.byLevel: "RwUInt8" = None
    self.curLP: "RwInt32" = None
    self.maxLP: "RwInt32" = None
    self.wCurEP: "RwUInt16" = None
    self.wMaxEP: "RwUInt16" = None
    self.uiWorldTableIndex: "RwUInt32" = None
    self.uiWorldID: "RwUInt32" = None
    self.v3Pos: "RwV3d" = None

class eSLGuildEvent(IntEnum):
    SLGE_GUILD_INFO = auto()  #/< 길드 정보를 받는다

    SLGE_ADD_MEMBER = auto()  #/< 길드 맴버 한명의 정보를 받는다
    SLGE_DEL_MEMBER = auto()  #/< 길드 맴버 한명의 정보를 지운다

    SLGE_APPOINT_MASTER = auto()  #/< 길드장 임명
    SLGE_APPOINT_SECOND_MASTER = auto()  #/< 부길드장 임명
    SLGE_DISMISS_SECOND_MASTER = auto()  #/< 부길드장 직위 해제
    SLGE_APPOINT_MEMBER = auto()  #/< 일반 길드원으로 임명

    SLGE_BEING_DISBAND = auto()  #/< ±æµå ÇØ»ê ´ë±â
    SLGE_CANCLE_DISBAND = auto()  #/< ÇØ»ê Ãë¼Ò
    SLGE_DISBAND = auto()  #/< ±æµå ÇØ»ê

    SLGE_MEM_POS = auto()  #/< 맴버 위치 변경
    SLGE_MEM_CLASS = auto()  #/< ¸É¹ö Å¬·¡½º º¯°æ
    SLGE_MEM_LEVEL = auto()  #/< ¸É¹ö ·¹º§ º¯°æ
    SLGE_MEM_REPUTATION = auto()  #/< 맴버 평판 변경
    SLGE_MEM_NAME = auto()  #/<

    SLGE_MEM_ONLINE = auto()  #/< 맴버 게임 접속
    SLGE_MEM_OFFLINE = auto()  #/< 맴버 게임 나감

    SLGE_CHANGE_GUILD_NAME = auto()  #/< 길드의 이름이 바뀌었다
    SLGE_CHANGE_GUILD_EMBLEM = auto()  #/< 길드의 문장이 바뀌었다
    SLGE_CHANGE_FUNCTION = auto()  #/< ±æµå ±â´É º¯°æ
    SLGE_CHANGE_REPUTATION = auto()  #/< ±æµå ¸í¼º º¯°æ
    SLGE_CHANGE_INVEST_ZENNY = auto()  #/< 길드를 위해 제니를 투자하였다

    SLGE_NOTICE = auto()  #/< 길드 공지 변경
    SLGE_DOGI = auto()  #/< µµº¹ »ö»ó º¯°æ
    SLGE_DOGI_NFY = auto()  #/< 도복 색상 변경된 데이터

@dataclass  # was a struct
class SNtlEventGuild:
    self.iMessage: "RwInt32" = None
    self.uiParam: "RwUInt32" = None
    self.pData: "void" = None
    self.pExData: "void" = None

@dataclass  # was a struct
class SNtlEventNotifyGuild:
    self.iMessage: "RwInt32" = None
    self.uiParam: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventChangleGuildName(SNtlEventSob):
    self.pwcGuildName: "WCHAR" = None

@dataclass  # was a struct
class SNtlEventChangleGuildEmblem:
    self.hHandle: "SERIAL_HANDLE" = None
    self.byTypeA: "RwUInt8" = None
    self.byTypeAColor: "RwUInt8" = None
    self.byTypeB: "RwUInt8" = None
    self.byTypeBColor: "RwUInt8" = None
    self.byTypeC: "RwUInt8" = None
    self.byTypeCColor: "RwUInt8" = None

class eDojoEventType(IntEnum):
    DOJO_EVENT_DOJO_INFO = auto()  #/< 도장 기본 정보를 받았다
    DOJO_EVENT_CHANGE_LEVEL = auto()  #/< 도장의 레벨 변경
    DOJO_EVENT_CHANGE_TENKAI_SEED_PLAYER = auto()  #/< 도장을 소유한 유파의 천하제일 무도회 시드 출전자 변경
    DOJO_EVENT_CHANGE_DOJO_NOTICE = auto()  #/< 도장 공지
    DOJO_EVENT_NPC_GUI_INFO = auto()  #/< GUI Ç¥½Ã Á¤º¸
    DOJO_EVENT_LOST_DOJO = auto()  #/< 도장의 소유권을 잃었다

    DOJO_EVENT_SCRAMBLE_ACCEPT = auto()  #/< 도장 쟁탈전 수락
    DOJO_EVENT_SCRAMBLE_TELEPORT_PROPOSAL = auto()  #/< 도장 쟁탈전 텔레포트를 할 수 있다는 서버의 알림

    DOJO_EVENT_SEAL_ATTACK_STATE = auto()  #/< 도장 쟁탈전중 인장 위치, 상태 정보
    DOJO_EVENT_SEAL_ATTACK_BEGIN = auto()  #/< 도장 쟁탈전중 인장을 뺏기 위한 캐스팅을 시작한다
    DOJO_EVENT_SEAL_ATTACK_END = auto()  #/< 도장 쟁탈전중 인장을 뺏기 위한 캐스팅을 종료한다
    DOJO_EVENT_SCRAMBLE_SCORE = auto()  #/< 도장 쟁탈전 점수
    DOJO_EVENT_SCRAMBLE_CHANGE_SEAL_OWNER = auto()  #/< 도장 인장 소유 유파 변경

    DOJO_EVENT_SCRAMBLE_RESULT = auto()  #/< 도장 쟁탈전 결과
    DOJO_EVENT_SCRAMBLE_REWARD = auto()  #/< 도장 쟁탈전 보상

@dataclass  # was a struct
class SNtlEventDojo:
    self.byDojoEvent: "RwUInt8" = None
    self.uiParam: "RwUInt32" = None
    self.pExData: "VOID" = None
    self.pExData2: "VOID" = None
    self.pExData3: "VOID" = None

@dataclass  # was a struct
class SNtlEventDojoMessage:
    self.uiDojoTableIndex: "RwUInt32" = None
    self.byDojoState: "RwUInt8" = None
    self.ui64time: "RwUInt64" = None

@dataclass  # was a struct
class SNtlEventScrambleDefaultInfo:
    self.uiDojoTableIndex: "RwUInt32" = None
    self.uiDefenceGuildID: "RwUInt32" = None
    self.uiOffenceGuildID: "RwUInt32" = None
    self.pwcDefenceGuildName: "WCHAR" = None
    self.pwcOffenceGuildName: "WCHAR" = None
    self.pDefenceGuildEmblem: "VOID" = None
    self.pOffenceGuildEmblem: "VOID" = None

class eGuildWarehouseEventType(IntEnum):
    GUILD_WAREHOUSE_EVENT_START = auto()
    GUILD_WAREHOUSE_EVENT_SET_ZENNY = auto()
    GUILD_WAREHOUSE_EVENT_ADD_ZENNY = auto()
    GUILD_WAREHOUSE_EVENT_SUB_ZENNY = auto()
    GUILD_WAREHOUSE_EVENT_SET_ITEM = auto()
    GUILD_WAREHOUSE_EVENT_END = auto()

@dataclass  # was a struct
class SNtlGuildWarehouse:
    self.byMessage: "RwUInt8" = None
    self.uiParam: "RwUInt32" = None
    self.uiParam2: "RwUInt32" = None

SNtlGuildWarehouseNotify = SNtlGuildWarehouse

@dataclass  # was a struct
class SNtlGuildWarehouseItemInfo:
    self.byPlace: "RwUInt8" = None
    self.byItemCount: "RwUInt8" = None
    self.pData: "VOID" = None

@dataclass  # was a struct
class SNtlGuildWarehouseItemMove:
    self.hSrcItem: "SERIAL_HANDLE" = None
    self.hDestItem: "SERIAL_HANDLE" = None
    self.bySrcPlace: "RwUInt8" = None
    self.bySrcPos: "RwUInt8" = None
    self.byDestPlace: "RwUInt8" = None
    self.byDestPos: "RwUInt8" = None

@dataclass  # was a struct
class SNtlGuildWarehouseItemStackMove:
    self.hSrcItem: "SERIAL_HANDLE" = None
    self.hDestItem: "SERIAL_HANDLE" = None
    self.bySrcPlace: "RwUInt8" = None
    self.bySrcPos: "RwUInt8" = None
    self.byDestPlace: "RwUInt8" = None
    self.byDestPos: "RwUInt8" = None
    self.bySrcStackCount: "RwUInt8" = None
    self.byDestStackCount: "RwUInt8" = None

@dataclass  # was a struct
class SNtlGuildWarehouseZennuInfo:
    self.uiZenny: "RwUInt32" = None

#-----------------------------
# OtherParam Evect
#_____________________________

@dataclass  # was a struct
class SNtlEventHelpHint:
    self.uiHelpHint: "RwUInt32" = None

class eTMQEventType(IntEnum):
    TBT_COUNTDOWN = auto()  #/< TMQ Play time 계산 진행 여부
    TET_REWARD = auto()  #/< TMQ º¸»ó
    TET_INFOMATION_NFY = auto()  #/< Á¤º¸ Å¸ÀÔ eTIMEQUEST_INFORMATION_TYPE
    TET_COUPON_COUNT = auto()  #/< TMQ 쿠폰 정보
    TET_TMQ_POINT = auto()  #/< TMQ 포인트
    TET_GAME_TIME = auto()  #/< TMQ 게임 시간
    TET_CLEAR_TIME = auto()
    TET_BONUS_TIME = auto()
    TET_DAY_RECORD = auto()
    TET_IS_BEST_RECORD = auto()
    TET_TIME_UNTIL_TELEPORT_TO_MAINWORLD = auto()

@dataclass  # was a struct
class SNtlEventTMQ:
    self.uiEventType: "RwUInt32" = None
    self.hTargetHandle: "SERIAL_HANDLE" = None
    self.uiValue: "RwUInt32" = None
    self.pExData: "void" = None

@dataclass  # was a struct
class SNtlEventTMQNotify:
    self.uiEventType: "RwUInt32" = None
    self.uiValue: "RwUInt32" = None

#////////////////////////////////////////////
# Rank Battle °ü·Ã
#struct SNtlEventRBBoardUpdate
#{
#	RwUInt32		tblidx;
#	RwUInt16		wTotalPage;
#	RwUInt16		wCurPage;
#	RwUInt8			byRoomCount;
#	RwUInt8			byRoomType;
#	void*			pRoomList;
#};
#
#struct SNtlEventRBRoomInfo
#{
#	RwUInt8			byRoomMode;
#	void*			pRoomInfo;
#};
#
#struct SNtlEventRBRoom
#{
#	enum TYPE { ROOM_CREATE, ROOM_LEAVE, ROOM_CHALLENGE, ROOM_JOIN_CHALLENGE, ROOM_JOIN_OWNER };
#
#	RwInt32			type;
#	RwUInt32		tblidx;
#	RwUInt32		roomidx;
#};
#
#struct SNtlEventRBMatch
#{
#	enum TYPE { MATCH_READY, MATCH_START, MATCH_CANCEL, MATCH_CANCELED };
#
#	RwInt32			type;
#	RwUInt8			byDataCount;
#	void*			pReadyData;
#};

@dataclass  # was a struct
class SNtlEventRBBoardInfo:
    self.uiRemainTime: "RwUInt32" = None  # second
    self.byBattleMode: "RwUInt8" = None
    self.byArenaCount: "RwUInt8" = None
    self.pArenaInfo: "sRANKBATTLE_ARENA_INFO" = None

@dataclass  # was a struct
class SNtlEventRBJoin:
    class TYPE(IntEnum):
        STATE_JOIN = auto()
        STATE_JOINFAIL = auto()
        STATE_LEAVE = auto()
        STATE_CANCELED = auto()
        STATE_START = auto()

    self.eType: "RwInt32" = None

    union
        # Join
        struct
            bRes: "RwBool" = None  # TRUE : RES, FALSE : NFY
            hBoardObject: "RwUInt32" = None
            tblidx: "RwUInt32" = None
            uiRemainTime: "RwUInt32" = None  # second
            byArenaCount: "RwUInt8" = None
            pArenaInfo: "sRANKBATTLE_ARENA_INFO" = None

        # Start
        struct
            wResultCode: "RwUInt16" = None

@dataclass  # was a struct
class SNtlEventRBBattleStateUpdate:
    self.byBattleState: "RwUInt8" = None
    self.byStage: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventRBBattleTeamInfo:
    self.wStraightWinCount: "RwUInt16" = None
    self.wPerfectWinCount: "RwUInt16" = None
    self.byCount: "RwUInt8" = None
    self.pMemberList: "void" = None
    self.wcOwnerPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
    self.wcChallengerPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]

@dataclass  # was a struct
class SNtlEventRBBattlePlayerState:
    self.hSerial: "RwUInt32" = None
    self.byState: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventRBBattleKillScoreUpdate:
    self.byOwnerKillScore: "RwUInt8" = None
    self.byChallengerKillScore: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventRBBattleStageFinish:
    self.byBattleResult: "RwUInt8" = None
    self.pStageScoreData: "void" = None

@dataclass  # was a struct
class SNtlEventRBBattleMatchFinish:
    self.pMatchResult: "void" = None

@dataclass  # was a struct
class SNtlEventRBBattleEnd:
    self.byWinner: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventRBTotalScoreUpdate:
    self.byBattleMode: "RwUInt8" = None
    self.pTotalScoreData: "void" = None

#////////////////////////////////////////////
#
# 정보 얻어오기.

@dataclass  # was a struct
class SNtlEventSobGetState(SNtlEventSob):
    self.byServerState: "RwUInt8" = None
    self.byClientState: "RwUInt8" = None
    self.chClientState: "RwChar" = None

@dataclass  # was a struct
class SNtlEventSobGetFightingMode(SNtlEventSob):
    self.bFightingMode: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventSobGetAirMode(SNtlEventSob):
    self.bAirMode: "RwUInt8" = None

#////////////////////////////////////////////
#
# trigger event

@dataclass  # was a struct
class sNtlEventReloadTS:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventRegQuest_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.bNewRegister: "bool" = None  # 퀘스트 등록시 New type의 등록 여부
    self.bQuestShare: "bool" = None  # Äù½ºÆ® °øÀ¯
    self.uiQuestAreaName: "RwUInt32" = None  # Äù½ºÆ® Áö¿ª ÀÌ¸§
    self.uiQuestState: "RwUInt32" = None  # 퀘스트 상태
    self.uiQuestTitle: "RwUInt32" = None  # Äù½ºÆ® Á¦¸ñ
    self.uiQuestGoal: "RwUInt32" = None  # 퀘스트 목적
    self.eQuestSortType: "eQUEST_SORT_TYPE" = None  # 퀘스트 종류의 타입

@dataclass  # was a struct
class SNtlEventUnregQuest_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventShowQuestWindow:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventShowQuestWindow_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.uiQuestAreaName: "RwUInt32" = None  # Äù½ºÆ® Áö¿ª ÀÌ¸§
    self.uiQuestTitle: "RwUInt32" = None  # Äù½ºÆ® Á¦¸ñ
    self.uiQuestSort: "RwUInt32" = None  # Äù½ºÆ® Á¾·ù
    self.uiQuestGrade: "RwUInt32" = None  # Äù½ºÆ® ³­ÀÌµµ
    self.eGradeType: "eGRADE_TYPE" = None  # Äù½ºÆ® ³­ÀÌµµ Å¸ÀÔ
    self.uiQuestGoal: "RwUInt32" = None  # Äù½ºÆ® ¸ñÇ¥
    self.uiQuestContents: "RwUInt32" = None  # Äù½ºÆ® ³»¿ë
    self.sDefaultReward = [None] * MAX_DEFAULT_REWARD  # was sREWARD_INFO[MAX_DEFAULT_REWARD]  # Äù½ºÆ® º¸»ó Á¤º¸ - ±âº» º¸»ó
    self.sSelectReward = [None] * MAX_SELECTION_REWARD  # was sREWARD_INFO[MAX_SELECTION_REWARD]  # Äù½ºÆ® º¸»ó Á¤º¸ - ¼±ÅÃ º¸»ó
    self.uiRewardExp: "int" = None
    self.uiRewardZeni: "int" = None
    self.eEvtInfoType: "eSTOC_EVT_DATA_TYPE" = None  # 서버 이벤트 정보 - 데이터 타입
    self.uEvtInfoData: "uSTOC_EVT_DATA" = None  # 서버 이벤트 정보 - 데이터
    self.uiTimeLimit: "RwUInt32" = None  # Å¸ÀÓ Á¦ÇÑ Á¤º¸
    self.uiEventType: "RwUInt32" = None  # eEVENT_GEN_TYPE ( 현재는 eEVENT_GEN_TYPE_CLICK_NPC 만 사용함 )
    self.uiEventID: "RwUInt32" = None  # uiEventType ¿¡ µû¸¥ ÀÎµ¦½º eEVENT_GEN_TYPE_CLICK_NPC	: Mob table index
    self.bIsEventStarter: "RwBool" = None  # Event type [ True : Starter, False : Reward ]

@dataclass  # was a struct
class SNtlEventUpdateQuestState_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.bOutStateMsg: "RwBool" = None  # 퀘스트 상태 메시지 출력 여부
    self.uiUpdatedQuestFlag: "RwUInt32" = None  # 갱신된 퀘스트 상태 플래그
    self.uiQuestState: "RwUInt32" = None  # 퀘스트 상태

    self.uiQuestTitle: "RwUInt32" = None  # Äù½ºÆ® Á¦¸ñ
    self.eEvtInfoType: "eSTOC_EVT_DATA_TYPE" = None  # 서버 이벤트 정보 - 데이터 타입
    self.uEvtInfoData: "uSTOC_EVT_DATA" = None  # 서버 이벤트 정보 - 데이터

    self.uiEventType: "RwUInt32" = None  # eEVENT_GEN_TYPE ( 현재는 eEVENT_GEN_TYPE_CLICK_NPC 만 사용함 )
    self.uiEventID: "RwUInt32" = None  # uiEventType ¿¡ µû¸¥ ÀÎµ¦½º eEVENT_GEN_TYPE_CLICK_NPC	: Mob table index
    self.bIsEventStarter: "RwBool" = None  # Event type [ True : Starter, False : Reward ]
    self.indicatorTargetPos: "RwV3d" = None
    self.indicatorTargetWorldID: "RwUInt32" = None
    self.indicatorNpcTblidx: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventUpdateQuestProgressInfo_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.eEvtInfoType: "eSTOC_EVT_DATA_TYPE" = None  # 서버 이벤트 정보 - 데이터 타입
    self.uEvtInfoData: "uSTOC_EVT_DATA" = None  # 서버 이벤트 정보 - 데이터
    self.uiTimeLimit: "RwUInt32" = None  # Å¸ÀÓ Á¦ÇÑ Á¤º¸

@dataclass  # was a struct
class SNtlEventGiveUpQuest:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventShowIndicator:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.bAuto: "RwBool" = None

@dataclass  # was a struct
class SNtlEventHideIndicator:
    self.sTSKey: "sTS_KEY" = None  # UI¿¡¼­¸¸ »ç¿ë.

@dataclass  # was a struct
class SNtlEventShowIndicator_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.uiQState: "RwUInt32" = None  # 퀘스트 상태
    self.uiQuestTitle: "RwUInt32" = None  # Äù½ºÆ® Á¦¸ñ
    self.uiQuestGoal: "RwUInt32" = None  # 퀘스트 목적
    self.eEvtInfoType: "eSTOC_EVT_DATA_TYPE" = None  # 서버 이벤트 정보 - 데이터 타입
    self.uEvtInfoData: "uSTOC_EVT_DATA" = None  # 서버 이벤트 정보 - 데이터
    self.uiTimeLimit: "RwUInt32" = None  # Å¸ÀÓ Á¦ÇÑ Á¤º¸
    self.bAuto: "RwBool" = None
    self.indicatorTargetPos: "RwV3d" = None
    self.indicatorTargetWorldID: "RwUInt32" = None
    self.indicatorNpcTblidx: "RwUInt32" = None
    self.m_eGradeType: "eGRADE_TYPE" = None

@dataclass  # was a struct
class SNtlEventDoQuest:
    self.sQuestInfo: "sQUEST_INFO" = None  # Quest Á¤º¸
    self.eEventGenType: "eEVENT_GEN_TYPE" = None  # Event Á¾·ù
    self.uiOwnerID: "RwUInt32" = None  # Owner ID
    self.bTransCameraCtrlRight: "RwBool" = None  # 카메라 제어권을 넘기는 경우 TRUE

@dataclass  # was a struct
class SNtlEventQuestProposalDialog_Req:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.bDisplaySummary: "RwBool" = None  # Äù½ºÆ® ¿ä¾à Á¤º¸ ¹Ì¸®º¸±â º¸¿©ÁÖ±â ¿©ºÎ
    self.uiQuestTitle: "RwUInt32" = None  # Äù½ºÆ® Á¦¸ñ
    self.uiQuestGoal: "RwUInt32" = None  # Äù½ºÆ® ¸ñÇ¥
    self.uiQuestGrade: "RwUInt32" = None  # Äù½ºÆ® ³­ÀÌµµ
    self.eGradeType: "eGRADE_TYPE" = None  # Äù½ºÆ® ³­ÀÌµµ Å¸ÀÔ
    self.uiQuestSort: "RwUInt32" = None  # Äù½ºÆ® Á¾·ù
    self.uiQuestContents: "RwUInt32" = None  # Äù½ºÆ® ³»¿ë
    self.sDefaultReward = [None] * MAX_DEFAULT_REWARD  # was sREWARD_INFO[MAX_DEFAULT_REWARD]  # Äù½ºÆ® º¸»ó Á¤º¸ - ±âº» º¸»ó
    self.sSelectReward = [None] * MAX_SELECTION_REWARD  # was sREWARD_INFO[MAX_SELECTION_REWARD]  # Äù½ºÆ® º¸»ó Á¤º¸ - ¼±ÅÃ º¸»ó
    self.uiRewardExp: "int" = None
    self.uiRewardZeni: "int" = None

@dataclass  # was a struct
class SNtlEventQuestProposalDialog_Res:
    self.bResult: "bool" = None  # 퀘스트 수락(true) 또는 거절(false)

    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventQuestUserSelectDialog_Req:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.uiTargetType: "RwUInt32" = None  # 타겟의 종류 ( eUSER_SEL_TARGET_TYPE -> eUSER_SEL_TARGET_TYPE_NPC, eUSER_SEL_TARGET_TYPE_OBJECT, eUSER_SEL_TARGET_TYPE_INVALID )
    self.uiTargetTblIdx: "RwUInt32" = None  # 타겟의 테이블 인덱스
    self.uiQuestTitle: "RwUInt32" = None  # Äù½ºÆ® Á¦¸ñ
    self.uiConv: "RwUInt32" = None  # ´ëÈ­
    self.nBranchCnt: "RwInt32" = None  # 현재 사용중인 Branch의 개수
    self.asBranchInfo = [None] * eBRANCH_INFO_MAX  # was sTS_BRANCH_INFO[eBRANCH_INFO_MAX]  # Branch info

@dataclass  # was a struct
class SNtlEventQuestUserSelectDialog_Res:
    self.bResult: "bool" = None  # Ok(true) ¶Ç´Â Cancel(false)

    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.tcSelID: "NTL_TS_TC_ID" = None  # 선택된 퀘스트 아이디

@dataclass  # was a struct
class SNtlEventQuestNarrationUserSelectDialog_Req:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.eProgState: "eUSER_SEL_PROGRESS_STATE" = None  # Narration 진행 상태
    self.uiConv: "RwUInt32" = None  # ´ëÈ­
    self.nBranchCnt: "RwInt32" = None  # 현재 사용중인 Branch의 개수
    self.asBranchInfo = [None] * eBRANCH_INFO_MAX  # was sTS_BRANCH_INFO[eBRANCH_INFO_MAX]  # Branch info

@dataclass  # was a struct
class SNtlEventQuestNarrationUserSelectDialog_Res:
    self.bResult: "bool" = None  # Ok(true) ¶Ç´Â Cancel(false)

    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.tcSelID: "NTL_TS_TC_ID" = None  # 선택된 퀘스트 아이디

@dataclass  # was a struct
class SNtlEventTSFinished:
    self.byTSType: "char" = None  # Trigger type ( TS_TYPE_QUEST_CS, TS_TYPE_PC_TRIGGER_CS )
    self.tID: "NTL_TS_T_ID" = None  # 종료되는 트리거 아이디

@dataclass  # was a struct
class SNtlEventTSSkipContainer:
    self.tID: "NTL_TS_T_ID" = None
    self.tcID: "NTL_TS_TC_ID" = None

@dataclass  # was a struct
class SNtlEventQuestRewardDialog_Req:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.eRewardType: "eREWARD_CONTAINER_TYPE" = None  # º¸»ó Å¸ÀÔ
    self.uiLimitTime: "RwUInt32" = None  # º¸»ó Á¦ÇÑ ½Ã°£
    self.uiQuestTitle: "RwUInt32" = None  # Äù½ºÆ® Á¦¸ñ
    self.uiQuestGoal: "RwUInt32" = None  # Äù½ºÆ® ¸ñÇ¥
    self.uiQuestGrade: "RwUInt32" = None  # Äù½ºÆ® ³­ÀÌµµ
    self.eGradeType: "eGRADE_TYPE" = None  # Äù½ºÆ® ³­ÀÌµµ Å¸ÀÔ
    self.uiQuestSort: "RwUInt32" = None  # Äù½ºÆ® Á¾·ù
    self.uiQuestContents: "RwUInt32" = None  # Äù½ºÆ® ¼³¸í
    self.sDefaultReward = [None] * MAX_DEFAULT_REWARD  # was sREWARD_INFO[MAX_DEFAULT_REWARD]  # Äù½ºÆ® º¸»ó Á¤º¸ - ±âº» º¸»ó
    self.sSelectReward = [None] * MAX_SELECTION_REWARD  # was sREWARD_INFO[MAX_SELECTION_REWARD]  # Äù½ºÆ® º¸»ó Á¤º¸ - ¼±ÅÃ º¸»ó
    self.uiRewardExp: "int" = None
    self.uiRewardZeni: "int" = None

@dataclass  # was a struct
class SNtlEventQuestRewardDialog_Res:
    self.bResult: "bool" = None  # Ok(true) ¶Ç´Â Cancel(false)

    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.nSelRwdIdx: "int" = None  # 선택 보상의 선택된 인덱스

@dataclass  # was a struct
class SNtlEventQuestNarrationDialog_Req:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.eProgState: "eNARRATION_PROGRESS_STATE" = None  # Narration 진행 상태
    self.eOwnerType: "eNARRATION_OWNER_TYPE" = None  # OwnerÀÇ Á¾·ù
    self.uiOwnerIdx: "RwUInt32" = None  # Owner의 테이블 인덱스
    self.eOwnerState: "eNARRATION_OWNER_STATE" = None  # Owner의 상태
    self.eDialogDirType: "eNARRATION_DIALOG_DIR_TYPE" = None  # ´ëÈ­ ¿¬Ãâ Á¾·ù
    self.uiDialog: "RwUInt32" = None  # ´ëÈ­ ³»¿ë
    self.eGUIType: "eNARRATION_GUI_TYPE" = None  # GUI Á¾·ù
    self.uiMaxLifeTime: "RwUInt32" = None  # 이 시간 이상 나레이션 창이 유지 되는 경우 자동으로 Next로 넘어가야 한다.

@dataclass  # was a struct
class SNtlEventQuestNarrationDialog_Res:
    self.bResult: "bool" = None  # Ok(true) ¶Ç´Â Cancel(false)

    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventQuestNPCDialog_Req:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.eNPCConvType: "eNPCCONV_TYPE" = None  # NPC ´ëÈ­ Å¸ÀÔ
    self.uiNPCIdx: "int" = None  # NPC table index
    self.uiDesc: "RwUInt32" = None  # ´ëÈ­

@dataclass  # was a struct
class SNtlEventQuestNPCDialog_Res:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventQuestShare_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventQuestAcceptProposal_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventQuestAcceptReward_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.uiQTitle: "int" = None  # Quest Á¦¸ñ
    self.bOutStateMsg: "RwBool" = None  # 퀘스트 상태 메시지 출력 여부

@dataclass  # was a struct
class SNtlEventQuestAcceptGiveUp_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.uiQTitle: "int" = None  # Quest Á¦¸ñ

@dataclass  # was a struct
class SNtlEventQuestObjDialog_Req:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

    self.eObjConvType: "eOBJCONV_TYPE" = None  # Object ´ëÈ­ Å¸ÀÔ
    self.uiWorldIdx: "RwUInt32" = None  # Object ¼Ò¼Ó ¿ùµå
    self.uiObjIdx: "RwUInt32" = None  # Object table index
    self.uiDesc: "RwUInt32" = None  # ´ëÈ­

@dataclass  # was a struct
class SNtlEventQuestObjDialog_Res:
    self.sTSKey: "sTS_KEY" = None  # TS Å°

@dataclass  # was a struct
class SNtlEventShowTutorialHint_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.bShow: "bool" = None  # 튜토리얼 힌트창 열고 닫기
    self.tblidx: "TBLIDX" = None  # Guide hint table index

@dataclass  # was a struct
class SNtlEventShowHelp_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.bShow: "bool" = None  # 헬프창 열고 닫기

@dataclass  # was a struct
class SNtlEventShowInventory_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.bShow: "bool" = None  # ÀÎº¥Åä¸®Ã¢ ¿­°í ´Ý±â

@dataclass  # was a struct
class SNtlEventShowSkill_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.bShow: "bool" = None  # 스킬창 열고 닫기

@dataclass  # was a struct
class SNtlEventShowCharInfo_Nfy:
    self.sTSKey: "sTS_KEY" = None  # TS Å°
    self.bShow: "bool" = None  # Ä³¸¯ÅÍ Á¤º¸Ã¢ ¿­°í ´Ý±â

class eTutorialNfyType(IntEnum):
    TUTORIAL_HINT = auto()  # 튜토리얼 힌트
    TUTORIAL_HELP_DIALOG_SWITCH = auto()  # 튜토리얼 헬프 다이얼로그 열고 닫기
    TUTORIAL_BAG_SWITCH = auto()  # °¡¹æ ¿­°í ´Ý±â
    TUTORIAL_SKILL_DIALOG_SWITCH = auto()  # 스킬 다이얼로그 열고 닫기
    TUTORIAL_CHARINFO_DIALOG_SWITCH = auto()  # 캐릭터 정보 다이얼로그 열고 닫기

@dataclass  # was a struct
class SNtlEventTutorialNfy:
    self.uiMessage: "RwUInt32" = None
    self.bShow: "RwBool" = None
    self.uiParam: "RwUInt32" = None


@dataclass  # was a struct
class SNtlEventTSRemovingTMQQuest_Nfy:
    self.tRmvTSId: "NTL_TS_T_ID" = None

@dataclass  # was a struct
class SNtlEventTSPCDialog_Nfy:
    self.uiMessage: "RwUInt32" = None


@dataclass  # was a struct
class SNtlEventTSMudosaTeleport_Req:
    self.sTSKey: "sTS_KEY" = None


@dataclass  # was a struct
class SNtlEventTSMudosaTeleport_Res:
    self.sTSKey: "sTS_KEY" = None
    self.byMudosaIndex: "RwUInt8" = None
    self.bCancel: "RwBool" = None


# Client => TS


@dataclass  # was a struct
class SNtlEventTSItemUse:
    self.pItemAction: "void" = None

@dataclass  # was a struct
class SNtlEventTSItemGet:
    self.uiItemIdx: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventTSItemEquip:
    self.uiItemIdx: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventTSScoutUse:
    self.uiItemIdx: "RwUInt32" = None
    self.uiTargetClassID: "RwUInt32" = None
    self.uiTargetIdx: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventTSSkillUse:
    self.uiSkillType: "RwUInt32" = None
    self.uiSkillIdx: "RwUInt32" = None
    self.byRpBonusType: "RwUInt8" = None
    self.arhTargetHandle = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was SERIAL_HANDLE[NTL_MAX_NUMBER_OF_SKILL_TARGET]

@dataclass  # was a struct
class SNtlEventTSRankBattle:
    self.uiRBTblIdx: "RwUInt32" = None
    self.eRBCondFlag: "eRB_COND_FLAG" = None

@dataclass  # was a struct
class SNtlEventTSColTriggerObject:
    self.hTriggerObject: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventTSBindStone:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSSearchQuest:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSItemUpgrade:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSTeleport:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSBudokai:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSSlotMachine:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSHoipoiMix:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSPrivateShop:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSFreeBattle:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSItemIdentity:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSUseMail:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSParty:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSClickSideIcon:
    self.bySideIconType: "RwUInt8" = None  # CDboTSClickSideIcon side icon type (sitype)

@dataclass  # was a struct
class SNtlEventTSLevelCheck:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTSQuest:
    pass  # TODO(snake): port the rest of this

# ts dialog open type (dotype in the quest scripts), raised by the tw client once the dialog is open
class eTS_DIALOG_OPEN_TYPE(IntEnum):
    TS_DIALOG_OPEN_TYPE_MAILBOX = auto()
    TS_DIALOG_OPEN_TYPE_PET_MACHINE = auto()
    TS_DIALOG_OPEN_TYPE_PRIVATE_SHOP = auto()

@dataclass  # was a struct
class SNtlEventTSDialogOpen:
    self.byDialogOpenType: "RwUInt8" = None  # eTS_DIALOG_OPEN_TYPE

#////////////////////////////////////////////
#
# 퀘스트 위치 마크
#////////////////////////////////////////////

@dataclass  # was a struct
class SNtlEventRegisterQuestPosMark:
    self.QMKey: "QM_KEY" = None  # Quest mark key - Key 값 중복 가능함

    self.eTargetType: "eQMI_TARGET_TYPE" = None  # Å¸°Ù ¸¶Å© Á¾·ù
    self.uiTargetWorldTblIdx: "int" = None  # 타겟이 소속된 월드 테이블 인덱스
    self.uiTargetTableIdx: "int" = None  # 타겟의 테이블 인덱스
    self.fTargetPosX: "float" = None  # 타겟의 위치 ( x, y, z )
    self.fTargetPosY: "float" = None
    self.fTargetPosZ: "float" = None
    self.uiTooltipTblIdx: "int" = None  # 툴팁에 출력할 테이블 인덱스

@dataclass  # was a struct
class SNtlEventUnregisterQuestPosMark:
    self.QMKey: "QM_KEY" = None  # Quest mark key - Key 값 중복 가능하므로 해당 Key 값에 해당하는 데이터 다 지워 줘야 함

@dataclass  # was a struct
class SNtlEventShowQuestPosMark:
    self.sTSKey: "sTS_KEY" = None
    self.bShow: "RwBool" = None

#////////////////////////////////////////////
#
# dbo ¿¬Ãâ ½Ã½ºÅÛ(UI, Camera, Flash)¿¡ trigger event¸¦ forward ½ÃÅ²´Ù.

@dataclass  # was a struct
class SNtlEventQuestDirect_Forward:
    self.pTCUnit: "CNtlTCUnit" = None  # 이 변수는 보간하고 있다가 Echo 시켜주어야 한다.
    self.eTDType: "ETriggerDirectType" = None  # ¿¬Ãâ type
    union
        chData = [None] * 512  # was char[512]
        sProposal: "SNtlEventQuestProposalDialog_Req" = None
        sUserSelect: "SNtlEventQuestUserSelectDialog_Req" = None
        sReward: "SNtlEventQuestRewardDialog_Req" = None
        sNarration: "SNtlEventQuestNarrationDialog_Req" = None
        sNarrationUserSelect: "SNtlEventQuestNarrationUserSelectDialog_Req" = None

@dataclass  # was a struct
class SNtlEventQuestDirect_Echo:
    self.pTCUnit: "CNtlTCUnit" = None  # SNtlEventQuestDirect_Forward 구조체의 pTCUnit 값을 그대로 echo 시켜준다.
    self.eTDType: "ETriggerDirectType" = None  # ¿¬Ãâ type
    union
        chData = [None] * 512  # was char[512]
        sProposal: "SNtlEventQuestProposalDialog_Res" = None
        sUserSelect: "SNtlEventQuestUserSelectDialog_Res" = None
        sReward: "SNtlEventQuestRewardDialog_Res" = None
        sNarration: "SNtlEventQuestNarrationDialog_Res" = None
        sNarrationUserSelect: "SNtlEventQuestNarrationUserSelectDialog_Res" = None

@dataclass  # was a struct
class SNtlEventQuestMark(SNtlEventSob):
    self.byMarkType: "RwUInt8" = None
    self.pQuestInfo: "void" = None


#////////////////////////////////////////////
#
# Trigger object

@dataclass  # was a struct
class SNtlEventTObjectUpdateState(SNtlEventSob):
    self.tblIdx: "TBLIDX" = None
    self.byMainState: "RwUInt8" = None
    self.bySubState: "RwUInt8" = None
    self.uiStateTime: "RwUInt32" = None


#////////////////////////////////////////////
#
# 트리거 오브젝트 스카우터 연출 관련
#////////////////////////////////////////////

@dataclass  # was a struct
class SNtlEventTrigObjScouterDir_WearScouterItem:
    self.hSerial: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventTrigObjScouterDir_TakeOffScouterItem:
    self.hSerial: "SERIAL_HANDLE" = None

# µå·¡°ïº¼ ÄÃ·º¼Ç °ü·Ã
@dataclass  # was a struct
class SNtlEventDBCNarration:
    class State(IntEnum):
        DBC_NARRATION_START = auto()
        DBC_NARRATION_PROGRESS = auto()
        DBC_NARRATION_END = auto()
        DBC_NARRATION_END_ATONCE = auto()
        DBC_NARRATION_INVALID = -1

    self.pszTextureName: "char" = None
    self.pwszText: "WCHAR" = None
    self.eNarrationState: "RwInt32" = None

# 서버로 받은 응답을 담을 구조체 (공용)
@dataclass  # was a struct
class SNtlEventDBC_Res:
    self.uiAltarID: "RwUInt32" = None
    self.wResultCode: "WORD" = None

# 드래곤볼 수입 스케쥴 패킷 구조체
@dataclass  # was a struct
class SNtlEventDBCSchedule_Info:
    self.bIsAlive: "bool" = None  # 기간 유무 false: 기간이 아니다
    self.byEventType: "BYTE" = None  # eSCHEDULE_EVENT_TYPE
    self.nStartTime: "__int64" = None  # 최초기간 시작
    self.nEndTime: "__int64" = None  # ¸¶Áö¸· ±â°£ ³¡³ª´Â ½Ã°£
    self.dwMainTerm: "DWORD" = None  # 기간 단위 (달은 시작일 나머지는 초)
    self.dwSubTerm: "DWORD" = None  # 기간 단위 (달은 만료일 나머지는 초)
    self.byTermType: "BYTE" = None  # 0: ´Þ 1: ÀÏ 2: ½Ã

# SideIcon : HintIcon
class eSideHintIconEventType(IntEnum):
    HINTICON_HELP = auto()
    HINTICON_GUIDE = auto()

@dataclass  # was a struct
class SNtlEventRegSideHintIcon:
    self.uiEventType: "RwUInt32" = None
    self.uiTableIndex: "RwUInt32" = None

#////////////////////////////////////////////////////////////////////////////////
# Private Shop
#////////////////////////////////////////////////////////////////////////////////

# 판매자 이벤트 타입
class ePrivateShopStateEventType(IntEnum):
    PRIVATESHOP_EVENT_CREATE = auto()
    PRIVATESHOP_EVENT_EXIT = auto()
    PRIVATESHOP_EVENT_OPEN = auto()
    PRIVATESHOP_EVENT_CLOSE = auto()

# 구매자 이벤트 타입
class ePrivateShopStateVisitorEventType(IntEnum):
    PRIVATESHOP_EVENT_ENTER = auto()
    PRIVATESHOP_EVENT_LEAVE = auto()

class ePrivateShopItemEventType(IntEnum):
    PRIVATESHOP_EVENT_ITEM_INSERT = auto()
    PRIVATESHOP_EVENT_ITEM_UPDATE = auto()
    PRIVATESHOP_EVENT_ITEM_DELETE = auto()

# °³ÀÎ»óÁ¡
@dataclass  # was a struct
class SNtlEventPrivateShopState:
    self.uiEventType: "RwUInt32" = None  # ePrivateShopStateEventType
    self.uiPrivateShopState: "RwUInt32" = None  # ePRIVATESHOP_STATE
    self.IsAvatarPrivateShop: "RwBool" = None
    self.pPrivateShopData: "sPRIVATESHOP_SHOP_DATA" = None

@dataclass  # was a struct
class SNtlEventPrivateShopStateVisitor:
    self.uiEventType: "RwUInt32" = None  # ePrivateShopStateVisitorEventType
    self.pPrivateShopData: "sPRIVATESHOP_SHOP_DATA" = None


@dataclass  # was a struct
class SNtlEventPrivateShopItem:
    self.uiEventType: "RwUInt32" = None  # ePrivateShopItemEventType
    self.sPrivateShopItemData: "sPRIVATESHOP_ITEM_DATA" = None

@dataclass  # was a struct
class SNtlEventPrivateShopItemDataInfo:
    self.hOwnerSerial: "SERIAL_HANDLE" = None
    self.sPrivateShopItemData: "sPRIVATESHOP_ITEM_DATA" = None

@dataclass  # was a struct
class SNtlEventPrivateShopItemSelect:
    self.uiPrivateShopPos: "RwUInt8" = None
    self.uiItemState: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventPrivateShopItemState:
    self.auiItemState = [None] * NTL_MAX_PRIVATESHOP_INVENTORY  # was RwUInt8[NTL_MAX_PRIVATESHOP_INVENTORY]
    self.iStateCount: "RwInt32" = None

@dataclass  # was a struct
class SNtlEventPrivateShopItemBuying:
    self.hOwnerSerial: "SERIAL_HANDLE" = None
    self.bIsBuyAvatar: "RwBool" = None
    self.uiBuyCount: "RwUInt8" = None
    self.asPrivateShopItemData = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sPRIVATESHOP_ITEM_DATA[NTL_MAX_BUY_SHOPPING_CART]

@dataclass  # was a struct
class SNtlEventWorldConceptState:
    self.eWorldConcept: "EWorldPlayConcept" = None
    self.uiState: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventTMQServerState:
    self.eWorldConcept: "EWorldPlayConcept" = None
    self.uiState: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventMailStart:
    self.hSerial: "SERIAL_HANDLE" = None
    self.bIsAway: "RwBool" = None
    self.bSucceeded: "RwBool" = None

@dataclass  # was a struct
class SNtlEventMailLoadInfo:
    self.sMailProfile: "sMAIL_PROFILE" = None

@dataclass  # was a struct
class SNtlEventMailLoadData:
    self.sMailProfile: "sMAIL_PROFILE" = None

@dataclass  # was a struct
class SNtlEventMailSend:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.pwcTargetName: "WCHAR" = None

@dataclass  # was a struct
class SNtlEventMailRead:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.mailID: "MAILID" = None
    self.uiExpiredDay: "RwUInt8" = None
    self.endTime: "DBOTIME" = None

@dataclass  # was a struct
class SNtlEventMailDel:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.mailID: "MAILID" = None

@dataclass  # was a struct
class SNtlEventMailReturn:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.mailID: "MAILID" = None

@dataclass  # was a struct
class SNtlEventMailReload:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.pmailID: "MAILID" = None
    self.uiMailCount: "RwUInt8" = None
    self.uiUnreadMailCountNormal: "RwUInt8" = None
    self.uiUnreadMailCountManager: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventMailReloadNfy:
    self.pmailID: "MAILID" = None
    self.uiMailCount: "RwUInt8" = None
    self.uiUnreadMailCountNormal: "RwUInt8" = None
    self.uiUnreadMailCountManager: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventMailLoad:
    self.hSerialID: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SNtlEventMailItemReceive:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.mailID: "MAILID" = None

@dataclass  # was a struct
class SNtlEventMailLock:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.mailID: "MAILID" = None
    self.bIsLock: "RwBool" = None
    self.uiExpiredDay: "RwUInt8" = None
    self.endTime: "DBOTIME" = None

@dataclass  # was a struct
class SNtlEventMailSystemNfy:
    self.uiNotifyType: "RwUInt32" = None
    self.uiNotifyValue: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventMailMultiDelRes:
    self.hObject: "SERIAL_HANDLE" = None
    self.byCount: "RwUInt8" = None
    self.aMailID = [None] * NTL_MAX_COUNT_OF_MULTI_DEL  # was MAILID[NTL_MAX_COUNT_OF_MULTI_DEL]

@dataclass  # was a struct
class SNtlEventAuctionHouseListRes:
    self.uiPage: "RwUInt32" = None
    self.uiMaxPage: "RwUInt32" = None
    self.byListNum: "BYTE" = None
    self.byPage: "BYTE" = None

@dataclass  # was a struct
class SNtlEventAuctionHouseSellRes:
    self.byPlace: "BYTE" = None
    self.byPosition: "BYTE" = None
    self.byCount: "BYTE" = None

@dataclass  # was a struct
class SNtlEventAuctionHouseSellCancelRes:
    self.nItem: "ITEMID" = None

@dataclass  # was a struct
class SNtlEventAuctionHouseBuyRes:
    self.nItem: "ITEMID" = None

@dataclass  # was a struct
class SNtlEventAuctionHouseListData:
    self.pItemData: "void" = None

@dataclass  # was a struct
class SNtlEventCharAway:
    self.bIsAway: "RwBool" = None

@dataclass  # was a struct
class SNtlEventPrivateShopNameTag:
    self.hOwnerSerial: "SERIAL_HANDLE" = None
    self.bIsOwnerEmpty: "RwBool" = None
    self.uiPrivateShopState: "RwUInt32" = None
    self.pwcPrivateShopName: "WCHAR" = None
    #	WCHAR			awcPrivateShopName[NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1];

# Tool Tip UI를 표시한다.
@dataclass  # was a struct
class SNtlEventToolTip:
    self.bShow: "RwBool" = None  #/< 툴팁 표시 유무
    self.nX: "RwInt32" = None  #/< 표시할 X 좌표
    self.nY: "RwInt32" = None  #/< 표시할 Y 좌표
    self.wstrText: "str" = None  #/< 표시할 텍스트

@dataclass  # was a struct
class SNtlEventBind:
    self.byBindType: "RwUInt8" = None
    self.BindedWorldID: "WORLDID" = None
    self.uiBindObjectTblIdx: "RwUInt32" = None

# ActionMap
@dataclass  # was a struct
class SNtlEventActionMapLoadInfo:
    self.byCount: "BYTE" = None
    self.asData = [None] * NTL_SHORTCUT_MAX_COUNT  # was sSHORTCUT_DATA[NTL_SHORTCUT_MAX_COUNT]

@dataclass  # was a struct
class SNtlEventActionMapUpdateRes:
    self.bSuccess: "RwBool" = None

#
# \brief 액션맵 상태 변경 ( Client 단과의 통신 )
@dataclass  # was a struct
class SNtlEventActionMapClientNotify:
    class eTYPE(IntEnum):
        ACTIONMAP_OK = 0  #/< 액션맵이 정상적으로 지정됨
        ACTIONMAP_RELEASE = auto()  #/< 키가 해제된 액션이 있음
        ACTIONMAP_FIXEDKEY = auto()  #/< 현재 키는 유저가 임의로 사용할 수 없는 키입니다.
        ACTIONMAP_NOTCOMBINE = auto()  #/< 조합키로 사용하지 못하는 액션입니다.
        ACTIONMAP_SAMEKEY = auto()  #/< 키가 중복되어 있습니다.

    self.byType: "RwUInt8" = None
    self.wParam1: "RwUInt16" = None
    self.wParam2: "RwUInt16" = None

@dataclass  # was a struct
class SNtlEventPortalInfoRes:
    self.byCount: "BYTE" = None  #/< 포탈의 개수
    self.paPortalID: "BYTE" = None  #/< 포탈 인덱스의 배열

@dataclass  # was a struct
class SNtlEventPortalAddReq:
    self.hNPCSerailID: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventPortalAddRes:
    self.portalID: "BYTE" = None

@dataclass  # was a struct
class SNtlEventPortalRes:
    self.byPoint: "BYTE" = None  #/< 포탈의 포인트 (테이블의 포인트 번호)

@dataclass  # was a struct
class SNtlEventOperateObjectTimeBar:
    self.bShow: "bool" = None  # true : 타임바 보여주기, false : 타임바 숨기기
    self.uiPlayTime: "RwUInt32" = None  # Å¸ÀÓ¹Ù Ãâ·Â ½Ã°£

# 방송 대사를 어느 텍스트 테이블에서 가져올지
class ETelecastTextTable(IntEnum):
    E_TELECAST_TEXT_NPC_SPEECH = auto()
    E_TELECAST_TEXT_QUEST = auto()

@dataclass  # was a struct
class SNtlEventTeleCastBegNfy:
    self.npcTblidx: "TBLIDX" = None  # 방송을 하는 NPC 테이블 인덱스
    self.byTelecastType: "BYTE" = None  # ¹æ¼Û Å¸ÀÔ eTELECAST_MESSAGE_TYPE
    self.eTextTable: "ETelecastTextTable" = None  # 대사를 담고 있는 텍스트 테이블 종류
    self.speechTblidx: "TBLIDX" = None  # 방송내용을 담은 Speech 테이블 인덱스
    self.wstrNotifyMsg: "str" = None  # 서버에서 내려오는 알림 메시지 (Notify 타입일때만 유효)
    self.dwDisplayTime: "DWORD" = None  # 방송시간을 나타내는 millisec ( INVALID_DWORD 이면 telecast를 계속 띄우고, 아니면 이 시간이 지나면 없앨 것 )

#/ 방향 지시용 오브젝트 생성 이벤트
@dataclass  # was a struct
class SNtlEventDirectionNfy:
    self.bCreate: "RwBool" = None  # TRUE : Ç¥½Ã »ý¼º, FALSE : Ç¥½Ã »èÁ¦
    self.vLoc: "RwV3d" = None  # 지정된 위치 (오브젝트가 생성되지 않았을 경우 참조할 것)

@dataclass  # was a struct
class SNtlEventBroadMsgBegNfy:
    self.byMsgType: "RwUInt8" = None  # eBROAD_MSG_TYPE
    self.defMsgDataList: "vecdef_BroadMsgDataList" = None  # Broad msg data list

@dataclass  # was a struct
class SNtlEventBroadMsgEndNfy:
    self.byMsgType: "RwUInt8" = None  # eBROAD_MSG_TYPE

# Skill RpBonus Setup Result
@dataclass  # was a struct
class SNtlEventRpBonusSetupRes:
    self.skillId: "TBLIDX" = None  # Skill의 테이블 ID
    self.bySlotIndex: "BYTE" = None  # ¾Æ¹ÙÅ¸°¡ °¡Áö°í ÀÖ´Â °íÀ¯ÀÇ Skill ½½·Ô Index
    self.byRpBonusType: "BYTE" = None  # eDBO_RP_BONUS_TYPE
    self.bRpBonusAutoMode: "RwBool" = None

# Friend List
@dataclass  # was a struct
class SNtlEventFriendAddRes:
    self.wResultCode: "WORD" = None  #/< °á°ú ÄÚµå
    self.wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #/< 캐릭터 네임
    self.uiTargetID: "RwUInt32" = None  #/< Å¸°ÙID

@dataclass  # was a struct
class SNtlEventFriendDelRes:
    self.wResultCode: "WORD" = None
    self.uiTargetID: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventFriendMoveRes:
    self.wResultCode: "WORD" = None
    self.uiTargetID: "RwUInt32" = None
    self.wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #/< 캐릭터 네임
    # 클라이언트 구조상 필요해서, 클라이언트 구조체에만 Name을 추가한다.

@dataclass  # was a struct
class SNtlEventFriendListInfo:
    self.byCount: "BYTE" = None
    self.asInfo = [None] * NTL_MAX_COUNT_FRIEND + NTL_MAX_COUNT_FRIEND  # was sFRIEND_FULL_INFO[NTL_MAX_COUNT_FRIEND + NTL_MAX_COUNT_FRIEND]

@dataclass  # was a struct
class SNtlEventBlackListAddRes:
    self.wResultCode: "WORD" = None
    self.wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.uiTargetID: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventBlackListDelRes:
    self.wResultCode: "WORD" = None
    self.uiTargetID: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventFriendInfo:
    self.sInfo: "sFRIEND_INFO" = None
    self.bIsFirst: "bool" = None  # true : 처음 false : 나중

@dataclass  # was a struct
class SNtlEventFriendInfoChange:
    self.targetID: "CHARACTERID" = None
    self.byChangeType: "BYTE" = None  # NtlFriend.h eFRIEND_CHANGE_TYPE
    self.dwChangeValue: "DWORD" = None  # Online 1:On 2:Off , Class , Level , Channel, PositionMapTblidx

# 친구 리스트 관련 추가 메시지 (서버에서 날라오는 메시지 이외의 클라이언트에서만 필요에 따라 추가하는 메세지)
class eFriendExtraEvent(IntEnum):
    SLFE_FRIEND_LOGIN = auto()  #/< 친구가 로그인시에 받는 메시지

@dataclass  # was a struct
class SNtlEventFriendInfoNotify:
    self.nNotifyMsg: "RwInt32" = None
    self.targetID: "CHARACTERID" = None

@dataclass  # was a struct
class SNtlEventBlockingNfy:
    self.bStartOrEnd: "RwBool" = None
    self.dwCoolingTime: "DWORD" = None

@dataclass  # was a struct
class SNtlEventChargingNfy:
    self.bStartOrEnd: "RwBool" = None


# 커뮤니케이션 타겟을 설정하는 타입
class ECommuTargetType(IntEnum):
    COMMU_TARGET_FRIEND = auto()
    COMMU_TARGET_GUILD = auto()
    COMMU_TARGET_PARTY = auto()

@dataclass  # was a struct
class SNtlEventCommuTargetSelect:
    self.uiCharID: "CHARACTERID" = None  #/< 캐릭터 ID (커뮤니티 서버로부터 받은 ID)
    self.uiSerialID: "SERIAL_HANDLE" = None  #/< ½Ã¸®¾ó ID
    self.wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.eTargetType: "ECommuTargetType" = None

@dataclass  # was a struct
class SNtlEventCommuTargetRelease:
    self.uiSerialID: "SERIAL_HANDLE" = None

#
# \brief 포포 아이콘 문자열 Notify
@dataclass  # was a struct
class SNtlEventPopoNotify:
    self.pwcTitle: "WCHAR" = None  #/< Notify의 제목 ( 최대 32글자 ) ( 노란색 표시 )
    self.pwcBuffer: "WCHAR" = None  #/< Notify의 내용 ( 최대 64글자 )
    self.bImmediate: "RwBool" = None  #/< TRUE : 즉시 표시 , FALSE : 포포아이콘의 스택에 저장
    self.fLifeTime: "RwReal" = None  #/< 즉시 표시라면 얼마 동안 출력될 것인가? ( 0.0f = 자동으로 닫히지 않음 )

#/ º¯½Å ÀÌº¥Æ®
@dataclass  # was a struct
class SNtlEventTransform(SNtlEventSob):
    self.sApsectState: "sASPECTSTATE" = None  #/< º¯½Å Á¤º¸

#/ ¸÷ º¯½Å ÀÌº¥Æ®
@dataclass  # was a struct
class SNtlEventMobTransform(SNtlEventSob):
    self.tblTransformMobID: "TBLIDX" = None  #/< 변신 후의 몹 테이블 인덱스

#/ Äµµð º¯½Å ÀÌº¥Æ®
@dataclass  # was a struct
class SNtlEventTransformCandy(SNtlEventSob):
    self.bTransform: "RwBool" = None  #/< º¯½Å À¯¹«

#/ rolling attack ball transformation
@dataclass  # was a struct
class SNtlEventTransformRollingAttack(SNtlEventSob):
    self.bTransform: "RwBool" = None

@dataclass  # was a struct
class SNtlEventBotCaution_Nfy(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventBotHelpMe_Nfy(SNtlEventSob):
    self.bIsRequester: "RwBool" = None  #/< 1: Mobs for help 2: Mobs for help

FPS_INTERPOLATION_TIME = 0.2 ///< General camera . FPS camera interpolation time
@dataclass  # was a struct
class SNtlEventCameraFPS:
    self.vCurrLookAt: "RwV3d" = None  #/< Direction you are looking at
    self.vTargetLookAt: "RwV3d" = None  #/< Direction to look when changed to first person camera

class eScouterEventType(IntEnum):
    SCOUTER_EVENT_STATUS = auto()  #/< Event set scouter status on/off

    SCOUTER_EVENT_MEASURE_POWER_START = auto()  #/< Start measuring attack power
    SCOUTER_EVENT_MEASURE_MEASURE_RESULT = auto()  #/< I have received a measure of attack power.
    SCOUTER_EVENT_MEASURE_ERROR = auto()  #/< Force measurement error

    SCOUTER_EVENT_EXIT_AFTER_OUT_OF_ORDER = auto()  #/< Scout failure
    SCOUTER_EVENT_EXIT = auto()  #/< When leaving Scout (End of Use)

    SCOUTER_EVENT_PC_INFO_VIEW = auto()  #/< View PC information

@dataclass  # was a struct
class SDboEventScouter:
    self.iType: "int" = None  #/< Scouter에 전달되는 데이터 타입

    self.uiUserData: "RwUInt32" = None
    self.iUserData2: "int" = None
    self.iUserData3: "int" = None
    self.iUserData4: "int" = None
    self.iUserData5: "int" = None
    self.iUserData6: "int" = None
    self.iUserData7: "int" = None
    self.iUserData8: "int" = None

#/ 파티 공유 타겟에 대한 응답
@dataclass  # was a struct
class SNtlEventPartyShareTargetRes:
    self.wResultCode: "WORD" = None

#/ 파티 공유 타겟에 대한 알림
@dataclass  # was a struct
class SNtlEventPartyShareTargetNfy:
    self.sharetargetInfo = [None] * NTL_MAX_SHARETARGET_COUNT  # was sSHARETARGET_INFO[NTL_MAX_SHARETARGET_COUNT]

@dataclass  # was a struct
class SNtlEventShareTargetSelect(SNtlEventSob):
    self.bySlot: "RwUInt8" = None  #/< 타겟이 몇번 공유 타겟인지의 슬롯

@dataclass  # was a struct
class SNtlEventShareTargetRelease(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

# Passenger
@dataclass  # was a struct
class SNtlEventSobOnBus(SNtlEventSob):
    self.bRideOn: "RwBool" = None  #/< 버스 탑승시에는 True, 하차시에는 False
    self.hBusSerialId: "SERIAL_HANDLE" = None  #/< ¹ö½ºÀÇ ½Ã¸®¾ó ID

@dataclass  # was a struct
class SNtlEventSobOnVehicle(SNtlEventSob):
    self.bRideOn: "RwBool" = None  # TRUE : ride on, FALSE : ride off
    self.hDriverId: "SERIAL_HANDLE" = None  # Driver handle
    self.uiVehicleTblIdx: "RwUInt32" = None  # Vehicle table index

class eBUS_MOVE_TYPE(IntEnum):
    BUS_MOVE_POS_DIR = auto()
    BUS_MOVE_DELETE_BUS = auto()
    BUS_MOVE_RESET = auto()

@dataclass  # was a struct
class SNtlEventBusMove:
    self.byMessage: "RwUInt8" = None
    self.hBus: "SERIAL_HANDLE" = None
    self.idxBusTable: "TBLIDX" = None
    self.pV3Pos: "RwV3d" = None
    self.pV3Dir: "RwV3d" = None

# Driver
@dataclass  # was a struct
class SNtlEventSobVehicleStart(SNtlEventSob):
    self.hVehicleItem: "SERIAL_HANDLE" = None
    self.tblVehicleItem: "TBLIDX" = None
    self.tblFuelItemTblIdx: "TBLIDX" = None

@dataclass  # was a struct
class SNtlEventSobRideOnOffVehicle(SNtlEventSob):
    self.bRideOn: "RwBool" = None  # TRUE : ride on, FALSE : ride off
    self.uiVehicleTblIdx: "RwUInt32" = None  # Vehicle table index

@dataclass  # was a struct
class SNtlEventSobVehicleEngine(SNtlEventSob):
    self.byMessage: "RwUInt8" = None  # eVehicleEngineMessgeType
    self.uiParam: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventSobVehicleStunt(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventAfterEffectRemainTimeNfy:
    self.dwTimeRemaining: "DWORD" = None

    def __init__(self):
        dwTimeRemaining = 0

@dataclass  # was a struct
class SNtlEventTLDefaultSkin:
    self.pFontName: "char" = None
    self.rgbFontBackColor: "RwRGBA" = None
    self.rgbFontColor: "RwRGBA" = None
    self.nFontSize: "RwInt32" = None
    self.uiFontAllign: "RwUInt32" = None
    self.vFontOffset: "RwV2d" = None

    self.vMsgLayerOffset: "RwV2d" = None

    self.vOkOffset: "RwV2d" = None

    self.vIMGOffset: "RwV2d" = None

@dataclass  # was a struct
class SNtlEventTLGuideMsg_ShowHide:
    self.uiTextTblIdx: "RwUInt32" = None
    self.fFadeInOutTime: "RwReal" = None
    self.bShow: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTLGuideMsg_ChangeColor:
    self.uiTextTblIdx: "RwUInt32" = None
    self.fFadeInOutTime: "RwReal" = None
    self.rgbFontBackColor: "RwRGBA" = None
    self.rgbFontColor: "RwRGBA" = None

@dataclass  # was a struct
class SNtlEventTLGuideIMG_ShowHide:
    self.pIMGName: "RwChar" = None
    self.fFadeInOutTime: "RwReal" = None
    self.bShow: "RwBool" = None
    self.fSizeRate: "RwReal" = None

@dataclass  # was a struct
class SNtlEventTLGuideIMGOk_ShowHide:
    self.fFadeInOutTime: "RwReal" = None
    self.bShow: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTLUIIndicator_ShowHide:
    self.uiTLIndicatorType: "RwUInt32" = None
    self.pcFlashName: "RwChar" = None
    self.vFocusOffPos: "RwV2d" = None
    self.bShow: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTLMouseInputLockUnlock:
    self.uiMouseInputType: "RwUInt32" = None
    self.bLock: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTLKeyboardInputLockUnlock:
    self.uiKeyboardInputType: "RwUInt32" = None
    self.bLock: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTLActionMapBackup:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTLActionMapRestore:
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventTLExcuteQuest:
    self.tQuestID: "RwUInt16" = None

@dataclass  # was a struct
class SNtlEventTLAttackLockUnlock:
    self.uiAttackType: "RwUInt32" = None
    self.bLock: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTLPlayCamera:
    self.uiCameraType: "RwUInt32" = None
    self.uiTblIdx: "RwUInt32" = None
    self.vTargetPos: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventTLMinimap:
    self.bShow: "RwBool" = None

class eNtlTLLockType(IntEnum):
    TLLOCK_MOUSE = auto()
    TLLOCK_KEYBOARD = auto()
    TLLOCK_ATTACK = auto()

@dataclass  # was a struct
class SNtlEventTLLockUnlcok:
    self.byLockType: "RwUInt8" = None
    self.byIndex: "RwUInt8" = None
    self.bLock: "RwBool" = None

# Condition
@dataclass  # was a struct
class SNtlEventTLCondition:
    self.uiCondType: "RwUInt32" = None
    self.uiParam1: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventTLDisableDialogMoveOption:
    self.bDiableDialogMoveOption: "RwBool" = None

@dataclass  # was a struct
class SNtlEventTLEnableSkip:
    self.bEnableSkip: "RwBool" = None

@dataclass  # was a struct
class SNtlEventCondTerror:
    self.bAffect: "RwBool" = None  #/< Àû¿ë À¯¹«
    self.hSubject: "RwUInt32" = None  #/< 효과를 당한 대상 (아바타 or 펫)
    self.hAttackerSerialId: "RwUInt32" = None  #/< 공격한 타겟의 시리얼 ID

@dataclass  # was a struct
class SNtlEventCondConfused:
    self.bAffect: "RwBool" = None  #/< Àû¿ë À¯¹«
    self.hSubject: "RwUInt32" = None  #/< 효과를 당한 대상 (아바타 or 펫)
    self.hTargetSerialId: "RwUInt32" = None  #/< 공격할 타겟의 시리얼 ID

#/ 기숨기기 이벤트 구조체
@dataclass  # was a struct
class SNtlEventCondHidingKi:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.bAffect: "RwBool" = None  #/< Àû¿ë À¯¹«

# 천하제일 무도회
@dataclass  # was a struct
class SNtlEventMinorMatchStateUpdate:
    self.byMatchState: "RwUInt8" = None
    self.byStage: "RwUInt8" = None
    self.dwRemainTime: "RwUInt32" = None
    self.bEnterState: "RwBool" = None

@dataclass  # was a struct
class SNtlEventMinorMatchTeamInfo:
    self.byMatchIndex: "RwUInt8" = None
    self.byTeamCount: "RwUInt8" = None
    self.wTeamInfo_var: "RwUInt16" = None
    self.pData: "sVARIABLE_DATA" = None

@dataclass  # was a struct
class SNtlEventMinorMatchPlayerState:
    self.hPlayer: "RwUInt32" = None
    self.byPcState: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventMinorMatchUpdateScore:
    self.wTeamType: "RwUInt16" = None
    self.byScore: "RwUInt8" = None
    self.hSlayer: "RwUInt32" = None
    self.hFainter: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventMinorMatchTeamScore:
    self.byCount: "RwUInt8" = None
    self.aTeamScore = [None] * BUDOKAI_MAX_MINORMATCH_TEAM_COUNT  # was sMATCH_MINORMATCH_TEAM_SCORE[BUDOKAI_MAX_MINORMATCH_TEAM_COUNT]

@dataclass  # was a struct
class SNtlEventMinorMatchSelection:
    self.wWinnerTeam: "RwUInt16" = None
    self.byTeamCount: "RwUInt8" = None
    self.aSelection = [None] * BUDOKAI_MAX_MINORMATCH_TEAM_COUNT  # was sMINORMATCH_SELECTION_DATA[BUDOKAI_MAX_MINORMATCH_TEAM_COUNT]

@dataclass  # was a struct
class SNtlEventMinorMatchStageFinish:
    self.byStageResult: "RwUInt8" = None
    self.wStageWinner: "RwUInt16" = None

@dataclass  # was a struct
class SNtlEventMinorMatchMatchFinish:
    self.byMatchResult: "RwUInt8" = None
    self.wMatchWinner: "RwUInt16" = None
    self.byKillCount: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventMajorMatchStateUpdate:
    self.byMatchState: "RwUInt8" = None
    self.byStage: "RwUInt8" = None
    self.dwRemainTime: "RwUInt32" = None
    self.bEnterState: "RwBool" = None

@dataclass  # was a struct
class SNtlEventMajorMatchTeamInfo:
    self.byMatchDepth: "RwUInt8" = None
    self.byMatchIndex: "RwUInt8" = None
    self.byTeamCount: "RwUInt8" = None
    self.wTeamInfo_var: "RwUInt16" = None
    self.pData: "sVARIABLE_DATA" = None

@dataclass  # was a struct
class SNtlEventMajorMatchPlayerState:
    self.hPlayer: "RwUInt32" = None
    self.byPcState: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventMajorMatchUpdateScore:
    self.pStageScore: "sMATCH_SCORE" = None

@dataclass  # was a struct
class SNtlEventMajorMatchStageFinish:
    self.pStageScore: "sMATCH_SCORE" = None
    self.wStageWinner: "RwUInt16" = None
    self.byStageResult: "RwUInt8" = None
    self.bIsObserver: "bool" = None

@dataclass  # was a struct
class SNtlEventMajorMatchMatchFinish:
    self.pStageScore: "sMATCH_SCORE" = None
    self.wMatchWinner: "RwUInt16" = None
    self.byMatchResult: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventFinalMatchStateUpdate:
    self.byMatchState: "RwUInt8" = None
    self.byStage: "RwUInt8" = None
    self.dwRemainTime: "RwUInt32" = None
    self.bEnterState: "RwBool" = None

@dataclass  # was a struct
class SNtlEventFinalMatchTeamInfo:
    self.byMatchDepth: "RwUInt8" = None
    self.byMatchIndex: "RwUInt8" = None
    self.byTeamCount: "RwUInt8" = None
    self.wTeamInfo_var: "RwUInt16" = None
    self.pData: "sVARIABLE_DATA" = None

@dataclass  # was a struct
class SNtlEventFinalMatchPlayerState:
    self.hPlayer: "RwUInt32" = None
    self.byPcState: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventFinalMatchUpdateScore:
    self.pStageScore: "sMATCH_SCORE" = None

@dataclass  # was a struct
class SNtlEventFinalMatchStageFinish:
    self.pStageScore: "sMATCH_SCORE" = None
    self.wStageWinner: "RwUInt16" = None
    self.byStageResult: "RwUInt8" = None
    self.bIsObserver: "bool" = None

@dataclass  # was a struct
class SNtlEventFinalMatchMatchFinish:
    self.pStageScore: "sMATCH_SCORE" = None
    self.wMatchWinner: "RwUInt16" = None
    self.byMatchResult: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventAwardInfo:
    self.paTeamNameIndex: "RwUInt16" = None
    self.pData: "sVARIABLE_DATA" = None

#
# \brief 천하제일 무도회의 현재 상태
@dataclass  # was a struct
class sNtlEventBudokaiStateInfoNfy:
    self.wSeasonCount: "RwUInt16" = None
    self.tmDefaultOpenTime: "BUDOKAITIME" = None

    self.sStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None
    self.aMatchStateInfo = [None] * MAX_BUDOKAI_MATCH_TYPE  # was sBUDOKAI_UPDATE_MATCH_STATE_INFO[MAX_BUDOKAI_MATCH_TYPE]

    self.sJoinInfo: "sBUDOKAI_JOIN_INFO" = None

#
# \brief 천하제일 무도회의 Main State Update
@dataclass  # was a struct
class sNtlEventBudokaiUpdateStateNfy:
    self.sStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None

#
# \brief 천하제일 무도회의 Match State update
@dataclass  # was a struct
class sNtlEventBudokaiUpdateMatchStateNfy:
    self.byMatchType: "RwUInt8" = None
    self.sStateInfo: "sBUDOKAI_UPDATE_MATCH_STATE_INFO" = None

#
# \brief 천하제일 무도회 개인전 등록 결과
@dataclass  # was a struct
class SNtlEventBudokaiJoinIndividualRes:
    self.wResultCode: "RwUInt16" = None
    self.wJoinId: "RwUInt16" = None
    self.bDojoRecommender: "RwBool" = None

#
# \brief 천하제일 무도회 개인전 취소 결과
@dataclass  # was a struct
class SNtlEventBudokaiLeaveIndividualRes:
    self.wResultCode: "RwUInt16" = None

#
# \brief 천하제일 무도회 팀 정보 결과
@dataclass  # was a struct
class SNtlEventBudokaiJoinTeamInfoRes:
    self.wResultCode: "RwUInt16" = None

    self.byMemberCount: "RwUInt8" = None
    self.asPointInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TEAM_POINT_INFO[NTL_MAX_MEMBER_IN_PARTY]

#
# \brief 천하제일 무도회 파티전 등록 결과
@dataclass  # was a struct
class SNtlEventBudokaiJoinTeamRes:
    self.wResultCode: "RwUInt16" = None
    self.hTroublePc: "RwUInt32" = None
    self.fTotalRankPoint: "RwReal" = None
    self.wJoinId: "RwUInt16" = None
    self.wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1]

    self.byMemberCount: "BYTE" = None
    self.aTeamInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TEAM_POINT_INFO[NTL_MAX_MEMBER_IN_PARTY]

#
# \brief 천하제일 무도회 파티전 등록 알림
@dataclass  # was a struct
class SNtlEventBudokaiJoinTeamNfy:
    self.fTotalRankPoint: "RwReal" = None
    self.wJoinId: "RwUInt16" = None
    self.wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1]

    self.byMemberCount: "BYTE" = None
    self.aTeamInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TEAM_POINT_INFO[NTL_MAX_MEMBER_IN_PARTY]

#
# \brief 천하제일 무도회 파티전 취소 결과
@dataclass  # was a struct
class SNtlEventBudokaiLeaveTeamRes:
    self.wResultCode: "RwUInt16" = None

#
# \brief 천하제일 무도회 파티전 멤버 취소 결과
@dataclass  # was a struct
class SNtlEventBudokaiLeaveTeamMemberRes:
    self.wResultCode: "RwUInt16" = None

#
# \brief 천하제일 무도회 파티전 멤버 취소 알림
@dataclass  # was a struct
class SNtlEventBudokaiLeaveTeamMemberNfy:
    self.pwcMemberName: "WCHAR" = None

#
# \brief 천하제일 무도회 등록 정보
@dataclass  # was a struct
class SNtlEventBudokaiJoinInfoRes:
    self.wResultCode: "RwUInt16" = None

    self.byMatchType: "RwUInt8" = None

    union
        sIndividualInfo: "sBUDOKAI_REGISTER_INDIVIDUAL_INFO" = None
        sTeamInfo: "sBUDOKAI_REGISTER_TEAM_INFO" = None

#
# \brief 무도사 텔레포트 정보
@dataclass  # was a struct
class SNtlEventBudokaiMudosaInfoRes:
    self.wResultCode: "RwUInt16" = None
    self.byMudosaCount: "RwUInt8" = None
    self.aMudosaInfo = [None] * BUDOKAI_MAX_MUDOSA_INFO_COUNT  # was sBUDOKAI_MUDOSA_INFO[BUDOKAI_MAX_MUDOSA_INFO_COUNT]

#/ 스크린샷 찍은후의 이벤트
@dataclass  # was a struct
class SNtlEventScreenShot:
    self.strFileName: "str" = None  #/< 스크린샷 찍은 파일의 이름 (확장자 제외)

@dataclass  # was a struct
class SNtlEventSkillSelectMode:
    self.bSelect: "bool" = None
    self.hSerialId: "SERIAL_HANDLE" = None  #skill handle

#
# \brief 천하제일 무도회 참가 상태
@dataclass  # was a struct
class SNtlEventBudokaiJoinStateNfy:
    self.byMatchType: "RwUInt8" = None  # eBUDOKAI_MATCH_TYPE
    self.byJoinState: "RwUInt8" = None  # eBUDOKAI_JOIN_STATE
    self.byJoinResult: "RwUInt8" = None  # eBUDOKAI_JOIN_RESULT

@dataclass  # was a struct
class SNtlEventBudokaiJoinStateRes:
    self.wResultCode: "RwUInt16" = None
    self.byMatchType: "RwUInt8" = None  # eBUDOKAI_MATCH_TYPE
    self.byJoinState: "RwUInt8" = None  # eBUDOKAI_JOIN_STATE
    self.byJoinResult: "RwUInt8" = None  # Âü°¡ °á°ú

#
# \brief 천하제일 무도회 사이드 아이콘 공지 구조체
@dataclass  # was a struct
class SNtlEventBudokaiNoticeNfy:
    self.byNoticeType: "RwUInt8" = None
    self.tblidxNotice: "RwUInt32" = None
    self.pData: "VOID" = None

#
# \brief 시네마틱 커맨드

@dataclass  # was a struct
class SNtlEventCinematicGuiCommand:
    self.szCommand: "RwChar" = None
    self.bShow: "RwBool" = None

class eDialogMoveType(IntEnum):
    TRM_DIALOG_DIALOG_MOVABLE_DEFAULT_POSITION = auto()  #/< 다이얼로그가 움직일 수 있을 때 기본 위치 세팅
    TRM_DIALOG_DIALOG_MOVABLE = auto()  #/< 다이얼로그를 움직일 수 있는 모드로 전환
    TRM_DIALOG_DIALOG_DISMOVABLE = auto()  #/< 다이얼로그를 움직일 수 없는 모드로 전환

@dataclass  # was a struct
class SNtlEventDialogMove:
    self.nType: "RwInt32" = None

@dataclass  # was a struct
class SNtlEventGambleAniStart(SNtlEventSob):
    pass  # TODO(snake): port the rest of this

@dataclass  # was a struct
class SNtlEventGambleAniEnd:
    self.hGambleNpc: "RwInt32" = None

class eEVENT_GAME_OPTION_TYPE(IntEnum):
    OPTION_CHAT_INPUTMODE = 0
    OPTION_CHAT_WINDOWLOCK = auto()
    OPTION_CHAT_WINDOWMSCROLL = auto()
    OPTION_CHAT_ADDEDWINDOW = auto()
    OPTION_CHAT_WINDOWOPACITY = auto()

    OPTION_CHAT_NORMAL = auto()
    OPTION_CHAT_WISPHER = auto()
    OPTION_CHAT_PARTY = auto()
    OPTION_CHAT_GUILD = auto()
    OPTION_CHAT_TRADE = auto()
    OPTION_CHAT_SHOUT = auto()
    OPTION_CHAT_FIND_PARTY = auto()
    #	OPTION_CHAT_RAID,
    OPTION_CHAT_SYSTEM = auto()

    # ¸ðµç ¿É¼Ç Àû¿ë ÈÄ ¸®ÇÁ·¹½¬
    OPTION_CHAT_REFRESH = auto()

    GAME_OPTION_MOVIE_VOLUME = auto()

@dataclass  # was a struct
class SNtlEventGameChatOption:
    self.byData1: "RwUInt8" = None
    self.byData2: "RwUInt8" = None
    self.byData3: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventTenkaichiMarking(SNtlEventSob):
    self.byType: "BYTE" = None  # ¸¶Å· Å¸ÀÔ

@dataclass  # was a struct
class SNtlEventTitleEffect(SNtlEventSob):
    self.bCreate: "bool" = None
    self.pchBone: "char" = None
    self.pchEffect: "char" = None

@dataclass  # was a struct
class SNtlEventBudokaiProgressMessageNfy:
    self.byMsgId: "RwUInt8" = None

#/ 회전 공격을 받아서 슬라이딩 되는 이벤트
@dataclass  # was a struct
class SNtlEventSobPushingNfy(SNtlEventSob):
    self.byAttackResult: "BYTE" = None
    self.wAttackResultValue: "WORD" = None
    self.vDestPos: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventChangeClassAuthorityChanged:
    self.bCanChangeClass: "RwBool" = None

@dataclass  # was a struct
class SNtlEventSobGuardCrush(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobMovePatternSync(SNtlEventSob):
    self.bySyncUnitId: "RwUInt8" = None


@dataclass  # was a struct
class SNtlEventSobWarMode(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobTransfromSequela(SNtlEventSob):
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SNtlEventSobCinematicScale(SNtlEventSob):
    self.fScale: "float" = None
    self.fTime: "float" = None

@dataclass  # was a struct
class SNtlEventChangeCharName:
    self.charid: "CHARACTERID" = None
    self.wchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.wchOldCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class SNtlEventChangeNickName:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.nicknameTblidx: "TBLIDX" = None

@dataclass  # was a struct
class SNtlEventHTPRpResult:
    self.iAttackPoint: "RwInt32" = None
    self.iDefenderPoint: "RwInt32" = None
    self.bWin: "RwBool" = None
    self.bAttacker: "RwBool" = None

@dataclass  # was a struct
class SNtlEventHoipoiMixItemMachineMake:
    self.byPlace: "RwUInt8" = None
    self.byPos: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventDynamicObjectUpdateState:
    self.uiHandle: "SERIAL_HANDLE" = None
    self.pBrief: "sDYNAMIC_OBJECT_BRIEF" = None
    self.pState: "sDYNAMIC_OBJECT_STATE" = None

@dataclass  # was a struct
class SNtlEventHoipoiMixItemRecipeInfo:
    self.wCount: "RwUInt16" = None
    self.pRecipeData: "void" = None

@dataclass  # was a struct
class SNtlEventHoipoiMixRecipeRegNfy:
    self.idxRecipeTbl: "TBLIDX" = None

@dataclass  # was a struct
class SNtlEventHoipoiMixItemMakeExpNfy:
    self.dwCurExp: "RwUInt32" = None
    self.byCurLevel: "RwUInt8" = None
    self.dwExpGained: "DWORD" = None

class eHOIPOIMIX_INFO_UPDATE_TYPE(IntEnum):
    eHOIPOIMIX_INFO_LEVELUP = auto()
    eHOIPOIMIX_INFO_ADD_EXP = auto()

@dataclass  # was a struct
class SNtlEventHoipoiMixInfoUpdate:
    self.byType: "RwUInt8" = None
    self.dwData: "RwUInt32" = None


@dataclass  # was a struct
class SNtlEventCharRefreshBattleAttributeModifier:
    self.hSerialID: "SERIAL_HANDLE" = None
    self.fHonestOffenceModifier: "RwReal" = None
    self.fHonestDefenceModifier: "RwReal" = None
    self.fStrangeOffenceModifier: "RwReal" = None
    self.fStrangeDefenceModifier: "RwReal" = None
    self.fWildOffenceModifier: "RwReal" = None
    self.fWildDefenceModifier: "RwReal" = None
    self.fEleganceOffenceModifier: "RwReal" = None
    self.fEleganceDefenceModifier: "RwReal" = None
    self.fFunnyOffenceModifier: "RwReal" = None
    self.fFunnyDefenceModifier: "RwReal" = None

#////////////////////////////////////////////////////////////////////////
# QuickSlot Gui Mode
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class SNtlEventQuickSlotGuiMode:
    self.bExpand1: "RwBool" = None
    self.bExpand2: "RwBool" = None

@dataclass  # was a struct
class SNtlEventQuickSlotLockMode:
    self.bLock: "RwBool" = None

#////////////////////////////////////////////////////////////////////////
# Mob °ü·Ã Event
@dataclass  # was a struct
class SNtlEventMobDie:
    self.m_hSerialID: "SERIAL_HANDLE" = None

#/ 어택 상태 종료를 서버에 알려주는 이벤트
@dataclass  # was a struct
class SNtlEventSobSendAttackEnd(SNtlEventSob):
    pass  # TODO(snake): port the rest of this



# #endif
