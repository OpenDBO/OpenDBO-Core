# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketQG.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketQG.h` (2575 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)
from NtlPetition import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlHlsItem import *  # noqa: F403 (it is fine)
from NtlCharTitle import *  # noqa: F403 (it is fine)
from NtlHlsMachine import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)
from NtlEventDef import *  # noqa: F403 (it is fine)
from NtlDWC import *  # noqa: F403 (it is fine)


class eOPCODE_QG(IntEnum):
    QG_OPCODE_BEGIN = 39000

    QG_LOAD_PC_DATA_RES = QG_OPCODE_BEGIN
    QG_ITEM_CREATE_RES = auto()
    QG_ITEM_MOVE_RES = auto()
    QG_ITEM_MOVE_STACK_RES = auto()
    QG_ITEM_UPDATE_RES = auto()
    QG_ITEM_DELETE_RES = auto()
    QG_ITEM_EQUIP_REPAIR_RES = auto()
    QG_ITEM_REPAIR_RES = auto()
    QG_ITEM_DUR_UPDATE_RES = auto()
    QG_ITEM_USE_RES = auto()
    QG_ITEM_UPGRADE_RES = auto()
    QG_ITEM_IDENTIFY_RES = auto()
    QG_ITEM_CREATE_EX_RES = auto()  # 아이템 생성 확장형(여러개 생성 가능)
    QG_ITEM_DELETE_EX_RES = auto()  # 아이템 삭제 확장형(여러개 생성 가능)
    QG_ITEM_AUTO_EQUIP_RES = auto()  # 아이템 자동 장착(Quest에서 사용)
    QG_ITEM_AUTO_EQUIP_ROLLBACK_RES = auto()  # 아이템 자동 장착 RollBack(Quest에서 사용)

    QG_ITEM_PICK_RES = auto()
    QG_ZENNY_PICK_RES = auto()

    QG_SKILL_RP_BONUS_SETTING_RES = auto()
    QG_SKILL_LOAD_RES = auto()
    QG_BUFF_LOAD_RES = auto()
    QG_HTB_SKILL_LOAD_RES = auto()

    QG_LOAD_PC_BANK_DATA_RES = auto()
    QG_LOAD_PC_BANK_DATA = auto()
    QG_BANK_MOVE_RES = auto()
    QG_BANK_MOVE_STACK_RES = auto()
    QG_BANK_ZENNY_RES = auto()
    QG_BANK_BUY_RES = auto()
    QG_BANK_ADD_WITH_COMMAND_RES = auto()
    QG_BANK_ITEM_DELETE_RES = auto()

    QG_PC_UPDATE_POSITION_RES = auto()
    QG_PC_UPDATE_EXP_RES = auto()
    QG_PC_UPDATE_LPEPRP_RES = auto()
    QG_PC_UPDATE_LEVEL_RES = auto()
    QG_SAVE_PC_DATA_RES = auto()
    QG_SAVE_SKILL_DATA_RES = auto()
    QG_SAVE_HTB_DATA_RES = auto()
    QG_SAVE_BUFF_DATA_RES = auto()

    QG_PC_EXIT_RES = auto()
    #QG_MAKE_AUTH_KEY_RES,

    QG_SHOP_BUY_RES = auto()
    QG_SHOP_SELL_RES = auto()

    QG_PARTY_LOOTING_ITEM_RES = auto()
    QG_PARTY_LOOTING_ZENNY_RES = auto()

    QG_PC_UPDATE_BIND_RES = auto()
    QG_CHAR_CONVERT_CLASS_RES = auto()
    QG_CHAR_PUNISH_RES = auto()  # PUNISH CHARACTER
    QG_CHAR_AWAY_RES = auto()
    QG_CHAR_KEY_UPDATE_RES = auto()

    QG_UPDATE_CHAR_ZENNY_RES = auto()

    QG_QUEST_ITEM_CREATE_RES = auto()  # 퀘스트 아이템 생성
    QG_QUEST_ITEM_DELETE_RES = auto()  # 퀘스트 아이템 삭제
    QG_QUEST_ITEM_MOVE_RES = auto()  # 퀘스트 아이템 이동
    QG_QUEST_PROGRESS_DATA_CREATE_RES = auto()  # 퀘스트 진행 정보 생성
    QG_QUEST_PROGRESS_DATA_DELETE_RES = auto()  # 퀘스트 진행 정보 삭제
    QG_QUEST_COMPLETE_DATA_UPDATE_RES = auto()  # 퀘스트 완료 정보 업데이트
    QG_QUEST_DATA_RESET_RES = auto()  # 퀘스트 정보를 지정된 범위만큼 리셋한다.
    QG_QUEST_STATE_UPDATE_RES = auto()  # 상태의 변경
    QG_QUEST_TSP_UPDATE_RES = auto()  # TS 포인터의 변경
    QG_QUEST_EXCEPTION_TIMER_UPDATE_RES = auto()  # 예외 타이머의 등록 및 삭제-> 등록 및 삭제??
    QG_QUEST_SSM_UPDATE_RES = auto()  # 메모리 슬롯의 업데이트
    QG_QUEST_SERVER_EVENT_UPDATE_RES = auto()  # 서버 이벤트 데이터의 업데이트
    QG_QUEST_EXC_CLIENT_GROUP_RES = auto()  # 클라이언트 실행 그룹 아이디
    QG_QUEST_INFO_UPDATE_RES = auto()  # 퀘스트 정보 출력 데이터의 업데이트
    #------------------------------------------------------------------

    QG_QUICK_SLOT_UPDATE_RES = auto()
    QG_QUICK_SLOT_DEL_RES = auto()

    QG_SAVE_SPAWNED_SUMMON_PET_DATA_RES = auto()  # 소환되어 있는 summon pet의 저장
    QG_SAVE_SPAWNED_ITEM_PET_DATA_RES = auto()  # 소환되어 있는 item pet의 저장
    QG_LOAD_SUMMON_PET_DATA_RES = auto()  # 소환된 summon pet 정보
    QG_LOAD_ITEM_PET_DATA_RES = auto()  # 소환된 item pet 정보
    QG_LOAD_PET_BUFF_RES = auto()  # 소환된 pet이 가지고 있는 buff 정보
    QG_DELETE_ALL_TEMPORARY_PET_DATA_RES = auto()  # 임시로 저장된 펫 정보의 삭제

    QG_TRADE_RES = auto()

    QG_SCHEDULE_INFO = auto()
    QG_TUTORIAL_HINT_UPDATE_RES = auto()
    QG_BALL_ITEM_PICK_RES = auto()
    QG_BALL_ITEM_PARTY_PICK_RES = auto()
    QG_BALL_ITEM_REWARD_RES = auto()

    QG_PRIVATESHOP_ITEM_BUYING_RES = auto()
    QG_PRIVATESHOP_ITEM_INSERT_RES = auto()
    QG_PRIVATESHOP_ITEM_DELETE_RES = auto()
    QG_PRIVATESHOP_ITEM_UPDATE_RES = auto()
    QG_PRIVATESHOP_SHOP_LOADING_RES = auto()
    QG_PRIVATESHOP_ITEM_DATA_INFO = auto()
    QG_PRIVATESHOP_CREATE_RES = auto()
    QG_PRIVATESHOP_UPDATE_RES = auto()

    QG_RANKBATTLE_SCORE_UPDATE_RES = auto()

    QG_TMQ_DAYRECORD_RESET_RES = auto()  # DayRecord 리셋 요청 응답
    QG_TMQ_DAYRECORD_UPDATE_RES = auto()  # DayRecord 기록 요청 응답
    QG_TMQ_DAYRECORD_LIST_RES = auto()  # DayRecord 리스트 요청(게시판) 응답
    QG_TMQ_DAYRECORD_RES = auto()  # DayRecord 응답

    QG_MAIL_START_RES = auto()
    QG_MAIL_SEND_RES = auto()
    QG_MAIL_READ_RES = auto()
    QG_MAIL_DEL_RES = auto()
    QG_MAIL_RETURN_RES = auto()
    QG_MAIL_RELOAD_RES = auto()
    QG_MAIL_LOAD_RES = auto()
    QG_MAIL_ITEM_RECEIVE_RES = auto()
    QG_MAIL_LOCK_RES = auto()
    QG_MAIL_EVENT_SEND_RES = auto()
    QG_MAIL_MULTI_DEL_RES = auto()

    QG_PORTAL_START_RES = auto()
    QG_PORTAL_ADD_RES = auto()

    QG_WAR_FOG_UPDATE_RES = auto()

    QG_ITEM_UPGRADE_ALL_RES = auto()

    QG_GUILD_BANK_LOAD_RES = auto()
    QG_GUILD_BANK_MOVE_RES = auto()
    QG_GUILD_BANK_MOVE_STACK_RES = auto()
    QG_GUILD_BANK_ZENNY_RES = auto()
    QG_GUILD_BANK_LOAD_DATA = auto()

    QG_SHOP_ITEM_IDENTIFY_RES = auto()

    QG_BUDOKAI_DATA_RES = auto()
    QG_BUDOKAI_INIT_DATA_NFY = auto()
    QG_BUDOKAI_INIT_DATA_RES = auto()
    QG_BUDOKAI_UPDATE_STATE_RES = auto()
    QG_BUDOKAI_UPDATE_MATCH_STATE_RES = auto()
    QG_BUDOKAI_UPDATE_CLEAR_RES = auto()
    QG_RANKPOINT_RESET_RES = auto()
    QG_RANKBATTLE_ALLOW_RES = auto()

    QG_BUDOKAI_INDIVIDUAL_ALLOW_REGISTER_RES = auto()
    QG_BUDOKAI_JOIN_INDIVIDUAL_RES = auto()
    QG_BUDOKAI_LEAVE_INDIVIDUAL_RES = auto()
    QG_BUDOKAI_INDIVIDUAL_SELECTION_RES = auto()
    QG_BUDOKAI_INDIVIDUAL_LIST_START = auto()
    QG_BUDOKAI_INDIVIDUAL_LIST_DATA = auto()
    QG_BUDOKAI_INDIVIDUAL_LIST_END = auto()
    QG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_RES = auto()  # 토너먼트 진출자 추가
    QG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_LIST_START = auto()  # 토너먼트 진출자 리스트 시작
    QG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_LIST_DATA = auto()  # 토너먼트 진출자 리스트 데이타
    QG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_LIST_END = auto()  # 토너먼트 진출자 리스트 끝
    QG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_MATCH_RESULT_RES = auto()  # 토너먼트 경기 결과 추가
    QG_BUDOKAI_TOURNAMENT_INDIVIDUAL_MATCH_RESULT_RES = auto()  # 토너먼트 경기 결과 리스트 요청

    QG_BUDOKAI_TEAM_ALLOW_REGISTER_RES = auto()
    QG_BUDOKAI_JOIN_TEAM_RES = auto()
    QG_BUDOKAI_LEAVE_TEAM_RES = auto()
    QG_BUDOKAI_LEAVE_TEAM_MEMBER_RES = auto()
    QG_BUDOKAI_TEAM_SELECTION_RES = auto()
    QG_BUDOKAI_TEAM_LIST_START = auto()
    QG_BUDOKAI_TEAM_LIST_DATA = auto()
    QG_BUDOKAI_TEAM_LIST_END = auto()
    QG_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_RES = auto()  # 토너먼트 진출자 추가
    QG_BUDOKAI_TOURNAMENT_TEAM_ENTRY_LIST_START = auto()  # 토너먼트 진출자 리스트 시작
    QG_BUDOKAI_TOURNAMENT_TEAM_ENTRY_LIST_DATA = auto()  # 토너먼트 진출자 리스트 데이타
    QG_BUDOKAI_TOURNAMENT_TEAM_ENTRY_LIST_END = auto()  # 토너먼트 진출자 리스트 끝
    QG_BUDOKAI_TOURNAMENT_TEAM_ADD_MATCH_RESULT_RES = auto()  # 토너먼트 경기 결과 추가
    QG_BUDOKAI_TOURNAMENT_TEAM_MATCH_RESULT_RES = auto()  # 토너먼트 경기 결과 리스트 요청

    QG_BUDOKAI_JOIN_INFO_RES = auto()
    QG_BUDOKAI_JOIN_STATE_RES = auto()
    QG_BUDOKAI_HISTORY_WRITE_RES = auto()  # 개인전 season history 저장 응답
    QG_BUDOKAI_HISTORY_WINNER_PLAYER_RES = auto()  # 해당 season 의 player info 응답
    QG_BUDOKAI_JOIN_STATE_LIST_RES = auto()  # 리스트 요청 응답
    QG_BUDOKAI_JOIN_STATE_LIST_DATA = auto()  # 리스트 데이터(수량만큼 반복)
    QG_BUDOKAI_SET_OPEN_TIME_RES = auto()  # Set Open Time

    QG_MATCH_REWARD_RES = auto()  # 경기 보상

    QG_SCOUTER_ITEM_SELL_RES = auto()

    QG_SHOP_EVENTITEM_BUY_RES = auto()

    QG_SHOP_GAMBLE_BUY_RES = auto()

    QG_BUDOKAI_UPDATE_MUDOSA_POINT_RES = auto()
    QG_BUDOKAI_ADD_MUDOSA_POINT_RES = auto()

    QG_ITEM_REPLACE_RES = auto()

    QG_UPDATE_MARKING_RES = auto()

    QG_SKILL_ADD_RES = auto()
    QG_SKILL_UPGRADE_RES = auto()
    QG_HTB_SKILL_ADD_RES = auto()
    QG_SKILL_BUY_RES = auto()

    QG_SKILL_INIT_RES = auto()

    QG_RECIPE_REG_RES = auto()
    QG_HOIPOIMIX_JOB_SET_RES = auto()
    QG_HOIPOIMIX_JOB_RESET_RES = auto()
    QG_HOIPOIMIX_ITEM_MAKE_RES = auto()

    QG_ITEM_STACK_UPDATE_RES = auto()

    QG_DOJO_BANK_HISTORY_RES = auto()
    QG_DOJO_BANK_ZENNY_UPDATE_RES = auto()
    QG_WORLD_SCHEDULE_SET_RES = auto()

    QG_SWITCH_CHILD_ADULT_RES = auto()
    QG_SET_CHANGE_CLASS_AUTHORITY_RES = auto()

    QG_ITEM_CHANGE_ATTRIBUTE_RES = auto()

    QG_CHANGE_NETP_RES = auto()

    QG_ITEM_CHANGE_DURATIONTIME_RES = auto()

    QG_SHOP_NETPYITEM_BUY_RES = auto()

    QG_DURATION_ITEM_BUY_RES = auto()
    QG_DURATION_RENEW_RES = auto()

    QG_GM_COMMAND_LOG_RES = auto()

    GQ_CASHITEM_HLSHOP_REFRESH_RES = auto()
    QG_CASHITEM_INFO = auto()
    QG_CASHITEM_INFO_RES = auto()
    QG_CASHITEM_MOVE_RES = auto()
    QG_CASHITEM_DEL_RES = auto()
    QG_CASHITEM_UNPACK_RES = auto()
    QG_CASHITEM_BUY_RES = auto()

    QG_GMT_UPDATE_RES = auto()

    QG_PC_DATA_LOAD_RES = auto()
    QG_PC_ITEM_LOAD_RES = auto()
    QG_PC_SKILL_LOAD_RES = auto()
    QG_PC_BUFF_LOAD_RES = auto()
    QG_PC_HTB_LOAD_RES = auto()
    QG_PC_QUEST_ITEM_LOAD_RES = auto()
    QG_PC_QUEST_COMPLETE_LOAD_RES = auto()
    QG_PC_QUEST_PROGRESS_LOAD_RES = auto()
    QG_PC_QUICK_SLOT_LOAD_RES = auto()
    QG_PC_SHORTCUT_LOAD_RES = auto()
    QG_PC_ITEM_RECIPE_LOAD_RES = auto()
    QG_PC_GMT_LOAD_RES = auto()

    QG_TENKAICHIDAISIJYOU_SERVERDATA_RES = auto()
    QG_TENKAICHIDAISIJYOU_PERIODEND_RES = auto()
    QG_TENKAICHIDAISIJYOU_SELL_CANCEL_RES = auto()
    QG_TENKAICHIDAISIJYOU_BUY_RES = auto()

    QG_HLS_SLOT_MACHINE_RELOAD_RES = auto()
    QG_HLS_SLOT_MACHINE_EXTRACT_RES = auto()
    QG_HLS_SLOT_MACHINE_WINNER_LIST_RES = auto()
    QG_INIT_WAGU_MACHINE_QNTT_RES = auto()
    QG_HLS_SLOT_MACHINE_LIST_RES = auto()

    QG_MAIL_START_INFO = auto()
    QG_MAIL_LOAD_INFO = auto()

    QG_QUICK_TELEPORT_INFO_LOAD_RES = auto()
    QG_QUICK_TELEPORT_UPDATE_RES = auto()
    QG_QUICK_TELEPORT_DEL_RES = auto()
    QG_QUICK_TELEPORT_USE_RES = auto()

    QG_PC_ITEM_COOL_TIME_LOAD_RES = auto()
    QG_SAVE_ITEM_COOL_TIME_DATA_RES = auto()

    QG_CASHINFOREFRESH_RES = auto()
    QG_CASHITEM_SEND_GIFT_RES = auto()

    QG_PC_MASCOT_LOAD_RES = auto()
    QG_MASCOT_REGISTER_RES = auto()

    QG_PC_DATA_LOAD_STRESSTEST_RES = auto()

    QG_MATERIAL_DISASSEMBLE_RES = auto()

    QG_ITEM_SOCKET_INSERT_BEAD_RES = auto()
    QG_ITEM_SOCKET_DESTROY_BEAD_RES = auto()

    QG_CASHITEM_PUBLIC_BANK_ADD_RES = auto()
    QG_ITEM_EXCHANGE_RES = auto()
    QG_CHARACTER_RENAME_RES = auto()
    QG_ITEM_CHANGE_OPTION_RES = auto()
    QG_WAGUWAGUMACHINE_COIN_INCREASE_RES = auto()
    QG_DYNAMIC_FIELD_SYSTEM_COUNTING_RES = auto()
    QG_ITEM_SEAL_RES = auto()
    QG_ITEM_SEAL_EXTRACT_RES = auto()

    QG_DRAGONBALL_SCRAMBLE_END_NFY = auto()

    QG_ITEM_UPGRADE_BY_COUPON_RES = auto()
    QG_ITEM_GRADEINIT_BY_COUPON_RES = auto()

    QG_EVENT_REWARD_LOAD_INFO = auto()
    QG_EVENT_REWARD_LOAD_RES = auto()
    QG_EVENT_REWARD_SELECT_RES = auto()

    QG_MASCOT_SEAL_SET_RES = auto()
    QG_MASCOT_SEAL_CLEAR_RES = auto()

    QG_INVENTORY_SORT_RES = auto()

    QG_PC_DWC_LOAD_RES = auto()

    QG_EVENT_REWARD_ADD_RES = auto()

    QG_OPCCODE_END_DUMMY = auto()
    QG_OPCODE_END = QG_OPCCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_QG(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(push, 1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):

    def END_PROTOCOL():
        #------------------------------------------------------------------
        def BEGIN_PROTOCOL(arg0):
            handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
bRestrictUpdate: "bool" = None
bySrcRestrictState: "BYTE" = None
byDestRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
byStackCount1: "BYTE" = None
byStackCount2: "BYTE" = None
splitItemId: "ITEMID" = None  # Created Item ID
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
hItem: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
npcHandle: "HOBJECT" = None
dwZenny: "DWORD" = None
wResultCode: "WORD" = None
byCount: "BYTE" = None
asItemData = [None] * EQUIP_SLOT_TYPE_COUNT  # was sITEM_REPAIR[EQUIP_SLOT_TYPE_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
npcHandle: "HOBJECT" = None
dwZenny: "DWORD" = None
wResultCode: "WORD" = None
sItemData: "sITEM_REPAIR" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
byDur: "BYTE" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
hItem: "HOBJECT" = None
byStack: "BYTE" = None
dwItemUseEventId: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
wResultCode: "WORD" = None  # DB 성공 유무
byStack: "BYTE" = None  # 스톤 사용후 스택갯수					-> 변경될 스택
byGrade: "BYTE" = None  # 변경될 그레이드						-> 변경될 그레이드
byItemPlace: "BYTE" = None  # 업그레이드 할 아이템의 컨테이너 위치
byItemPos: "BYTE" = None  # 업그레이드 할 아이템의 위치
byStonPlace: "BYTE" = None  # 호이포이스톤 컨테이너 위치
byStonPos: "BYTE" = None  # 호이포이스톤 위치
bType: "bool" = None  # true 삭제 false 업그레이드
byBattleAttribute: "BYTE" = None  # 업데이트 할 속성
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None  # 응답 코드
byRequestType: "BYTE" = None  # 아이템 생성 타입 eITEM_CREATE_TYPE
uSubData: "uITEM_CREATE_SUB_DATA" = None  # 추가 정보
byUpdateCount: "BYTE" = None  # Stack 변경갯수
asUpdateData = [None] * ITEM_CREATE_EX_MAX_COUNT  # was sITEM_BASIC_DATA[ITEM_CREATE_EX_MAX_COUNT]
byItemCount: "BYTE" = None  # 아이템 갯수
aItem = [None] * 1  # was sITEM_DATA[1]  # 아이템 정보
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None  # 응답 코드
byRequestType: "BYTE" = None  # 아이템 생성 타입 eITEM_CREATE_TYPE
uSubData: "uITEM_DELETE_SUB_DATA" = None  # 추가 정보
byItemCount: "BYTE" = None  # 아이템 갯수
aItem = [None] * 1  # was sITEM_DELETE_DATA[1]  # 아이템 정보
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
sTSMSerial: "sTSM_SERIAL" = None
sItem: "sITEM_AUTO_EQUIP_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
sTSMSerial: "sTSM_SERIAL" = None
sItem: "sITEM_AUTO_EQUIP_ROLLBACK_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
bIsNew: "bool" = None
wResultCode: "WORD" = None
sItemData: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
wResultCode: "WORD" = None
dwZenny: "DWORD" = None
dwOrgZenny: "DWORD" = None
dwBonusZenny: "DWORD" = None
def END_PROTOCOL():
    #---------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
skillId: "TBLIDX" = None
bySkillSlotIndex: "BYTE" = None
byRpBonusType: "BYTE" = None
bIsRpBonusAuto: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
sSkill = [None] * NTL_MAX_PC_HAVE_SKILL  # was sSKILL_DATA[NTL_MAX_PC_HAVE_SKILL]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
sBuff = [None] * DBO_MAX_BUFF_CHARACTER_HAS  # was sBUFF_DATA[DBO_MAX_BUFF_CHARACTER_HAS]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
asSkill = [None] * NTL_HTB_MAX_PC_HAVE_HTB_SKILL  # was sHTB_SKILL_DATA[NTL_HTB_MAX_PC_HAVE_HTB_SKILL]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
npchandle: "HOBJECT" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
byTotalCount: "BYTE" = None
byCurPacketCount: "BYTE" = None
byItemCount: "BYTE" = None
asItemData = [None] * NTL_MAX_BANK_ITEM_SLOT  # was sITEM_DATA[NTL_MAX_BANK_ITEM_SLOT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
bRestrictUpdate: "bool" = None
bySrcRestrictState: "BYTE" = None
byDestRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
byStackCount1: "BYTE" = None
byStackCount2: "BYTE" = None
splitItemId: "ITEMID" = None  # Created Item ID
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
npchandle: "HOBJECT" = None
wResultCode: "WORD" = None
dwZenny: "DWORD" = None
bIsSave: "bool" = None  # 1: 저금 0: 인출
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
npchandle: "HOBJECT" = None
wResultCode: "WORD" = None
byMerchantTab: "BYTE" = None
byMerchantPos: "BYTE" = None
dwZenny: "DWORD" = None
itemNo: "TBLIDX" = None  # Template Number
charId: "CHARACTERID" = None  # Owner Serial
byPlace: "BYTE" = None  # eCONTAINER_TYPE
byPosition: "BYTE" = None
byRank: "BYTE" = None  # 0 1 2 3 //창고종류로 쓸것임
itemID: "ITEMID" = None
byDurationType: "BYTE" = None
nUseStartTime: "DBOTIME" = None
nUseEndTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
itemNo: "TBLIDX" = None  # Template Number
charId: "CHARACTERID" = None  # Owner Serial
itemID: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
hItem: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
fPositionX: "float" = None
fPositionY: "float" = None
fPositionZ: "float" = None
fDirX: "float" = None
fDirZ: "float" = None
worldTblidx: "TBLIDX" = None
worldId: "WORLDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
dwEXP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
wLP: "WORD" = None
wEP: "WORD" = None
wRP: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
byLevel: "BYTE" = None
dwEXP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
eCharLeavingType: "eCHARLEAVING_TYPE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    # BEGIN_PROTOCOL(QG_MAKE_AUTH_KEY_RES)
    # HOBJECT					handle;
    # WORD					wResultCode;
    # ACCOUNTID				accountId;
    # CHARACTERID				charId;
    # END_PROTOCOL()
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
hNpchandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwMoney: "DWORD" = None
byBuyCount: "BYTE" = None
itemID = [None] * NTL_MAX_BUY_SHOPPING_CART  # was ITEMID[NTL_MAX_BUY_SHOPPING_CART]
sInven = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_INVEN[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
hNpchandle: "HOBJECT" = None
dwMoney: "DWORD" = None
charId: "CHARACTERID" = None
bySellCount: "BYTE" = None
sInven = [None] * NTL_MAX_SELL_SHOPPING_CART  # was sSHOP_SELL_INVEN[NTL_MAX_SELL_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
# The item owner can be found out with using 'sItemData.charId'.
# 아이템을 가질 플레이어는 'sItemData.charId'로 알아낼 수 있다.
# by YOSHIKI(2007-03-09)
hItem: "HOBJECT" = None
bNeedNewSlot: "bool" = None
itemData: "sITEM_DATA" = None
bByAutoDistribution: "bool" = None

# For Game Log
winnerAccountId: "ACCOUNTID" = None
partyId: "PARTYID" = None
aZennyData = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sDBO_ZENNY_DATA[NTL_MAX_MEMBER_IN_PARTY]
bIsPartyInven: "bool" = None
byItemSlot: "BYTE" = None
byMemberIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
looterCharId: "CHARACTERID" = None
hDroppedZenny: "HOBJECT" = None
dwTotalZenny: "DWORD" = None
bIsShared: "bool" = None
byMemberCount: "BYTE" = None
aZennyInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sZENNY_INFO[NTL_MAX_MEMBER_IN_PARTY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
fBindX: "float" = None
fBindY: "float" = None
fBindZ: "float" = None
fBindDirX: "float" = None
fBindDirZ: "float" = None
worldId: "WORLDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
byClass: "BYTE" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
targetCharID: "CHARACTERID" = None
byPunishType: "BYTE" = None  # Punish Type
dwPunishAmount: "DWORD" = None  # How Many Day or Minutes
bDateOption: "bool" = None  # 0: Day 1: Minutes
bIsOn: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
bIsAway: "bool" = None  # On 1: Off: 0
wResultCode: "WORD" = None  # 메일이 이미 삭제 되었을 때는 실패
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
dwZenny: "DWORD" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byRequestType: "BYTE" = None  # sub data : Create Type [eQUEST_ITEM_REQUEST_TYPE]
uSubData: "uQUEST_ITEM_UPDATE_SUB_DATA" = None  # sub data;
byItemCount: "BYTE" = None
aItems = [None] * 1  # was sQUEST_ITEM_UPDATE_DATA[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byRequestType: "BYTE" = None  # sub data : Create Type [eQUEST_ITEM_REQUEST_TYPE]
uSubData: "uQUEST_ITEM_UPDATE_SUB_DATA" = None  # sub data;
byItemCount: "BYTE" = None
aItems = [None] * 1  # was sQUEST_ITEM_UPDATE_DATA[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
dwSrcTblidx: "TBLIDX" = None
bySrcPos: "BYTE" = None
dwDestTblidx: "TBLIDX" = None
byDestPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
progressInfo: "sQUEST_PROGRESS_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
questID: "QUESTID" = None  # 퀘스트 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byPos: "BYTE" = None
sData: "sCOMPLETE_QUEST_BIT_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
bCompleteQuestData: "bool" = None  # 완료 정보 삭제 여부
bProgressQuestData: "bool" = None  # 진행 정보 삭제 여부
startResetQID: "QUESTID" = None  # 삭제 범위
endResetQID: "QUESTID" = None  # 삭제 범위
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 상태의 변경
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
wTSState: "WORD" = None  # 변경 할 상태 값
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # TS 포인터의 변경
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
sMainTSP: "sMAIN_TSP" = None  # TS 포인터
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 예외 타이머의 업데이트
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
sExceptTimerSlot: "sEXCEPT_TIMER_SLOT" = None  # 예외 타이머 정보
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 메모리 슬롯의 업데이트
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
byIdx: "BYTE" = None
dwValue: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 서버 이벤트 데이터의 업데이트
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
bySvrEvtType: "BYTE" = None  # Server Event Type
sSvrEvt: "sSTOC_EVT_DB_DATA" = None  # Server Event Data
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 강제 이동 포인터의 업데이트
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
tgExcCGroup: "NTL_TS_TG_ID" = None  # 클라이언트 실행 그룹아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 퀘스트 정보 출력 데이터의 업데이트
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
tcId: "NTL_TS_TC_ID" = None  # Trigger Container ID
taId: "NTL_TS_TA_ID" = None  # Trigger Action ID
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
wResultCode: "WORD" = None
tblidx: "TBLIDX" = None
bySlotID: "BYTE" = None  # QuickSlot 아이디
byType: "BYTE" = None  # 아이템인가 스킬인가 소셜액숀인가?
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
wResultCode: "WORD" = None
bySlotID: "BYTE" = None  # QuickSlot 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
petData: "sSUMMON_PET_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
petData: "sITEM_PET_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
byCount: "BYTE" = None
aPetBuff = [None] * NTL_MAX_BLESS_BUFF_CHARACTER_HAS + NTL_MAX_CURSE_BUFF_CHARACTER_HAS  # was sPET_BUFF_DATA[NTL_MAX_BLESS_BUFF_CHARACTER_HAS + NTL_MAX_CURSE_BUFF_CHARACTER_HAS]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
charID: "CHARACTERID" = None
dstcharID: "CHARACTERID" = None  # 옮겨질 캐릭터 아이디
bySendCount: "BYTE" = None
byRecvCount: "BYTE" = None
asSendData = [None] * TRADE_INVEN_MAX_COUNT  # was sTRADE_INVEN[TRADE_INVEN_MAX_COUNT]
asRecvData = [None] * TRADE_INVEN_MAX_COUNT  # was sTRADE_INVEN[TRADE_INVEN_MAX_COUNT]
dwGiveZenny: "DWORD" = None  # 줄 제니
dwTakeZenny: "DWORD" = None  # 받을 제니
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byCount: "BYTE" = None
asInfo = [None] * SCHEDULE_EVENT_TYPE_COUNT  # was sSCHEDULE_INFO[SCHEDULE_EVENT_TYPE_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
dwTutorialHint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
wResultCode: "WORD" = None
sItemData: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
wResultCode: "WORD" = None
sItemData: "sITEM_DATA" = None
byCount: "BYTE" = None
aCharID = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
asEmpty = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sEMPTY_INVEN[NTL_MAX_MEMBER_IN_PARTY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
hTarget: "HOBJECT" = None  # TS Object
wResultCode: "WORD" = None
asData = [None] * NTL_ITEM_MAX_DRAGONBALL  # was sITEM_DELETE_DATA[NTL_ITEM_MAX_DRAGONBALL]
byRewardType: "BYTE" = None  #eDRAGONBALL_REWARD_TYPE
skillId: "TBLIDX" = None
sItemData: "sITEM_DATA" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
wResultCode: "WORD" = None
charID_From: "CHARACTERID" = None
charID_To: "CHARACTERID" = None
dwAllZenny: "DWORD" = None
byItemCount: "BYTE" = None
asPrivateShopItemPos = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sPRIVATESHOP_ITEM_POS_DATA[NTL_MAX_BUY_SHOPPING_CART]
asEmpty = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sINVEN_ITEM_POS_DATA[NTL_MAX_BUY_SHOPPING_CART]
byPrivateShopState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
sPrivateShopEmpty: "sPRIVATESHOP_ITEM_POS_DATA" = None
sInventoryItemPos: "sINVEN_ITEM_POS_DATA" = None
dwZenny: "DWORD" = None  # 등록 가격
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
sItemPos: "sPRIVATESHOP_ITEM_POS_DATA" = None
sInventoryEmpty: "sINVEN_ITEM_POS_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
dwAfterZenny: "DWORD" = None
dwBeforeZenny: "DWORD" = None
byFromPos: "BYTE" = None
byToPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
wcPrivateShopName = [None] * NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1]
wcNotice = [None] * NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1]
nCashShopStartTime: "__int64" = None  #유료 샵이 된 날짜
nCashShopEndTime: "__int64" = None  #유료 샵 만료일
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
sItem: "sITEM_DATA" = None  #PRIVATESHOP_ITEM_DATA::IsSaveItem이 true일 경우 query에서 채워서 game에게 보내야 합니다
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
nCashShopStartTime: "__int64" = None  #유료 샵이 된 날짜
nCashShopEndTime: "__int64" = None  #유료 샵 만료일
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
wcPrivateShopName = [None] * NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1]
wcNotice = [None] * NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1]
bIsOwnerEmpty: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byBattleMode: "BYTE" = None
sTotalScore: "sRANKBATTLE_SCORE_INFO" = None
dwMudosaPoint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

dwDay: "DWORD" = None  # 년월일 (ex.20071116) 과 같이 전송됨
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None  # eTIMEQUEST_DIFFICULTY

dwClearTime: "DWORD" = None
bIsBestRecord: "bool" = None  # BestRecord 기록자인가?
wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME+1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME+1]
byCount: "BYTE" = None
asMember = [None] * 1  # was sTIMEQUEST_MEMBER_DATA[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
worldId: "WORLDID" = None  # res 에서 TMQ 에 재 접근 하기 위함
tmqTblidx: "TBLIDX" = None

dwDayRecordTime: "DWORD" = None  # DayRecord 일 경우 INVALID_DWORD
bIsBestRecord: "bool" = None  # best record 인가?
byRank: "BYTE" = None  # 현재 등수 x / 5
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
byTeamCount: "BYTE" = None
asTeam = [None] * DBO_TIMEQUEST_DEFAULT_DAYRECORD_RANK_COUNT  # was sTIMEQUEST_TEAM_DATA[DBO_TIMEQUEST_DEFAULT_DAYRECORD_RANK_COUNT]  # 용량 주의
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
tmqTblidx: "TBLIDX" = None
roomId: "ROOMID" = None
adwDayRecord = [None] * MAX_TIMEQUEST_DIFFICULTY  # was DWORD[MAX_TIMEQUEST_DIFFICULTY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
wResultCode: "WORD" = None  # 결과
bIsAway: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 받을 캐릭 이름
byMailType: "BYTE" = None  # eMAIL_TYPE
wResultCode: "WORD" = None  # 성공유무
sItemData: "sINVEN_ITEM_POS_DATA" = None  # 아이템정보
dwZenny: "DWORD" = None  # Req or Give Zenny
targetCharID: "CHARACTERID" = None
mailID: "MAILID" = None
bIsTemp: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
wResultCode: "WORD" = None  # 메일이 이미 삭제 되었을 때는 실패
byRemainDay: "BYTE" = None
endTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
wResultCode: "WORD" = None  # 메일이 이미 삭제 되었을 때는 실패
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
wResultCode: "WORD" = None  # 메일이 이미 삭제 되었을 때는 실패
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
wResultCode: "WORD" = None  # 성공유무
bIsSchedule: "bool" = None  # 0 = reload by user / 1 = reload by system
byCount: "BYTE" = None  # 현재메일카운트
asMailID = [None] * NTL_MAX_MAIL_SLOT_COUNT  # was MAILID[NTL_MAX_MAIL_SLOT_COUNT]
asMailInfo = [None] * NTL_MAX_MAIL_SLOT_COUNT  # was sMAIL_BRIEF[NTL_MAX_MAIL_SLOT_COUNT]  # 카운트에 해당하는 저장된 메일

byTotalCount: "BYTE" = None
byNormalCount: "BYTE" = None
byManagerCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
wResultCode: "WORD" = None  # 성공유무
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None
charID: "CHARACTERID" = None
wResultCode: "WORD" = None
mailID: "MAILID" = None
sItemData: "sITEM_DATA" = None
dwZenny: "DWORD" = None  # Req or Give Zenny
fromCharId: "CHARACTERID" = None
byMailType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
bIsLock: "bool" = None  # Lock 1: Unlock: 0
wResultCode: "WORD" = None  # 메일이 이미 삭제 되었을 때는 실패
byExpiredDay: "BYTE" = None  # Unlock시 남은 날짜 갱신에 사용
endTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
targetCharID: "CHARACTERID" = None
byMailType: "BYTE" = None  # eMAIL_TYPE
bySenderType: "BYTE" = None  # eMAIL_SENDER_TYPE
wResultCode: "WORD" = None  # 성공유무
itemTblidx: "TBLIDX" = None  # 아이템인덱스
dwZenny: "DWORD" = None  # Req or Give Zenny
mailID: "MAILID" = None
itemID: "ITEMID" = None
bIsTemp: "bool" = None
byDay: "BYTE" = None  # 유효만료날짜 최대 10일
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
wResultCode: "WORD" = None  # 메일이 이미 삭제 되었을 때는 실패
byCount: "BYTE" = None
aMailID = [None] * NTL_MAX_COUNT_OF_MULTI_DEL  # was MAILID[NTL_MAX_COUNT_OF_MULTI_DEL]  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
wResultCode: "WORD" = None
byCount: "BYTE" = None
aPortalID = [None] * NTL_PORTAL_MAX_COUNT  # was PORTALID[NTL_PORTAL_MAX_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
hNpcHandle: "HOBJECT" = None
wResultCode: "WORD" = None
PortalID: "PORTALID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
hObject: "HOBJECT" = None
wResultCode: "WORD" = None
bIsCheat: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
wResultCode: "WORD" = None
abyGrade = [None] * NTL_ITEM_UPGRADE_EQUIP_COUNT  # was BYTE[NTL_ITEM_UPGRADE_EQUIP_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
wResultCode: "WORD" = None
guildID: "GUILDID" = None
hNpcHandle: "HOBJECT" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
bRestrictUpdate: "bool" = None
bySrcRestrictState: "BYTE" = None
byDestRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
byStackCount1: "BYTE" = None
byStackCount2: "BYTE" = None
splitItemId: "ITEMID" = None  # Created Item ID
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
npchandle: "HOBJECT" = None
wResultCode: "WORD" = None
dwZenny: "DWORD" = None
bIsSave: "bool" = None  # 1: 저금 0: 인출
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
byTotalCount: "BYTE" = None
byCurPacketCount: "BYTE" = None
byItemCount: "BYTE" = None
asItemData = [None] * NTL_MAX_GUILD_ITEM_SLOT / 2  # was sITEM_DATA[NTL_MAX_GUILD_ITEM_SLOT / 2]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemID: "ITEMID" = None
hNpchandle: "HOBJECT" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None  # DB Data가 존재하지 않을 경우에도 GAME_SUCCESS를 보내준다.
bIsExistData: "bool" = None  # Db Data가 존재하는가?
sBudokaiData: "sBUDOKAI_UPDATEDB_INITIALIZE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wSeasonCount: "WORD" = None  # 몇회차인지.
byBudokaiStep: "BYTE" = None  # 현재 진행 단계, eBUDOKAI_STEP_TYPE
nDefaultOpenTime: "__int64" = None  # 기본 시작시간
nNextStepTime: "__int64" = None  # 다음 단계의 시작 시간
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
bIsFirstUpdate: "bool" = None  # true : 서버를 처음 가동하여 DB에 데이타가 없는 경우, false : 새로운 시즌을 시작하게된 경우
sInitData: "sBUDOKAI_UPDATEDB_INITIALIZE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
sStateData: "sBUDOKAI_STATE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
sStateData: "sBUDOKAI_MATCHSTATE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

byMinLevel: "BYTE" = None
byMaxLevel: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

bAllow: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
bAllow: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
fPoint: "float" = None
wJoinId: "WORD" = None
bDojoRecommender: "bool" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
joinId: "JOINID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wIndividualAllCount: "WORD" = None  # 전체 등록 명수
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wDataCount: "WORD" = None
aData = [None] * BUDOKAI_MAX_INDIVIDUAL_DB_DATA_PACKET_COUNT  # was sBUDOKAI_REGISTER_INDIVIDUAL_DATA[BUDOKAI_MAX_INDIVIDUAL_DB_DATA_PACKET_COUNT]  # max = BUDOKAI_MAX_INDIVIDUAL_DB_DATA_PACKET_COUNT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
joinData: "sBUDOKAI_JOIN_STATE_DATA" = None
byMatchIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMaxCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byCount: "BYTE" = None
aEntryData = [None] * BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_ENTRY_PACKET_COUNT  # was sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA[BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_ENTRY_PACKET_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
sMatchData: "sBUDOKAI_TOURNAMENT_MATCH_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMatchDataCount: "BYTE" = None
aMatchData = [None] * BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_MATCH_RECORD_COUNT  # was sBUDOKAI_TOURNAMENT_MATCH_DATA[BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_MATCH_RECORD_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
bAllow: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
byMemberCount: "BYTE" = None
aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
fPoint: "float" = None
wJoinId: "WORD" = None
aTeamInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TEAM_POINT_INFO[NTL_MAX_MEMBER_IN_PARTY]  # game server 에서 사용하는데이터 by niam
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byMemberCount: "BYTE" = None
aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
wJoinId: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
wszMemberName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wTeamAllCount: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
wDataCount: "WORD" = None
aData = [None] * BUDOKAI_MAX_TEAM_DB_DATA_PACKET_COUNT  # was sBUDOKAI_REGISTER_TEAM_DATA[BUDOKAI_MAX_TEAM_DB_DATA_PACKET_COUNT]  # max = BUDOKAI_MAX_TEAM_DB_DATA_PACKET_COUNT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMatchIndex: "BYTE" = None
joinData: "sBUDOKAI_JOIN_STATE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMaxCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMemberCount: "BYTE" = None
aEntryData = [None] * BUDOKAI_MAX_TOURNAMENT_TEAM_ENTRY_PACKET_COUNT  # was sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA[BUDOKAI_MAX_TOURNAMENT_TEAM_ENTRY_PACKET_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
sMatchData: "sBUDOKAI_TOURNAMENT_MATCH_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMatchDataCount: "BYTE" = None
aMatchData = [None] * BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_RECORD_COUNT  # was sBUDOKAI_TOURNAMENT_MATCH_DATA[BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_RECORD_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None

byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
byJoinState: "BYTE" = None  # 참가 상태
byJoinResult: "BYTE" = None  # 참가 결과

union
    sIndividualInfo: "sBUDOKAI_REGISTER_INDIVIDUAL_INFO" = None
    sTeamInfo: "sBUDOKAI_REGISTER_TEAM_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bIsClientReq: "bool" = None

byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
byJoinState: "BYTE" = None  # 참가 상태
byJoinResult: "BYTE" = None  # 참가 결과

# 정보가 없을 경우
# byMatchType = INVALID_BUDOKAI_MATCH_TYPE
# byJoinState = INVALID_BUDOKAI_JOIN_STATE
# byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byBudokaiType: "BYTE" = None
byMatchType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

wSeasonCount: "WORD" = None  # 해당 season 의 player info 요청
byBudokaiType: "BYTE" = None
byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
byJoinResult: "BYTE" = None  # JoinResult 보다 크거나 같은 값만 로드한다.

byPlayerCount: "BYTE" = None
aPlayerInfo = [None] * BUDOKAI_MAX_SEASON_HISTORY_WINNER_PLAYER_COUNT  # was sBUDOKAI_PREV_SEASON_PLAYER_INFO[BUDOKAI_MAX_SEASON_HISTORY_WINNER_PLAYER_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE

byDataCount: "BYTE" = None
aJoinStateData = [None] * BUDOkAI_MAX_PLAYER_JOIN_STATE_DATA_COUNT  # was sBUDOKAI_JOIN_STATE_DATA[BUDOkAI_MAX_PLAYER_JOIN_STATE_DATA_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

byState: "BYTE" = None  # eBUDOKAI_STATE
tmOpenTime: "BUDOKAITIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

hPc: "HOBJECT" = None
charId: "CHARACTERID" = None
byReqType: "BYTE" = None
dwMudosaPoint: "DWORD" = None
byItemCount: "BYTE" = None
aItems = [None] * MAX_BUDOKAI_MATCH_REWARD_ITEM_COUNT  # was sITEM_DATA[MAX_BUDOKAI_MATCH_REWARD_ITEM_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
itemId: "ITEMID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
hNpchandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwMudosaPoint: "DWORD" = None
byBuyCount: "BYTE" = None
itemID = [None] * NTL_MAX_BUY_SHOPPING_CART  # was ITEMID[NTL_MAX_BUY_SHOPPING_CART]
sInven = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_INVEN[NTL_MAX_BUY_SHOPPING_CART]
byDeleteItemCount: "BYTE" = None
asDeleteItem = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sITEM_DELETE_DATA[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
hNpchandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwMudosaPoint: "DWORD" = None
sInven: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
dwMudosaPoint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
dwMudosaPoint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byItemProcessType: "BYTE" = None  #eITEM_PROCESS_TYPE
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sDeleteItem: "sITEM_DELETE_DATA" = None
sCreateItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
#	sMARKING				sMarking;
byContentsType: "BYTE" = None  # eMARKING_CONTENTS_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
skillId: "TBLIDX" = None
byNewClass: "BYTE" = None
dwZenny: "DWORD" = None
dwSP: "DWORD" = None
bySkillFrom: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
oldSkillId: "TBLIDX" = None
newSkillId: "TBLIDX" = None
bySlot: "BYTE" = None
bIsRpBonusAuto: "bool" = None
dwSP: "DWORD" = None
bForced: "bool" = None
bForMax: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
skillId: "TBLIDX" = None
nSkillTime: "int" = None
dwZenny: "DWORD" = None
dwSP: "DWORD" = None
bTrainerCheck: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
hNpchandle: "HOBJECT" = None
bySellType: "BYTE" = None
skillId: "TBLIDX" = None
byNewClass: "BYTE" = None
dwZenny: "DWORD" = None
dwSP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bySkillResetMethod: "BYTE" = None  # 0 = init by npc / 1 = init by item / 2 = init by class change
itemId: "ITEMID" = None
dwSP: "DWORD" = None
dwZeni: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
recipeTblidx: "TBLIDX" = None
byRecipeType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
hNpchandle: "HOBJECT" = None
byRecipeType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
hNpchandle: "HOBJECT" = None
byRecipeType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 아이템 만들기
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
objHandle: "HOBJECT" = None
recipeTblidx: "TBLIDX" = None
dwMixExp: "DWORD" = None  # 결과 EXp
byMixLevel: "BYTE" = None  # 결과 Level
bIsNew: "bool" = None
dwSpendZenny: "DWORD" = None
sCreateData: "sITEM_DATA" = None  # 생성 아이템
dwExpGained: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
hItem: "HOBJECT" = None
byStackCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
asData = [None] * DBO_MAX_COUNT_DOJO_BANK_HISTORY  # was sDBO_DOJO_BANK_HISTORY_DATA[DBO_MAX_COUNT_DOJO_BANK_HISTORY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
guildId: "GUILDID" = None
dwZenny: "DWORD" = None
bIsSave: "bool" = None  # 1: 저금 0: 인출
byType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
sInfo: "sSCHEDULE_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
hSubject: "HOBJECT" = None
bIsAdult: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
hSubject: "HOBJECT" = None
bCanChangeClass: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charID: "CHARACTERID" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charId: "CHARACTERID" = None
handle: "HOBJECT" = None
netP: "NETP" = None
byUpdateType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
charId: "CHARACTERID" = None
netpyPoint: "NETP" = None
byBuyCount: "BYTE" = None
itemID = [None] * NTL_MAX_BUY_SHOPPING_CART  # was ITEMID[NTL_MAX_BUY_SHOPPING_CART]
sInven = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_INVEN[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byPayType: "BYTE" = None
dwPayAmount: "DWORD" = None
merchantTblidx: "TBLIDX" = None
byPos: "BYTE" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byPayType: "BYTE" = None
dwPayAmount: "DWORD" = None
hItemHandle: "HOBJECT" = None
sData: "sITEM_DURATION" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
wResultCode: "WORD" = None
dwRemainAmount: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
aInfo = [None] * DBO_MAX_CASHITEM_COUNT_IN_PACKET_SERVER  # was sCASHITEM_BRIEF[DBO_MAX_CASHITEM_COUNT_IN_PACKET_SERVER]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
qwProductId: "QWORD" = None
sData: "sSHOP_BUY_INVEN" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
qwProductId: "QWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
qwProductId: "QWORD" = None
byCount: "BYTE" = None  # UnPack해서 넣어줄 아이템 숫자
aInfo = [None] * 1  # was sCASHITEM_BRIEF[1]  # UnPack해서 나올 CASHITEM
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
accountId: "ACCOUNTID" = None
characterId: "CHARACTERID" = None
qwProductId: "QWORD" = None
HLSitemTblidx: "TBLIDX" = None
byCount: "BYTE" = None  # UnPack해서 넣어줄 아이템 숫자
dwPrice: "DWORD" = None
dwRemainAmount: "DWORD" = None  #cash remaining
tRegTime: "sDBO_TIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
hPc: "HOBJECT" = None
sUpdateData: "sGAME_MANIA_TIME_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
sPcData: "sPC_DATA" = None
serverChangeInfo: "sDBO_SERVER_CHANGE_INFO" = None
bTutorialFlag: "bool" = None
sWarFogInfo: "sCHAR_WAR_FOG_FLAG" = None
sMailBrief: "sMAIL_NEW_BREIF" = None
sRankBattleScore: "sRANKBATTLE_SCORE_INFO" = None
TitleIndexFlag = [None] * NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG  # was BYTE[NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG]
wWaguCoins: "WORD" = None
wEventCoins: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
wTotalCount: "WORD" = None
wTotalPacketCount: "WORD" = None
wCurPacketCount: "WORD" = None
bHaveNetPosition: "bool" = None
byItemCount: "BYTE" = None
asItemData = [None] * DBO_ITEM_IN_BAG_COUNT_PER_PACKET  # was sITEM_DATA[DBO_ITEM_IN_BAG_COUNT_PER_PACKET]  # Max = NTL_MAX_COUNT_USER_HAVE_INVEN_ITEM
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
bySkillCount: "BYTE" = None
asSkill = [None] * NTL_MAX_PC_HAVE_SKILL  # was sSKILL_DATA[NTL_MAX_PC_HAVE_SKILL]  # Max = NTL_MAX_PC_HAVE_SKILL
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byBuffCount: "BYTE" = None
asBuff = [None] * DBO_MAX_BUFF_CHARACTER_HAS  # was sBUFF_DATA[DBO_MAX_BUFF_CHARACTER_HAS]  # Max = NTL_MAX_BLESS_BUFF_CHARACTER_HAS + NTL_MAX_CURSE_BUFF_CHARACTER_HAS
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byHTBSkillCount: "BYTE" = None
asHTBSkill = [None] * NTL_HTB_MAX_PC_HAVE_HTB_SKILL  # was sHTB_SKILL_DATA[NTL_HTB_MAX_PC_HAVE_HTB_SKILL]  # Max = NTL_HTB_MAX_PC_HAVE_HTB_SKILL
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byQuestInventoryCount: "BYTE" = None
asQuestInventory = [None] * NTL_QUEST_INVENTORY_SLOT_COUNT  # was sQUEST_INVENTORY_DATA[NTL_QUEST_INVENTORY_SLOT_COUNT]  # Max = NTL_QUEST_INVENTORY_SLOT_COUNT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
sQuestCompleteData: "sQUEST_COMPLETE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byQuestProgressCount: "BYTE" = None
asQuestProgress = [None] * eMAX_CAN_PROGRESS_QUEST_NUM  # was sQUEST_PROGRESS_DATA[eMAX_CAN_PROGRESS_QUEST_NUM]  # Max = eMAX_CAN_PROGRESS_QUEST_NUM
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byQuickSlotCount: "BYTE" = None
asQuickSlotData = [None] * NTL_CHAR_QUICK_SLOT_MAX_COUNT  # was sQUICK_SLOT_DATA[NTL_CHAR_QUICK_SLOT_MAX_COUNT]  # Max = NTL_CHAR_QUICK_SLOT_MAX_COUNT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byShortcutCount: "BYTE" = None
asShortcutData = [None] * NTL_SHORTCUT_MAX_COUNT  # was sSHORTCUT_DATA[NTL_SHORTCUT_MAX_COUNT]  # Max = NTL_SHORTCUT_MAX_COUNT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
wRecipeCount: "WORD" = None
asRecipeData = [None] * NTL_ITEM_RECIPE_MAX_COUNT  # was sRECIPE_DATA[NTL_ITEM_RECIPE_MAX_COUNT]  # Max = NTL_ITEM_RECIPE_MAX_COUNT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
sGMT_Current: "sGAME_MANIA_TIME_DATA" = None
sGMT_Next: "sGAME_MANIA_TIME_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------

    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
byCurPacketCount: "BYTE" = None
uiPage: "int" = None
uiMaxPage: "int" = None
byListNum: "BYTE" = None
sData = [None] * 10  # was sTENKAICHIDAISIJYOU_DATA[10]
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
nItem: "QWORD" = None
mailId: "MAILID" = None
bList: "BOOL" = None
charId: "CHARACTERID" = None
itemId: "QWORD" = None
dwPrice: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
wResultCode: "WORD" = None
nItem: "QWORD" = None
#	MAILID			mailId;
#	ITEMID			itemID;
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
sellerCharId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
wResultCode: "WORD" = None
nItem: "QWORD" = None
dwMoney: "DWORD" = None
#	MAILID			mailId;
#	ITEMID			itemID;
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
sData: "sHLS_SLOT_MACHINE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode = [None] * 10  # was WORD[10]
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
byHlsMachineType: "BYTE" = None
wMachineIndex: "WORD" = None
ItemTblidx = [None] * 10  # was TBLIDX[10]
byStackCount = [None] * 10  # was BYTE[10]
bySetCount = [None] * 10  # was BYTE[10]
byQnttIndex = [None] * 10  # was BYTE[10]
bWinner = [None] * 10  # was bool[10]
wWinCount: "WORD" = None
nExtractTime: "DBOTIME" = None
nWinnerIndex: "int" = None
byExtractCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wMachineIndex: "WORD" = None
byInfoCount: "BYTE" = None
WCHAR wszPlayer[3][NTL_MAX_SIZE_CHAR_NAME + 1]
wWinCount = [None] * 3  # was WORD[3]
nExtractTime = [None] * 3  # was DBOTIME[3]
nWinnerIndex = [None] * 3  # was int[3]
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        gmAccountId: "ACCOUNTID" = None
wResultCode: "WORD" = None
wMachineIndex: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
byCount: "BYTE" = None
sData = [None] * 81  # was sHLS_SLOT_MACHINE_DATA[81]
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
byTotalCount: "BYTE" = None
byCurPacketCount: "BYTE" = None
byCount: "BYTE" = None
asData = [None] * NTL_MAX_LOAD_MAIL_PACKET  # was sMAIL_DATA[NTL_MAX_LOAD_MAIL_PACKET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
byTotalCount: "BYTE" = None
byCurPacketCount: "BYTE" = None
byCount: "BYTE" = None
asData = [None] * NTL_MAX_LOAD_MAIL_PACKET  # was sMAIL_DATA[NTL_MAX_LOAD_MAIL_PACKET]
def END_PROTOCOL():
    #------------------------------------------------------------------


    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
byCount: "BYTE" = None
asData = [None] * NTL_QUICK_PORTAL_MAX_COUNT  # was sQUICK_TELEPORT_INFO[NTL_QUICK_PORTAL_MAX_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
asData: "sQUICK_TELEPORT_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
bySlot: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
wResultCode: "WORD" = None
bySlot: "BYTE" = None
sData: "sSHOP_SELL_INVEN" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byItemCoolTimeCount: "BYTE" = None
asItemCoolTimeData = [None] * NTL_MAX_ITEM_COOL_DOWN  # was sDBO_ITEM_COOL_TIME[NTL_MAX_ITEM_COOL_DOWN]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
hSubject: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
dwRemainCash: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
SenderCharId: "CHARACTERID" = None
wchSenderName = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
DestAccountId: "ACCOUNTID" = None
wchDestName = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
DestServerFarmId: "SERVERFARMID" = None
dwIdxHlsTable: "TBLIDX" = None
qwProductId: "QWORD" = None
byCount: "BYTE" = None
dwPrice: "DWORD" = None
dwRemainAmount: "DWORD" = None
tRegTime: "sDBO_TIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
charID: "CHARACTERID" = None
byMascotCount: "BYTE" = None
asMascotData = [None] * GMT_MAX_PC_HAVE_MASCOT  # was sMASCOT_DATA_EX[GMT_MAX_PC_HAVE_MASCOT]
def END_PROTOCOL():
    #------------------------------------------------------------------



    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
sPcData: "sPC_DATA" = None
serverChangeInfo: "sDBO_SERVER_CHANGE_INFO" = None
bTutorialFlag: "bool" = None
sWarFogInfo: "sCHAR_WAR_FOG_FLAG" = None
sMailBrief: "sMAIL_NEW_BREIF" = None
sRankBattleScore: "sRANKBATTLE_SCORE_INFO" = None
byGMTResetCount: "BYTE" = None
byPunishCount: "BYTE" = None
TitleIndexFlag = [None] * NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG  # was char[NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG]
randid: "int" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sDeleteItem: "sITEM_DELETE_DATA" = None
byCount: "BYTE" = None
asCreateItem = [None] * ITEM_DISASSEMBLE_MAX_RESULT  # was sITEM_DATA[ITEM_DISASSEMBLE_MAX_RESULT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
ItemId: "ITEMID" = None
byRestrictState: "BYTE" = None
byDurationType: "BYTE" = None
byBeadPlace: "BYTE" = None
byBeadPos: "BYTE" = None
BeadItemId: "ITEMID" = None
byBeadRemainStack: "BYTE" = None
sItemRandomOption = [None] * NTL_MAX_OPTION_IN_ITEM  # was sITEM_RANDOM_OPTION[NTL_MAX_OPTION_IN_ITEM]
nUseStartTime: "DBOTIME" = None
nUseEndTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
ItemId: "ITEMID" = None
byRestrictState: "BYTE" = None
byDurationType: "BYTE" = None
bTimeOut: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
hlsItemNo: "TBLIDX" = None
itemNo: "TBLIDX" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
dwProductID: "ITEMID" = None
itemID: "ITEMID" = None
byPlace: "BYTE" = None
byPosition: "BYTE" = None
byRank: "BYTE" = None
byDurationType: "BYTE" = None
nUseStartTime: "DBOTIME" = None
nUseEndTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
dwMudosapoint: "DWORD" = None
wResultCode: "WORD" = None
byReplaceCount: "BYTE" = None
byCreateCount: "BYTE" = None
aCreateItem = [None] * ITEM_BULK_CREATE_COUNT  # was sITEM_DATA[ITEM_BULK_CREATE_COUNT]  # ITEM_BULK_CREATE_COUNT
byUpdateCount: "BYTE" = None
aUpdateItem = [None] * ITEM_BULK_UPDATE_COUNT  # was sITEM_BASIC_DATA[ITEM_BULK_UPDATE_COUNT]  # ITEM_BULK_UPDATE_COUNT
byDeleteCount: "BYTE" = None
aDeleteItem = [None] * ITEM_BULK_DELETE_COUNT  # was sITEM_DELETE_DATA[ITEM_BULK_DELETE_COUNT]  # ITEM_BULK_DELETE_COUNT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
dwRemainMin: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
ItemId: "ITEMID" = None
byKitPlace: "BYTE" = None
byKitPos: "BYTE" = None
KitItemId: "ITEMID" = None
byKitStack: "BYTE" = None
sItemOptionSet: "sITEM_OPTION_SET" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
accountId: "ACCOUNTID" = None
characterId: "CHARACTERID" = None
qwProductId: "ITEMID" = None
wWaguCoin: "WORD" = None
wTotalWaguCoin: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        tblidx: "TBLIDX" = None
dwTotalCount: "DWORD" = None
dwSettingCount: "DWORD" = None
tWpsEndTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
itemId: "ITEMID" = None
byRestrictState: "BYTE" = None
bySealPlace: "BYTE" = None
bySealPos: "BYTE" = None
SealitemId: "ITEMID" = None
bySealStack: "BYTE" = None
bySealRemainStack: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
itemId: "ITEMID" = None
byRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
couponId: "ITEMID" = None
byGrade: "BYTE" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byCouponPlace: "BYTE" = None
byCouponPos: "BYTE" = None
byStack: "BYTE" = None
byDurationType: "BYTE" = None
nUseStartTime: "DBOTIME" = None
nUseEndTime: "DBOTIME" = None
byRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
asNameInfo = [None] * NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET  # was sEVENT_PC_NAME[NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET]
asInfo = [None] * NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET  # was sEVENT_REWARD_INFO[NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
eventTblidx: "TBLIDX" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byMascotPos: "BYTE" = None
bySealPlace: "BYTE" = None
bySealPos: "BYTE" = None
SealitemId: "ITEMID" = None
bySealStack: "BYTE" = None
sNewItemData: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wResultCode: "WORD" = None
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byInventoryType: "BYTE" = None
byCount: "BYTE" = None
aItem = [None] * NTL_MAX_SORT_ITEM  # was sITEM_SORT_DATA[NTL_MAX_SORT_ITEM]
def END_PROTOCOL():
    #------------------------------------------------------------------

    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
byScenarioCount: "BYTE" = None
asScenario = [None] * MAX_DWC_COUNT  # was sDWC_SCENARIO_DATA[MAX_DWC_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
hGm: "HOBJECT" = None
gmCharId: "CHARACTERID" = None
byTarget: "BYTE" = None  # eEVENT_REWARD_ADD_TARGET
eventTblidx: "TBLIDX" = None
dwCount: "DWORD" = None  # accounts given the reward
accountId: "ACCOUNTID" = None  # EVENT_REWARD_ADD_TARGET_CHAR: the account of the character
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack(pop)
