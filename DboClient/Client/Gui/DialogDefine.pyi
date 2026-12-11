# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DialogDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DialogDefine.h` (399 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DialogDefine.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 8. 11
# Abstract		:
#
# Desc			: Dialog 관련 정의

# pragma once: Python only imports a module once, so this is now a feature

class eDialogVisible(IntEnum):
    DIALOGVISIBLE_FALSE = auto()  #/< 다이얼로그를 닫는다.
    DIALOGVISIBLE_TRUE = auto()  #/< 다이얼로그를 연다.

# Be careful not to overlap the SideDilaog index
class eDialogType(IntEnum):
    DIALOG_FIRST = auto()

    # GM Dialog (not affected by ESC key)

    DIALOG_GM_FIRST = DIALOG_FIRST

    DIALOG_GM_QUICKSLOT = DIALOG_GM_FIRST

    DIALOG_GM_LAST = DIALOG_GM_QUICKSLOT


    # Default dialog (default dialog to be displayed during game, not affected by ESC key)

    DIALOG_DEFAULT_FIRST = auto()

    DIALOG_HP = DIALOG_DEFAULT_FIRST  #/< HP 윈도우
    DIALOG_EXP = auto()  #/< EXP 창(경험치)
    DIALOG_CHAT = auto()  #/< 채팅창
    DIALOG_QUICKSLOT = auto()  #/< 퀵슬롯 창
    DIALOG_BAGSLOT = auto()  #/< 캡슐 슬롯
    DIALOG_MINIMAP = auto()  #/< 미니맵
    DIALOG_MAINMENUBUTTON = auto()  #/< 메인 메뉴 버튼
    DIALOG_SIDEICON = auto()  #/< 사이드 아이콘
    DIALOG_SIDEDIALOG_MANAGER = auto()  #/< 사이드 다이얼로그 매니저
    DIALOG_SIDEDIALOG_CONTROLLER = auto()  #/< Side dialog controller
    DIALOG_PARTYMENU = auto()  #/< 파티 메뉴(파티 맴버창을 자식으로 갖는다)
    DIALOG_GM_CHATTING = auto()  #/< GM 채팅
    DIALOG_GROUP_CHAT_MANAGER = auto()  #/< Group 채팅 매니저
    DIALOG_DICE_MANAGER = auto()  #/< 주사위 매니저
    DIALOG_VEHICLE = auto()  #/< 탈 것 조작창

    DIALOG_DEFAULT_LAST = DIALOG_VEHICLE


    # Event Dialog (Basically it is not affected by ESC key)

    DIALOG_EVENT_FIRST = auto()

    DIALOG_TARGER_UI = DIALOG_EVENT_FIRST  #/< 타겟 UI	// 19 in TW client
    DIALOG_SCOUTER_MEASURE = auto()  #/< 스카우터 전투력 측정
    DIALOG_SHOPING_CART = auto()  #/< 상점의 카트
    DIALOG_TRADECART = auto()  #/< 트레이드 카트
    DIALOG_PRIVATESHOP_CART = auto()  #/< 개인상점 카트
    DIALOG_NETPYSHOP_TRADE = auto()  #/< NetPy Shop Trade Cart
    DIALOG_WAREHOUSE_1 = auto()  #/< 1번 창고
    DIALOG_WAREHOUSE_2 = auto()  #/< 2번 창고
    DIALOG_WAREHOUSE_3 = auto()  #/< 3번 창고
    DIALOG_WAREHOUSE_COMMON = auto()  #/< 공유 창고
    DIALOG_DBC_REWARD = auto()  #/< 드래곤볼 보상 GUI
    DIALOG_DBC_DRAGON_DIALOG = auto()  #/< 용신의 대화 말풍선 GUI
    DIALOG_DROPITEM_INFO = auto()  #/< 드롭아이템 정보창
    DIALOG_TMQ_REWARD = auto()  #/< 타임머쉰 퀘스트 보상창
    DIALOG_BACKBOARD = auto()  #/< 화면전체를 가리는 백보드창
    DIALOG_FLASH_NOTIFY = auto()  #/< Flash를 이용한 Notify 알림창
    DIALOG_INTERFACE_SHAKE = auto()  #/< Window to speed up recovery by manipulating the interface at the time of knockdown
    DIALOG_NET_CONNECT_BOX = auto()  #/< 서버 연결 실패시 상태를 표시하는 다이얼로그 박스
    DIALOG_TELECAST = auto()  #/< Broadcasting window // by daneos: is this required??
    DIALOG_TIME_NOTIFY = auto()  #/< 시간 알림 표시창
    DIALOG_GUILD_WAREHOUSE_1 = auto()  #/< 길드 1번 창고
    DIALOG_GUILD_WAREHOUSE_2 = auto()  #/< 길드 2번 창고
    DIALOG_GUILD_WAREHOUSE_3 = auto()  #/< 길드 3번 창고
    DIALOG_TUTORIAL_DIALOG_FOCUS = auto()  #/< 튜토리얼 다이얼로그 포커스창
    DIALOG_TUTORIAL_EXAMPLE = auto()  #/< 튜토리얼 예시창
    DIALOG_TUTORIAL_MESSAGE = auto()  #/< 튜토리얼 메세지
    DIALOG_TUTORIAL_CONFIRM = auto()  #/< 튜토리얼 확인 메세지
    DIALOG_PETITION_SATISFACTION = auto()  #/< GM 상담 만족도 조사창
    DIALOG_BROADCAST = auto()
    DIALOG_BROADCAST_SYSTEM = auto()
    DIALOG_PET_STATUSBAR = auto()  #/< 펫 상태 창
    DIALOG_PET_SKILL_SLOT = auto()  #/< 펫을 소환했을때 나타나는 스킬 슬롯창

    DIALOG_ITEM_EXCHANGE_CART = auto()

    DIALOG_SCRAMBLE_NOTIFY = auto()  #/< 도장 쟁탈전 진행 알림창
    DIALOG_CCBD_NOTIFY = auto()
    DIALOG_CCBD_REWARD = auto()
    DIALOG_DWC_REWARD = auto()  #/< dwc mission result (tw 0x49)
    DIALOG_DWC_BACKGROUND = auto()  #/< dwc curtain on entering the dwc world (tw 0x4A)

    DIALOG_EVENT_LAST = DIALOG_DWC_BACKGROUND


    # A dialog drawn on the screen by the user's operation

    DIALOG_NORMAL_FIRST = auto()

    DIALOG_MAINMENU = DIALOG_NORMAL_FIRST  #/< 메인 메뉴
    DIALOG_ESCMENU = auto()  #/< ESC Menu			// 83 IN TW
    DIALOG_STATUS = auto()  #/< 스테이터스 윈도우
    DIALOG_SKILL = auto()  #/< 스킬창
    DIALOG_CHAT_LOG = auto()  #/< 채팅로그창
    DIALOG_COMMUNITY = auto()  #/< 커뮤니티 다이얼로그
    DIALOG_FRIEND_LIST = auto()  #/< 친구 리스트/블랙 리스트
    DIALOG_WORLDMAP = auto()  #/< 월드맵
    DIALOG_OPTIONWND = auto()  #/< 옵션 윈도우
    DIALOG_HELPWND = auto()  #/< 헬프 윈도우
    DIALOG_PRIVATESHOP = auto()  #/< 개인상점
    DIALOG_MAILSYSTEM = auto()  #/< 메일 시스템
    DIALOG_MAILSYSTEM_READ = auto()  #/< 메일 시스템 : 메일 읽기
    DIALOG_DBC_ALTAR = auto()  #/< 드래곤볼 컬렉션 제단 윈도우
    DIALOG_COMMU_TARGET = auto()  #/< 커뮤니티 타겟창

    DIALOG_HOIPOIMIX_RECIPE = auto()
    DIALOG_HOIPOIMIX_CRAFT = auto()

    DIALOG_CAPSULE_1 = auto()  #/< 가방
    DIALOG_CAPSULE_2 = auto()
    DIALOG_CAPSULE_3 = auto()
    DIALOG_CAPSULE_4 = auto()
    DIALOG_CAPSULE_5 = auto()
    DIALOG_CAPSULE_NETPY = auto()  #/<

    #DIALOG_MSGBOX,							///< Message box (center alignment)

    DIALOG_QUESTLIST = auto()  #/< 퀘스트리스트
    DIALOG_QUESTPROGRESS = auto()  #/< 퀘스트진행

    DIALOG_SKILL_RPBONUS = auto()  #/< RP BONUS 스킬 사용 GUI
    DIALOG_SKILL_RPBONUS_AUTO = auto()

    DIALOG_RANKBOARD = auto()  #/< Ranking Board

    # Mascot
    DIALOG_MASCOT = auto()
    DIALOG_MASCOT_FUSION = auto()
    DIALOG_MASCOT_SKILL_REMAKE = auto()
    DIALOG_MASCOT_STATUS_BAR = auto()

    DIALOG_BUDOKAI_NEWS = auto()  #/< 천하제일 무도회 소식지
    DIALOG_BUDOKAI_REQUEST = auto()  #/< 천하제일 무도회 신청서
    DIALOG_BUDOKAI_TOURNAMENT = auto()
    DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO = auto()  #/< 토너먼트 MatchInfo

    DIALOG_TBGAMBLERESULT = auto()  #/< 겜블 캡슐 확인 창
    DIALOG_CHANNGEL_CHANGE = auto()  #/< 게임중 채널 변경 창		// 137 in tw
    DIALOG_PETITION = auto()  #/< GM 상담 요청창

    DIALOG_SKILLABILITYSET = auto()  #/< Skill Ability 설정 GUI
    DIALOG_SKILLABILITYUSE = auto()

    DIALOG_SKILL_HTB_RPUSE = auto()  #/< HTB Skill Rp Use Gui

    DIALOG_ITEM_OPTIONRESTRUCTURE = auto()
    DIALOG_QUICK_TELEPORT = auto()
    DIALOG_PLAYER_TITLE = auto()
    DIALOG_DWC_CHALLENGE = auto()  #/< dwc card collection (tw 0x92)
    DIALOG_DWC_HEROINFO = auto()  #/< dwc card details (tw 0x93)
    DIALOG_DWC_SCENARIO_INFO = auto()  #/< dwc scenario details and admission conditions (tw 0x94)
    DIALOG_DWC_SCENARIO_MAIN = auto()  #/< objectives of the dwc the avatar plays (tw 0x95)
    DIALOG_DWC_PROLOG = auto()  #/< prologue of the dwc the avatar plays (tw 0x96)
    DIALOG_EVENTREWARD_SUB = auto()  #/< details of the event reward picked in the list (tw 0x8E)

    DIALOG_NORMAL_LAST = DIALOG_EVENTREWARD_SUB


    #NPC-related dialog (Basically, it is not affected by ESC key)

    DIALOG_NPCDIALOG_FIRST = auto()

    DIALOG_MULTIDIALOG = DIALOG_NPCDIALOG_FIRST  #/< NPC 멀티다이얼로그

    DIALOG_QUESTMESSAGE = auto()  #/< 퀘스트메세지
    DIALOG_QUESTPROPOSAL = auto()  #/< 퀘스트제안
    DIALOG_QUESTREWARD = auto()  #/< 퀘스트보상
    DIALOG_ITEMUPGRADE = auto()  #/< 아이템 업그레이드
    DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE = auto()
    DIALOG_RBBOARD = auto()  #/< 랭크배틀 게시판
    DIALOG_RBCHALLENGE = auto()  #/< 랭크배틀 도전정보
    DIALOG_NPCSHOP = auto()  #/< NPC 상점
    DIALOG_TMQBOARD = auto()  #/< 타임머신 퀘스트 게시판
    DIALOG_ULTIMATEDUNGEON = auto()
    DIALOG_WAREHOUSEBAR = auto()  #/< 창고 컨트롤 바
    DIALOG_PORTAL = auto()  #/< 포탈 NPC
    DIALOG_OBJECT_CLICK = auto()  #/< 오브젝트 클릭
    DIALOG_GUILD_WAREHOUSEBAR = auto()  #/< 길드 창고 컨트롤 바
    DIALOG_DOJO_INFO = auto()  #/< 도장 정보창
    DIALOG_DOJO_ACCOUNT = auto()  #/< 도장 창고 사용내역
    DIALOG_DOGI = auto()  #/< 도복 다이얼로그
    DIALOG_DOJO_UPGRADE = auto()  #/< Painting Upgrade Dialog

    DIALOG_BIND_SEALING = auto()
    DIALOG_ITEM_EXCHANGE_SHOP = auto()  #buy items with items

    DIALOG_NETPYSHOP = auto()
    DIALOG_DURATION_EXTEND_CONFIRM = auto()  #/< Extension Dialog

    DIALOG_GIFTSHOP = auto()
    DIALOG_GIFTSHOP_TRADE = auto()  #/< Gift Shop Cart

    DIALOG_DBSCRAMBLE_CONFIRM = auto()  #/< Dragonball scramble join confirm

    DIALOG_HLSHOP = auto()
    DIALOG_HLSHOP_WAREHOUSE = auto()
    DIALOG_HLSHOP_BUY = auto()
    DIALOG_HLSHOP_BUY_CONFIRM = auto()
    DIALOG_HLSHOP_GIFT = auto()
    DIALOG_HLSHOP_GIFT_CONFIRM = auto()
    DIALOG_HLSHOP_WAGU_INFO = auto()
    DIALOG_AUCTION_HOUSE = auto()

    DIALOG_CCBD_BOARD = auto()

    DIALOG_MASCOT_REMOTE_SELL = auto()  #/< sell cart of the mascot remote shop skill

    DIALOG_SMITHY = auto()  #/< item upgrade npc smithy (disassemble tab)
    DIALOG_DWC_FIELDLIST = auto()  #/< dwc entry list of the dwc npc (tw 0x97)
    DIALOG_EVENTREWARD_MAIN = auto()  #/< reward list of the event manager npc (tw 0x8D)

    DIALOG_NPCDIALOG_LAST = DIALOG_EVENTREWARD_MAIN

    DIALOG_NUM = auto()

    DIALOG_LAST = DIALOG_NPCDIALOG_LAST

    DIALOG_UNKNOWN = 0xFF  #/< 잘못된 다이얼로그 인덱스

class eDialogMode(IntEnum):
    DIALOGMODE_ITEM_REPAIR = auto()  #/< 아이템 수리 모드
    DIALOGMODE_ITEM_IDENTIFICATION = auto()  #/< 미확인 아이템 감정
    DIALOGMODE_NPCSHOP_ITEM_IDENTIFICATION = auto()  #/< 상점에서 미확인 아이템 감정
    DIALOGMODE_NARRATION = auto()  #/< 내레이션 모드

    DIALOGMODE_CHATTING_RESIZE_HORI = auto()  #/< 채팅 디스플레이창 수직 리사이즈
    DIALOGMODE_CHATTING_RESIZE_RIGHTUP = auto()  #/< 채팅 디스플레이창 우상단 리사이즈
    DIALOGMODE_CHATTING_RESIZE_RIGHTDOWN = auto()  #/< 채팅 디스플레이창 우하단 리사이즈
    DIALOGMODE_CHATTING_RESIZE_VERT = auto()  #/< 채팅 디스플레이창 수평 리사이즈

    DIALOGMODE_ITEM_DISASSEMBLE = auto()
    DIALOGMODE_ITEM_BEAD = auto()
    DIALOGMODE_SKILL_SELECT = auto()
    DIALOGMODE_RESET_ONE_SKILL = auto()

    DIALOGMODE_UNKNOWN = auto()

    DIALOGMODE_FIRST = DIALOGMODE_ITEM_REPAIR
    DIALOGMODE_LAST = DIALOGMODE_NARRATION


# Regular dialog attribute
dRDA_NORMAL = 0x00000000
dRDA_EXCLUSIVE = 0x00000001 ///< Do not yield when another regular dialog opens
dRDA_HALFSIZE = 0x00000002 ///< 다른 레귤러 다이얼로그보다 절반 정도의 크기로 아래쪽 정렬된다
dRDA_NOT_ESC = 0x00000004 ///< It is not affected by the ESC key

# Entire focusing dialog attribute
dEFDA_NORMAL = 0x00000000
dEFDA_BACKBOARD = 0x00000001


# GUI Common Define
dDIALOG_CLEINT_EDGE_GAP = 0

DBOGUI_DIALOG_TITLE_X = 30
DBOGUI_DIALOG_TITLE_Y = 2

DBOGUI_STACKNUM_WIDTH = 32
DBOGUI_STACKNUM_HEIGHT = 32
DBOGUI_STACKNUM_FONT = "detail"
DBOGUI_STACKNUM_FONTHEIGHT = 75
DBOGUI_STACKNUM_FONTEFFECTMODE = TE_OUTLINE
DBOGUI_STACKNUM_FONTATTR = 0
DBOGUI_STACKNUM_ALIGN = COMP_TEXT_LEFT | COMP_TEXT_DOWN

DBOGUI_SLOT_KEYNAME_FONT = "detail"
DBOGUI_SLOT_KEYNAME_FONTHEIGHT = 75
DBOGUI_SLOT_KEYNAME_FONTEFFECTMODE = TE_OUTLINE
DBOGUI_SLOT_KEYNAME_FONTATTR = 0
DBOGUI_SLOT_KEYNAME_ALIGN = COMP_TEXT_LEFT | COMP_TEXT_UP

DBOGUI_QUESTBALLOON_FONTHEIGHT = 105

DBOGUI_ICON_SIZE = 32
DBOGUI_ICON_SIZEDIFF = 2

NTL_LINKED_DIALOG_GAP = 5

dINPUTBOX_CARET_WIDTH = 2
dINPUTBOX_CARET_HEIGHT = 12


# Text Color
INFOCOLOR_0 = RGB( 254, 254, 254 ) // white #fefefe
INFOCOLOR_1 = RGB( 148, 191, 234 ) // blue #94bfea
INFOCOLOR_2 = RGB( 38, 158, 255 ) // blue #269eff
INFOCOLOR_3 = RGB( 172, 250, 80 ) // yellow/green #acfa50
INFOCOLOR_4 = RGB( 176, 254, 90 ) // yellow/green #acfa50
INFOCOLOR_5 = RGB( 243, 106, 124 ) // pink/red #f3677c
INFOCOLOR_6 = RGB( 255, 168, 68 ) // orange #ffa844
INFOCOLOR_7 = RGB( 255, 218, 75 ) // yellow #ffda4b
INFOCOLOR_8 = RGB( 231, 121, 210 ) // purple #e779d2
INFOCOLOR_9 = RGB( 180, 180, 180 ) // grey
INFOCOLOR_13 = RGB( 167, 184, 193 ) // grey
INFOCOLOR_14 = RGB( 35, 255, 60 ) // green #23ff3c

INFOCOLOR_LOBBY_FOC = RGB( 255, 255, 255 )
INFOCOLOR_LOBBY_DOWN = RGB( 193, 193, 193 )

RANKBATTLE_COLOR_YELLOW = RGB( 255, 254, 0 )
RANKBATTLE_COLOR_RED = RGB( 255, 0, 0 )
RANKBATTLE_COLOR_WHITE = RGB( 254, 254, 254 )
RANKBATTLE_COLOR_GRAY = RGB( 127, 127, 127 )
RANKBATTLE_COLOR_GREEN = RGB( 131, 255, 143 )

# button defalut color
NTL_BUTTON_UP_COLOR = RGB(255, 255, 255)
NTL_BUTTON_DOWN_COLOR = RGB(255, 210, 29)
NTL_BUTTON_FOCUS_COLOR = RGB(255, 255, 255)
NTL_BUTTON_DISABLE_COLOR = RGB(180, 180, 180)

# Party button color
NTL_PARTY_BUTTON_UP_COLOR = RGB(255, 210, 29)
NTL_PARTY_BUTTON_DOWN_COLOR = RGB(255, 210, 29)
NTL_PARTY_BUTTON_FOCUS_COLOR = RGB(255, 255, 255)
NTL_PARTY_BUTTON_DISABLE_COLOR = RGB(180, 180, 180)

# Team Color
NTL_RED_TEAM_COLOR = RGB( 255, 0, 0 )
NTL_BLUE_TEAM_COLOR = RGB( 0, 135, 255 )

NTL_BUTTON_CLICK_DIFFX = 2
NTL_BUTTON_CLICK_DIFFY = 3

# RPGauge
RPGAUGE_TIME_SERVER = 1.0
RPGAUGE_TIME_EPSILON = 0.0

# LP Warning ramp rate
dLPWARNING_RATE = 0.3

# RP Bonus Apply KeyTime
SKILL_RPBONUS_KEYTIME = 0.5

# Item Duration warning
ITEM_DURATION_WARNING = 0.3

# Dialog를 클릭했을 시 해당에 Link된 Dialog와 자신을 최상단에 그리기 위한 매크로
CAPTURE_MOUSEDOWN_RAISE = lambda eDialog, PosX, PosY: None
if m_pThis.GetParent().GetChildComponentReverseAt(PosX, PosY) != m_pThis:
    \
return
\
\
rect = m_pThis.GetScreenRect(); \
\
if rect.PtInRect(PosX, PosY):
    \
{ \
RaiseLinked(); \
GetDialogManager().RaiseDialogbyUser(eDialog); \


# Dialog를 클릭했을 시 해당 Dialog를 Link하고 있는 Dialog와 그 Dialog에 Link된 Dialog들을
# 최상단에 그리기 위한 매크로
CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED = lambda TopLinkedDialog, PosX, PosY: None
if m_pThis.GetParent().GetChildComponentReverseAt(PosX, PosY) != m_pThis:
    \
return
\
\
rect = m_pThis.GetScreenRect(); \
\
if rect.PtInRect(PosX, PosY):
    \
def GetDialogManager(RaiseLinked): ...


# MouseWheelMove Macro
CAPTURE_MOUSEWHEELMOVE_SCROLLBAR = lambda  bShow, pDialog, pComponent, pScrollBar, sDelta, pos : None
if not bShow:
    return
    \
if pDialog.GetParent().GetChildComponentReverseAt( pos.x - pDialog.GetParent().GetScreenRect().left, pos.y - pDialog.GetParent().GetScreenRect().top ) != pDialog:
    return
    \
if pComponent.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
    return
    \
\
nValue = pScrollBar.GetValue();\
nMaxValue = pScrollBar.GetMaxValue();\
nDelta = nValue - sDelta / GUI_MOUSE_WHEEL_DELTA
\
\
if nDelta < 0:
    nDelta = 0
    \
elif nDelta > nMaxValue:
    nDelta = nMaxValue
    \
pScrollBar.SetValue( nDelta )
