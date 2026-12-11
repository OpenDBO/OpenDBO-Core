# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboDef.h` (517 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboDef.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 9. 28
# Abstract		: DBO standard definition.
#
# Desc         :
#

# #ifndef __DBO_DEF_H___  (preprocessor? i barely know her)
__DBO_DEF_H___ = True

from DboCompileOpt import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

from NtlSob import *  # noqa: F403 (it is fine)

#----------------------------------------------------------------------------
DEFAULT_SCREEN_WIDTH = 1024
DEFAULT_SCREEN_HEIGHT = 768

EXTRA_SCREEN_WIDTH = 1280 // cj占쏙옙 占쏙옙청占쏙옙 占쏙옙占쌔쇽옙.
EXTRA_SCREEN_HEIGHT = 1024 // cj占쏙옙 占쏙옙청占쏙옙 占쏙옙占쌔쇽옙.

DEFAULT_CAMERA_NEAR = 0.5
DEFAULT_CAMERA_FAR = 768.0

#----------------------------------------------------------------------------
# serialize file

USEROPT_SERIALIZE_FOLDERNAME = ".\\user"

ACCOUNTOPT_SERIALIZE_FILENAME = "Account.opt"
ACCOUNTCONTRACT_SERIALIZE_FILENAME = "Contract.opt"
SYSTEMENV_SERIALIZE_FILENAME = "SystemEnv.txt"
GAMEENV_SERIALIZE_FILENAME = "GameEnv.txt"
EXTRAENV_SERIALIZE_FILENAME = "ExtraEnv.txt"

CHARACTERENV_SERIALIZE_FILENAME = "CharacterEnv.txt";
SCOUTEROPT_SERILIZE_FILENAME = "Scouter.opt";
QUESTOPT_SERIALIZE_FILENAME = "QuestIndicator.opt";


#----------------------------------------------------------------------------
# client control data

PICK_TERRAIN_LIMIT = 300.0
PICK_OBJECT_LIMIT = 100.0

MOUSE_DASH_LIMIT = 0.5

PLAYER_MAX_LEVEL = 70

#-----------------------------------------------------------------------------
# stage name
LOGIN_STAGE_NAME = "LogIn"
CHARACTER_STAGE_NAME = "Character"
GAME_STAGE_NAME = "Game"
GAME_LOADING_STAGE_NAME = "GameLoading"

#-----------------------------------------------------------------------------
# client 占쏙옙체 buffer length

MAX_VIRTUAL_SERVER_PACKET_SIZE = 2048
MAX_MSG_BOX_STRING_LEN = 512
CHAT_MSG_BUFFER_LEN = 512 /** Ŭ���̾�Ʈ ��ü ��� */

#-----------------------------------------------------------------------------
# Message sender name
SENDERNAME_SYSTEM = L"System"
SENDERNAME_NOTICE = L"Notice"


#-----------------------------------------------------------------------------
# Error Report
ERROR_REPORT_FILE_NAME = "DboErrorInfo.xml"

#-----------------------------------------------------------------------------
# Flash Notify Invalid index && file name
dINVALID_FLASH_NOTIFY_FILE_INDEX = 0xff
dINVALID_FLASH_NOTIFY_FILE_TMQ = "fn000000.swf"
dINVALID_FLASH_NOTIFY_FILE_PLEASE_WAIT = "TMQ_PleaseWait.swf"
dINVALID_FLASH_NOTIFY_FILE_CLASS_CHANGE = "ClassChange_Success.swf"
dINVALID_FLASH_NOTIFY_FILE_LEVEL_UP = "Level_Up.swf"
dINVALID_FLASH_NOTIFY_FILE_HOIPOIMIX_LEVEL_UP = "Mix_Level_Up.swf"
dINVALID_FLASH_NOTIFY_FILE_DBS_JOIN = "DragonBallScramble.swf"

#-----------------------------------------------------------------------------
# Flash Notify Invalid index && file name
dDELAY_BEFORE_VISIBLE_MESSAGEBOX = 7. // 占쌨쇽옙占쏙옙 占쌘쏙옙占쏙옙 占쌩깍옙占쏙옙占쏙옙占쏙옙 占쌍댐옙 占쏙옙占쏙옙占시곤옙
dREMAIN_FOR_SERVER_REPLY = 60. // ���� ������ ��ٸ��� �ִ� �ð�

#-----------------------------------------------------------------------------
# guild contribution zenny
dGUILD_CONTRIBUTION_ZENNY_50000 = 50000
dGUILD_CONTRIBUTION_ZENNY_100000 = 100000
dGUILD_CONTRIBUTION_ZENNY_500000 = 500000
dGUILD_CONTRIBUTION_ZENNY_1000000 = 1000000
dGUILD_CONTRIBUTION_ZENNY_10000000 = 10000000
dGUILD_CONTRIBUTION_ZENNY_100000000 = 100000000

#-----------------------------------------------------------------------------
# Moive
dLOGO_MOVIE = "movie/logo.avi"
dOPENING_MOVIE = "movie/opening.avi"

#-----------------------------------------------------------------------------
# gui Message box

MAX_GUI_MESSAGE_BOX_BUTTONS = 4


class EMsgBoxResult(IntEnum):
    MBR_OPENCANCELED = -1  #/ �޽����ڽ� ������ü�� ���. �޽��� �ڽ��� �ߺ��� ���.
    MBR_CANCEL = 0  #/ ���.
    MBR_OK = 1  #/ 확占쏙옙, 占쏙옙占쏙옙,

@dataclass  # was a struct
class sMsgBoxCustomBtn:
    def __init__(self, arg1):
        Init()

    def Init(self, arg1) -> "VOID":
        bHasButton = False
        strMessage = ""
        strToolTip = ""

    self.bHasButton: "RwReal" = None
    self.strMessage: "str" = None
    self.strToolTip: "str" = None

#-----------------------------------------------------------------------------

#/< avooo : ǥ�õǴ� �켱������ ���� �����Ͽ���.
#/< peessi : Display String Define占쏙옙 占쏙옙占실듸옙 占쏙옙占쌘울옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙치占쌔억옙占쏙옙.
class EIconPopupWork(IntEnum):
    PMW_USE = 0  #/< ����ϱ�
    PMW_OPEN = auto()  #/< (占쏙옙占쏙옙)占쏙옙占쏙옙
    PMW_EQUIP = auto()  #/< 占쏙옙占쏙옙占싹깍옙
    PMW_CANCEL_EQUIP = auto()  #/< 占쏙옙占쏙옙占쏙옙占쏙옙
    PMW_VIEW = auto()  #/< 占쏙옙占쏙옙
    PMW_PICKUP = auto()  #/< 占쏙옙占쏙옙
    PMW_STOP_USE = auto()  #/< �������
    PMW_PULLOUT = auto()  #/< 占쏙옙占쏙옙占쏙옙
    PMW_SELL = auto()  #/< 占싫깍옙
    PMW_DIVIDE = auto()  #/< 占쏙옙占쏙옙占쏙옙
    PMW_CLEAR = auto()  #/< 占쏙옙占쏙옙
    PMW_DELETE = auto()  #/< 占쏙옙占쏙옙占쏙옙
    PMW_PARTY_CREATE = auto()  #/< ��Ƽ �����
    PMW_PARTY_INVITE = auto()  #/< 占쏙옙티 占십댐옙
    PMW_PARTY_LEADER_CHANGE = auto()  #/< 占쏙옙티占쏙옙 占쏙옙占쏙옙
    PMW_PARTY_KICK_OUT = auto()  #/< 占쏙옙티 占쏙옙占쏙옙
    PMW_PARTY_LEAVE = auto()  #/< 占쏙옙티 탈占쏙옙
    PMW_PVP_REQUEST_FIGHT = auto()  #/< ��� ��û
    PMW_USER_TRADE = auto()  #/< 占쏙옙占쏙옙 트占쏙옙占싱듸옙
    PMW_GUILD_INVITE = auto()  #/< ��� �ʴ�
    PMW_GUILD_CHANGE_MASTER = auto()  #/< ����� �̾�
    PMW_GUILD_APPOINT_SECOND_MASTER = auto()  #/< �α���� �Ӹ�
    PMW_GUILD_DISAPPOINT_SECOND_MASTER = auto()  #/< �α���� �Ӹ� ����
    PMW_GUILD_KICK_OUT = auto()  #/< ��� �߹�
    PMW_GUILD_POST = auto()  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
    PMW_FRIEND_ADD = auto()  #/< 친占쏙옙 占쌩곤옙
    PMW_FOLLOW = auto()  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙
    PMW_SEND_WHISPER = auto()
    PMW_CANCEL = auto()  #/< ���
    PMW_SET_SHARETARGET_1 = auto()  # 1占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_SET_SHARETARGET_2 = auto()  # 2占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_SET_SHARETARGET_3 = auto()  # 3占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_SET_SHARETARGET_4 = auto()  # 4占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_SET_SHARETARGET_5 = auto()  # 5占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_UNSET_SHARETARGET_1 = auto()  # 1占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_UNSET_SHARETARGET_2 = auto()  # 2占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_UNSET_SHARETARGET_3 = auto()  # 3占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_UNSET_SHARETARGET_4 = auto()  # 4占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_UNSET_SHARETARGET_5 = auto()  # 5占쏙옙 占쏙옙占쏙옙타占쏙옙 占쏙옙占쏙옙
    PMW_PARTY_MENU_SWITCH_MEMBER = auto()  #/< 占쏙옙티 占심뱄옙창 占쏙옙占쏙옙치
    PMW_PARTY_MENU_SWITCH_MEMBER_BUFF = auto()  #/< 占쏙옙티 占심뱄옙창 占쏙옙占쏙옙 占쏙옙占쏙옙치
    PMW_PARTY_DUNGEON_INIT = auto()  #/< 占쏙옙占쏙옙 占십깍옙화
    PMW_PARTY_DUNGEON_NORMAL = auto()  #/< 占쏙옙占쏙옙 占쏙옙占싱듸옙 占쏙옙占쏙옙
    PMW_PARTY_DUNGEON_HARD = auto()  #/< ���� ���̵� �����
    PMW_PARTY_DUNGEON_LEGENDARY = auto()
    PMW_PARTY_DIVIDE_PICKUP_PERSON = auto()  #/< �ݴ� ��� ȹ��
    PMW_PARTY_DIVIDE_EQUAL = auto()  #/< 占싫곤옙占쏙옙 占쏙옙占쏙옙占쏙옙
    PMW_PARTY_DIVIDE_ORDER = auto()  #/< 占쏙옙占쏙옙占실뤄옙 占싻뱄옙
    PMW_PARTY_GRADE_ITEM = auto()  #/< ��޺� �����Ƿ� �й�
    PMW_PARTY_LOOTING_BY_DICE = auto()
    PMW_PARTY_LOOTING_BY_DICE_BY_EQUIPPED = auto()
    PMW_PARTY_GRADE_NORMAL = auto()
    PMW_PARTY_GRADE_SUPERIOR = auto()
    PMW_PARTY_GRADE_EXCELLENT = auto()
    PMW_PARTY_GRADE_RARE = auto()
    PMW_PARTY_GRADE_LEGENDARY = auto()
    PMW_PARTY_USE_INVEN = auto()
    PMW_USER_BLOCK = auto()
    PMW_ITEM_SORT = auto()
    PMW_HELP = auto()
    PMW_SCOUTER_CHECK_MENU_EQUIPMENT = auto()
    PMW_WAGU_ITEM_BUNCH = auto()
    PMW_WAGU_ITEM_BUNCH2 = auto()

    NUM_PMW = auto()

class EPlace(IntEnum):
    PLACE_NONE = 0
    PLACE_EQUIP = auto()
    PLACE_BAG = auto()
    PLACE_SCOUTER_SLOT = auto()
    PLACE_BAGSLOT = auto()
    PLACE_POPUPMENU = auto()
    PLACE_QUICKSLOT = auto()
    PLACE_SKILL = auto()
    PLACE_BUFF = auto()
    PLACE_NPCSHOP = auto()
    PLACE_TRADECART = auto()
    PLACE_QUESTBAG = auto()
    PLACE_ITEMUPGRADE = auto()
    PLACE_WAREHOUSE = auto()
    PLACE_PRIVATESHOP = auto()  #/< 占쏙옙占싸삼옙占쏙옙
    PLACE_PRIVATESHOP_TRADEBOX = auto()  #/< 占쏙옙占싸삼옙占쏙옙 占쏙옙占쏙옙 (占쏙옙占쏙옙 占쏙옙占쏙옙)
    PLACE_GUILD_WAREHOUSE = auto()
    PLACE_DOJO_UPRAGE = auto()
    PLACE_DOGI = auto()
    PLACE_ITEM_OPTIONRECONSTRUCTION = auto()

    PLACE_SUB_SKILLRQ = auto()
    PLACE_SUB_SKILLNOTLEARN = auto()
    PLACE_SUB_HTB = auto()
    PLACE_SUB_QUICKSLOTITEM = auto()
    PLACE_SUB_QUICKSLOTSKILL = auto()
    PLACE_SUB_TARGETUI = auto()  # 36 in tw
    PLACE_SUB_PARTY_MENU_MEMBER = auto()
    PLACE_SUB_PARTY_MENU_DIVIDE_ZENNY = auto()
    PLACE_SUB_PARTY_MENU_DIVIDE_ITEM = auto()
    PLACE_SUB_PARTY_MENU_SWITCH = auto()
    PLACE_SUB_PARTY_MENU_DUNGEON = auto()
    PLACE_SUB_PARTYMEMBERUI = auto()
    PLACE_SUB_GUILD_DIALOG = auto()
    PLACE_SUB_MAILSYSTEM_ITEM = auto()
    PLACE_SUB_HOIPOIMIXCREATE = auto()

    PLACE_SUB_BIND_SEALING_ITEM = auto()

    # Zenny
    PLACE_ZENNY_FIRST = auto()

    PLACE_SUB_BAG_ZENNY = PLACE_ZENNY_FIRST
    PLACE_SUB_BAG = auto()
    PLACE_SUB_WAREHOUSE_ZENNY = auto()
    PLACE_SUB_GUILD_WAREHOUSE_ZENNY = auto()
    PLACE_SUB_TRADECART_ZENNY = auto()
    PLACE_SUB_MAILSYSTEM_ZENNY = auto()

    PLACE_SUB_AUCTIONHOUSE_MIN_LEVEL = auto()
    PLACE_SUB_AUCTIONHOUSE_MAX_LEVEL = auto()
    PLACE_SUB_AUCTIONHOUSE_PRICE = auto()
    PLACE_SUB_AUCTIONHOUSE_ITEM = auto()

    PLACE_WAGU_ITEM_BUNCH = auto()

    PLACE_CCBD_DIALOG = auto()

    PLACE_GIFTSHOP = auto()

    PLACE_SUB_WAREHOUSE_MENU = auto()  # the private bank popup menu (sort)

    PLACE_ZENNY_LAST = PLACE_CCBD_DIALOG


class ELogInStageState(IntEnum):
    LOGIN_STATE_NONE = auto()
    LOGIN_STATE_LOGO = auto()
    LOGIN_STATE_SERVER_CONNECT = auto()
    LOGIN_STATE_SERVER_CONNECT_FAIL = auto()
    LOGIN_STATE_IDLE = auto()
    LOGIN_STATE_CONTRACT = auto()
    LOGIN_STATE_LOGINREQ = auto()
    LOGIN_STATE_CHAR_SERVER_CONNECT = auto()  # character server connecting
    LOGIN_STATE_CHAR_SERVER_LOGIN = auto()  # character server login
    LOGIN_STATE_EXIT = auto()  # character server login
    LOGIN_STATE_END = auto()

class ECharacterStageState(IntEnum):
    CHAR_STATE_NONE = auto()

    CHAR_STATE_BEGIN = auto()

    CHAR_STATE_SERVER_INFORMAION = auto()  # server information 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙.
    CHAR_STATE_SERVER_ENTER = auto()
    CHAR_STATE_SERVER_IDLE = auto()
    CHAR_STATE_SERVER_CHANGE = auto()
    CHAR_STATE_SERVER_EXIT = auto()  # 14 in tw

    CHAR_STATE_MAKE_ENTER = auto()
    CHAR_STATE_MAKE_IDLE = auto()  # on tw its 15
    CHAR_STATE_MAKE_EXIT = auto()
    CHAR_STATE_MAKE_REQUEST = auto()

    CHAR_STATE_SELECT_INFOMATION = auto()  # Channel Infomation 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙
    CHAR_STATE_SELECT_INFOMATION_FROM_SERVER_LIST = auto()  # ���� ����Ʈ ȭ�鿡�� ä�� ���� ��û��	// 13 on tw
    CHAR_STATE_SELECT_ENTER = auto()  # 21 in tw
    CHAR_STATE_SELECT_IDLE = auto()  # on tw its 19
    CHAR_STATE_SELECT_DEL_CHAR = auto()
    CHAR_STATE_SELECT_RECOVERY_CHAR = auto()
    CHAR_STATE_SELECT_RENAME_REQ = auto()
    CHAR_STATE_SELECT_EXIT = auto()  # on tw its 22

    CHAR_STATE_RETURN_LOGIN = auto()

    CHAR_STATE_GAME_SERVER_WAIT_CHECK_REQ = auto()
    CHAR_STATE_CHARACTER_SELECT_REQ = auto()
    CHAR_STATE_SUCCESS_ENTER_GAME = auto()
    CHAR_STATE_WAITING_GAME_SERVER_RESPONSE = auto()
    CHAR_STATE_FAIL_ENTER = auto()

    CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_ENTER = auto()
    CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_IDLE = auto()
    CHAR_STATE_IMMEDIATLY_RETURN_LOGIN_EXIT = auto()

    CHAR_STATE_READY_ENTER_TUTORIAL = auto()
    CHAR_STATE_WAIT_FOR_TUTORIAL = auto()
    CHAR_STATE_WAIT_CANCEL = auto()

    CHAR_STATE_WAIT_GAME_SERVER_CONNECT = auto()  #in tw its 37
    CHAR_STATE_CANCEL_WAIT_GAME_SERVER_CONNECT = auto()

    CHAR_STATE_END = auto()
    CHAR_MAX_STATE = auto()

class EGameStageState(IntEnum):
    GAME_STATE_NONE = auto()
    GAME_STATE_IDLE = auto()
    GAME_STATE_CHAR_SERVER_CONNECT = auto()
    GAME_STATE_CHAR_SERVER_LOGIN = auto()  # character server login
    GAME_STATE_CHAR_EXIT = auto()  # Clicking terminate connection in the game to go to the character selection screen
    GAME_STATE_END = auto()

@dataclass  # was a struct
class sMsgDboItemInfo:
    self.hSerial: "RwUInt32" = None
    self.ePlace: "EPlace" = None
    self.nPlaceIdx: "RwInt32" = None
    self.nSlotIdx: "RwInt32" = None

@dataclass  # was a struct
class sMsgDboBindEquipToEquipSlotMove:
    self.hSerial: "RwUInt32" = None
    self.bySrcPlace: "RwInt8" = None
    self.bySrcPos: "RwInt8" = None
    self.byDestPos: "RwInt8" = None
    self.bBank: "bool" = None
    self.bGuildBank: "bool" = None
    self.hNPCHandle: "RwUInt32" = None

@dataclass  # was a struct
class sMsgWaguExcuteRes:
    self.byRanking = [None] * 10  # was BYTE[10]
    self.ItemTblidx = [None] * 10  # was TBLIDX[10]
    self.byStackCount = [None] * 10  # was BYTE[10]
    self.bySetCount = [None] * 10  # was BYTE[10]
    self.byReallyExtractCount: "BYTE" = None
    self.isWagu: "RwBool" = None

@dataclass  # was a struct
class sMsgShopBuyCart:
    self.byMerchantTab: "BYTE" = None
    self.byItemPos: "BYTE" = None
    self.byStack: "BYTE" = None

@dataclass  # was a struct
class sMsgChangeItemBattleAttribute:
    self.m_hNPCSerial: "HOBJECT" = None
    self.byItemPlace: "BYTE" = None
    self.byItemPos: "BYTE" = None
    self.byAdditialItemPlace: "BYTE" = None
    self.byAdditialItemPos: "BYTE" = None
    self.byAdditionalAttribute: "BYTE" = None

#
# \brief UNION - 占쏙옙占쏙옙 占쏙옙占쏙옙
@dataclass  # was a struct
class sMsgBoxData:
    union
        sItemInfo: "sMsgDboItemInfo" = None
        sWaguInfo: "sMsgWaguExcuteRes" = None

        sShopBuy: "sMsgShopBuyCart" = None

        sMoveEquipInfo: "sMsgDboBindEquipToEquipSlotMove" = None

        uiTblIdx: "RwUInt32" = None

        uiParam: "RwUInt64" = None

        struct
            hHandle: "SERIAL_HANDLE" = None
            byIndex: "RwUInt8" = None

        struct
            byBuffIndex: "RwUInt8" = None
            byBuffSourceType: "RwUInt8" = None
            buffSourceTblidx: "TBLIDX" = None

        struct
            sTSKey: "sTS_KEY" = None
            uiQuestTitle: "RwUInt32" = None

        struct
            hNpc: "SERIAL_HANDLE" = None
            dwcTblidx: "TBLIDX" = None
        # DST_DWC_ENTER_QUESTION

        struct
            hNpc: "SERIAL_HANDLE" = None
            eventTblidx: "TBLIDX" = None
        # DST_REWARD_SENT_CHARACTER

        pData: "VOID" = None

        ucData = [None] * 256  # was RwUInt8[256]  # Reserved;

    self.pwcText: "WCHAR" = None
    self.hExtendHandle: "SERIAL_HANDLE" = None  #/< The user sets / uses TEXT and SerialHandle simultaneously in Input Box.


@dataclass  # was a struct
class sMINIMAPINFO:
    self.iType: "RwInt32" = None
    self.wcsString: "str" = None

MINIMAPINFO_LIST = list
MINIMAPINFO_ITER = list.iterator


@dataclass  # was a struct
class sQUEST_SEARCH_INFO:
    self.pwstrNPCName: "str" = None
    self.pListQuestTitle: "list" = None

QUEST_SEARCH_LIST = list
QUEST_SEARCH_ITER = list.iterator


class eMIniMapInfoType(IntEnum):
    MMIT_NPC = auto()
    MMIT_MOB = auto()
    MMIT_QUEST = auto()
    MMIT_PARTY = auto()
    MMIT_LANDMARK = auto()
    MMIT_BIND_POS = auto()
    MMIT_NEXTQUEST_POSITION = auto()

    NUM_MMIT = auto()

@dataclass  # was a struct
class sDetailTime:
    self.uiYear: "RwUInt32" = None
    self.byMonth: "RwUInt8" = None
    self.byDay: "RwUInt8" = None
    self.byHour: "RwUInt8" = None
    self.byMinute: "RwUInt8" = None
    self.bySecond: "RwUInt8" = None

    self.strDay: "str" = None  #/< 占쏙옙占쏙옙

    self.byDay_of_Year: "RwUInt8" = None  #/< 占쏙옙 占쏙옙占쏙옙 占쏙옙 占쏙옙째 占쏙옙占싸곤옙

@dataclass  # was a struct
class sWorldPickInfo_for_Cursor:
    self.bWorldPick: "RwBool" = None
    self.pSobObj: "CNtlSob" = None

# #endif
