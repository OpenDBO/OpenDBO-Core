# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCoreDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCoreDefine.h` (1282 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCOREDEFINE_H_  (preprocessor? i barely know her)
_DBO_TSCOREDEFINE_H_ = True

from NtlQuest import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	Classification of the trigger system
#
#////////////////////////////////////////////////////////////////////////

TS_TYPE_QUEST_CS = (0)
TS_TYPE_PC_TRIGGER_CS = (1)
TS_TYPE_OBJECT_TRIGGER_S = (2)
TS_TYPE_INVALID = (0xff)


#////////////////////////////////////////////////////////////////////////
#
#	TS Key
#
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sTS_KEY:
    def Init(self) -> None:
        byTSType = TS_TYPE_INVALID
        tID = NTL_TS_T_ID_INVALID
        tgID = NTL_TS_TG_ID_INVALID
        tcID = NTL_TS_TC_ID_INVALID
        taID = NTL_TS_TA_ID_INVALID

    self.byTSType: "BYTE" = None
    self.tID: "NTL_TS_T_ID" = None
    self.tgID: "NTL_TS_TG_ID" = None
    self.tcID: "NTL_TS_TC_ID" = None
    self.taID: "NTL_TS_TA_ID" = None


#////////////////////////////////////////////////////////////////////////
#
#	Quest mark key
#
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sQuestMark_Key:
    self.byQProgType: "BYTE" = None
    self.tId: "NTL_TS_T_ID" = None
    self.tcId: "NTL_TS_TC_ID" = None
    self.byType: "BYTE" = None
    self.uiUserData1: "int" = None
    self.uiUserData2: "int" = None

    def Init(self) -> None:
        byQProgType = 0
        tId = NTL_TS_T_ID_INVALID
        tcId = NTL_TS_TC_ID_INVALID
        byType = 0xff
        uiUserData1 = 0xffffffff
        uiUserData2 = 0xffffffff

    def __operator__3c__(self, data) -> "bool":
        return _memicmp( self, data, len( sQuestMark_Key ) ) < 0 ? True : False



class eQMI_TARGET_TYPE(IntEnum):
    eQMI_TARGET_TYPE_NPC = auto()
    eQMI_TARGET_TYPE_OBJECT = auto()
    eQMI_TARGET_TYPE_POSITION = auto()

    NUM_eQMI_TARGET_TYPE = auto()


#////////////////////////////////////////////////////////////////////////
#
#	Branch info
#
#////////////////////////////////////////////////////////////////////////

class AnonymousEnum1629(IntEnum):
    eBRANCH_INFO_MAX = 10

@dataclass  # was a struct
class sTS_BRANCH_INFO:
    self.uiBranchText: "int" = None
    self.tcID: "NTL_TS_TC_ID" = None


#////////////////////////////////////////////////////////////////////////
#
#	TS state
#
#////////////////////////////////////////////////////////////////////////

class AnonymousEnum3883(IntEnum):
    # Server, storage, and related conditions
    eTS_PROG_STATE_PROGRESS_FAILED = 0x00000001  # 퀘스트 진행 실패 플래그
    eTS_PROG_STATE_ERROR_BLOCK = 0x00000002  # 퀘스트 에러 처리를 위한 플래그
    eTS_PROG_STATE_ESCORT = 0x00000004  # 호위 상태
    eTS_PROG_STATE_SVR_EVT_WORLD_RANGE = 0x00000008  # 서버이벤트(몹킬...)의 적용 대상이 월드 ( 이 플래그가 켜져 있지 않으면 파티 기준으로 처리됨 )
    eTS_PROG_STATE_WPS_MODE = 0x00000010  # World play script 액션이 동작중
    eTS_PROG_STATE_USER_OUT_FAILED_WPS = 0x00000020  # World play script 동작중 유저가 로그 아웃 한 경우 Failed 처리 되어야 하는 경우를 저장하는 플래그

    # Without regard to server storage
    eTS_PROG_STATE_CLEARED = 0x00010000  # 퀘스트 클리어
    eTS_PROG_STATE_EXIT = 0x00020000  # 종료 상태
    eTS_PROG_STATE_CS_COM_WAIT = 0x00040000  # 서버와 클라이언트 통신 중
    eTS_PROG_STATE_CLIENT_COM_WAIT = 0x00080000  # 클라이언트와 통신 중
    eTS_PROG_STATE_SVR_COM_WAIT = 0x00100000  # 서버와 통신 중
    eTS_PROG_STATE_UI_PROGRESS = 0x00200000  # 퀘스트 진행중인 상태
    eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT = 0x00400000  # 서버와 통신후 클라이언트 대기
    eTS_PROG_STATE_SUCCESS = 0x00800000  # Success
    eTS_PROG_STATE_COMPLETE = 0x01000000  # Complete


#////////////////////////////////////////////////////////////////////////
#
#	Quest types
#
#////////////////////////////////////////////////////////////////////////

class eQUEST_SORT_TYPE(IntEnum):
    eQUEST_SORT_TYPE_BEGIN = 0

    eQUEST_SORT_TYPE_TASK = eQUEST_SORT_TYPE_BEGIN
    eQUEST_SORT_TYPE_SCENARIO = auto()
    eQUEST_SORT_TYPE_TIMEMACHINE = auto()
    eQUEST_SORT_TYPE_CHANGEJOB = auto()
    eQUEST_SORT_TYPE_DRAGONBALL = auto()
    eQUEST_SORT_TYPE_TIMELEAPQUEST = auto()
    eQUEST_SORT_TYPE_SYSTEM = auto()
    eQUEST_SORT_TYPE_EVENT = auto()
    eQUEST_SORT_TYPE_ELITE = auto()

    eQUEST_SORT_TYPE_END = auto()

    eQUEST_SORT_TYPE_INVALID = 0xffffffff


#////////////////////////////////////////////////////////////////////////
#
#	Storage slot memory
#
#////////////////////////////////////////////////////////////////////////

class eSSM_ID(IntEnum):
    eSSM_ID_0 = auto()
    eSSM_ID_1 = auto()
    eSSM_ID_2 = auto()
    eSSM_ID_3 = auto()
    eSSM_ID_4 = auto()
    eSSM_ID_5 = auto()
    eSSM_ID_6 = auto()
    eSSM_ID_7 = auto()
    eSSM_ID_MAX = auto()

    eSSM_ID_INVALID = 0xffffffff


#////////////////////////////////////////////////////////////////////////
#
#	Parameter stack
#
#////////////////////////////////////////////////////////////////////////

class ePS_TYPE(IntEnum):
    ePS_TYPE_AVATAR = auto()
    ePS_TYPE_CLICKED_OBJECT = auto()
    ePS_TYPE_CLICKED_NPC = auto()
    ePS_TYPE_MAX = auto()

    ePS_TYPE_INVALID = 0xffffffff


#////////////////////////////////////////////////////////////////////////
#
#	Group
#
#////////////////////////////////////////////////////////////////////////

# Main group id It is fixed to zero
NTL_TS_MAIN_GROUP_ID = (0)

# Except time limit group id can have values between 1~10
NTL_TS_EXCEPT_TLIMT_GROUP_ID_BEGIN = (1)
NTL_TS_EXCEPT_TLIMT_GROUP_ID_END = (10)

# Except server group id can have values between 11~20
NTL_TS_EXCEPT_SERVER_GROUP_ID_BEGIN = (11)
NTL_TS_EXCEPT_SERVER_GROUP_ID_END = (20)

# Except client group id can have values between 21~30
NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN = (21)
NTL_TS_EXCEPT_CLIENT_GROUP_ID_END = (30)

# Except give up group id can have values 254
NTL_TS_EXCEPT_GIVEUP_ID = (254)


#////////////////////////////////////////////////////////////////////////
#
#	Container
#
#////////////////////////////////////////////////////////////////////////

START_CONTAINER_ID = (0)


class eNARRATION_PROGRESS_STATE(IntEnum):
    eNARRATION_PROGRESS_STATE_START = auto()
    eNARRATION_PROGRESS_STATE_PROGRESS = auto()
    eNARRATION_PROGRESS_STATE_END = auto()
    eNARRATION_PROGRESS_STATE_SINGLE = auto()

    eNARRATION_PROGRESS_STATE_INVALID = 0xffffffff

class eNARRATION_OWNER_TYPE(IntEnum):
    eNARRATION_OWNER_NPC = auto()
    eNARRATION_OWNER_MOB = auto()
    eNARRATION_OWNER_PC = auto()

    eNARRATION_OWNER_INVALID = 0xffffffff

class eNARRATION_OWNER_STATE(IntEnum):
    eNARRATION_OWNER_STATE_1 = auto()
    eNARRATION_OWNER_STATE_2 = auto()
    eNARRATION_OWNER_STATE_3 = auto()
    eNARRATION_OWNER_STATE_4 = auto()

    eNARRATION_OWNER_STATE_INVALID = 0xffffffff

class eNARRATION_DIALOG_DIR_TYPE(IntEnum):
    eNARRATION_DIALOG_DIR_TYPE_NORMAL = auto()
    eNARRATION_DIALOG_DIR_TYPE_BLENDING = auto()
    eNARRATION_DIALOG_DIR_TYPE_LINE = auto()

    eNARRATION_DIALOG_DIR_TYPE_INVALID = 0xffffffff

class eNARRATION_GUI_TYPE(IntEnum):
    eNARRATION_GUI_TYPE_NORMAL = auto()
    eNARRATION_GUI_TYPE_BOMB = auto()

    eNARRATION_GUI_TYPE_INVALID = 0xffffffff

class eUSER_SEL_TYPE(IntEnum):
    eUSER_SEL_TYPE_GENERAL = auto()
    eUSER_SEL_TYPE_NARRATION = auto()

    eUSER_SEL_TYPE_INVALID = auto()

class eUSER_SEL_PROGRESS_STATE(IntEnum):
    eUSER_SEL_PROGRESS_STATE_START = auto()
    eUSER_SEL_PROGRESS_STATE_PROGRESS = auto()
    eUSER_SEL_PROGRESS_STATE_END = auto()
    eUSER_SEL_PROGRESS_STATE_SINGLE = auto()

    eUSER_SEL_PROGRESS_STATE_INVALID = 0xffffffff

class eUSER_SEL_TARGET_TYPE(IntEnum):
    eUSER_SEL_TARGET_TYPE_NPC = auto()
    eUSER_SEL_TARGET_TYPE_OBJECT = auto()

    eUSER_SEL_TARGET_TYPE_INVALID = 0xffffffff

class eBROAD_MSG_TYPE(IntEnum):
    eBROAD_MSG_TYPE_TS = auto()
    eBROAD_MSG_TYPE_EMERGENCY = auto()
    eBROAD_MSG_TYPE_MINI_NARRATION = auto()

class eBROAD_MSG_EXCUTION_TYPE(IntEnum):
    eBROAD_MSG_EXCUTION_TYPE_START = auto()
    eBROAD_MSG_EXCUTION_TYPE_END = auto()
    eBROAD_MSG_EXCUTION_TYPE_TIME = auto()

    eBROAD_MSG_EXCUTION_TYPE_INVALID = 0xff

#
# \brief Mini Narration UI 가 흔들리는 강도
class eBROAD_MSG_UI_DIR_TYPE(IntEnum):
    eBROAD_MSG_UI_DIR_TYPE_NORMAL = auto()  #/< Shake 없음
    eBROAD_MSG_UI_DIR_TYPE_WARNING = auto()  #/< Shake 약
    eBROAD_MSG_UI_DIR_TYPE_DANGER = auto()  #/< Shake 강

#
# \brief Mini Narration UI의 Show/Hide 연출 Type
class eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE(IntEnum):
    eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_NORMAL = auto()  #/< 그냥 나타나기
    eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_FADE = auto()  #/< Fade in/out
    eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_SLIDE = auto()  #/< Slide in/out
    eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_FADE_SLIDE = auto()  #/< Fade/Slide in/out

#
# \brief Mini Narration UI의 말풍선모양 Type
class eBROAD_MSG_UI_BALLOON_SHAPE_TYPE(IntEnum):
    eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_NORMAL = auto()  #/< 일반 말풍선
    eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_STAR = auto()  #/< 외치는 말풍선
    eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_THINK = auto()  #/< 생각하는 말풍선

#
# \brief Mini Narration UI의 Text 연출 Type
class eBROAD_MSG_UI_SPEECH_DIR_TYPE(IntEnum):
    eBROAD_MSG_UI_SPEECH_DIR_TYPE_NORMAL = auto()  #/< 그냥 나타나기
    eBROAD_MSG_UI_SPEECH_DIR_TYPE_BLENDING = auto()  #/< 블렌딩 되면서 나타나기
    eBROAD_MSG_UI_SPEECH_DIR_TYPE_LINE = auto()  #/< 한글자씩 나타나기

#
# \brief Mini Narration UI의 Owner의 Condition(감정, Type에 따라서 일러스트가 바뀐다.)
class eBROAD_MSG_OWNER_CONDITION(IntEnum):
    eBROAD_MSG_OWNER_CONDITION_1 = auto()  #/< %tblidx%_1_m.png
    eBROAD_MSG_OWNER_CONDITION_2 = auto()  #/< %tblidx%_2_m.png
    eBROAD_MSG_OWNER_CONDITION_3 = auto()  #/< %tblidx%_3_m.png
    eBROAD_MSG_OWNER_CONDITION_4 = auto()  #/< %tblidx%_4_m.png

#
# \brief Mini Narration UI에서 읽어들일 Table
class eBROAD_MSG_OWNER_TYPE(IntEnum):
    eBROAD_MSG_OWNER_TYPE_NPC = auto()  #/< Npc Table
    eBROAD_MSG_OWNER_TYPE_MOB = auto()  #/< Mob Table
    eBROAD_MSG_OWNER_TYPE_PC = auto()  #/< PC Table

#
# \brief BroadCast Msg의 Data 구조체
@dataclass  # was a struct
class sBROAD_MSG_DATA:
    self.eUIDirType: "eBROAD_MSG_UI_DIR_TYPE" = None  #/< 전체 연출 Type
    self.eUIShowHideType: "eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE" = None  #/< 등장 연출 Type
    self.eUIBalloonShapeType: "eBROAD_MSG_UI_BALLOON_SHAPE_TYPE" = None  #/< 말풍선 Type
    self.eUISpeechDirType: "eBROAD_MSG_UI_SPEECH_DIR_TYPE" = None  #/< 텍스트 연출 Type

    self.eOwnerCondition: "eBROAD_MSG_OWNER_CONDITION" = None  #/< 일러스트 Type

    self.eOwnerType: "eBROAD_MSG_OWNER_TYPE" = None  #/< NPC/MOB Table
    self.uiOwnerTblIdx: "int" = None  #/< Table Index

    self.wstrSpeech: "NtlWString" = None  #/< Text ( load from table )

    self.fDisplayTime: "float" = None  #/< 방송 창을 보여 주는 시간 (초단위)

vecdef_BroadMsgDataList = list

#////////////////////////////////////////////////////////////////////////
#
#	Event
#
#////////////////////////////////////////////////////////////////////////

# Type of event constructors
class eEVENT_GEN_TYPE(IntEnum):
    eEVENT_GEN_TYPE_CLICK_NPC = auto()
    eEVENT_GEN_TYPE_CLICK_OBJECT = auto()
    eEVENT_GEN_TYPE_COL_OBJECT = auto()
    eEVENT_GEN_TYPE_ITEM_USE = auto()
    eEVENT_GEN_TYPE_ITEM_GET = auto()
    eEVENT_GEN_TYPE_ITEM_EQUIP = auto()
    eEVENT_GEN_TYPE_SCOUT_USE = auto()
    eEVENT_GEN_TYPE_RCV_SVR_EVT = auto()
    eEVENT_GEN_TYPE_SKILL_USE = auto()
    eEVENT_GEN_TYPE_COL_REGION = auto()
    eEVENT_GEN_TYPE_RB = auto()
    eEVENT_GEN_TYPE_CLICK_MOB = auto()
    eEVENT_GEN_TYPE_SKIP_CONT = auto()
    eEVENT_GEN_TYPE_BIND_STONE = auto()
    eEVENT_GEN_TYPE_SEARCH_QUEST = auto()
    eEVENT_GEN_TYPE_ITEM_UPGRADE = auto()
    eEVENT_GEN_TYPE_TELEPORT = auto()
    eEVENT_GEN_TYPE_BUDOKAI = auto()
    eEVENT_GEN_TYPE_SLOTMACHINE = auto()
    eEVENT_GEN_TYPE_HOIPOIMIX = auto()
    eEVENT_GEN_TYPE_PRIVATESHOP = auto()
    eEVENT_GEN_TYPE_FREEBATTLE = auto()
    eEVENT_GEN_TYPE_ITEMIDENTITY = auto()
    eEVENT_GEN_TYPE_USEMAIL = auto()
    eEVENT_GEN_TYPE_PARTY = auto()
    eEVENT_GEN_TYPE_FLINK = auto()
    eEVENT_GEN_TYPE_CLICK_SIDEICON = auto()
    eEVENT_GEN_TYPE_LEVELCHECK = auto()
    eEVENT_GEN_TYPE_QUEST = auto()
    eEVENT_GEN_TYPE_DIALOGOPEN = auto()

    eEVENT_GEN_TYPE_INVALID = 0xffffffff

# 아이템 사용 대상의 종류
class eEVENT_ITEM_TARGET_TYPE(IntEnum):
    eEVENT_ITEM_TARGET_TYPE_MOB = auto()
    eEVENT_ITEM_TARGET_TYPE_NPC = auto()
    eEVENT_ITEM_TARGET_TYPE_AVATAR = auto()
    eEVENT_ITEM_TARGET_TYPE_ALL = auto()

    eEVENT_ITEM_TARGET_TYPE_INVALID = 0xffffffff

# 스카우터 사용 대상의 종류
class eEVENT_SCOUTER_TARGET_TYPE(IntEnum):
    eEVENT_SCOUTER_TARGET_TYPE_MOB = auto()
    eEVENT_SCOUTER_TARGET_TYPE_NPC = auto()
    eEVENT_SCOUTER_TARGET_TYPE_AVATAR = auto()
    eEVENT_SCOUTER_TARGET_TYPE_ALL = auto()

    eEVENT_SCOUTER_TARGET_TYPE_INVALID = 0xffffffff

# 스킬 타입
class eEVENT_SKILL_TYPE(IntEnum):
    eEVENT_SKILL_TYPE_DASH = auto()
    eEVENT_SKILL_TYPE_GUARD = auto()
    eEVENT_SKILL_TYPE_CHARGING = auto()
    eEVENT_SKILL_TYPE_AIR_JUMP = auto()  # tw: raised when the air jump (take off) starts
    eEVENT_SKILL_TYPE_AIR_DASH = auto()  # tw: air dash
    eEVENT_SKILL_TYPE_AIR_ACCEL = auto()  # tw: air accel (fast flight)
    eEVENT_SKILL_TYPE_SKILLIDX = auto()
    eEVENT_SKILL_TYPE_INVALID = auto()

# 스킬 사용 대상의 종류
class eEVENT_SKILL_TARGET_TYPE(IntEnum):
    eEVENT_SKILL_TARGET_TYPE_MOB = auto()
    eEVENT_SKILL_TARGET_TYPE_NPC = auto()
    eEVENT_SKILL_TARGET_TYPE_ALL = auto()

    eEVENT_SKILL_TARGET_TYPE_INVALID = 0xffffffff

class eEVENT_SKILL_RP(IntEnum):
    eEVENT_SKILL_RP_KNOCKDOWN = auto()
    eEVENT_SKILL_RP_POWER = auto()
    eEVENT_SKILL_RP_EP_MINUS = auto()
    eEVENT_SKILL_RP_KEEP_TIME_PLUS = auto()
    eEVENT_SKILL_RP_CASTING_TIME_MINUS = auto()
    eEVENT_SKILL_RP_COOL_TIME_NINUS = auto()
    eEVENT_SKILL_RP_GUARD_CRASH = auto()

    eEVENT_SKILL_RP_INVALID = 0xffffffff

class eEVENT_COL_RGN_TYPE(IntEnum):
    eEVENT_COL_RGN_TYPE_RADIUS = auto()
    eEVENT_COL_RGN_TYPE_RECTANGLE = auto()

    eEVENT_COL_RGN_TYPE_INVALID = 0xffffffff

class eCOL_RESULT_TYPE(IntEnum):
    # 비충돌시
    eCOL_RESULT_TYPE_NOT_COLLISION = 0x00000000  # 충돌이 발생하지 않음

    # 충돌시
    eCOL_RESULT_TYPE_ENTER = 0x00000001  # 충돌 영역 안으로 들어옴
    eCOL_RESULT_TYPE_LEAVE = 0x00000002  # 충돌 영역 밖으로 나감
    eCOL_RESULT_TYPE_THROUGH = 0x00000004  # 충돌 영역을 통과함

class eRB_COND_FLAG(IntEnum):
    eRB_COND_FLAG_INVALID = 0x00000000

    eRB_COND_FLAG_PRIVATE_ENTER = 0x00000001  # 개인전 참여
    eRB_COND_FLAG_PARTY_ENTER = 0x00000002  # 파티전 참여
    eRB_COND_FLAG_PRIVATE_WIN = 0x00000004  # 개인전 승리
    eRB_COND_FLAG_PARTY_WIN = 0x00000008  # 파티전 승리

#////////////////////////////////////////////////////////////////////////
#
#	Condition
#
#////////////////////////////////////////////////////////////////////////

# SSM 동작 방식
class eSSM_OP_TYPE(IntEnum):
    eSSM_OP_TYPE_EQUAL = auto()
    eSSM_OP_TYPE_NOT_EQUAL = auto()
    eSSM_OP_TYPE_LESS = auto()
    eSSM_OP_TYPE_LESS_EQUAL = auto()
    eSSM_OP_TYPE_MORE = auto()
    eSSM_OP_TYPE_MORE_EQUAL = auto()
    eSSM_OP_TYPE_MAX = auto()

    eSSM_OP_TYPE_INVALID = 0xffffffff

# PS 동작 방식
class ePS_OP_TYPE(IntEnum):
    ePS_OP_TYPE_EMPTY = auto()
    ePS_OP_TYPE_POP = auto()
    ePS_OP_TYPE_MAX = auto()

    ePS_OP_TYPE_INVALID = 0xffffffff

# Quest item
class eQUEST_ITEM_CHECK_TYPE(IntEnum):
    eQUEST_ITEM_CHECK_TYPE_EQUAL = auto()
    eQUEST_ITEM_CHECK_TYPE_MORE = auto()
    eQUEST_ITEM_CHECK_TYPE_LESS = auto()

    eQUEST_ITEM_CHECK_TYPE_INVALID = 0xffffffff

# Budokai
class eTS_BUDOKAI_MODE(IntEnum):
    eTS_BUDOKAI_MODE_ADULT = auto()
    eTS_BUDOKAI_MODE_CHILD = auto()
    eTS_BUDOKAI_MODE_ALL = auto()

class eTS_BUDOKAI_STATE(IntEnum):
    eTS_BUDOKAI_STATE_OPEN = auto()
    eTS_BUDOKAI_STATE_CLOSE = auto()

#////////////////////////////////////////////////////////////////////////
#
#	Action
#
#////////////////////////////////////////////////////////////////////////

# 퀘스트 아이템
class eQITEM_TYPE(IntEnum):
    eQITEM_TYPE_CREATE = auto()
    eQITEM_TYPE_DELETE = auto()

# 일반 아이템
class eTSITEM_TYPE(IntEnum):
    eTSITEM_TYPE_CREATE = auto()
    eTSITEM_TYPE_DELETE = auto()

class eTSITEM_SLOT_TYPE(IntEnum):
    eTSITEM_SLOT_TYPE_EQUIP = auto()
    eTSITEM_SLOT_TYPE_BAG = auto()
    eTSITEM_SLOT_TYPE_PARTS = auto()

# Exceptions timer type
class eEXCEPT_TIMER_SORT(IntEnum):
    eEXCEPT_TIMER_SORT_LIMIT_TIMER = auto()
    eEXCEPT_TIMER_SORT_SERVER_TIMER = auto()
    eEXCEPT_TIMER_SORT_CLIENT_TIMER = auto()

# Server event start / end
class eSTOC_EVT_TYPE(IntEnum):
    eSTOC_EVT_TYPE_START = auto()
    eSTOC_EVT_TYPE_END = auto()

# Type of server events
class eSTOC_EVT_DATA_TYPE(IntEnum):
    eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT = auto()
    eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT = auto()
    eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM = auto()
    eSTOC_EVT_DATA_TYPE_OBJECT_ITEM = auto()
    eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT = auto()
    eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT = auto()
    eSTOC_EVT_DATA_TYPE_VISIT = auto()
    eSTOC_EVT_DATA_TYPE_NPCHUNT = auto()

    eSTOC_EVT_DATA_TYPE_MAX = auto()
    eSTOC_EVT_DATA_TYPE_INVALID = 0xffffffff


# 몹 죽이기
@dataclass  # was a struct
class sSTOC_EVT_DATA_MOB_KILL_CNT:
    self.uiMobIdx: "int" = None
    self.nMobCnt: "int" = None
    self.nCurMobCnt: "int" = None

# 몹 아이템 루팅 하기
@dataclass  # was a struct
class sSTOC_EVT_DATA_MOB_KILL_ITEM_CNT:
    self.uiMobLIIdx: "int" = None
    self.nMobLICnt: "int" = None
    self.nCurMobLICnt: "int" = None

# 아이템 배달하기
@dataclass  # was a struct
class sSTOC_EVT_DATA_DELIVERY_ITEM:
    self.uiItemIdx: "int" = None
    self.nItemCnt: "int" = None
    self.nCurItemCnt: "int" = None

# 오브젝트 아이템
@dataclass  # was a struct
class sSTOC_EVT_DATA_OBJECT_ITEM:
    self.uiItemIdx: "int" = None
    self.nItemCnt: "int" = None
    self.nCurItemCnt: "int" = None

# public Mob item routing - Mob common drop events
@dataclass  # was a struct
class sSTOC_EVT_DATA_PUBLIC_MOB_ITEM_CNT:
    self.uiItemIdx: "int" = None
    self.uiRequireItemIdx: "int" = None
    self.fDropRate: "float" = None  # drop rate : 0.0 ~ 1.0
    self.nItemCnt: "int" = None
    self.nCurItemCnt: "int" = None

# Custom event count (increased)
@dataclass  # was a struct
class sSTOC_EVT_DATA_CUSTOM_EVT_CNT:
    self.uiQTextTblIdx: "int" = None  # 퀘스트 텍스트 테이블 인덱스
    self.uiCustomEvtID: "int" = None  # 사용
    self.nMaxCnt: "int" = None  # 최대 카운터
    self.nCurCnt: "int" = None  # 최소 카운터

# Server events, such as visiting the NPC ...
@dataclass  # was a struct
class sSTOC_EVT_DATA_VISIT_EVT:
    self.bCompleted: "bool" = None
    self.byObjType: "char" = None  # eOBJTYPE : [ OBJTYPE_NPC | OBJTYPE_TOBJECT ] 만 사용 한다.
    self.uiWorldTblIdx: "int" = None
    self.uiObjTblIdx: "int" = None
    self.uiIndicatorQText: "int" = None
    self.uiDialogText: "int" = None
    self.uiItemTblIdx: "int" = None  # 생성할 퀘스트 아이템 tblidx [10/15/2008 niam]

class uSTOC_EVT_DATA:
    class AnonymousEnum7168(IntEnum):
        MAX_MOB_KILL = 3
        MAX_MOB_KILL_ITEM = 3
        MAX_DELIVERY_ITEM = 3
        MAX_OBJECT_ITEM = 3
        MAX_PUBLIC_MOB_ITEM = 1
        MAX_CUSTOM_EVT_CNT = 1
        MAX_VISIT_EVT = 3

    self.sMobKillCnt = [None] * MAX_MOB_KILL  # was sSTOC_EVT_DATA_MOB_KILL_CNT[MAX_MOB_KILL]
    self.sMobKillItemCnt = [None] * MAX_MOB_KILL_ITEM  # was sSTOC_EVT_DATA_MOB_KILL_ITEM_CNT[MAX_MOB_KILL_ITEM]
    self.sDeliveryItemCnt = [None] * MAX_DELIVERY_ITEM  # was sSTOC_EVT_DATA_DELIVERY_ITEM[MAX_DELIVERY_ITEM]
    self.sObjectItemCnt = [None] * MAX_OBJECT_ITEM  # was sSTOC_EVT_DATA_OBJECT_ITEM[MAX_OBJECT_ITEM]
    self.sPublicMobItemCnt = [None] * MAX_PUBLIC_MOB_ITEM  # was sSTOC_EVT_DATA_PUBLIC_MOB_ITEM_CNT[MAX_PUBLIC_MOB_ITEM]
    self.sCustomEvtCnt = [None] * MAX_CUSTOM_EVT_CNT  # was sSTOC_EVT_DATA_CUSTOM_EVT_CNT[MAX_CUSTOM_EVT_CNT]
    self.sVisitEvt = [None] * MAX_VISIT_EVT  # was sSTOC_EVT_DATA_VISIT_EVT[MAX_VISIT_EVT]

# 서버 이벤트 검사 조건의 종류
class eSTOC_EVT_COND_DATA_TYPE(IntEnum):
    eSTOC_EVT_COND_DATA_TYPE_AUTO_EQUIP_ITEM = auto()
    eSTOC_EVT_COND_DATA_TYPE_EQUIP_ITEM = auto()
    eSTOC_EVT_COND_DATA_TYPE_HAVE_ITEM = auto()
    eSTOC_EVT_COND_DATA_TYPE_HAVE_QITEM = auto()

    eSTOC_EVT_COND_DATA_TYPE_MAX = auto()
    eSTOC_EVT_COND_DATA_TYPE_INVALID = 0xffffffff

@dataclass  # was a struct
class sSTOC_EVT_COND_DATA_AUTO_EQUIP_ITEM:
    self.uiItemTblIdx: "int" = None

@dataclass  # was a struct
class sSTOC_EVT_COND_DATA_EQUIP_ITEM:
    self.uiItemTblIdx: "int" = None

@dataclass  # was a struct
class sSTOC_EVT_COND_DATA_HAVE_ITEM:
    self.uiItemTblIdx: "int" = None

@dataclass  # was a struct
class sSTOC_EVT_COND_DATA_HAVE_QITEM:
    self.uiQItemTblIdx: "int" = None
    self.nQITemCnt: "int" = None

class uSTOC_EVT_COND_DATA:
    class AnonymousEnum8541(IntEnum):
        MAX_AUTO_EQUIP_ITEM = 1
        MAX_EQUIP_ITEM = 1
        MAX_HAVE_ITEM = 1
        MAX_HAVE_QITEM = 1

    self.sAutoEquipItem = [None] * MAX_AUTO_EQUIP_ITEM  # was sSTOC_EVT_COND_DATA_AUTO_EQUIP_ITEM[MAX_AUTO_EQUIP_ITEM]
    self.sEquipItem = [None] * MAX_EQUIP_ITEM  # was sSTOC_EVT_COND_DATA_EQUIP_ITEM[MAX_EQUIP_ITEM]
    self.sHaveItem = [None] * MAX_HAVE_ITEM  # was sSTOC_EVT_COND_DATA_HAVE_ITEM[MAX_HAVE_ITEM]
    self.sHaveQItem = [None] * MAX_HAVE_QITEM  # was sSTOC_EVT_COND_DATA_HAVE_QITEM[MAX_HAVE_QITEM]

# 서버 이벤트 검사 보조 조건의 종류
class eSTOC_EVT_SUB_COND_DATA_FLAG(IntEnum):
    eSTOC_EVT_SUB_COND_DATA_FLAG_INVALID = 0x00000000

    eSTOC_EVT_SUB_COND_DATA_FLAG_LEVEL_DIFF_LESS = 0x00000001

@dataclass  # was a struct
class sSTOC_EVT_SUB_COND_DATA_LEVEL_DIFF_LESS:
    self.nLevelDiff: "int" = None

@dataclass  # was a struct
class sSTOC_EVT_SUB_COND_DATA:
    self.sLevelDiffLess: "sSTOC_EVT_SUB_COND_DATA_LEVEL_DIFF_LESS" = None

# NPC 대화 타입
class eNPCCONV_TYPE(IntEnum):
    eNPCCONV_TYPE_DIALOGBOX = auto()
    eNPCCONV_TYPE_TOOLTIP = auto()

    eNPCCONV_TYPE_INVALID = 0xffffffff

# Object 대화 타입
class eOBJCONV_TYPE(IntEnum):
    eOBJCONV_TYPE_DIALOGBOX = auto()
    eOBJCONV_TYPE_TOOLTIP = auto()

    eOBJCONV_TYPE_INVALID = 0xffffffff

# Grade type
class eGRADE_TYPE(IntEnum):
    eGRADE_TYPE_VERY_EASY = auto()
    eGRADE_TYPE_EASY = auto()
    eGRADE_TYPE_NORMAL = auto()
    eGRADE_TYPE_HARD = auto()
    eGRADE_TYPE_VERY_HARD = auto()
    eGRADE_TYPE_IMPOSSIBLE = auto()

    eGRADE_TYPE_INVALID = 0xffffffff

# 신 연출 타입
class eCINE_TYPE(IntEnum):
    eCINE_TYPE_NARRATION = auto()
    eCINE_TYPE_INVALID = 0xffffffff

# 트리거 실행 타입
class eEXC_TRIG_TYPE(IntEnum):
    eEXC_TRIG_TYPE_QUEST = auto()
    eEXC_TRIG_TYPE_OBJECT = auto()
    eEXC_TRIG_TYPE_NPC = auto()
    eEXC_TRIG_TYPE_WORLD = auto()

# 포탈 타입
class ePORTAL_TYPE(IntEnum):
    ePORTAL_TYPE_TELEPORT = auto()
    ePORTAL_TYPE_GATEWAY = auto()

# 윈도우 타입
class eWINDOW_TYPE(IntEnum):
    eWINDOW_TYPE_TUTORIALHINT = auto()
    eWINDOW_TYPE_HELP = auto()
    eWINDOW_TYPE_INVENTORY = auto()
    eWINDOW_TYPE_SKILL = auto()
    eWINDOW_TYPE_CHARINFO = auto()

    eWINDOW_TYPE_INVALID = auto()

# 보상의 최대 가능 개수
MAX_DEFAULT_REWARD = (4)
MAX_SELECTION_REWARD = (4)

class eREWARD_CONTAINER_TYPE(IntEnum):
    eREWARD_CONTAINER_TYPE_QUEST = auto()
    eREWARD_CONTAINER_TYPE_TMQ = auto()

# 보상 종류

class eREWARD_TYPE(IntEnum):
    eREWARD_TYPE_NORMAL_ITEM = auto()
    eREWARD_TYPE_QUEST_ITEM = auto()
    eREWARD_TYPE_EXP = auto()
    eREWARD_TYPE_SKILL = auto()
    eREWARD_TYPE_ZENY = auto()
    eREWARD_TYPE_CHANGE_CLASS = auto()
    eREWARD_TYPE_BUFF = auto()
    eREWARD_TYPE_PROBABILITY = auto()
    eREWARD_TYPE_REPUTATION = auto()
    eREWARD_TYPE_CHANGE_ADULT = auto()
    eREWARD_TYPE_GET_CONVERT_CLASS_RIGHT = auto()
    eREWARD_TYPE_USE_SELECT_REWARD_TABLE = auto()

    eREWARD_TYPE_INVALID = 0xffffffff


# TS Type for the condition
class eTSSTATE_TYPE(IntEnum):
    eTSSTATE_TYPE_ADD = auto()
    eTSSTATE_TYPE_REMOVE = auto()

# TS 방송 타입
class eTSTELECAST_TYPE(IntEnum):
    eTSTELECAST_TYPE_TIME = auto()
    eTSTELECAST_TYPE_BEGIN = auto()
    eTSTELECAST_TYPE_END = auto()

    eTSTELECAST_TYPE_INVALID = 0xff

# 파티 인스턴스 던젼
class ePARTY_DUNGEON_TYPE(IntEnum):
    ePARTY_DUNGEON_TYPE_ENTER = auto()
    ePARTY_DUNGEON_TYPE_LEAVE = auto()
    ePARTY_DUNGEON_TYPE_INVALID = auto()

# Time Leap Quest 던젼
class eTLQ_DUNGEON_TYPE(IntEnum):
    eTLQ_DUNGEON_TYPE_ENTER = auto()
    eTLQ_DUNGEON_TYPE_LEAVE = auto()
    eTLQ_DUNGEON_TYPE_INVALID = auto()

# Dojo 던젼
class eDOJO_DUNGEON_TYPE(IntEnum):
    eDOJO_DUNGEON_TYPE_ENTER = auto()
    eDOJO_DUNGEON_TYPE_LEAVE = auto()
    eDOJO_DUNGEON_TYPE_INVALID = auto()

# 트리거 오브젝트 친밀도 타입
class eTOBJ_FRIENDLY(IntEnum):
    eTOBJ_FRIENDLY_PC = auto()
    eTOBJ_FRIENDLY_NPC = auto()
    eTOBJ_FRIENDLY_MOB = auto()

    eTOBJ_FRIENDLY_MAX = auto()

class eTOBJ_FRIENDLY_FLAG(IntEnum):
    eTOBJ_FRIENDLY_FLAG_PC = 1 << eTOBJ_FRIENDLY_PC
    eTOBJ_FRIENDLY_FLAG_NPC = 1 << eTOBJ_FRIENDLY_NPC
    eTOBJ_FRIENDLY_FLAG_MOB = 1 << eTOBJ_FRIENDLY_MOB

class eREG_C_TIMING(IntEnum):
    eREG_C_TIMING_MOB_CLICK = auto()
    eREG_C_TIMING_NPC_CLICK = auto()
    eREG_C_TIMING_OBJ_CLICK = auto()
    eREG_C_TIMING_ENTER_RGN = auto()
    eREG_C_TIMING_GET_QITEM = auto()
    eREG_C_TIMING_QLISTWND_QTITLE_CLICK = auto()
    eREG_C_TIMING_ACCEPT_QUEST = auto()
    eREG_C_TIMING_SUCCESS_QUEST = auto()
    eREG_C_TIMING_PRE_REWARD = auto()
    eREG_C_TIMING_POST_REWARD = auto()

    eREG_C_TIMING_MAX = auto()

class eREG_C_TIMING_FLAG(IntEnum):
    eREG_C_TIMING_MOB_CLICK_FLAG = 1 << eREG_C_TIMING_MOB_CLICK
    eREG_C_TIMING_NPC_CLICK_FLAG = 1 << eREG_C_TIMING_NPC_CLICK
    eREG_C_TIMING_OBJ_CLICK_FLAG = 1 << eREG_C_TIMING_OBJ_CLICK
    eREG_C_TIMING_ENTER_RGN_FLAG = 1 << eREG_C_TIMING_ENTER_RGN
    eREG_C_TIMING_GET_QITEM_FLAG = 1 << eREG_C_TIMING_GET_QITEM
    eREG_C_TIMING_QLISTWND_QTITLE_CLICK_FLAG = 1 << eREG_C_TIMING_QLISTWND_QTITLE_CLICK
    eREG_C_TIMING_ACCEPT_QUEST_FLAG = 1 << eREG_C_TIMING_ACCEPT_QUEST
    eREG_C_TIMING_SUCCESS_QUEST_FLAG = 1 << eREG_C_TIMING_SUCCESS_QUEST
    eREG_C_TIMING_PRE_REWARD_FLAG = 1 << eREG_C_TIMING_PRE_REWARD
    eREG_C_TIMING_POST_REWARD_FLAG = 1 << eREG_C_TIMING_POST_REWARD

@dataclass  # was a struct
class sREG_C_TIMING_DATA_MOB_CLICK:
    self.uiMobGroupIdx: "int" = None

@dataclass  # was a struct
class sREG_C_TIMING_DATA_NPC_CLICK:
    self.uiNpcIdx: "int" = None

@dataclass  # was a struct
class sREG_C_TIMING_DATA_OBJ_CLICK:
    self.uiWorldIdx: "int" = None
    self.uiObjIdx: "int" = None

@dataclass  # was a struct
class sREG_C_TIMING_DATA_ENTER_RGN:
    self.uiWorldIdx: "int" = None
    float fMinX, fMinZ
    float fMaxX, fMaxZ

@dataclass  # was a struct
class sREG_C_TIMING_DATA_GET_QITEM:
    self.uiQItemIdx: "int" = None

class eREG_C_TIMING_EXCUTE_TYPE(IntEnum):
    eREG_C_TIMING_EXCUTE_TYPE_MINI_NARRATION = auto()

    eREG_C_TIMING_EXCUTE_TYPE_INVALID = 0xff

@dataclass  # was a struct
class sREG_C_TIMING_EXCUTE_DATA_MINI_NARRATION:
    self.uiTblIdx: "int" = None

class uREG_C_TIMING_EXCUTE_DATA:
    self.sMiniNarration: "sREG_C_TIMING_EXCUTE_DATA_MINI_NARRATION" = None

#////////////////////////////////////////////////////////////////////////
#
#	기타
#
#////////////////////////////////////////////////////////////////////////

# GUI 와 통신 하는 과정에서 필요한 타입
class eQUEST_PROGRESS_TYPE(IntEnum):
    eQUEST_PROGRESS_TYPE_NEW = auto()
    eQUEST_PROGRESS_TYPE_PROGRESS = auto()
    eQUEST_PROGRESS_TYPE_REWARD = auto()

# GUI 와 통신 하는 과정에서 필요한 구조체
@dataclass  # was a struct
class sQUEST_INFO:
    self.sKey: "sTS_KEY" = None
    self.bVisitOP: "bool" = None  # Visit에서만 사용됨
    self.uiVisitTitle: "int" = None  # Visit에서만 사용됨
    self.uiVisitDiag: "int" = None  # Visit에서만 사용됨
    self.eProgType: "eQUEST_PROGRESS_TYPE" = None
    self.dwQuestTitle: "DWORD" = None
    self.dwQuestStartDialog: "DWORD" = None
    self.uiNPCTblIdx: "int" = None  # Quest search에서만 사용됨
    float fXPos, fZPos  # Quest search에서만 사용됨

vecdef_QUEST_INFO_LIST = list

@dataclass  # was a struct
class SGET_QUEST_INFO:
    self.dwType: "DWORD" = None
    self.QuestInfoList: "vecdef_QUEST_INFO_LIST" = None

@dataclass  # was a struct
class SSkillUseTargetInfo:
    self.uiClassID: "int" = None
    self.tblIdx: "TBLIDX" = None

vecdef_SkillTargetList = list

@dataclass  # was a struct
class SSkillUseInfo:
    self.eSkillType: "eEVENT_SKILL_TYPE" = None
    self.byRpBonusType: "char" = None
    self.defSkillTargetList: "vecdef_SkillTargetList" = None

@dataclass  # was a struct
class SItemUseTargetInfo:
    self.uiClassID: "int" = None
    self.tblIdx: "TBLIDX" = None

vecdef_ItemTargetList = list

@dataclass  # was a struct
class SScouterUseTargetInfo:
    self.uiClassID: "int" = None
    self.tblIdx: "TBLIDX" = None

    def Clear(self) -> None:
        uiClassID = 0xffffffff
        tblIdx = 0xffffffff

@dataclass  # was a struct
class SMobTargetInfo:
    self.hTarget: "int" = None

    def Clear(self) -> None:
        hTarget = 0xffffffff

@dataclass  # was a struct
class sCOL_RGN_DATA:
    class eWORLD_CHANGE_TYPE(IntEnum):
        eWORLD_CHANGE_TYPE_ENTER = auto()
        eWORLD_CHANGE_TYPE_LEAVE = auto()
        eWORLD_CHANGE_TYPE_NO = auto()

    self.eWorldChangeType: "eWORLD_CHANGE_TYPE" = None
    self.uiWorldIdx: "int" = None
    float fBeginX, fBeginZ
    float fEndX, fEndZ

    def Clear(self) -> None:
        eWorldChangeType = eWORLD_CHANGE_TYPE_NO
        uiWorldIdx = 0xffffffff
        fBeginX = 3.402823466e+38
        fBeginZ = 3.402823466e+38
        fEndX = 3.402823466e+38
        fEndZ = 3.402823466e+38

@dataclass  # was a struct
class SRB_DATA:
    self.eRBCondFlag: "eRB_COND_FLAG" = None

    def Clear(self) -> None:
        eRBCondFlag = eRB_COND_FLAG_INVALID


#////////////////////////////////////////////////////////////////////////
#
#	Entity id
#
#////////////////////////////////////////////////////////////////////////

# 이벤트 컴포넌트의 아이디
DBO_EVENT_TYPE_ID_CLICK_NPC = (NTL_TSENTITY_TYPE_EVENT_NEXT+0)
DBO_EVENT_TYPE_ID_CLICK_OBJECT = (NTL_TSENTITY_TYPE_EVENT_NEXT+1)
DBO_EVENT_TYPE_ID_COL_OBJECT = (NTL_TSENTITY_TYPE_EVENT_NEXT+2)
DBO_EVENT_TYPE_ID_ITEM_USE = (NTL_TSENTITY_TYPE_EVENT_NEXT+3)
DBO_EVENT_TYPE_ID_ITEM_GET = (NTL_TSENTITY_TYPE_EVENT_NEXT+4)
DBO_EVENT_TYPE_ID_ITEM_EQUIP = (NTL_TSENTITY_TYPE_EVENT_NEXT+5)
DBO_EVENT_TYPE_ID_SCOUT_USE = (NTL_TSENTITY_TYPE_EVENT_NEXT+6)
DBO_EVENT_TYPE_ID_RCV_SVR_EVT = (NTL_TSENTITY_TYPE_EVENT_NEXT+7)
DBO_EVENT_TYPE_ID_SKILL_USE = (NTL_TSENTITY_TYPE_EVENT_NEXT+8)
DBO_EVENT_TYPE_ID_COL_RGN = (NTL_TSENTITY_TYPE_EVENT_NEXT+9)
DBO_EVENT_TYPE_ID_RB = (NTL_TSENTITY_TYPE_EVENT_NEXT+10)
DBO_EVENT_TYPE_ID_CLICK_MOB = (NTL_TSENTITY_TYPE_EVENT_NEXT+11)
DBO_EVENT_TYPE_ID_BIND_STONE = (NTL_TSENTITY_TYPE_EVENT_NEXT+12)
DBO_EVENT_TYPE_ID_SEARCH_QUEST = (NTL_TSENTITY_TYPE_EVENT_NEXT+13)
DBO_EVENT_TYPE_ID_ITEM_UPGRADE = (NTL_TSENTITY_TYPE_EVENT_NEXT+14)
DBO_EVENT_TYPE_ID_TELEPORT = (NTL_TSENTITY_TYPE_EVENT_NEXT+15)
DBO_EVENT_TYPE_ID_BUDOKAI = (NTL_TSENTITY_TYPE_EVENT_NEXT+16)
DBO_EVENT_TYPE_ID_SLOTMACHINE = (NTL_TSENTITY_TYPE_EVENT_NEXT+17)
DBO_EVENT_TYPE_ID_HOIPOIMIX = (NTL_TSENTITY_TYPE_EVENT_NEXT+18)
DBO_EVENT_TYPE_ID_PRIVATESHOP = (NTL_TSENTITY_TYPE_EVENT_NEXT+19)
DBO_EVENT_TYPE_ID_FREEBATTLE = (NTL_TSENTITY_TYPE_EVENT_NEXT+20)
DBO_EVENT_TYPE_ID_ITEMIDENTITY = (NTL_TSENTITY_TYPE_EVENT_NEXT+21)
DBO_EVENT_TYPE_ID_USERMAIL = (NTL_TSENTITY_TYPE_EVENT_NEXT+22)
DBO_EVENT_TYPE_ID_PARTY = (NTL_TSENTITY_TYPE_EVENT_NEXT+23)

#new
DBO_EVENT_TYPE_ID_FLINK = (NTL_TSENTITY_TYPE_EVENT_NEXT+25)
DBO_EVENT_TYPE_ID_CLICK_SIDEICON = (NTL_TSENTITY_TYPE_EVENT_NEXT+26)
DBO_EVENT_TYPE_ID_DIALOGOPEN = (NTL_TSENTITY_TYPE_EVENT_NEXT+27)
DBO_EVENT_TYPE_ID_QUEST = (NTL_TSENTITY_TYPE_EVENT_NEXT+28)
DBO_EVENT_TYPE_ID_LEVELCHECK = (NTL_TSENTITY_TYPE_EVENT_NEXT+29)


# 조건 컴포넌트의 아이디
DBO_COND_TYPE_ID_CHECK_LVL = (NTL_TSENTITY_TYPE_COND_NEXT+0)
DBO_COND_TYPE_ID_CHECK_PCCLS = (NTL_TSENTITY_TYPE_COND_NEXT+1)
DBO_COND_TYPE_ID_CHECK_PCRACE = (NTL_TSENTITY_TYPE_COND_NEXT+2)
DBO_COND_TYPE_ID_CHECK_QITEM = (NTL_TSENTITY_TYPE_COND_NEXT+3)
DBO_COND_TYPE_ID_CHECK_CLRQST = (NTL_TSENTITY_TYPE_COND_NEXT+4)
DBO_COND_TYPE_ID_CHECK_STOCEVT = (NTL_TSENTITY_TYPE_COND_NEXT+5)
DBO_COND_TYPE_ID_CHECK_ITEM = (NTL_TSENTITY_TYPE_COND_NEXT+6)
DBO_COND_TYPE_ID_CHECK_WITEM = (NTL_TSENTITY_TYPE_COND_NEXT+7)
DBO_COND_TYPE_ID_CHECK_SSM = (NTL_TSENTITY_TYPE_COND_NEXT+8)
DBO_COND_TYPE_ID_CHECK_OBJITEM = (NTL_TSENTITY_TYPE_COND_NEXT+9)
DBO_COND_TYPE_ID_CHECK_IN_NPC = (NTL_TSENTITY_TYPE_COND_NEXT+10)
DBO_COND_TYPE_ID_CHECK_OBJ_STATE = (NTL_TSENTITY_TYPE_COND_NEXT+11)
DBO_COND_TYPE_ID_CHECK_IN_WORLD = (NTL_TSENTITY_TYPE_COND_NEXT+12)
DBO_COND_TYPE_ID_CHECK_OPERATEOBJECT = (NTL_TSENTITY_TYPE_COND_NEXT+13)
DBO_COND_TYPE_ID_CHECK_HASCOUPON = (NTL_TSENTITY_TYPE_COND_NEXT+14)
DBO_COND_TYPE_ID_CHECK_NPCDEAD = (NTL_TSENTITY_TYPE_COND_NEXT+15)
DBO_COND_TYPE_ID_CHECK_DIST_WITH_NPC = (NTL_TSENTITY_TYPE_COND_NEXT+16)
DBO_COND_TYPE_ID_CHECK_STOC_DELIVERTY = (NTL_TSENTITY_TYPE_COND_NEXT+17)
DBO_COND_TYPE_ID_CHECK_ATTACH_OBJ = (NTL_TSENTITY_TYPE_COND_NEXT+18)
DBO_COND_TYPE_ID_CHECK_PROG_QUEST = (NTL_TSENTITY_TYPE_COND_NEXT+19)
DBO_COND_TYPE_ID_CHECK_REPUTATION = (NTL_TSENTITY_TYPE_COND_NEXT+20)
DBO_COND_TYPE_ID_CHECK_BUDOKAI_STATE = (NTL_TSENTITY_TYPE_COND_NEXT+21)
DBO_COND_TYPE_ID_CHECK_CUSTOMEVENT = (NTL_TSENTITY_TYPE_COND_NEXT+22)
DBO_COND_TYPE_ID_CHECK_AVATARDEAD = (NTL_TSENTITY_TYPE_COND_NEXT+23)
DBO_COND_TYPE_ID_CHECK_OUTRGN = (NTL_TSENTITY_TYPE_COND_NEXT+24)
DBO_COND_TYPE_ID_LEVEL_CHECK = (NTL_TSENTITY_TYPE_COND_NEXT+25)


# 액션 컴포넌트의 아이디
DBO_ACT_TYPE_ID_ACT_ITEM = (NTL_TSENTITY_TYPE_ACT_NEXT+0)
DBO_ACT_TYPE_ID_ACT_STOCEVT = (NTL_TSENTITY_TYPE_ACT_NEXT+1)
DBO_ACT_TYPE_ID_ACT_QITEM = (NTL_TSENTITY_TYPE_ACT_NEXT+2)
DBO_ACT_TYPE_ID_ACT_NPCCONV = (NTL_TSENTITY_TYPE_ACT_NEXT+3)
DBO_ACT_TYPE_ID_ACT_REGQINFO = (NTL_TSENTITY_TYPE_ACT_NEXT+4)
DBO_ACT_TYPE_ID_ACT_DIR = (NTL_TSENTITY_TYPE_ACT_NEXT+5)
DBO_ACT_TYPE_ID_ACT_OPCAM = (NTL_TSENTITY_TYPE_ACT_NEXT+6)
DBO_ACT_TYPE_ID_ACT_TWAITTS = (NTL_TSENTITY_TYPE_ACT_NEXT+7)
DBO_ACT_TYPE_ID_ACT_INSSM = (NTL_TSENTITY_TYPE_ACT_NEXT+8)
DBO_ACT_TYPE_ID_ACT_TSSTATE = (NTL_TSENTITY_TYPE_ACT_NEXT+9)
DBO_ACT_TYPE_ID_ACT_EXCEPT_TIMER_S = (NTL_TSENTITY_TYPE_ACT_NEXT+10)
DBO_ACT_TYPE_ID_ACT_EXCEPT_TIMER_E = (NTL_TSENTITY_TYPE_ACT_NEXT+11)
DBO_ACT_TYPE_ID_ACT_PORTAL = (NTL_TSENTITY_TYPE_ACT_NEXT+12)
DBO_ACT_TYPE_ID_ACT_OBJSTATE = (NTL_TSENTITY_TYPE_ACT_NEXT+13)
DBO_ACT_TYPE_ID_ACT_CONC_CHECK = (NTL_TSENTITY_TYPE_ACT_NEXT+14)
DBO_ACT_TYPE_ID_ACT_OBJCONV = (NTL_TSENTITY_TYPE_ACT_NEXT+15)
DBO_ACT_TYPE_ID_ACT_HINT = (NTL_TSENTITY_TYPE_ACT_NEXT+16)
DBO_ACT_TYPE_ID_ACT_SEND_SVR_EVT = (NTL_TSENTITY_TYPE_ACT_NEXT+17)
DBO_ACT_TYPE_ID_ACT_TMQ_STAGE = (NTL_TSENTITY_TYPE_ACT_NEXT+18)
DBO_ACT_TYPE_ID_ACT_OPEN_WINDOW = (NTL_TSENTITY_TYPE_ACT_NEXT+19)
DBO_ACT_TYPE_ID_ACT_TMQ_TIMEBONUS = (NTL_TSENTITY_TYPE_ACT_NEXT+20)
DBO_ACT_TYPE_ID_ACT_TELECAST = (NTL_TSENTITY_TYPE_ACT_NEXT+21)
DBO_ACT_TYPE_ID_ACT_DIRINDICATOR = (NTL_TSENTITY_TYPE_ACT_NEXT+22)
DBO_ACT_TYPE_ID_ACT_OPERATEOBJECT = (NTL_TSENTITY_TYPE_ACT_NEXT+23)
DBO_ACT_TYPE_ID_ACT_DROP = (NTL_TSENTITY_TYPE_ACT_NEXT+24)
DBO_ACT_TYPE_ID_ACT_RMV_COUPON = (NTL_TSENTITY_TYPE_ACT_NEXT+25)
DBO_ACT_TYPE_ID_ACT_ESCORT = (NTL_TSENTITY_TYPE_ACT_NEXT+26)
DBO_ACT_TYPE_ID_ACT_TMQINFOTYPE = (NTL_TSENTITY_TYPE_ACT_NEXT+27)
DBO_ACT_TYPE_ID_ACT_WORLDPLAYSCRIPT = (NTL_TSENTITY_TYPE_ACT_NEXT+28)
DBO_ACT_TYPE_ID_ACT_SWPROBSF = (NTL_TSENTITY_TYPE_ACT_NEXT+29)
DBO_ACT_TYPE_ID_ACT_PCCONV = (NTL_TSENTITY_TYPE_ACT_NEXT+30)
DBO_ACT_TYPE_ID_ACT_CUSTOMEVT = (NTL_TSENTITY_TYPE_ACT_NEXT+31)
DBO_ACT_TYPE_ID_ACT_TELMUDOSA = (NTL_TSENTITY_TYPE_ACT_NEXT+32)
DBO_ACT_TYPE_ID_ACT_TELMINORMATCH = (NTL_TSENTITY_TYPE_ACT_NEXT+33)
DBO_ACT_TYPE_ID_ACT_PIDGN = (NTL_TSENTITY_TYPE_ACT_NEXT+34)
DBO_ACT_TYPE_ID_ACT_TLQ = (NTL_TSENTITY_TYPE_ACT_NEXT+35)
DBO_ACT_TYPE_ID_ACT_DO_SKILL = (NTL_TSENTITY_TYPE_ACT_NEXT+36)
DBO_ACT_TYPE_ID_ACT_TOBJ_FRIENDLY = (NTL_TSENTITY_TYPE_ACT_NEXT+37)
DBO_ACT_TYPE_ID_ACT_BROAD_MSG = (NTL_TSENTITY_TYPE_ACT_NEXT+38)
DBO_ACT_TYPE_ID_ACT_MINI_NARRATION = (NTL_TSENTITY_TYPE_ACT_NEXT+39)
DBO_ACT_TYPE_ID_ACT_REG_C_TIMING = (NTL_TSENTITY_TYPE_ACT_NEXT+40)
DBO_ACT_TYPE_ID_ACT_EXC_C_GROUP = (NTL_TSENTITY_TYPE_ACT_NEXT+41)
DBO_ACT_TYPE_ID_ACT_SKIP_CONT = (NTL_TSENTITY_TYPE_ACT_NEXT+42)
DBO_ACT_TYPE_ID_ACT_OBJ_WPS = (NTL_TSENTITY_TYPE_ACT_NEXT+43)
DBO_ACT_TYPE_ID_ACT_DOJO = (NTL_TSENTITY_TYPE_ACT_NEXT+44)
#new
DBO_ACT_TYPE_ID_ACT_OUT_MSG = (NTL_TSENTITY_TYPE_ACT_NEXT+45)
DBO_ACT_TYPE_ID_ACT_WPSFD = (NTL_TSENTITY_TYPE_ACT_NEXT+46)
DBO_ACT_TYPE_ID_ACT_MAIL = (NTL_TSENTITY_TYPE_ACT_NEXT+47)
DBO_ACT_TYPE_ID_ACT_AVATARDEAD = (NTL_TSENTITY_TYPE_ACT_NEXT+48)
DBO_ACT_TYPE_ID_ACT_SKYDGN = (NTL_TSENTITY_TYPE_ACT_NEXT+49)


# 컨테이너 컴포넌트의 아이디
DBO_CONT_TYPE_ID_CONT_GCOND = (NTL_TSENTITY_TYPE_CONT_NEXT+0)
DBO_CONT_TYPE_ID_CONT_START = (NTL_TSENTITY_TYPE_CONT_NEXT+1)
DBO_CONT_TYPE_ID_CONT_GACT = (NTL_TSENTITY_TYPE_CONT_NEXT+2)
DBO_CONT_TYPE_ID_CONT_REWARD = (NTL_TSENTITY_TYPE_CONT_NEXT+3)
DBO_CONT_TYPE_ID_CONT_END = (NTL_TSENTITY_TYPE_CONT_NEXT+4)
DBO_CONT_TYPE_ID_CONT_USERSEL = (NTL_TSENTITY_TYPE_CONT_NEXT+5)
DBO_CONT_TYPE_ID_CONT_NARRATION = (NTL_TSENTITY_TYPE_CONT_NEXT+6)
DBO_CONT_TYPE_ID_CONT_PROPOSAL = (NTL_TSENTITY_TYPE_CONT_NEXT+7)
DBO_CONT_TYPE_ID_CONT_SWITCH = (NTL_TSENTITY_TYPE_CONT_NEXT+8)
DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION = (NTL_TSENTITY_TYPE_CONT_NEXT+9)


# #endif
