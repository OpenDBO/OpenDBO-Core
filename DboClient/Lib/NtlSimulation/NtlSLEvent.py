# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLEvent.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLEvent.cpp` (997 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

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

g_EventNetSendError: "RWS.CEventId" = None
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
# avatar/camera 이동 및 회전
#////////////////////////////////////////////

g_EventCameraSmoothingMove: "RWS.CEventId" = None  # camera smoothing move.
g_EventCameraShake: "RWS.CEventId" = None  # 진동 camera.
g_EventCameraDash: "RWS.CEventId" = None  # dash camera.
g_EventCameraNpc: "RWS.CEventId" = None  # npc click 연출 camera.
g_EventCameraDB: "RWS.CEventId" = None  # dragon ball 연출 camera.
g_EventCameraDTClear: "RWS.CEventId" = None  # camera direct node clear.
g_EventCameraDTSplineNode: "RWS.CEventId" = None  # camera direct spline node
g_EventCameraFree: "RWS.CEventId" = None  # Free Camera
g_EventCameraTimeMachine: "RWS.CEventId" = None  # 타임머신 출발 연출 카메라 이벤트
g_EventCameraExplosion: "RWS.CEventId" = None  # 폭발 카메라 이벤트
g_EventCameraTimeMachineArrive: "RWS.CEventId" = None  # 타이머신 도착 카메라 이벤트
g_EventCameraKnockDownMatrix: "RWS.CEventId" = None  # knockdown matrix camera 연출.
g_EventCameraFPS: "RWS.CEventId" = None  # 1인칭 카메라
g_EventCameraBus: "RWS.CEventId" = None  # 버스 카메라
g_EventCameraObserver: "RWS.CEventId" = None  # 천하제일무도회 옵저버 카메라
g_EventCameraControlDelete: "RWS.CEventId" = None  # camera control delete.

#////////////////////////////////////////////
#
# action mapping
#////////////////////////////////////////////

g_EventActionMapHalt: "RWS.CEventId" = None

g_EventActionMapJump: "RWS.CEventId" = None

g_EventActionMapAirJump: "RWS.CEventId" = None

g_EventActionMapSitAndStand: "RWS.CEventId" = None

g_EventActionMapSkillUse: "RWS.CEventId" = None

g_EventActionMapHTBUse: "RWS.CEventId" = None

g_EventActionMapItemUse: "RWS.CEventId" = None

g_EventActionMapSocialUse: "RWS.CEventId" = None

g_EventActionMapPrivateShopOpen: "RWS.CEventId" = None

g_EventActionMapCharging: "RWS.CEventId" = None

g_EventActionMapBlocking: "RWS.CEventId" = None

g_EventActionMapAutoFollow: "RWS.CEventId" = None

g_EventActionMapDice: "RWS.CEventId" = None
g_EventScreenShot: "RWS.CEventId" = None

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
# simulation 기본 event
#--------------------

g_EventSobShowNfy: "RWS.CEventId" = None

#--------------------
# input에 관한 event
#--------------------

g_EventTerrainClick: "RWS.CEventId" = None
g_EventKeyboardMove: "RWS.CEventId" = None
g_EventKeyboardMoveStop: "RWS.CEventId" = None
g_EventKeyboardDashMove: "RWS.CEventId" = None
g_EventMouseDashMove: "RWS.CEventId" = None
g_EventAirDashMove: "RWS.CEventId" = None
g_EventAirAccelMove: "RWS.CEventId" = None
g_EventAvatarAirUpDown: "RWS.CEventId" = None
g_EventInputChangeHeading: "RWS.CEventId" = None
g_EventSobTargetSelect: "RWS.CEventId" = None
g_EventSobTargetSelectRelease: "RWS.CEventId" = None
g_EventSobAttackMarkRelease: "RWS.CEventId" = None
g_EventSobAttackSelect: "RWS.CEventId" = None
g_EventSobTargetMarkSelect: "RWS.CEventId" = None  #/< 타겟 마킹할 오브젝트를 선택할때 (메가 도동파 스킬)
g_EventSobTargetMarkRelease: "RWS.CEventId" = None  #/< 타겟 마킹할 오브젝트를 릴리즈
g_EventSobGotFocus: "RWS.CEventId" = None
g_EventSobLostFocus: "RWS.CEventId" = None
g_EventCommuTargetSelect: "RWS.CEventId" = None
g_EventCommuTargetRelease: "RWS.CEventId" = None
g_EventBotCaution_Nfy: "RWS.CEventId" = None
g_EventBotHelpMe_Nfy: "RWS.CEventId" = None
g_EventShareTargetSelect: "RWS.CEventId" = None
g_EventShareTargetRelease: "RWS.CEventId" = None
g_EventTenkaichiMarking: "RWS.CEventId" = None
g_EventAvatarTargetStateChange: "RWS.CEventId" = None

#
g_EventSobEventTitleEffect: "RWS.CEventId" = None

#-----------------------------
# create/delete에 관한 함수.
#-----------------------------

g_EventSobCreate: "RWS.CEventId" = None

g_EventSobDelete: "RWS.CEventId" = None

g_EventSobSummonPetSpawnSync: "RWS.CEventId" = None

#-----------------------------
# 펫 생성에 관련된 이벤트
#-----------------------------

g_EventSobPetSkillInfo: "RWS.CEventId" = None  # 펫 스킬에 대한 정보

#-----------------------------
# server A function for moving a synchronization object.
#-----------------------------
g_EventSobMove: "RWS.CEventId" = None
g_EventSobMoveSync: "RWS.CEventId" = None
g_EventSobMoveCollision: "RWS.CEventId" = None
g_EventSobMoveCollisionEnd: "RWS.CEventId" = None
g_EventSobChangeHeading: "RWS.CEventId" = None
g_EventSobSecondDestMove: "RWS.CEventId" = None
g_EventSobSplineMove: "RWS.CEventId" = None
g_EventSobAdjustMovePosition: "RWS.CEventId" = None
g_EventSobDash: "RWS.CEventId" = None
g_EventSobMoveStop: "RWS.CEventId" = None
g_EventSobDirectionFloat: "RWS.CEventId" = None
g_EventSobFollowMove: "RWS.CEventId" = None
g_EventSobAdjustMove: "RWS.CEventId" = None
g_EventSobPushingNfy: "RWS.CEventId" = None  #/< 회전 공격을 받아서 슬라이딩 되는 이벤트
g_EventSobGuardCrush: "RWS.CEventId" = None  # simulation object guard crush를 당한다.
g_EventSobMovePatternSync: "RWS.CEventId" = None  # 현재 monster만 사용하고 있슴.
g_EventSobAirJump: "RWS.CEventId" = None
g_EventSobAirAccel: "RWS.CEventId" = None

#-----------------------------
# item 장착과 해제에 관한 event.
#-----------------------------

g_EventSobItemAdd: "RWS.CEventId" = None

g_EventSobItemDelete: "RWS.CEventId" = None
g_EventSobItemSort: "RWS.CEventId" = None

g_EventSobItemMove: "RWS.CEventId" = None

g_EventSobItemUpdate: "RWS.CEventId" = None

g_EventSobItemStackMove: "RWS.CEventId" = None

g_EventSobItemDurUpdate: "RWS.CEventId" = None

g_EventSobEquipChange: "RWS.CEventId" = None

g_EventSobEquipItemDurDown: "RWS.CEventId" = None

g_EventSobItemUseAction: "RWS.CEventId" = None

g_EventSobItemUpgrade: "RWS.CEventId" = None

g_EventSobItemChangeOptionSet: "RWS.CEventId" = None

g_EventSobItemChangeBattleAttribute: "RWS.CEventId" = None

g_EventSobEquippedItemUpgradeAll: "RWS.CEventId" = None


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

g_EventSobItemCancel: "RWS.CEventId" = None

g_EventSobItemUseResFailed: "RWS.CEventId" = None

g_EventSobItemCasting: "RWS.CEventId" = None

g_EventSobCheckItemInOut: "RWS.CEventId" = None


g_EventSobItemRestrictionUpdate: "RWS.CEventId" = None

g_EventItemSocketInsertBead: "RWS.CEventId" = None
g_EventItemSocketDestroyBead: "RWS.CEventId" = None


#////////////////////////////////////////////////////////////////////////
# Dynamic Object 관련 이벤트
#////////////////////////////////////////////////////////////////////////
g_EventDynamicObjectUpdateState: "RWS.CEventId" = None  #/< 동적 오브젝트 상태 Update
g_EventHoipoiMixRecipeRegNfy: "RWS.CEventId" = None  #/< 믹스 레시피 등록 알림
g_EventHoipoiMixItemRecipeInfo: "RWS.CEventId" = None  #/< 레시피의 정보
g_EventHoipoiMixItemMakeExpNfy: "RWS.CEventId" = None  #/< 아이템 만들기 경험치 증가 알림
g_EventHoipoiMixInfoUpdate: "RWS.CEventId" = None  #/< 호이포이믹스 인포 업데이트


#////////////////////////////////////////////////////////////////////////
# 변신 관련 이벤트
#////////////////////////////////////////////////////////////////////////
g_EventTransform: "RWS.CEventId" = None
g_EventMobTransform: "RWS.CEventId" = None
g_EventTransformCandy: "RWS.CEventId" = None
g_EventTransformRollingAttack: "RWS.CEventId" = None
g_EventSobTransformSequela: "RWS.CEventId" = None
g_EventAfterEffectRemainTimeNfy: "RWS.CEventId" = None
g_EventSobCondTerror: "RWS.CEventId" = None
g_EventSobCondConfused: "RWS.CEventId" = None
g_EventSobCondHindingKi: "RWS.CEventId" = None

g_EventCinematicScale: "RWS.CEventId" = None

#-----------------------------
# server 동기에 대한 action들에 관한 event.
#-----------------------------

g_EventSobStanding: "RWS.CEventId" = None

g_EventSobFightingMode: "RWS.CEventId" = None

g_EventSobAttack: "RWS.CEventId" = None
g_EventSobSpecialAttack: "RWS.CEventId" = None
g_EventSobBattleNotification: "RWS.CEventId" = None  #/< Send battlenotification to chat

g_EventSobAttacked: "RWS.CEventId" = None

g_EventSobPetBeginAttack: "RWS.CEventId" = None

g_EventSobHit: "RWS.CEventId" = None

g_EventSobAttackFollow: "RWS.CEventId" = None

g_EventSobAttackMode: "RWS.CEventId" = None
g_EventSobSendAttackEnd: "RWS.CEventId" = None  #/< 어택모드 종료를 서버에 알리는 이벤트

g_EventSobJump: "RWS.CEventId" = None

g_EventSobJumpDirection: "RWS.CEventId" = None

g_EventSobJumpEnd: "RWS.CEventId" = None

g_EventSobSit: "RWS.CEventId" = None

g_EventSobPrivateShop: "RWS.CEventId" = None

g_EventSobConvertClass: "RWS.CEventId" = None
g_EventSobChangeAdult: "RWS.CEventId" = None

g_EventCharTitleSelectNfy: "RWS.CEventId" = None

g_EventEnableAir: "RWS.CEventId" = None  # enable / disable air gui in HpGui
g_EventSetAp: "RWS.CEventId" = None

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

g_EventSobSkillCancel: "RWS.CEventId" = None

g_EventSobSkillAffectingCancel: "RWS.CEventId" = None

g_EventSobSkillCasting: "RWS.CEventId" = None

g_EventSobSkillAction: "RWS.CEventId" = None

g_EventSobSkillActioned: "RWS.CEventId" = None
g_EventSobSkillResult: "RWS.CEventId" = None

g_EventSobSkillAdd: "RWS.CEventId" = None

g_EventSobSkillUpgrade: "RWS.CEventId" = None

g_EventSobSkillResetOne: "RWS.CEventId" = None

g_EventSobHTBSkillAdd: "RWS.CEventId" = None

g_EventSobHTBSkillAction: "RWS.CEventId" = None

g_EventSobSocialAction: "RWS.CEventId" = None

g_EventSobSocialActionCooling: "RWS.CEventId" = None

g_EventRpBonusSetupRes: "RWS.CEventId" = None

g_EventSkillInit: "RWS.CEventId" = None

g_EventSetSkillPassiveEffect: "RWS.CEventId" = None

g_EventSkillInfoText: "RWS.CEventId" = None

#-----------------------------
# buff event.
#-----------------------------

g_EventSobBuffAdd: "RWS.CEventId" = None

g_EventSobBuffDrop: "RWS.CEventId" = None

g_EventSobBuffRefreshAll: "RWS.CEventId" = None

g_EventSobBuffActivate: "RWS.CEventId" = None

g_EventSobFakeBuffAdd: "RWS.CEventId" = None

g_EventSobFakeBuffDrop: "RWS.CEventId" = None

g_EventSobFakeBuffRefreshAll: "RWS.CEventId" = None
g_EventSobFakeBuffActivate: "RWS.CEventId" = None

g_EventSobBuffAutoRecover: "RWS.CEventId" = None

#-----------------------------
# state event
#_____________________________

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

g_EventPartyShareTargetRes: "RWS.CEventId" = None
g_EventPartyShareTargetNfy: "RWS.CEventId" = None

#-----------------------------
# guild event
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
# 도장
#-----------------------------

g_EventDojo: "RWS.CEventId" = None
g_EventDojoNotify: "RWS.CEventId" = None
g_EventDojoState: "RWS.CEventId" = None
g_EventDojoStateNotify: "RWS.CEventId" = None

g_EventScrambleDefaultInfo: "RWS.CEventId" = None
g_EventScrambleDefaultInfoNotify: "RWS.CEventId" = None

#-----------------------------
# HTB RP
#-----------------------------

g_EventHTBRPStock: "RWS.CEventId" = None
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

# 개인 상점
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
g_EventRBJoin: "RWS.CEventId" = None  # 랭크배틀 신청관련.

#RWS::CEventId g_EventRBBoardUpdate;			// 랭크배틀 게시판 갱신
#RWS::CEventId g_EventRBRoomInfo;				// 방의 정보
#RWS::CEventId g_EventRBRoom;					// 랭크배틀룸 개설 삭제 퇴장 도전
#RWS::CEventId g_EventRBMatch;					// 랭크배틀 준비 시작 취소

g_EventRBBattleStateUpdate: "RWS.CEventId" = None  # 랭크배틀 경기장 상태정보
g_EventRBBattleTeamInfo: "RWS.CEventId" = None  # 팀 정보 알림
g_EventRBBattlePlayerState: "RWS.CEventId" = None  # 팀 정보 알림
g_EventRBBattleKillScoreUpdate: "RWS.CEventId" = None  # 킬 스코어 업데이트
g_EventRBBattleStageFinish: "RWS.CEventId" = None  # 스테이지 마침
g_EventRBBattleMatchFinish: "RWS.CEventId" = None  # 경기 마침
g_EventRBBattleEnd: "RWS.CEventId" = None  # RBBattle 월드 나가기 직전
g_EventRBForcedEnd: "RWS.CEventId" = None  # 서버쪽에서의 강제종료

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

#////////////////////////////////////////////
#
# simulation information update
#////////////////////////////////////////////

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
g_EventNPCCommuExit: "RWS.CEventId" = None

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

g_EventCharReady: "RWS.CEventId" = None

#-----------------------------
# trigger event
#_____________________________

#////////////////////////////////////////////////////////////////////////
# Client 와 TS 간의 연동 메시지들
#////////////////////////////////////////////////////////////////////////

# Client => TS


# TS => Client

g_EventReloadTS: "RWS.CEventId" = None

g_EventRegQuest_Nfy: "RWS.CEventId" = None

g_EventUnregQuest_Nfy: "RWS.CEventId" = None

g_EventShowQuestWindow: "RWS.CEventId" = None

g_EventShowQuestWindow_Nfy: "RWS.CEventId" = None

g_EventUpdateQuestState_Nfy: "RWS.CEventId" = None

g_EventUpdateQuestProgressInfo_Nfy: "RWS.CEventId" = None

g_EventGiveUpQuest: "RWS.CEventId" = None

g_EventHideIndicator: "RWS.CEventId" = None

g_EventShowIndicator: "RWS.CEventId" = None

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

g_EventShowTutorialNfy: "RWS.CEventId" = None

g_EventTSRemovingTMQQuest_Nfy: "RWS.CEventId" = None

g_EventTSPCDialog_Nfy: "RWS.CEventId" = None

g_EventTSMudosaTeleport_Req: "RWS.CEventId" = None

g_EventTSMudosaTeleport_Res: "RWS.CEventId" = None

g_EventQuestNarrationUserSelectDialog_Req: "RWS.CEventId" = None

g_EventQuestNarrationUserSelectDialog_Res: "RWS.CEventId" = None

g_EventTSFinished: "RWS.CEventId" = None

g_EventTSSkipContainer: "RWS.CEventId" = None


# Client => TS

g_EventTSItemUse: "RWS.CEventId" = None
g_EventTSItemGet: "RWS.CEventId" = None
g_EventTSItemEquip: "RWS.CEventId" = None
g_EventTSScoutUse: "RWS.CEventId" = None
g_EventTSSkillUse: "RWS.CEventId" = None
g_EventTSRankBattle: "RWS.CEventId" = None
g_EventTSColTriggerObject: "RWS.CEventId" = None
g_EventTSBindStone: "RWS.CEventId" = None
g_EventTSSearchQuest: "RWS.CEventId" = None
g_EventTSItemUpgrade: "RWS.CEventId" = None
g_EventTSTeleport: "RWS.CEventId" = None
g_EventTSBudokai: "RWS.CEventId" = None
g_EventTSSlotMachine: "RWS.CEventId" = None
g_EventTSHoipoiMix: "RWS.CEventId" = None
g_EventTSPrivateShop: "RWS.CEventId" = None
g_EventTSFreeBattle: "RWS.CEventId" = None
g_EventTSItemIdentity: "RWS.CEventId" = None
g_EventTSUseMail: "RWS.CEventId" = None
g_EventTSParty: "RWS.CEventId" = None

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
g_EventDBCNarration: "RWS.CEventId" = None
g_EventDBCNarrationEnd: "RWS.CEventId" = None
g_EventDBCCheck_Res: "RWS.CEventId" = None
g_EventDBCReward_Res: "RWS.CEventId" = None
g_EventDBCCollect_Nfy: "RWS.CEventId" = None
g_EventDBCShedule_Info: "RWS.CEventId" = None
g_EventDBCScatter: "RWS.CEventId" = None  # 드래곤볼이 흩어지는 연출 시작을 알리는 이벤트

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
# UI - ToolTip
#////////////////////////////////////////////////////////////////////////
g_EventToolTip: "RWS.CEventId" = None
g_EventUIConfigReload: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# Portal System
#////////////////////////////////////////////////////////////////////////
g_EventPortalInfoRes: "RWS.CEventId" = None  #/< 포탈 정보를 받을때
g_EventPortalAddReq: "RWS.CEventId" = None
g_EventPortalAddRes: "RWS.CEventId" = None  #/< 포탈을 등록 추가했을 때의 응답
g_EventPortalRes: "RWS.CEventId" = None  #/< 포탈을 이동요청 했을 때의 응답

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
# PoPo Icon Notify
#////////////////////////////////////////////////////////////////////////
g_EventPopoNotify: "RWS.CEventId" = None

#_____________________________
# 버스 및 탈것 관련 이벤트
#_____________________________
g_EventSobOnBus: "RWS.CEventId" = None  #/< 버스 탑승
g_EventSobOnVehicle: "RWS.CEventId" = None  #/< 승객이 Vehicle에 타거나 내리는 경우의 이벤트

g_EventSobVehicleStart: "RWS.CEventId" = None
g_EventSobRideOnOffVehicle: "RWS.CEventId" = None  #/< 운전자가 Vehicle에 타거나 내리는 경우의 이벤트
g_EventSobVehicleEngine: "RWS.CEventId" = None  #/< 탈 것 엔진 관련 이벤트

g_EventSobVehicleStunt: "RWS.CEventId" = None  #/< 탈 것 연출

g_EventBusMove: "RWS.CEventId" = None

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


#////////////////////////////////////////////////////////////////////////////
# Tenkaichi Budokai
#////////////////////////////////////////////////////////////////////////////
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

g_EventBudokaiNoticeNfy: "RWS.CEventId" = None
g_EventBudokaiStateInfoNfy: "RWS.CEventId" = None
g_EventBudokaiUpdateStateNfy: "RWS.CEventId" = None
g_EventBudokaiUpdateMatchStateNfy: "RWS.CEventId" = None
g_EventBudokaiJoinIndividualRes: "RWS.CEventId" = None
g_EventBudokaiLeaveIndividualRes: "RWS.CEventId" = None
g_EventBudokaiJoinTeamInfoRes: "RWS.CEventId" = None
g_EventBudokaiJoinTeamRes: "RWS.CEventId" = None
g_EventBudokaiJoinTeamNfy: "RWS.CEventId" = None
g_EventBudokaiLeaveTeamRes: "RWS.CEventId" = None
g_EventBudokaiLeaveTeamNfy: "RWS.CEventId" = None
g_EventBudokaiLeaveTeamMemberRes: "RWS.CEventId" = None
g_EventBudokaiLeaveTeamMemberNfy: "RWS.CEventId" = None
g_EventBudokaiJoinInfoRes: "RWS.CEventId" = None
g_EventBudokaiMudosaInfoRes: "RWS.CEventId" = None
g_EventBudokaiJoinStateNfy: "RWS.CEventId" = None
g_EventBudokaiJoinStateRes: "RWS.CEventId" = None

g_EventBudokaiProgressMessageNfy: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# Cinematic Command
#/////////////////////////////////////////////////////////////////////////////////////////
g_EventCinematicGuiCommand: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# Dialog Moveable Option
#/////////////////////////////////////////////////////////////////////////////////////////
g_EventDialogMove: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# 겜블 NPC
#/////////////////////////////////////////////////////////////////////////////////////////
g_EventGambleAniStart: "RWS.CEventId" = None
g_EventGambleAniEnd: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# game server change
#/////////////////////////////////////////////////////////////////////////////////////////

g_EventGameServerChangeOut: "RWS.CEventId" = None
g_EventGameServerChangeIn: "RWS.CEventId" = None
g_EventGameServerChannelChanged: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# game chatting option
#/////////////////////////////////////////////////////////////////////////////////////////
g_EventGameChatOption: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# Naming
#/////////////////////////////////////////////////////////////////////////////////////////
g_EventChangeCharName: "RWS.CEventId" = None

g_EventChangeNickName: "RWS.CEventId" = None  #/< 별명 바꾸기

#/////////////////////////////////////////////////////////////////////////////////////////
# Change Class Authority Changed
#/////////////////////////////////////////////////////////////////////////////////////////
g_EventChangeClassAuthorityChangedNfy: "RWS.CEventId" = None  #/< 아바타 생성뒤에도 한번 날라온다.

#/////////////////////////////////////////////////////////////////////////////////////////
# BattleAttribute refresh ( 타겟팅된 상대의 대한 정보 )
g_EventCharRefreshBattleAttributeModifier: "RWS.CEventId" = None

#/////////////////////////////////////////////////////////////////////////////////////////
# RankPoint reset notify
g_EventCharRankPointResetNfy: "RWS.CEventId" = None

#////////////////////////////////////////////////////////////////////////
# Gui Option
g_EventQuickSlotGuiMode: "RWS.CEventId" = None  #/< 퀵슬롯 관련 이벤트
g_EventQuickSlotLockMode: "RWS.CEventId" = None  #/< 퀵슬롯 락 모드

#////////////////////////////////////////////////////////////////////////
# Mob 관련 Event
g_EventMobDie: "RWS.CEventId" = None  #/< Mob Die

g_EventSobCreateDropItemInfo: "RWS.CEventId" = None
