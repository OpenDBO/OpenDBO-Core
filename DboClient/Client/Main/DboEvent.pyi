# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboEvent.h` (1719 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboEvent.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 28
# Abstract		: DBO standard event.
#
# Desc         :
#

# #ifndef __DBO_EVENT_H___  (preprocessor? i barely know her)
__DBO_EVENT_H___ = True

# shared
from NtlSharedDef import *  # noqa: F403 (it is fine)

from ceventhandler import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
from ScriptLinkTable import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////////////
#
# network에 관련된 event

g_EventVirtualServerPacket: "RWS.CEventId" = None  # virutal server packet event

g_EventLogInServerConnect: "RWS.CEventId" = None  # lobby server에 연결되었다.

g_EventLobbyServerConnect: "RWS.CEventId" = None  # lobby server에 연결되었다.

g_EventGameServerConnect: "RWS.CEventId" = None  # game server에 연결되었다.

#////////////////////////////////////////////////////////////////////////////////
# LogIn stage
g_EventLogInStageStateEnter: "RWS.CEventId" = None  # login stage state enter

g_EventLogInStageStateExit: "RWS.CEventId" = None  # login stage state exit

g_EventLogInStageTimeOut: "RWS.CEventId" = None  # login stage state exit

g_EventLoginSuccess: "RWS.CEventId" = None  # login succeeded.

g_EventVirtualKeyboard: "RWS.CEventId" = None  # on-screen virtual keyboard key press


#////////////////////////////////////////////////////////////////////////////////
# 캐릭터 셀렉트 & 메이킹

g_EventCharStageStateEnter: "RWS.CEventId" = None  # character stage state enter

g_EventCharStageStateExit: "RWS.CEventId" = None  # character stage state exit

g_EventCharMake: "RWS.CEventId" = None  # Character Making 관련

g_EventLoginMessage: "RWS.CEventId" = None  # Login Message

g_EventLobbyMessage: "RWS.CEventId" = None  # Lobby Message

#////////////////////////////////////////////////////////////////////////////////
#
# gui에 관련된 event

g_EventDebug_for_Developer: "RWS.CEventId" = None  # 개발자를 위한 디버깅 모드 이벤트

g_EventLobbyPacketHelper: "RWS.CEventId" = None  # login Packet helper

g_EventLoginGuiEnable: "RWS.CEventId" = None  # login gui enable

g_EventCharSelectGuiEnable: "RWS.CEventId" = None  # char select gui enable

g_EventMsgBoxShow: "RWS.CEventId" = None  # Message box show event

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

g_EventCalcPopupShow: "RWS.CEventId" = None  # CalcPopup SHow

g_EventCalcPopupResult: "RWS.CEventId" = None  # CalcPopup Result

g_EventPickedUpHide: "RWS.CEventId" = None

g_EventShop: "RWS.CEventId" = None  # 상점 이벤트

g_EventDialog: "RWS.CEventId" = None  # 다이얼로그 이벤트

g_EventPostDialog: "RWS.CEventId" = None  # 다이얼로그 포스트 이벤트

g_EventUpdateRP: "RWS.CEventId" = None  # RP 변화 이벤트.
g_EventUpdateRpStock: "RWS.CEventId" = None  # RP Stock 이벤트

g_EventUpdateExp: "RWS.CEventId" = None  # EXP 변화 이벤트.

g_EventCharObjDelete: "RWS.CEventId" = None  # 캐릭터 오브젝트 삭제.

g_EventItemUpgradeResult: "RWS.CEventId" = None  # 아이템 업그레이드 결과

g_EventItemChangeOptionConfirmation: "RWS.CEventId" = None
g_EventItemChangeOptionResult: "RWS.CEventId" = None

g_EventItemChangeBattleAttributeResult: "RWS.CEventId" = None

g_EventItemDisassembleResult: "RWS.CEventId" = None

g_EventRegisterItemUpgrade: "RWS.CEventId" = None  # 아이템 업그레이드 슬롯에 등록. (마우스 오른쪽 버튼)

g_EventRegisterItemChangeBattleAttribute: "RWS.CEventId" = None

g_EventCharTitleSelectRes: "RWS.CEventId" = None
g_EventCharTitleUpdate: "RWS.CEventId" = None

g_EventQuickSlotInfo: "RWS.CEventId" = None  # 저장된 퀵슬롯 데이터 출력.

g_EventQuickSlotDelNfy: "RWS.CEventId" = None  # 서버에서의 퀵슬롯 삭제 명령.

g_EventNPCDialogOpen: "RWS.CEventId" = None  # NPC관련 다이얼로그 오픈

g_EventEndterWorld: "RWS.CEventId" = None  # 월드의 진입이나 순간이동시

g_EventMap: "RWS.CEventId" = None  # 미니맵, 존, 월드맵 메세지

g_EventUserTrade: "RWS.CEventId" = None  # 유저 트레이드

g_EventServerCharDialog: "RWS.CEventId" = None  # Server의 명령에 의한 대화창 생성.

g_EventOpenHelpWindow: "RWS.CEventId" = None  # Help Wnd 오픈과 동시에 Condition Check 표시

g_EventOpenHelpContent: "RWS.CEventId" = None  # Help Wnd 오픈과 동시에 컨텐츠의 htm 파일을 오픈

g_EventEnableItemIcon: "RWS.CEventId" = None  # ItemIcon의 Enable여부.
g_EventCapsuleLockItem: "RWS.CEventId" = None  # ItemIcon의 Lock/Unlock 여부
g_EventCapsuleLockItemWithoutBag: "RWS.CEventId" = None  # ItemIcon의 Lock/Unlock 여부(가방에서 링크된 아이템용)

g_EventDirectMoveIcon: "RWS.CEventId" = None  # 아이콘을 직접 옮기기 위함.

g_EventPrivateShopSelectNfy: "RWS.CEventId" = None  # 개인상점 아이템을 셀렉트 했단걸 알려주는 이벤트

g_EventRegPrivateShopCartItem: "RWS.CEventId" = None  # 개인상점 카트에 아이템을 등록한다.

g_EventRegPrivateShopItem: "RWS.CEventId" = None  # 개인상점에 판매아이템을 등록한다.

g_EventPrivateShopBusinessStart: "RWS.CEventId" = None  # 개인상점 흥정을 시작

g_EventPrivateShopBusinessFluctuations: "RWS.CEventId" = None  # 개인상점 흥정 가격 조정 시작

g_EventPrivateShopBusinessCloseWindow: "RWS.CEventId" = None

g_EventBackboard: "RWS.CEventId" = None  # Backboard Gui 이벤트

g_EventSummonPet: "RWS.CEventId" = None  # SummonPet UI를 위한 이벤트

g_EventOpenSendMail: "RWS.CEventId" = None  # SendMail을 연다.

g_EventReadingMail: "RWS.CEventId" = None  # ReadMail을 읽고 있다.

g_EventRegMailAttachItem: "RWS.CEventId" = None  # Mail에 아이템을 등록

g_EventRegBindSealingAttachItem: "RWS.CEventId" = None

g_EventRegHoiPoiMixMaterialItem: "RWS.CEventId" = None

g_EventRegCCBDCouponItem: "RWS.CEventId" = None

g_EventRegOptionReconstructItem: "RWS.CEventId" = None

g_EventOpenQuickTeleport: "RWS.CEventId" = None
g_EventQuickTeleportLoad: "RWS.CEventId" = None
g_EventQuickTeleportUpdate: "RWS.CEventId" = None
g_EventQuickTeleportDelete: "RWS.CEventId" = None
g_EventQuickTeleportMove: "RWS.CEventId" = None

g_EventRegAuctionHouseItem: "RWS.CEventId" = None

g_EventMailSlotUpdate: "RWS.CEventId" = None  # Mail Slot이 업데이트 됐음

g_EventQuestMessage: "RWS.CEventId" = None  # Quest message창 관련 이벤트

g_EventQuestMessage2: "RWS.CEventId" = None  # Quest message2창 관련 이벤트

g_EventRpBonusSetup: "RWS.CEventId" = None  # Skill RpBonus Setup UI를 Open한다.

g_EventRpBonusSelect: "RWS.CEventId" = None  # Skill RpBonus를 선택해야 한다.

g_EventRpBonusAuto: "RWS.CEventId" = None  # Skill RpBonus를 Auto로 사용하였다.

g_EventTargetStatusRefresh: "RWS.CEventId" = None  # 현재 타겟정보창을 리프레쉬. 스카우터 사용시 정보재표시 등에 사용.

g_EventRankBattleRankListRes: "RWS.CEventId" = None  # 랭킹 보드의 리스트를 받는다.

g_EventRankBattleRankFindCharacterRes: "RWS.CEventId" = None  # 랭킹 보드에서 캐릭터 검색 결과를 받는다.

g_EventRankBattleRankCompareDayRes: "RWS.CEventId" = None  # 랭킹 보드에서 비교날짜 요청 결과를 받는다.

g_EventRankBoardDisable: "RWS.CEventId" = None

g_EventZennyLootingEffect: "RWS.CEventId" = None  # 제니를 주웠을때 Effect

g_EventItemCreatedEffect: "RWS.CEventId" = None  # 아이템이 백으로 들어왔을때 Effect

g_EventSideDialog: "RWS.CEventId" = None  # 사이드 다이얼로그 관련

g_EventTMQRecordListRes: "RWS.CEventId" = None  # TMQ 랭킹의 리스트를 받는다.

g_EventTMQMemberListRes: "RWS.CEventId" = None  # TMQ 랭킹에서 순위의 파티 리스트를 받는다.

g_EventBudokaiNews: "RWS.CEventId" = None  # 천하제일 무도회 소식지
g_EventBudokaiPrizeWinnerName: "RWS.CEventId" = None  # 천하제일 무도회 우승자 이름

g_EventScriptLinkNotify: "RWS.CEventId" = None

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

# game teleport proposal notify
g_EventTeleportProposalNfy: "RWS.CEventId" = None  #/< 텔레포트 제안 이벤트
g_EventTeleportConfirmRes: "RWS.CEventId" = None  #/< 텔레포트 확정 리절트

g_EventObserverMenu: "RWS.CEventId" = None  #/< GM 메뉴 관련

g_EventRPCharge: "RWS.CEventId" = None  # RP Charge;

g_EventBattleCombatMode: "RWS.CEventId" = None

g_EventItemIdentifyEffect: "RWS.CEventId" = None  #/< 아이템 감정 이펙트

# Hoipoi Mix
g_EventHoipoiMixItemMakeRes: "RWS.CEventId" = None  #/< 아이템 만들기
g_EventHoipoiMixCreateStart: "RWS.CEventId" = None  #/< 레시피로 아이템 만들기

g_EventHintViewClosed: "RWS.CEventId" = None  #/< 사이드 뷰를 삭제한다.

# Loading
g_EventLoading: "RWS.CEventId" = None

# NetPyShop
g_EventNetPyShopEvent: "RWS.CEventId" = None

# GiftShop (Wagu Point Shop)
g_EventGiftShopEvent: "RWS.CEventId" = None

# Dynamic Field (World Boss event)
g_EventDynamicFieldCount: "RWS.CEventId" = None
g_EventDynamicFieldBossPosition: "RWS.CEventId" = None

# Dragonball scramble
g_EventDBScramble: "RWS.CEventId" = None

# CommercialExtend
g_EventCommercialExtendCommand: "RWS.CEventId" = None

#hlshop
g_EventHLShopEvent: "RWS.CEventId" = None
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

# hls slot machine (wagu / event)
g_EventHLShopEventWaguInfo: "RWS.CEventId" = None
g_EventWaguMachineInfo: "RWS.CEventId" = None
g_EventHlsCoinUpdateInfo: "RWS.CEventId" = None
g_EventWaguExcuteRes: "RWS.CEventId" = None
g_EventWaguWinnerInfoRes: "RWS.CEventId" = None

# Open BagGui, ScouterBackgroundGui, ...
g_EventOpenBagGui: "RWS.CEventId" = None
g_EventOpenScouterBackgroundGui: "RWS.CEventId" = None

g_EventBroadCastNfy: "RWS.CEventId" = None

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

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////

class eServerConnectType(IntEnum):
    SERVER_CONNECT_TYPE_CONNENCT_SUCCESS = auto()
    SERVER_CONNECT_TYPE_CONNENCT_FAIL = auto()
    SERVER_CONNECT_TYPE_CONNENCT_DISCONNECT = auto()

@dataclass  # was a struct
class SDboEventServerConnect:
    self.byConnectType: "RwUInt8" = None


#////////////////////////////////////////////////////////////////////////////////
#
# gui에 관련된 event, enum

class eDEVELOPER_TYPE(IntEnum):
    DEVELOPER_RESET_GUI = auto()  #/< GUI를 전부 삭제후 다시 로딩한다
    DEVELOPER_PREVIEW_OPEN = auto()  #/< 개발용 Preview Gui를 연다
    DEVELOPER_PREVIEW_CLOSE = auto()  #/< 개발용 Preview Gui를 닫는다

@dataclass  # was a struct
class sDboDeveloperData:
    self.uiType: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventLogInStageStateEnter:
    self.byState: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventLogInStageStateExit:
    self.byState: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventLogInStageTimeOut:
    self.byState: "RwUInt8" = None

#struct SDboEventConnectBoxShow
#{
#	//WCHAR		pString[MAX_MSG_BOX_STRING_LEN];
#	std::wstring	wstrString;
#	RwUInt8			byMsgBoxType;
#	RwUInt32		uiMsgProcessType;
#	RwReal			fRemainTime;
#	sMsgBoxData*	pExData;
#};

class eNetMsgBoxProcessType(IntEnum):
    NPT_NONE = auto()



@dataclass  # was a struct
class SDboEventCharStageStateEnter:
    self.byState: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventCharStageStateExit:
    self.byState: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventCharMake:
    self.bSetDefaultCamera: "RwBool" = None
    self.byRace: "BYTE" = None
    self.byClass: "BYTE" = None
    self.byHair: "BYTE" = None
    self.byHairColor: "BYTE" = None
    self.byFace: "BYTE" = None
    self.bySkinColor: "BYTE" = None
    self.byGender: "BYTE" = None

class eLoginEventType(IntEnum):
    LOGIN_EVENT_SUCCESS_LOGIN = auto()  # Login succeeded.
    LOGIN_EVENT_DISCONNECTED_AUTH_SERVER = auto()  # 인증 서버의 연결을 끊었다
    LOGIN_EVENT_FINISH_LOGO_PLAY = auto()  # 각 회사의 로고 표시가 끝났다
    LOGIN_EVENT_START_INTRO_MOVIE_PLAY = auto()  # 인트로 동영상을 보여준다
    LOGIN_EVENT_SHOW_CONTRACT_PAGE = auto()  # 약관 페이지를 보여준다
    LOGIN_EVENT_FINISH_LOADING_AND_MOVIE = auto()  # 로딩과 무비가 끝났다
    LOGIN_EVENT_RETRY_LOGIN_REQ = auto()  # Login failed and try again

@dataclass  # was a struct
class SDboEventLoginMessage:
    self.byMessage: "RwUInt8" = None  # 메세지
    self.fValue: "RwReal" = None  # 값
    self.uiExData: "RwUInt32" = None
    self.isButton: "RwBool" = None

@dataclass  # was a struct
class SDboEventKeyboard:
    self.key: "str" = None

class eLobbyEventType(IntEnum):
    LMT_UPDATE_SERVER = auto()  # 서버 업데이트
    LMT_UPDATE_CHANNEL = auto()  # 채널 업데이트
    LMT_REFRESH_SERVER = auto()  # 서버 상태 갱신
    LMT_REFRESH_CHANEL = auto()  # 채널 상태 갱신
    LMT_UPDATE_CHARACTER_LIST = auto()  # 캐릭터 리스트를 업데이트 하였다
    LMT_RENAME_CHARACTER = auto()  # 캐릭터 이름이 바뀌었다		// this is 8 in tw
    LMT_SELECT_CHARACTER = auto()  # 캐릭터를 선택했다			// this is 9 in tw
    LMT_DESTORY_LOBBY_AVATAR = auto()  # 로비의 아바타 정보를 지운다
    LMT_DESTORY_LOBBY_WORLD = auto()  # 로비의 월드를 삭제한다

    LMT_SELECT_CHANNEL = auto()  # Channel을 선택했다
    LMT_CREATE_CHARACTER = auto()  # 캐릭터 만들기 버튼을 눌렀다

    LMT_GAME_SERVER_WAIT_CHECK_REQ = auto()  # Game Server에 연결이 가능한지 체크한다
    LMT_START_CONNECT_GAME_SERVER = auto()  # Game Server에 연결을 시작한다		// 19 in tw

    LMT_ROTATION_STOP = auto()  # Stop Rotation					// 20 in tw
    LMT_ROTATION_FOREWARD = auto()  # 캐릭터가 정면을 바라보고 멈춘다
    LMT_ROTATION_LEFT = auto()  # Left Rotation
    LMT_ROTATION_RIGHT = auto()  # Right Rotation			// 23 in tw
    LMT_ROTATION = auto()  # 주어진 값 만큼 회전한다
    LMT_ZOOM_IN = auto()  # 캐릭터를 줌인한다
    LMT_ZOOM_OUT = auto()  # 캐릭터를 줌아웃한다
    LMT_ZOOM_FAR = auto()  # 가장 먼 줌 단계
    LMT_ZOOM_DEFUALT = auto()  # 캐릭터를 디폴트 줌
    LMT_ZOOM_FROM_FAR_TO_DEFUALUT = auto()  # 가장 먼 줌 단계에서 default 단계로 변화

@dataclass  # was a struct
class SDboEventLobbyMessage:
    self.byMessage: "RwUInt8" = None  # 메세지
    self.fValue: "RwReal" = None  # 값
    self.uiExData: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventVirtualServerPacket:
    self.iDataLen: "RwInt32" = None
    self.chPacket = [None] * MAX_VIRTUAL_SERVER_PACKET_SIZE  # was RwChar[MAX_VIRTUAL_SERVER_PACKET_SIZE]

@dataclass  # was a struct
class SDboEventLoadingEnable:
    self.bEnable: "RwBool" = None  # TRUE or FALSE

@dataclass  # was a struct
class SDboEventMsgBoxShow:  # Stage transition event data structer.
    self.wstrString: "str" = None
    self.strKey: "str" = None
    self.bPopup: "RwBool" = None
    self.fShowTime: "RwReal" = None
    self.bAcceptDuplicate: "RwBool" = None
    self.bHasInput: "RwBool" = None
    self.pData: "sMsgBoxData" = None
    self.bUpdate: "RwBool" = None
    self.plistCustomBtn: "list" = None

@dataclass  # was a struct
class SDboEventMsgBoxResult:
    self.eResult: "RwInt32" = None
    self.strID: "str" = None
    self.pData: "sMsgBoxData" = None

@dataclass  # was a struct
class SDboEventChatGuiMode:
    self.bMode: "RwBool" = None

@dataclass  # was a struct
class SDboEventSayMessage:
    self.byMsgType: "RwUInt8" = None
    self.uiSerial: "RwUInt32" = None
    self.wchUserName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.wchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
    self.byChannel: "BYTE" = None

@dataclass  # was a struct
class SDboEventTimeFixedNotify:
    self.bActive: "RwBool" = None
    self.strStringID: "str" = None
    self.pString: "WCHAR" = None

#
# brief CautionNotify에서 Caution SideIcon으로 보내는 이벤트
@dataclass  # was a struct
class SDboEventCautionSideNotify:
    self.bActive: "RwBool" = None
    self.strStringID: "str" = None  #/< String index
    self.pString: "WCHAR" = None  #/< String
    self.fLifeTime: "RwReal" = None  #/< duration

@dataclass  # was a struct
class SDboEventNotify:
    class TYPE(IntEnum):
        ACTION = auto()
        PUBLIC = auto()
        NPC = auto()
        RESULTCODE = auto()
        TERRITORY = auto()

    self.eType: "RwUInt32" = None
    self.wchMessage = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]

@dataclass  # was a struct
class SDboEventFlashNotify:
    self.byProgressType: "RwUInt8" = None
    self.byMessageValue: "RwUInt8" = None
    self.byMessageType: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventFlashNotifyString:
    self.pcFlashFile: "RwChar" = None
    self.pcSecondFlashFile: "RwChar" = None
    self.bFinishNotify: "RwBool" = None

@dataclass  # was a struct
class SDboEventFlashFinishNotify:
    self.byProgressType: "RwUInt8" = None
    self.byMessageValue: "RwUInt8" = None
    self.byMessageType: "RwUInt8" = None
    self.pcFlashFile: "RwChar" = None
    self.pcSecondFlashFile: "RwChar" = None

class eGroupNotifyType(IntEnum):
    GROUP_NOTIFY_PARTY = auto()
    GROUP_NOTIFY_GUILD = auto()

@dataclass  # was a struct
class SDboEventGroupNotify:
    self.byType: "RwUInt8" = None
    self.pwcText: "WCHAR" = None

@dataclass  # was a struct
class SDboEventNameNotify:
    self.pwcText: "WCHAR" = None

@dataclass  # was a struct
class SDboEventIconPopupShow:
    self.bShow: "RwBool" = None
    self.uiSerial: "RwUInt32" = None
    self.nSrcPlace: "RwInt32" = None
    self.nSrcSlotIdx: "RwInt32" = None
    self.nXPos: "RwInt32" = None
    self.nYPos: "RwInt32" = None

@dataclass  # was a struct
class SDboEventIconPopupResult:
    self.uiSerial: "RwUInt32" = None
    self.nSrcPlace: "RwInt32" = None
    self.nSrcSlotIdx: "RwInt32" = None
    self.nWorkId: "RwInt32" = None

@dataclass  # was a struct
class SDboEventCalcPopupShow:
    self.bShow: "RwBool" = None
    self.uiSerial: "RwUInt32" = None
    self.nSrcPlace: "RwInt32" = None
    self.nXPos: "RwInt32" = None
    self.nYPos: "RwInt32" = None
    self.uiMaxValue: "RwInt32" = None
    self.bAllowNull: "bool" = None

@dataclass  # was a struct
class SDboEventCalcPopupResult:
    self.uiSerial: "RwUInt32" = None
    self.nSrcPlace: "RwInt32" = None
    self.uiValue: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventShop:
    self.iType: "RwInt32" = None

    self.uiSerial: "RwUInt32" = None  #/< NPC or Item
    self.ulPrice: "long" = None  #/< Item Price
    self.pcItemName: "wchar_t" = None  #/< Item name
    self.needItemCount: "RwUInt32" = None

    # for Server
    self.iPlace: "RwInt32" = None  #/< NPC Stores tab, or bag number
    self.iPosition: "RwInt32" = None  #/< The position of the item registered in the tab, the slot number in the bag
    self.iOverlapCount: "RwInt32" = None  #/< amount

class eShopEventType(IntEnum):
    TRM_NPCSHOP_OPEN = auto()  #/< NPC 상점을 열었다
    TRM_ITEM_EXCHANGE_SHOP_OPEN = auto()

    TRM_REG_ITEM_BY_NPCSHOP = auto()  #/< NPC 상점에서 물건을 사기 위해 등록하였다.
    TRM_REG_ITEM_BY_NPCSHOP_LARGE_BUY = auto()  #/< NPC 상점에서 물건을 사기 위해 대량 등록하였다.
    TRM_REG_ITEM_BY_BAG = auto()  #/< 가방에서 물건을 팔기위해 등록하였다.

    TRM_BUY_SUCCESS = auto()  #/< 구입 성공
    TRM_SELL_SUCCESS = auto()  #/< 판매 성공

    TRM_CLOSE = auto()  #/< 카트를 닫는다.

    TRM_MESSAGETYPE_NUM = auto()

@dataclass  # was a struct
class SDboEventDialog:
    self.iType: "RwInt32" = None  #/< NPC 이벤트 타입

    self.iSrcDialog: "RwInt32" = None  #/< 이벤트를 발생시키는 Dialog
    self.iDestDialog: "RwInt32" = None  #/< 이벤트를 받는 Dialog

    self.iUserData: "RwInt32" = None
    self.iUserData2: "RwInt32" = None
    self.uiUserData3: "RwUInt32" = None
    self.uiUserData4: "RwUInt32" = None

class eDialogEventType(IntEnum):
    DIALOGEVENT_NPC_BYEBYE = auto()  #/< NPC와의 대화, 거래등의 작업을 중지하고 떠난다.
    DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG = auto()  #/< 가방 안의 아이템의 거래를 시작한다.
    #/< UserData : 가방 슬롯 인덱스, UserData2 : 슬롯 번호
    DIALOGEVENT_END_TRADING_ITEM_IN_BAG = auto()  #/< 가방 안의 아이템의 거래가 끝났다.
    #/< UserData : 가방 슬롯 인덱스, UserData2 : 슬롯 번호
    DIALOGEVENT_BEGIN_UPGRADE_ITEM_IN_BAG = auto()  #/< 가방안의 아이템을 업그레이드 한다.
    #/< UserData : 가방 슬롯 인덱스, UserData2 : 슬롯 번호
    DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG = auto()  #/< 가방안의 아이템을 업그레이드를 끝낸다.
    #/< UserData : 가방 슬롯 인덱스, UserData2 : 슬롯 번호

    DIALOGEVENT_BEGIN_ITEM_IN_OPTIONRECONSTRUCTION = auto()
    DIALOGEVENT_END_ITEM_IN_OPTIONRECONSTRUCTION = auto()

    DIALOGEVENT_OPEN_FAIL_NPC_DIALOG = auto()  #/< NPC 다이얼로그를 여는 것을 실패하였다
    DIALOGEVENT_INPUTEDITBOX_LOST_FOCUS_WITH_ESC_KEY = auto()  #/< InputEditbBox가 ESC키로 인해 포커스를 잃었다

    DIALOGEVENT_SKIP_MOUSE_WHEEL = auto()  #/< GUI Chatting Display창에서 MouseWheel이 작동하여 3D 로직의 MouseWheel은 무시한다

    DIALOGEVENT_CLOSE_EMBLEM_MAKER = auto()  #/< Guild Dialog의 Emlem Maker gui를 닫는다
    DIALOGEVENT_FAIL_CLOSE_EMBLEM_MAKER = auto()  #/< Guild Dialog의 Emlem Maker gui를 닫기를 실패했다

    DIALOGEVENT_CLOSE_GUILD_NOTICE = auto()  #/< Guild Dialog의 Notice gui를 닫는다
    DIALOGEVENT_FAIL_CLOSE_GUILD_NOTICE = auto()  #/< Guild Dialog의 Notice gui를 닫기를 실패했다

    DIALOGEVENT_REPAIR = auto()  #/< 내구력이 떨어진 한 아이템을 고쳤다.
    DIALOGEVENT_REPAIR_ALL = auto()  #/< 내구력이 떨어진 모든 아이템을 고쳤다.

    DIALOGEVENT_CREATE_DOJO_GUI = auto()  #/ 도장 GUI를 생성한다

@dataclass  # was a struct
class SDboEventUpdateRP:
    self.hSerial: "RwUInt32" = None
    self.nRP: "RwInt32" = None
    self.nMaxRP: "RwInt32" = None

@dataclass  # was a struct
class SDboEventUpdateRpStock:
    self.hSerial: "RwUInt32" = None
    self.nRpStock: "RwInt32" = None
    self.nMaxRpStock: "RwInt32" = None
    self.bDropByTime: "bool" = None

@dataclass  # was a struct
class SDboEventUpdateExp:
    self.uiIncreasedExp: "RwUInt32" = None  #/< 토탈 상승량
    self.uiAcquisitionExp: "RwUInt32" = None  #/< 원래 상승량, PC방 보너스때 사용한다
    self.uiBonusExp: "RwUInt32" = None  #/< 보너스 상승량, PC방 보너스때 사용한다.

@dataclass  # was a struct
class SDboEventPartyContribution:
    self.iType: "RwUInt32" = None  #/< 이벤트 타입
    self.byPos: "RwUInt8" = None  #/< 슬롯 위치
    self.uiValue: "RwUInt32" = None

@dataclass  # was a struct
class SDboItemUpgradeResult:
    self.wResultcode: "WORD" = None
    self.byGrade: "BYTE" = None
    self.wResultMessageCode: "WORD" = None
    self.byStoneCount: "BYTE" = None
    self.byGuardStoneCount: "BYTE" = None

@dataclass  # was a struct
class SDboRegisterItemUpgrade:
    self.hSrcSerial: "RwUInt32" = None
    self.eSrcPlace: "RwUInt32" = None
    self.uiSrcSlotIdx: "RwUInt32" = None

@dataclass  # was a struct
class SDboItemChangeOptionResult:
    self.pItemOptionSet: "void" = None
    self.byBoxCount: "BYTE" = None

@dataclass  # was a struct
class SDboItemChangeBattleAttributeResult:
    self.wResultcode: "WORD" = None
    self.byBattleAttribute: "RwUInt8" = None

@dataclass  # was a struct
class SDboItemDisassembleResult:
    self.ahResultItem = [None] * ITEM_DISASSEMBLE_MAX_RESULT  # was SERIAL_HANDLE[ITEM_DISASSEMBLE_MAX_RESULT]  # materials received, INVALID_SERIAL_ID if none

@dataclass  # was a struct
class SDboNpcDialogOpen:
    self.hSerialId: "RwUInt32" = None
    self.eDialog: "RwInt32" = None

class eMapMessageType(IntEnum):
    MMT_MINIMAP_ZOON_IN = auto()  #/< 미니맵 확대
    MMT_MINIMAP_ZOON_OUT = auto()  #/< 미니맵 축소

    MMT_APPEAR_HIDDEN_OBJECT = auto()  #/< 히든 오브젝트가 화면에 나타난다
    MMT_DISAPPEAR_HIDDEN_OBJECT = auto()  #/< 히든 오브젝트가 화면서 사라진다

    MMT_WARFOG_UPDATE = auto()  #/< 워포그를 업데이트 한다

    MMT_MINIMAP_SHOW_OUR_TEAM = auto()  #/< 미니맵에 우리팀을 표시한다
    MMT_MINIMAP_HIDE_OUR_TEAM = auto()  #/< 미니맵에 우리팀을 표시하지 않는다

    MMT_MINIMAP_SHOW_OTHER_TEAM = auto()  #/< 미니맵에 상대팀을 표시한다
    MMT_MINIMAP_HIDE_OTHER_TEAM = auto()  #/< 미니맵에 상대팀을 표시하지 않는다

@dataclass  # was a struct
class SDboEventMap:
    self.iMessage: "RwInt32" = None
    self.uiValue: "RwUInt32" = None

class eUserTradeEventType(IntEnum):
    USERTRADE_START = auto()  #/< 시작
    USERTRADE_ADD_ITEM = auto()  #/< 자신의 아이템이 등록되었다
    USERTRADE_DEL_ITEM = auto()  #/< 자신의 아이템이 해제되었다
    USERTRADE_UPDATE_ITEM = auto()  #/< 아이템의 갯수가 변경되었다
    USERTRADE_UPDATE_ZENNY = auto()  #/< 제니가 변경되었다
    USERTRADE_REDAY = auto()  #/< 거래 준비가 되었다

    USERTRADE_ADD_ITEM_NOTIFY = auto()  #/< 다른 사람의 아이템이 등록되었다
    USERTRADE_DEL_ITEM_NOTIFY = auto()  #/< 다른 사람의 아이템이 해제되었다
    USERTRADE_UPDATE_ITEM_NOTIFY = auto()  #/< 다른 사람이 아이템의 갯수를 변경하였다
    USERTRADE_UPDATE_ZENNY_NOTIFY = auto()  #/< 다른 사람이 제니를 변경하였다
    USERTRADE_REDAY_NOTIFY = auto()  #/< 다른 사람이 거래 준비가 되었다

    USERTRADE_END = auto()  #/< 종료
    USERTRADE_DECLINE = auto()  #/< 거래 신청 거부
    USERTRADE_ACCEPT = auto()  #/< 거래 신청 허용

@dataclass  # was a struct
class SDboEventUserTrade:
    self.byEventType: "RwUInt8" = None
    self.uiTarget: "RwUInt32" = None
    self.uiHandle: "RwUInt32" = None
    self.byCount: "RwUInt8" = None
    self.pData: "void" = None

@dataclass  # was a struct
class SDboEventServerCharDialog:
    self.uiSerial: "RwUInt32" = None
    self.byDialogType: "RwUInt8" = None
    self.uiTextTblIdx: "RwUInt32" = None
    self.bIsRefSpeechTable: "RwBool" = None
    self.wTextLen: "RwUInt16" = None
    self.pTextData: "WCHAR" = None

@dataclass  # was a struct
class SDboEventEnableItemIcon:
    self.bEnable: "RwBool" = None
    self.ePlace: "RwInt32" = None
    self.nPlaceIdx: "RwInt32" = None
    self.uiSlotIdx: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventCapsuleLockItem:
    self.bEnable: "RwBool" = None
    self.ePlace: "RwInt32" = None
    self.nPlaceIdx: "RwInt32" = None
    self.uiSlotidx: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventCapsuleLockItemWithoutBag:
    self.bEnable: "RwBool" = None
    self.hItem: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SDboEventDirectMoveIcon:
    self.uiSrcSerial: "RwUInt32" = None
    self.eSrcPlace: "RwUInt32" = None
    self.eDestPlace: "RwUInt32" = None
    self.uiSrcSlotIdx: "RwUInt32" = None
    self.uiSrcStackCount: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventOpenHelpWindow:
    self.uiTableIndex: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventOpenHelpContent:
    self.uiDialogType: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventTMQ:
    self.uiMessage: "RwUInt32" = None
    self.uiValue: "RwUInt32" = None
    self.uiValue2: "RwUInt32" = None
    self.pData: "VOID" = None

@dataclass  # was a struct
class SDboEventPrivateShopSelectNfy:
    self.uiPrivateShopPos: "RwUInt8" = None
    self.uiItemState: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventRegPrivateShopCartItem:
    self.uiSerial: "RwUInt32" = None
    self.uiPlace: "RwUInt32" = None
    self.uiPos: "RwUInt32" = None
    self.uiStackCount: "RwUInt32" = None
    self.uiPrice: "RwUInt32" = None
    self.pData: "void" = None

@dataclass  # was a struct
class SDboEventRegPrivateShopItem:
    self.uiPlace: "RwUInt32" = None
    self.uiIndex: "RwUInt32" = None
    self.uiPos: "RwUInt32" = None

#
# brief 개인상점 흥정 시작 이벤트의 구조체
@dataclass  # was a struct
class SDboEventPrivateShopBusinessStart:
    self.uiType: "RwUInt8" = None  #/< 상점주인, 손님 Type
    self.uiShopOwner: "RwUInt32" = None  #/< 상점주인의 핸들
    self.awcTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  #/< 상대방의 캐릭터 이름
    self.pPrivateShopItemData: "sPRIVATESHOP_ITEM_DATA" = None  #/< 개인상점 아이템 데이타 구조체
    self.pGui: "void" = None  #/< 개인상점의 GUI 클래스 포인터

#
# brief 개인상점 흥정 가격조정(즉시구매)의 구조체
@dataclass  # was a struct
class SDboEventPrivateShopBusinessFluctuations:
    self.uiType: "RwUInt8" = None  #/< 상점주인, 손님 Type
    self.pPrivateShopItemData: "sPRIVATESHOP_ITEM_DATA" = None  #/< 개인상점 아이템 데이타 구조체
    self.uiStartPrice: "RwUInt32" = None  #/< 흥정 시작가격

#
# brief 개인상점 흥정창을 닫으라는 이벤트
@dataclass  # was a struct
class SDboEventPrivateShopBusinessCloseWindowNfy:
    self.uiShopOwner: "RwUInt32" = None

class eBackboardEventType(IntEnum):
    BET_COLOR = auto()  #/< 색상을 바꾼다
    BET_ALPHA = auto()  #/< 투명도를 바꾼다

@dataclass  # was a struct
class SDboEventBackboard:
    self.uiMessage: "RwUInt32" = None
    self.byValue: "RwUInt8" = None
    self.byValue2: "RwUInt8" = None
    self.byValue3: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventSummonPet:
    self.bCreate: "RwBool" = None  # 생성이면 TRUE, 소멸이면 False
    self.uiSerialID: "RwUInt32" = None  # Summon Pet의 시리얼 ID

@dataclass  # was a struct
class SDboEventOpenSendMail:
    self.awcTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class SDboEventReadingMail:
    self.uiMailID: "RwUInt32" = None
    self.bReading: "RwBool" = None

class eQuestMessageType(IntEnum):
    QUEST_MESSAGE_QUEST_TEXT_TABLE = auto()
    QUEST_MESSAGE_TMQ_SCRIPT = auto()
    QUEST_MESSAGE_VISIT_QUEST = auto()

@dataclass  # was a struct
class SDboEventQuestMessage:
    self.uiValue: "RwUInt32" = None
    self.uiValue2: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventQuestMessage2:
    self.pQuestInfo: "sQUEST_INFO" = None
    self.uiEventGenType: "RwUInt32" = None
    self.uiID: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventRpBonusSetup:
    self.iXPos: "RwInt32" = None
    self.iYPos: "RwInt32" = None
    self.pData: "VOID" = None

@dataclass  # was a struct
class SDboEventRpBonusAuto:
    self.byRpBonusType: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventRankBattleRankListRes:
    self.wResultCode: "RwUInt16" = None
    self.dwPage: "RwUInt32" = None
    self.byCompareDay: "RwUInt8" = None
    self.byRankInfoCount: "RwUInt8" = None
    self.wRankInfo: "RwUInt16" = None
    self.sData: "VOID" = None

@dataclass  # was a struct
class SDboEventRankBattleRankFindCharacterRes:
    self.wResultCode: "RwUInt16" = None
    self.dwPage: "RwUInt32" = None
    self.byCompareDay: "RwUInt8" = None
    self.pwsCharName: "WCHAR" = None
    self.byRankInfoCount: "RwUInt8" = None
    self.wRankInfo: "RwUInt16" = None
    self.sData: "VOID" = None

@dataclass  # was a struct
class SDboEventRankBattleRankCompareDayRes:
    self.wResultCode: "RwUInt16" = None
    self.dwPage: "RwUInt32" = None
    self.byCompareDay: "RwUInt8" = None
    self.bIsFullList: "RwBool" = None
    self.byInfoCount: "RwUInt8" = None
    union
        wRankInfo: "RwUInt16" = None
        wCompareInfo: "RwUInt16" = None

    self.sData: "VOID" = None

@dataclass  # was a struct
class SDboEventZennyLootingEffect:
    self.uiZenny: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventItemCreatedEffect:
    self.hSerial: "RwUInt32" = None
    self.ucBagIdx: "RwUInt8" = None
    self.ucSlotIdx: "RwUInt8" = None

class eSideDialogMessageType(IntEnum):
    SDIALOG_MESSAGE_CONTROLLER_ADD_BUTTON = auto()  #/< Add a button to Side dialog controller
    SDIALOG_MESSAGE_CONTROLLER_DEL_BUTTON = auto()  #/< Delete the button from Side dialog controller
    SDIALOG_MESSAGE_MINIMIZE = auto()  #/< Side dialog minimization
    SDIALOG_MESSAGE_INACTIVE = auto()  #/< Side dialog Close Minimize window

@dataclass  # was a struct
class SDBoEventSideDialog:
    self.byMessage: "RwUInt8" = None
    self.uiSrcSDialog: "RwUInt32" = None
    self.uiDestSDialog: "RwUInt32" = None
    self.uiExData: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventTMQRecordListRes:
    self.wResultCode: "RwUInt16" = None
    self.tmqTblidx: "RwUInt32" = None
    self.byDifficult: "RwUInt8" = None
    self.byTeamCount: "RwUInt8" = None
    self.paTeam: "VOID" = None

@dataclass  # was a struct
class SDboEventTMQMemberListRes:
    self.wResultCode: "RwUInt16" = None
    self.tmqTblidx: "RwUInt32" = None
    self.byDifficult: "RwUInt8" = None
    self.byRank: "RwUInt8" = None
    self.pTeam: "VOID" = None

#
# brief 천하제일 무도회 소식지 Interface를 제어하는 이벤트 구조체
@dataclass  # was a struct
class SDboEventBudokaiNews:
    self.bShow: "RwBool" = None  #/< Open Close 여부
    self.byType: "RwUInt8" = None  #/< Open할 Type

#
# brief Script Link Table을 참조하라는 이벤트
@dataclass  # was a struct
class SDboEventScriptLinkNotify:
    self.byType: "RwUInt8" = None  #/< 연결할 컨텐츠의 타입
    self.byAction: "RwUInt8" = None  #/< 타입에 따라 행동할 내용
    self.wszValue = [None] * DBO_MAX_LENGTH_FILE + 1  # was WCHAR[DBO_MAX_LENGTH_FILE + 1]  #/< Value

@dataclass  # was a struct
class SDboEventBudokaiTournamentIndividualList:
    self.wEntryTeam_var: "RwUInt16" = None
    self.byMatchDataCount: "RwUInt8" = None
    self.wMatchData_var: "RwUInt16" = None
    self.pData: "sVARIABLE_DATA" = None

@dataclass  # was a struct
class SDboEventBudokaiTournamentIndividualInfo:
    self.wTeamType = [None] * 2  # was RwUInt16[2]
    self.pData: "sVARIABLE_DATA" = None

@dataclass  # was a struct
class SDboEventBudokaiTournamentTeamList:
    self.wEntryTeam_var: "RwUInt16" = None
    self.byMatchDataCount: "RwUInt8" = None
    self.wMatchData_var: "RwUInt16" = None
    self.pData: "sVARIABLE_DATA" = None

@dataclass  # was a struct
class SDboEventBudokaiTournamentTeamInfo:
    self.wTeamType = [None] * 2  # was RwUInt16[2]
    self.pData: "sVARIABLE_DATA" = None

@dataclass  # was a struct
class SDboEventDiceResult:
    self.hHandle: "SERIAL_HANDLE" = None
    self.byWorkID: "RwUInt8" = None
    self.byResultNum: "RwUInt8" = None

SDboEventDiceResultShow = SDboEventDiceResult

@dataclass  # was a struct
class SDboEventDiceStart:
    self.byWorkID: "RwUInt8" = None
    self.pExData: "void" = None

@dataclass  # was a struct
class SDboEventDiceRequesttoServer:
    self.byWorkID: "RwUInt8" = None

@dataclass  # was a struct
class SDboEventShopGambleBuyRes:
    self.wResultCode: "RwUInt16" = None
    self.hHandle: "RwUInt32" = None
    self.hItem: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventGambleUseEffect:
    self.ucBagIdx: "RwUInt8" = None  # 겜블 연출이 끝나면 Item 이 가방에 들어가는 연출을 해주기 위해
    self.ucSlotIdx: "RwUInt8" = None
    self.hCreateSerial: "RwUInt32" = None  #/< 겜블로 생성된 아이템
    self.szEffectFile = [None] * DBO_MAX_LENGTH_ITEM_ICON_NAME + 1  # was RwChar[ DBO_MAX_LENGTH_ITEM_ICON_NAME + 1 ]  # 연출 파일 이름

@dataclass  # was a struct
class SDboEventRegMailAttachItem:
    self.hHandle: "SERIAL_HANDLE" = None
    self.uiPlace: "RwUInt32" = None
    self.uiIndex: "RwUInt32" = None
    self.uiPos: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventQuickTeleportLoad:
    self.byCount: "BYTE" = None
    self.asData: "sQUICK_TELEPORT_INFO" = None

@dataclass  # was a struct
class SDboEventQuickTeleportUpdate:
    self.asData: "void" = None

@dataclass  # was a struct
class SDboEventQuickTeleportDeleteAndMove:
    self.bySlot: "BYTE" = None

class ePetitionEventType(IntEnum):
    PETITON_OPEN_DILAOG = auto()  #/< 상담(진정) 요청창을 연다
    PETITON_CLOSE_DILAOG = auto()  #/< 상담(진정) 요청창을 닫는다
    PETITON_REQUEST_OK = auto()  #/< 상담(진정)이 요청이 GM에게 전달되었다
    PETITON_MODIFY_OK = auto()  #/< 상담(진정)의 수정 요청이 GM에게 전달되었다
    PETITON_CANCEL = auto()  #/< 상담(진정)이 취소되었다.
    PETITON_FINISH = auto()  #/< 상담(진정)이 처리되었다.

    PETITON_ENABLE_PETITON_GUI = auto()  #/< PetitionGui를 활성화 한다

    PETITON_CHATTING_START = auto()  #/< GM 채팅을 시작한다
    PETITON_CHATTING_END = auto()  #/< GM 채팅을 종료한다
    PETITON_FINISH_RESEARCH_SATISFACTION = auto()  #/< 만족도 조사를 종료한다

@dataclass  # was a struct
class SDboEventPetition:
    self.uiEventType: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventTeleportProposalNfy:
    self.byTeleportType: "RwUInt8" = None
    self.byInfoIndex: "RwUInt8" = None

    self.wWaitTime: "RwUInt16" = None
    self.worldTblidx: "TBLIDX" = None

    union
        dwReserve: "RwUInt32" = None
        byBudokaiMatchDepth: "RwUInt8" = None

    self.wszSummonnerName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class SDboEventTeleportConfirmRes:
    self.wResultCode: "RwUInt16" = None
    self.byTeleportIndex: "RwUInt8" = None
    self.bTeleport: "bool" = None
    self.bClearInterface: "bool" = None

class eObserverMenuEventType(IntEnum):
    OBSERVER_START_OBSERVER = auto()  #/< 옵저버 메뉴를 시작한다
    OBSERVER_END_OBSERVER = auto()  #/< 옵저버 메뉴를 종료한다
    OBSERVER_SHOW_PLAYER_INFO = auto()  #/< PlayerInfo Gui를 보여준다
    OBSERVER_REMOVE_PLAYERINFO_GUI = auto()  #/< PlayerInfo Gui를 제거한다
    OBSERVER_SELECT_POPUPMENU = auto()  #/< Popup 메뉴에서 선택을 했다
    OBSERVER_TENKAICHI_MATCH_DATA_REQ = auto()  #/< 천하제일 무도회 진행정보를 요청했다
    OBSERVER_TENKAICHI_MATCH_DATA_RES = auto()  #/< 천하제일 무도회 진행정보를 받았다
    OBSERVER_TENKAICHI_MATCH_DATA = auto()  #/< 천하제일 무도회 진행정보 내용

@dataclass  # was a struct
class SDboEventObserverMenu:
    self.byEventType: "RwUInt8" = None
    self.hHandle: "SERIAL_HANDLE" = None
    self.uiValue: "RwUInt32" = None
    self.pExdata: "void" = None

@dataclass  # was a struct
class SDboEventRPCharge:
    self.bIncrease: "RwBool" = None  #/< or Decrease
    self.bStop: "RwBool" = None  #/< or Start

@dataclass  # was a struct
class SDboEventBattleCombatMode:
    self.bCombatMode: "bool" = None

@dataclass  # was a struct
class SDboEventItemIdentifyEffect:
    self.bHandle: "RwBool" = None  #/< Handle값이냐 Pos값이냐의 여부

    self.hItemHandle: "SERIAL_HANDLE" = None
    self.byPlace: "RwUInt8" = None
    self.byPos: "RwUInt8" = None

# Hoipoi

@dataclass  # was a struct
class SDboEventHoipoiMixItemMakeRes:
    self.wResultCode: "RwUInt16" = None
    self.itemTblidx: "TBLIDX" = None
    self.hObject: "HOBJECT" = None
    self.idxRecipeTbl: "TBLIDX" = None
    self.hItem: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SDboEventHoipoiMixCreateStart:
    self.idxRecipeTbl: "TBLIDX" = None

class eMailSlotUpdateType(IntEnum):
    eMAILSLOT_UPDATE_LOCK = 0

    eMAILSLOT_UPDATE_NUMS = auto()
    eMAILSLOT_UPDATE_INVALID = 0xFF

@dataclass  # was a struct
class SDboEventMailSlotUpdate:
    self.byType: "RwUInt8" = None
    self.uiParam1: "RwUInt32" = None
    self.uiParam2: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventShopNetPyItemStartRes:
    self.byType: "RwUInt8" = None  # 0 : 기본 1 : 한정수량 판매 이벤트 NPC

class eNetPyShopEventType(IntEnum):
    eNETPYSHOP_EVENT_START = auto()
    eNETPYSHOP_EVENT_REG_ITEM = auto()
    eNETPYSHOP_EVENT_REG_ITEM_MAX = auto()
    eNETPYSHOP_EVENT_BUY_SUCCESS = auto()
    eNETPYSHOP_EVENT_END = auto()

    eNETPYSHOP_NUMS = auto()
    eNETPYSHOP_INVALID = 0xFF

# NetPyShop Event
@dataclass  # was a struct
class SDboEventNetPyShopEvent:
    self.byEventType: "RwUInt8" = None

    self.uiSerial: "RwUInt32" = None  #/< NPC or Item
    self.ulPrice: "long" = None  #/< 아이템 가격
    self.pcItemName: "wchar_t" = None  #/< 아이템 이름

    self.nPlace: "RwInt32" = None  #/< 상점의 탭, 혹은 가방의 번호
    self.nPosition: "RwInt32" = None  #/< 탭안 등록된 아이템의 위치, 가방 안의 슬롯 번호
    self.nOverlapCount: "RwInt32" = None  #/< 갯수

class eGiftShopEventType(IntEnum):
    eGIFTSHOP_EVENT_REG_ITEM = auto()
    eGIFTSHOP_EVENT_REG_ITEM_MAX = auto()
    eGIFTSHOP_EVENT_BUY_SUCCESS = auto()
    eGIFTSHOP_EVENT_WP_UPDATED = auto()  #/< WP balance changed by something other than a gift shop purchase (e.g. Wagu Machine) - display refresh only, no cart side effects

    eGIFTSHOP_NUMS = auto()
    eGIFTSHOP_INVALID = 0xFF

# GiftShop (Wagu Point Shop) Event
@dataclass  # was a struct
class SDboEventGiftShopEvent:
    self.byEventType: "RwUInt8" = None

    self.uiSerial: "RwUInt32" = None  #/< Item
    self.ulPrice: "long" = None  #/< 아이템 가격
    self.pcItemName: "wchar_t" = None  #/< 아이템 이름

    self.nPlace: "RwInt32" = None  #/< 상점의 탭
    self.nPosition: "RwInt32" = None  #/< 탭안 등록된 아이템의 위치
    self.nOverlapCount: "RwInt32" = None  #/< 갯수

# Dynamic Field (World Boss event) progress
@dataclass  # was a struct
class SDboEventDynamicFieldCount:
    self.dwCurCount: "RwUInt32" = None  #/< current kill count. Event starts when it reaches dwMaxCount
    self.dwMaxCount: "RwUInt32" = None
    self.nEventTime: "DBOTIME" = None  #/< remaining event time in seconds. 0 = no boss event in progress
    self.byBossCount: "RwUInt8" = None  #/< alive bosses while the event is in progress

    def IsEventActive(self) -> "bool":
        return nEventTime > 0
    def GetProgressPercent(self) -> "RwReal":
        if dwMaxCount == 0 or dwCurCount >= dwMaxCount:
            return dwMaxCount == 0 ? 0.0 : 100.0

        return dwCurCount * 100.0 / dwMaxCount

# Dynamic Field (World Boss event) boss locations
@dataclass  # was a struct
class SDboEventDynamicFieldBossPosition:
    self.byBossCount: "RwUInt8" = None
    self.paBossInfo: "sDYNAMIC_FIELD_BOSS_INFO" = None  #/< array of byBossCount entries. Only valid while the event is dispatched

class eDBSCRAMBLE_EVENT_TYPE(IntEnum):
    DBSCRAMBLE_EVENT_SEASON_START = auto()  #/< the scramble runs on this channel
    DBSCRAMBLE_EVENT_SEASON_END = auto()
    DBSCRAMBLE_EVENT_JOIN = auto()  #/< the avatar took part (or stopped taking part) in the scramble
    DBSCRAMBLE_EVENT_BALL_LOCATION = auto()  #/< ball positions updated

    NUM_DBSCRAMBLE_EVENT = auto()

# Dragonball scramble. The current state is in CDboGlobal::GetDBScrambleInfo()
@dataclass  # was a struct
class SDboEventDBScramble:
    self.byEventType: "RwUInt8" = None  #/< eDBSCRAMBLE_EVENT_TYPE

class eHLShopEventType(IntEnum):
    eHLSHOP_EVENT_START = auto()
    eHLSHOP_EVENT_REFRESH = auto()
    eHLSHOP_EVENT_END = auto()

@dataclass  # was a struct
class SDboEventHLShopEvent:
    self.byEventType: "BYTE" = None
    self.dwCash: "DWORD" = None

@dataclass  # was a struct
class SDboEventHLShopEventBuy:
    self.bConfirm: "bool" = None
    self.hlsItemIdx: "TBLIDX" = None

@dataclass  # was a struct
class SDboEventHLShopEventGift:
    self.bConfirm: "bool" = None
    self.hlsItemIdx: "TBLIDX" = None
    self.wchPlayer = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

@dataclass  # was a struct
class SDboEventHLShopEventItemInfo:
    self.byCount: "BYTE" = None
    self.aInfo: "sCASHITEM_BRIEF" = None

@dataclass  # was a struct
class SDboEventHLShopEventItemBuyRes:
    self.dwCash: "DWORD" = None

@dataclass  # was a struct
class SDboEventHLShopEventItemGiftRes:
    self.dwCash: "DWORD" = None

@dataclass  # was a struct
class SDboEventHLShopSelectCategory:
    self.Category: "int" = None

@dataclass  # was a struct
class SDboEventHLShopEventItemMoveRes:
    self.qwProductId: "QWORD" = None

@dataclass  # was a struct
class SDboEventHLShopEventItemAddNfy:
    self.aInfo: "sCASHITEM_BRIEF" = None

@dataclass  # was a struct
class SDboEventHLShopEventItemDelNfy:
    self.qwProductId: "QWORD" = None

@dataclass  # was a struct
class SDboEventBroadCastNfy:
    self.MsgType: "BYTE" = None
    self.pData: "sMSG_BROADCAST_DATA" = None

# CommercialExtend
class eCommercialExtendCommandType(IntEnum):
    eSTART_PROCESS_BUY_NPC_DURATION_ITEM = auto()  #/ durration item 거래 과정 시작
    eSTART_PROCESS_BUY_NETPY_DURATION_ITEM = auto()  #/ durration item 거래 과정 시작
    eSTART_PROCESS_MOVE_DURATION_ITEM = auto()  #/ durration item 야드래트 이동 과정 시작
    eSET_DURATION_ITEM = auto()  #/ 거래할 durration item tblidx setting
    eSET_DURATION_EXTEND_TARGET_ITEM = auto()  #/ 기간 연장할 Target NtlSobItem setting
    eCHANGE_COMMERCIALEXTEND_MODE = auto()  #/ COMMERCIALEXTEND_DIALOG에서   GUI_EXTEND_MODE 변경
    eOPEN_COMMERCIALEXTEND_DIALOG = auto()  #/ data: RwInt32 iMode, RwUInt32 uiItemIdx

    # Mascot
    eSUMMON_MASCOT = auto()
    eUNSUMMON_MASCOT = auto()
    eDELETE_MASCOT = auto()

    # HLS slot machine
    eWAGU_EXCUTE = auto()
    eWAGU_EXCUTE_RES = auto()

@dataclass  # was a struct
class SDboEventWaguExcuteData:
    self.Count: "BYTE" = None
    self.MachineIndex: "TBLIDX" = None
    self.Type: "BYTE" = None
    self.NeedCoin: "BYTE" = None

@dataclass  # was a struct
class SDboEventHLShopEventWaguInfo:
    self.pData: "TBLIDX" = None
    self.Name: "str" = None
    self.index: "TBLIDX" = None

@dataclass  # was a struct
class SDboEventWaguMachineInfo:
    self.byType: "BYTE" = None
    self.byMachineCount: "BYTE" = None
    self.wMachineIndex = [None] * 4  # was TBLIDX[4]
    self.byCoin = [None] * 4  # was BYTE[4]
    self.bOnOff = [None] * 4  # was int[4]
    TBLIDX ItemTblidx[4][10]
    self.wWaitingTime = [None] * 4  # was WORD[4]
    self.wCurrentCapsule = [None] * 4  # was WORD[4]
    self.wMaxCapsule = [None] * 4  # was WORD[4]

@dataclass  # was a struct
class SDboEventWaguWinnerInfo:
    self.wMachineIndex: "TBLIDX" = None
    self.byInfoCount: "BYTE" = None
    WCHAR wszPlayer[3][NTL_MAX_SIZE_CHAR_NAME + 1]
    self.wWinCount = [None] * 3  # was WORD[3]
    self.nExtractTime = [None] * 3  # was DBOTIME[3]
    self.nWinnerIndex = [None] * 3  # was QWORD[3]

@dataclass  # was a struct
class SDboEventHlsCoinUpdate:
    self.Coin: "WORD" = None
    self.Type: "BYTE" = None

@dataclass  # was a struct
class SDboEventWaguExcuteRes:
    self.wMachineIndex: "TBLIDX" = None
    self.byRanking = [None] * 10  # was BYTE[10]
    self.ItemTblidx = [None] * 10  # was TBLIDX[10]
    self.byStackCount = [None] * 10  # was BYTE[10]
    self.bySetCount = [None] * 10  # was BYTE[10]
    self.byReallyExtractCount: "BYTE" = None
    self.wNewWaguWaguPoints: "WORD" = None

@dataclass  # was a struct
class SDboEventCommercialExtendNPCData:
    self.uiItemIdx: "RwUInt32" = None
    self.uiNPCSerial: "RwUInt32" = None
    self.ShopBuyCart: "sSHOP_BUY_CART" = None

@dataclass  # was a struct
class SDboEventCommercialExtendNetpyData:
    self.uiItemIdx: "RwUInt32" = None
    self.uiMerchantTblidx: "RwUInt32" = None
    self.byMerchanSlotPos: "BYTE" = None

@dataclass  # was a struct
class SDboEventCommercialExtendYardratData:
    self.uiItemIdx: "RwUInt32" = None
    self.uiProductId: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventCommercialExtendOpenData:
    self.iMode: "int" = None  #/ GUI_EXTEND_MODE enum
    self.uiItemIdx: "RwUInt32" = None

@dataclass  # was a struct
class SDboEventCommercialExtendCommand:
    self.eCommandType: "eCommercialExtendCommandType" = None
    self.pData: "void" = None

# quickslot
@dataclass  # was a struct
class SDboEventQuickSlotDelNfy:
    self.bySlotIdx: "RwUInt8" = None
    self.hHandle: "HOBJECT" = None
    self.bSendPacket: "RwBool" = None

@dataclass  # was a struct
class SDboEventCharTitleSelectRes:
    self.uiTitle: "TBLIDX" = None

@dataclass  # was a struct
class SDboEventCharTitleUpdate:
    self.uiTitle: "TBLIDX" = None
    self.bDelete: "bool" = None

@dataclass  # was a struct
class SDboEventLoading:
    self.byMessage: "RwUInt8" = None

class eLOADING_EVENT_MESSAGE(IntEnum):
    LOADING_EVENT_FIRST_MOVIE_END = auto()
    LOADING_EVENT_SECOND_MOVIE_END = auto()
    LOADING_EVENT_THIRD_MOVIE_END = auto()

#////////////////////////////////////////////////////////////////////////
# 한국 PC방 관련
#////////////////////////////////////////////////////////////////////////
g_EventUpdateNetPy: "RWS.CEventId" = None  #/< NetPy가 변동 되었을때
g_EventNetMarbleMemberShipNfy: "RWS.CEventId" = None  #/< PC방 유저라는 통지가 왔을때

@dataclass  # was a struct
class SDboEventUpdateNetPy:
    self.netPy: "DWORD" = None  #/< 현재 넷피
    self.dwAccumlationNetPy: "DWORD" = None  #/< 접속후 누적 NetPy
    self.timeNextGainTime: "DWORD" = None  #/< 다음 NetPy 획득 타임 (초)

@dataclass  # was a struct
class SDboEventBudokaiPrizeWinnerName:
    self.byMatchType: "BYTE" = None

    self.wWinner: "WORD" = None
    self.wSecondWinner: "WORD" = None

    # sVARIABLE_DATA
    self.pData: "void" = None

# Mascot
@dataclass  # was a struct
class SDboEventMascotRegister:
    self.mascotdata: "sMASCOT_DATA_EX" = None

@dataclass  # was a struct
class SDboEventMascotOperate:
    self.index: "BYTE" = None

class eMASCOT_UPDATE_TYPE(IntEnum):
    MASCOT_UPDATE_VP = auto()
    MASCOT_UPDATE_EXP = auto()
    MASCOT_UPDATE_SKILL = auto()  #/< bySlot changed (learn, re-roll, upgrade)
    MASCOT_UPDATE_SKILL_SHOWN = auto()  #/< the skill window finished revealing the new skill in bySlot
    MASCOT_UPDATE_SKILL_USE = auto()  #/< bySlot was used, cooldown starts
    MASCOT_UPDATE_FUSION = auto()  #/< bSuccess tells whether the rank went up
    MASCOT_UPDATE_SEAL = auto()  #/< the mascot was sealed into an item and removed

@dataclass  # was a struct
class SDboEventMascotUpdate:
    self.byIndex: "BYTE" = None
    self.byType: "BYTE" = None  #/< eMASCOT_UPDATE_TYPE
    self.bySlot: "BYTE" = None
    self.bSuccess: "RwBool" = None

# Dragon World Challenge
class eDWC_EVENT_TYPE(IntEnum):
    DWC_EVENT_WORLDCOUNT_INFO = auto()  #/< pData: sGU_DWC_WORLDCOUNT_INFO_RES, opens the entry list of hNpc
    DWC_EVENT_ENTER_CONFIRM = auto()  #/< the entry was answered, closes the entry list
    DWC_EVENT_ENTER_DIRECTION = auto()  #/< hNpc, dwcTblidx: the entry direction starts
    DWC_EVENT_MISSION_REWARD = auto()  #/< pData: sGU_DWC_MISSION_REWARD_NFY
    DWC_EVENT_SCENARIO_INFO = auto()  #/< the card progress in the sl global changed, bValue: answer of UG_DWC_SCENARIO_INFO_REQ
    DWC_EVENT_ACHIEVEMENT = auto()  #/< the completed admission conditions changed
    DWC_EVENT_LIMIT_COUNT = auto()  #/< uiValue: entries left today
    DWC_EVENT_SCRIPT_STATUS = auto()  #/< the objectives of the server script changed
    DWC_EVENT_COUNTDOWN = auto()  #/< bValue: start, uiValue: seconds
    DWC_EVENT_CHALLENGE_OPEN = auto()  #/< the card collection opened

@dataclass  # was a struct
class SDboEventDwcNotify:
    self.byType: "RwUInt8" = None  #/< eDWC_EVENT_TYPE
    self.hNpc: "SERIAL_HANDLE" = None
    self.dwcTblidx: "RwUInt32" = None
    self.uiValue: "RwUInt32" = None
    self.bValue: "RwBool" = None
    self.pData: "void" = None

# Event reward of the event manager npc
class eNPC_REWARD_EVENT_TYPE(IntEnum):
    NPC_REWARD_EVENT_LOAD_INFO = auto()  #/< pData: sGU_EVENT_REWARD_LOAD_INFO, the rewards of the account
    NPC_REWARD_EVENT_LOAD = auto()  #/< pData: sGU_EVENT_REWARD_LOAD_RES, the names of the receivers, the list is complete
    NPC_REWARD_EVENT_SELECT = auto()  #/< pData: sGU_EVENT_REWARD_SELECT_RES, the reward was received
    NPC_REWARD_EVENT_DATA = auto()  #/< the list picked eventTblidx for charId (INVALID_CHARACTERID: the whole account) named pwcName

@dataclass  # was a struct
class SDboEventNpcReward:
    self.byType: "RwUInt8" = None  #/< eNPC_REWARD_EVENT_TYPE
    self.pData: "void" = None
    self.eventTblidx: "RwUInt32" = None
    self.charId: "RwUInt32" = None
    self.pwcName: "WCHAR" = None

# #endif
