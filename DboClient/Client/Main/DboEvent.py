# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboEvent.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboEvent.cpp` (303 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)

from ceventhandler import *  # noqa: F403 (it is fine)


g_EventVirtualServerPacket: "RWS.CEventId" = None  # virutal server packet event

g_EventLogInServerConnect: "RWS.CEventId" = None  # LogIn server에 연결되었다.

g_EventLobbyServerConnect: "RWS.CEventId" = None  # lobby server에 연결되었다.

g_EventGameServerConnect: "RWS.CEventId" = None  # game server에 연결되었다.


g_EventLogInStageStateEnter: "RWS.CEventId" = None  # login stage state enter

g_EventLogInStageStateExit: "RWS.CEventId" = None  # login stage state exit

g_EventLogInStageTimeOut: "RWS.CEventId" = None  # login stage time out

g_EventLoginSuccess: "RWS.CEventId" = None  # login succeeded.

g_EventVirtualKeyboard: "RWS.CEventId" = None  # on-screen virtual keyboard key press


g_EventCharStageStateEnter: "RWS.CEventId" = None  # character stage state enter

g_EventCharStageStateExit: "RWS.CEventId" = None  # character stage state exit

g_EventCharMake: "RWS.CEventId" = None  # Character Making 관련

g_EventLoginMessage: "RWS.CEventId" = None  # Login Message

g_EventLobbyMessage: "RWS.CEventId" = None  # Lobby Message


g_EventDebug_for_Developer: "RWS.CEventId" = None  # 개발자를 위한 디버깅 모드 이벤트

g_EventLobbyPacketHelper: "RWS.CEventId" = None  # login Packet helper

g_EventLoginGuiEnable: "RWS.CEventId" = None  # login gui enable

g_EventCharSelectGuiEnable: "RWS.CEventId" = None  # char select gui enable

g_EventMsgBoxShow: "RWS.CEventId" = None  # MsgBox show event

g_EventMsgBoxResult: "RWS.CEventId" = None  # Message box resount event

g_EventChatGuiMode: "RWS.CEventId" = None  # chatting gui mode

g_EventSayMessage: "RWS.CEventId" = None  # chatting message show

g_EventSetTextToChatInput: "RWS.CEventId" = None  # Set Text to Chat Input

g_EventTimeFixedNotify: "RWS.CEventId" = None  # Time Fixed Notify message

g_EventCautionSideNotify: "RWS.CEventId" = None  # Time Fixed Notify -> Caution SideIcon Notify

g_EventNotify: "RWS.CEventId" = None  # Notify

g_EventFlashNotify: "RWS.CEventId" = None  # Flash notify
g_EventFlashNotifyFinish: "RWS.CEventId" = None  # Flash notify finish

g_EventFlashNotifyString: "RWS.CEventId" = None  # Flash notify string

g_EventFlashFinishNotify: "RWS.CEventId" = None  # Flash finish notify

g_EventGroupNotify: "RWS.CEventId" = None  # Group Notify

g_EventNameNotify: "RWS.CEventId" = None  # Name Notify

g_EventIconMoveClick: "RWS.CEventId" = None  # Icon Move Click

g_EventIconPopupShow: "RWS.CEventId" = None  # PopupMenu show

g_EventIconPopupResult: "RWS.CEventId" = None  # PopupMenu Result

g_EventCalcPopupShow: "RWS.CEventId" = None  # CalcPopup

g_EventCalcPopupResult: "RWS.CEventId" = None  # CalcPopup Result

g_EventPickedUpHide: "RWS.CEventId" = None

g_EventShop: "RWS.CEventId" = None  # 상점 이벤트

g_EventDialog: "RWS.CEventId" = None  # 다이얼로그 이벤트

g_EventPostDialog: "RWS.CEventId" = None  # 다이얼로그 포스트 이벤트

g_EventUpdateRP: "RWS.CEventId" = None  # RP변화이벤트

g_EventUpdateRpStock: "RWS.CEventId" = None  # RP Stock 변화 이벤트

g_EventUpdateExp: "RWS.CEventId" = None  # Exp 증가 이벤트.

g_EventCharObjDelete: "RWS.CEventId" = None  # 캐릭터 소멸 이벤트.

g_EventItemUpgradeResult: "RWS.CEventId" = None  # 아이템 업그레이드 결과

g_EventItemChangeOptionConfirmation: "RWS.CEventId" = None
g_EventItemChangeOptionResult: "RWS.CEventId" = None

g_EventItemChangeBattleAttributeResult: "RWS.CEventId" = None  # 아이템 업그레이드 결과

g_EventItemDisassembleResult: "RWS.CEventId" = None

g_EventRegisterItemUpgrade: "RWS.CEventId" = None  # 아이템 업그레이드슬롯에 등록( 마우스 오른쪽버튼 )

g_EventRegisterItemChangeBattleAttribute: "RWS.CEventId" = None

g_EventCharTitleSelectRes: "RWS.CEventId" = None
g_EventCharTitleUpdate: "RWS.CEventId" = None

g_EventQuickSlotInfo: "RWS.CEventId" = None  # 저장된 퀵슬롯 데이터 출력.

g_EventQuickSlotDelNfy: "RWS.CEventId" = None  # 서버에서의 퀵슬롯 삭제 명령.

g_EventNPCDialogOpen: "RWS.CEventId" = None  # NPC관련 다이얼로그 오픈.

g_EventEndterWorld: "RWS.CEventId" = None  # 월드의 진입이나 순간이동시

g_EventMap: "RWS.CEventId" = None  # 미니맵, 존, 월드맵 메세지

g_EventUserTrade: "RWS.CEventId" = None  # 유저 트레이드

g_EventServerCharDialog: "RWS.CEventId" = None  # Server의 명령에 의한 대화창 생성.

g_EventOpenHelpWindow: "RWS.CEventId" = None  # Help Wnd 오픈과 동시에 Condition Check 표시

g_EventOpenHelpContent: "RWS.CEventId" = None

g_EventEnableItemIcon: "RWS.CEventId" = None  # ItemIcon의 Enable여부.
g_EventCapsuleLockItem: "RWS.CEventId" = None  # ItemIcon의 Lock/Unlock 여부
g_EventCapsuleLockItemWithoutBag: "RWS.CEventId" = None  # ItemIcon의 Lock/Unlock 여부(가방에서 링크된 아이템용)

g_EventDirectMoveIcon: "RWS.CEventId" = None  # 아이콘을 직접 옮기기 위함.

g_EventPrivateShopSelectNfy: "RWS.CEventId" = None  # 아이템을 등록하라는 노티파이

g_EventRegPrivateShopCartItem: "RWS.CEventId" = None  # 개인상점 카트에 아이템을 등록한다.

g_EventRegPrivateShopItem: "RWS.CEventId" = None  # 개인상점에 판매아이템을 등록한다.

g_EventPrivateShopBusinessStart: "RWS.CEventId" = None  # 개인상점 흥정을 시작

g_EventPrivateShopBusinessFluctuations: "RWS.CEventId" = None  # 개인상점 흥정 가격 조정 시작

g_EventPrivateShopBusinessCloseWindow: "RWS.CEventId" = None  # 개인상점 흥정창 Close

g_EventBackboard: "RWS.CEventId" = None  # Backboard Gui 이벤트

g_EventSummonPet: "RWS.CEventId" = None  # SummonPet UI를 위한 이벤트

g_EventOpenSendMail: "RWS.CEventId" = None  # SendMail을 연다.

g_EventReadingMail: "RWS.CEventId" = None  # ReadMail을 읽는 중이다.

g_EventRegMailAttachItem: "RWS.CEventId" = None  # 메일 Attach 창에 아이템을 등록한다.

g_EventRegBindSealingAttachItem: "RWS.CEventId" = None  # Attach bind sealing item (equipment or seal coin)

g_EventRegHoiPoiMixMaterialItem: "RWS.CEventId" = None

g_EventRegCCBDCouponItem: "RWS.CEventId" = None  # Attach CCBD coupon

g_EventRegOptionReconstructItem: "RWS.CEventId" = None

g_EventOpenQuickTeleport: "RWS.CEventId" = None
g_EventQuickTeleportLoad: "RWS.CEventId" = None
g_EventQuickTeleportUpdate: "RWS.CEventId" = None
g_EventQuickTeleportDelete: "RWS.CEventId" = None
g_EventQuickTeleportMove: "RWS.CEventId" = None

g_EventRegAuctionHouseItem: "RWS.CEventId" = None

g_EventMailSlotUpdate: "RWS.CEventId" = None  # 메일 Slot의 업데이트

g_EventQuestMessage: "RWS.CEventId" = None  # Quest message창 관련 이벤트

g_EventQuestMessage2: "RWS.CEventId" = None  # Quest message2창 관련 이벤트

g_EventRpBonusSetup: "RWS.CEventId" = None  # Skill RpBonus Setup UI를 Open한다.

g_EventRpBonusSelect: "RWS.CEventId" = None  # Skill RpBonus를 선택해야 한다.

g_EventRpBonusAuto: "RWS.CEventId" = None  # Skill RpBonus가 Auto로 사용이 되었다.

g_EventTargetStatusRefresh: "RWS.CEventId" = None  # 현재 타겟정보창을 리프레쉬. 스카우터 사용시 정보재표시 등에 사용.

g_EventRankBattleRankListRes: "RWS.CEventId" = None  # 랭킹 보드의 리스트를 받는다.

g_EventRankBattleRankFindCharacterRes: "RWS.CEventId" = None  # 랭킹 보드에서 캐릭터 검색 결과를 받는다.

g_EventRankBattleRankCompareDayRes: "RWS.CEventId" = None  # 랭킹 보드에서 비교날짜 요청 결과를 받는다.

g_EventRankBoardDisable: "RWS.CEventId" = None  # 랭크 보드를 Disable 상태로 전환하라.

g_EventZennyLootingEffect: "RWS.CEventId" = None  # 제니를 주웠을때 Effect

g_EventItemCreatedEffect: "RWS.CEventId" = None  # 아이템이 백으로 들어왔을때 Effect

g_EventSideDialog: "RWS.CEventId" = None  # 사이드 다이얼로그 관련

g_EventTMQRecordListRes: "RWS.CEventId" = None  # TMQ 랭킹의 리스트를 받는다.

g_EventTMQMemberListRes: "RWS.CEventId" = None  # TMQ 랭킹에서 순위의 파티 리스트를 받는다.

g_EventBudokaiNews: "RWS.CEventId" = None  # 천하제일 무도회 소식지 UI를 Open, 또는 Close 한다.
g_EventBudokaiPrizeWinnerName: "RWS.CEventId" = None

g_EventScriptLinkNotify: "RWS.CEventId" = None  # Script Link Table 이벤트

g_EventBudokaiTournamentIndividualList: "RWS.CEventId" = None  # 천하제일 무도회 개인토너먼트
g_EventBudokaiTournamentIndividualInfo: "RWS.CEventId" = None
g_EventBudokaiTournamentTeamList: "RWS.CEventId" = None  # 천하제일 무도회 개인토너먼트
g_EventBudokaiTournamentTeamInfo: "RWS.CEventId" = None

g_EventDiceStart: "RWS.CEventId" = None  # 주사위 열기

g_EventDiceResult: "RWS.CEventId" = None  # 주사위 굴린 결과
g_EventDiceResultShow: "RWS.CEventId" = None  # 주사위 결과를 표시한다

g_EventDiceRollReqtoServer: "RWS.CEventId" = None  # 주사위를 돌린 결과값을 서버로 요청한다

g_EventShopGambleBuyRes: "RWS.CEventId" = None  # 겜블 아이템 구입 결과
g_EventGambleUseEffect: "RWS.CEventId" = None  # 겜블 아이템 사용 연출

g_EventPetition: "RWS.CEventId" = None  # 유저 진정 시스템 관련 메세지

g_EventTeleportProposalNfy: "RWS.CEventId" = None  #/< 텔레포트 제안 이벤트
g_EventTeleportConfirmRes: "RWS.CEventId" = None  #/< 텔레포트 확정 리절트

g_EventObserverMenu: "RWS.CEventId" = None  #/< GM 메뉴 관련

g_EventRPCharge: "RWS.CEventId" = None  # RP Charge;

g_EventBattleCombatMode: "RWS.CEventId" = None

g_EventItemIdentifyEffect: "RWS.CEventId" = None

g_EventHoipoiMixItemMakeRes: "RWS.CEventId" = None  #/< 아이템 만들기
g_EventHoipoiMixCreateStart: "RWS.CEventId" = None  #/< 레시피로 아이템을 크리에이트 한다.

g_EventHintViewClosed: "RWS.CEventId" = None  #/< 사이드뷰를 하나 삭제한다.

g_EventLoading: "RWS.CEventId" = None

g_EventNetPyShopEvent: "RWS.CEventId" = None  #/< NetPyShop Event
g_EventGiftShopEvent: "RWS.CEventId" = None  #/< GiftShop (Wagu Point Shop) Event

g_EventDynamicFieldCount: "RWS.CEventId" = None  #/< Dynamic Field (World Boss) progress update
g_EventDynamicFieldBossPosition: "RWS.CEventId" = None  #/< Dynamic Field (World Boss) boss locations

g_EventDBScramble: "RWS.CEventId" = None  #/< Dragonball scramble state changes

g_EventCommercialExtendCommand: "RWS.CEventId" = None  #/< CommercialExtend command Event

g_EventHLShopEvent: "RWS.CEventId" = None  #/< HLShop Event
g_EventHLShopEventBuy: "RWS.CEventId" = None
g_EventHLShopEventGift: "RWS.CEventId" = None
g_EventHLShopEventItemInfo: "RWS.CEventId" = None
g_EventHLShopEventItemInfoRes: "RWS.CEventId" = None
g_EventHLShopEventItemBuyRes: "RWS.CEventId" = None
g_EventHLShopEventItemMoveRes: "RWS.CEventId" = None
g_EventHLShopEventItemUseRes: "RWS.CEventId" = None
g_EventHLShopEventItemAddNfy: "RWS.CEventId" = None
g_EventHLShopEventItemDelNfy: "RWS.CEventId" = None
g_EventHLShopEventItemGiftRes: "RWS.CEventId" = None

g_EventHLShopEventSelect: "RWS.CEventId" = None
g_EventHLShopEventWaguInfo: "RWS.CEventId" = None
g_EventWaguMachineInfo: "RWS.CEventId" = None
g_EventHlsCoinUpdateInfo: "RWS.CEventId" = None
g_EventWaguExcuteRes: "RWS.CEventId" = None
g_EventWaguWinnerInfoRes: "RWS.CEventId" = None

g_EventOpenBagGui: "RWS.CEventId" = None  #/< BagGui open시 발생
g_EventOpenScouterBackgroundGui: "RWS.CEventId" = None  #/< ScouterBackgroundGui open시 발생(use scouter)
g_EventBroadCastNfy: "RWS.CEventId" = None

#------------------------------------------------------
# PC방 관련 이벤트
g_EventUpdateNetPy: "RWS.CEventId" = None
g_EventNetMarbleMemberShipNfy: "RWS.CEventId" = None

#-------------------------------------------------------
# test code
g_EventSCS: "RWS.CEventId" = None

# Mascot
g_EventMascotRegister: "RWS.CEventId" = None
g_EventMascotDelete: "RWS.CEventId" = None
g_EventMascotSummon: "RWS.CEventId" = None
g_EventMascotUnSummon: "RWS.CEventId" = None
g_EventMascotUpdate: "RWS.CEventId" = None

# Dragon World Challenge
g_EventDwcNotify: "RWS.CEventId" = None

# Event reward of the event manager npc
g_EventNpcReward: "RWS.CEventId" = None
