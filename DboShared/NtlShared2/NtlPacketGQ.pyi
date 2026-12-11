# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketGQ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketGQ.h` (2435 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)
from NtlHlsItem import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)


class eOPCODE_GQ(IntEnum):
    GQ_OPCODE_BEGIN = 38000

    GQ_NOTIFY_SERVER_BEGIN = GQ_OPCODE_BEGIN

    GQ_LOAD_PC_DATA_REQ = auto()
    GQ_ITEM_CREATE_REQ = auto()
    GQ_ITEM_MOVE_REQ = auto()
    GQ_ITEM_MOVE_STACK_REQ = auto()
    GQ_ITEM_UPDATE_REQ = auto()
    GQ_ITEM_DELETE_REQ = auto()
    GQ_ITEM_EQUIP_REPAIR_REQ = auto()
    GQ_ITEM_REPAIR_REQ = auto()
    GQ_ITEM_DUR_DOWN = auto()
    GQ_ITEM_DUR_UPDATE_REQ = auto()
    GQ_ITEM_USE_REQ = auto()
    GQ_ITEM_UPGRADE_REQ = auto()
    GQ_ITEM_IDENTIFY_REQ = auto()
    GQ_ITEM_CREATE_EX_REQ = auto()  # 아이템 생성 확장형(여러개 생성 가능)
    GQ_ITEM_DELETE_EX_REQ = auto()  # 아이템 삭제 확장형(여러개 삭제 가능)
    GQ_ITEM_AUTO_EQUIP_REQ = auto()  # 아이템 자동 장착(Quest에서 사용)
    GQ_ITEM_AUTO_EQUIP_ROLLBACK_REQ = auto()  # 아이템 자동 장착 RollBack(Quest에서 사용)

    GQ_ITEM_PICK_REQ = auto()
    GQ_ZENNY_PICK_REQ = auto()

    GQ_SKILL_ADD_REQ = auto()
    GQ_SKILL_DEL_REQ = auto()
    GQ_SKILL_UPDATE_REQ = auto()
    GQ_SKILL_UPGRADE_REQ = auto()
    GQ_SKILL_RP_BONUS_SETTING_REQ = auto()
    GQ_SKILL_LOAD_REQ = auto()
    GQ_BUFF_ADD_REQ = auto()
    GQ_BUFF_DEL_REQ = auto()
    GQ_BUFF_UPDATE_REQ = auto()
    GQ_BUFF_LOAD_REQ = auto()
    GQ_HTB_SKILL_LOAD_REQ = auto()
    GQ_HTB_SKILL_ADD_REQ = auto()

    GQ_PC_UPDATE_POSITION_REQ = auto()
    GQ_PC_UPDATE_EXP_REQ = auto()
    GQ_PC_UPDATE_LPEPRP_REQ = auto()
    GQ_PC_UPDATE_LEVEL_REQ = auto()
    GQ_SAVE_PC_DATA_REQ = auto()
    GQ_SAVE_SKILL_DATA_REQ = auto()
    GQ_SAVE_HTB_DATA_REQ = auto()
    GQ_SAVE_BUFF_DATA_REQ = auto()

    GQ_PC_EXIT = auto()
    #GQ_MAKE_AUTH_KEY_REQ,	//

    GQ_SHOP_BUY_REQ = auto()
    GQ_SHOP_SELL_REQ = auto()

    GQ_LOAD_PC_BANK_DATA_REQ = auto()
    GQ_BANK_MOVE_REQ = auto()
    GQ_BANK_MOVE_STACK_REQ = auto()
    GQ_BANK_ZENNY_REQ = auto()
    GQ_BANK_BUY_REQ = auto()
    GQ_BANK_ADD_WITH_COMMAND_REQ = auto()
    GQ_BANK_ITEM_DELETE_REQ = auto()

    GQ_PARTY_LOOTING_ITEM_REQ = auto()
    GQ_PARTY_LOOTING_ZENNY_REQ = auto()

    GQ_PC_UPDATE_BIND_REQ = auto()
    GQ_CHAR_CONVERT_CLASS_REQ = auto()
    GQ_CHAR_CONVERT_GENDER_NFY = auto()

    GQ_UPDATE_CHAR_ZENNY_REQ = auto()
    GQ_UPDATE_CHAR_NETPY_REQ = auto()
    GQ_UPDATE_CHAR_WAGUPOINT_REQ = auto()

    GQ_QUEST_ITEM_CREATE_REQ = auto()  # 퀘스트 아이템 생성
    GQ_QUEST_ITEM_DELETE_REQ = auto()  # 퀘스트 아이템 삭제
    GQ_QUEST_ITEM_MOVE_REQ = auto()  # 퀘스트 아이템 이동
    GQ_QUEST_PROGRESS_DATA_CREATE_REQ = auto()  # 퀘스트 진행 정보 생성
    GQ_QUEST_PROGRESS_DATA_DELETE_REQ = auto()  # 퀘스트 진행 정보 삭제
    GQ_QUEST_COMPLETE_DATA_UPDATE_REQ = auto()  # 퀘스트 완료 정보 업데이트
    GQ_QUEST_DATA_RESET_REQ = auto()  # 퀘스트 정보를 지정된 범위만큼 리셋한다.
    GQ_QUEST_STATE_UPDATE_REQ = auto()  # 상태의 변경
    GQ_QUEST_TSP_UPDATE_REQ = auto()  # TS 포인터의 변경
    GQ_QUEST_EXCEPTION_TIMER_UPDATE_REQ = auto()  # 예외 타이머의 등록 및 삭제-> 등록 및 삭제??
    GQ_QUEST_SSM_UPDATE_REQ = auto()  # 메모리 슬롯의 업데이트
    GQ_QUEST_SERVER_EVENT_UPDATE_REQ = auto()  # 서버 이벤트 데이터의 업데이트
    GQ_QUEST_EXC_CLIENT_GROUP_REQ = auto()  # 클라이언트 실행 그룹 아이디
    GQ_QUEST_INFO_UPDATE_REQ = auto()  # 퀘스트 정보 출력 데이터의 업데이트

    GQ_QUICK_SLOT_UPDATE_REQ = auto()  # QuikSlot Add or Update
    GQ_QUICK_SLOT_DEL_REQ = auto()

    GQ_SAVE_SPAWNED_SUMMON_PET_DATA_REQ = auto()  # 소환되어 있는 summon pet의 저장
    GQ_SAVE_SPAWNED_ITEM_PET_DATA_REQ = auto()  # 소환되어 있는 item pet의 저장
    GQ_DELETE_SPAWNED_SUMMON_PET_DATA_REQ = auto()  # 소환되어 있는 summon pet의 삭제
    GQ_DELETE_SPAWNED_ITEM_PET_DATA_REQ = auto()  # 소환되어 있는 item pet의 삭제
    GQ_LOAD_SPAWNED_PET_DATA_REQ = auto()  # 소환되어 있는 펫 정보 요청
    GQ_DELETE_ALL_TEMPORARY_PET_DATA_REQ = auto()  # 임시로 저장된 펫 정보의 삭제

    GQ_CHAR_PUNISH_REQ = auto()

    GQ_TRADE_REQ = auto()
    GQ_TUTORIAL_HINT_UPDATE_REQ = auto()

    GQ_BALL_ITEM_PICK_REQ = auto()
    GQ_BALL_ITEM_PARTY_PICK_REQ = auto()
    GQ_BALL_ITEM_REWARD_REQ = auto()

    GQ_PRIVATESHOP_ITEM_BUYING_REQ = auto()  #  [7/2/2007 SGpro]
    GQ_PRIVATESHOP_ITEM_INSERT_REQ = auto()  #  [7/2/2007 SGpro]
    GQ_PRIVATESHOP_ITEM_DELETE_REQ = auto()  #  [7/2/2007 SGpro]
    GQ_PRIVATESHOP_ITEM_UPDATE_REQ = auto()  #  [7/2/2007 SGpro]
    GQ_PRIVATESHOP_SHOP_LOADING_REQ = auto()  #  [7/2/2007 SGpro]
    GQ_PRIVATESHOP_CREATE_REQ = auto()  #  [7/4/2007 SGpro]
    GQ_PRIVATESHOP_UPDATE_REQ = auto()  #  [7/4/2007 SGpro]

    GQ_RANKBATTLE_SCORE_UPDATE_REQ = auto()  # RankBattle Score Update
    GQ_TUTORIAL_DATA_UPDATE_REQ = auto()  # Tutorial Data Update

    GQ_TMQ_DAYRECORD_RESET_REQ = auto()  # DayRecord 리셋 요청
    GQ_TMQ_DAYRECORD_UPDATE_REQ = auto()  # DayRecord 기록 요청
    GQ_TMQ_DAYRECORD_LIST_REQ = auto()  # DayRecord 리스트 요청(게시판)
    GQ_TMQ_DAYRECORD_REQ = auto()  # DayRecord 요청

    GQ_MAIL_START_REQ = auto()
    GQ_MAIL_SEND_REQ = auto()
    GQ_MAIL_READ_REQ = auto()
    GQ_MAIL_DEL_REQ = auto()
    GQ_MAIL_RETURN_REQ = auto()
    GQ_MAIL_RELOAD_REQ = auto()
    GQ_MAIL_LOAD_REQ = auto()
    GQ_MAIL_ITEM_RECEIVE_REQ = auto()
    GQ_MAIL_LOCK_REQ = auto()
    GQ_MAIL_EVENT_SEND_REQ = auto()
    GQ_MAIL_MULTI_DEL_REQ = auto()

    GQ_CHAR_AWAY_REQ = auto()

    GQ_CHAR_KEY_UPDATE_REQ = auto()

    GQ_PORTAL_START_REQ = auto()
    GQ_PORTAL_ADD_REQ = auto()

    GQ_WAR_FOG_UPDATE_REQ = auto()

    GQ_ITEM_UPGRADE_ALL_REQ = auto()

    GQ_UPDATE_PLAYER_REPUTATION_REQ = auto()

    GQ_GUILD_BANK_LOAD_REQ = auto()
    GQ_GUILD_BANK_MOVE_REQ = auto()
    GQ_GUILD_BANK_MOVE_STACK_REQ = auto()
    GQ_GUILD_BANK_ZENNY_REQ = auto()

    GQ_SHOP_ITEM_IDENTIFY_REQ = auto()

    GQ_BUDOKAI_DATA_REQ = auto()
    GQ_BUDOKAI_INIT_DATA_REQ = auto()
    GQ_BUDOKAI_UPDATE_STATE_REQ = auto()
    GQ_BUDOKAI_UPDATE_MATCH_STATE_REQ = auto()
    GQ_BUDOKAI_UPDATE_CLEAR_REQ = auto()
    GQ_RANKPOINT_RESET_REQ = auto()
    GQ_RANKBATTLE_ALLOW_REQ = auto()

    # 천하제일무도회 개인
    GQ_BUDOKAI_INDIVIDUAL_ALLOW_REGISTER_REQ = auto()
    GQ_BUDOKAI_JOIN_INDIVIDUAL_REQ = auto()
    GQ_BUDOKAI_LEAVE_INDIVIDUAL_REQ = auto()
    GQ_BUDOKAI_INDIVIDUAL_SELECTION_REQ = auto()
    GQ_BUDOKAI_INDIVIDUAL_LIST_REQ = auto()
    GQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ = auto()  # 토너먼트 진출자 추가
    GQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_LIST_REQ = auto()  # 토너먼트 진출자 리스트 요청
    GQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_MATCH_RESULT_REQ = auto()  # 토너먼트 경기 결과 추가
    GQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_MATCH_RESULT_REQ = auto()  # 토너먼트 경기 결과 리스트 요청

    # 천하제일무도회 팀
    GQ_BUDOKAI_TEAM_ALLOW_REGISTER_REQ = auto()
    GQ_BUDOKAI_JOIN_TEAM_REQ = auto()
    GQ_BUDOKAI_LEAVE_TEAM_REQ = auto()
    GQ_BUDOKAI_LEAVE_TEAM_MEMBER_REQ = auto()
    GQ_BUDOKAI_TEAM_SELECTION_REQ = auto()
    GQ_BUDOKAI_TEAM_LIST_REQ = auto()
    GQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ = auto()  # 토너먼트 진출팀 추가
    GQ_BUDOKAI_TOURNAMENT_TEAM_ENTRY_LIST_REQ = auto()  # 토너먼트 진출팀 리스트 요청
    GQ_BUDOKAI_TOURNAMENT_TEAM_ADD_MATCH_RESULT_REQ = auto()  # 토너먼트 경기 결과 추가
    GQ_BUDOKAI_TOURNAMENT_TEAM_MATCH_RESULT_REQ = auto()  # 토너먼트 경기 결과 리스트 요청

    GQ_BUDOKAI_JOIN_INFO_REQ = auto()  # 참가 정보 요청
    GQ_BUDOKAI_JOIN_STATE_REQ = auto()  # 참가 상태 요청
    GQ_BUDOKAI_HISTORY_WRITE_REQ = auto()  # 개인전 season history 저장 요청
    GQ_BUDOKAI_HISTORY_WINNER_PLAYER_REQ = auto()  # 해당 season 의 player info 요청
    GQ_BUDOKAI_JOIN_STATE_LIST_REQ = auto()  # 참가 상태 리스트 요청
    GQ_BUDOKAI_SET_OPEN_TIME_REQ = auto()  # Set Open Time

    GQ_MATCH_REWARD_REQ = auto()  # 경기 보상

    GQ_SCOUTER_ITEM_SELL_REQ = auto()  # 스카우터를 통한 아이템 판매

    GQ_SHOP_EVENTITEM_BUY_REQ = auto()  # [7/14/2008 SGpro]
    GQ_SHOP_GAMBLE_BUY_REQ = auto()  # [7/14/2008 SGpro]

    GQ_BUDOKAI_UPDATE_MUDOSA_POINT_REQ = auto()
    GQ_ITEM_REPLACE_REQ = auto()  # [7/23/2008 SGpro]

    GQ_UPDATE_SP_POINT_REQ = auto()

    GQ_UPDATE_MARKING_REQ = auto()  # 칭호 [9/10/2008 SGpro]

    GQ_SKILL_BUY_REQ = auto()
    GQ_SKILL_INIT_REQ = auto()
    GQ_SKILL_ONE_RESET_REQ = auto()

    GQ_RECIPE_REG_REQ = auto()
    GQ_HOIPOIMIX_JOB_SET_REQ = auto()
    GQ_HOIPOIMIX_JOB_RESET_REQ = auto()
    GQ_HOIPOIMIX_ITEM_MAKE_REQ = auto()

    GQ_RUNTIME_PCDATA_SAVE_NFY = auto()

    GQ_ITEM_STACK_UPDATE_REQ = auto()
    GQ_DOJO_BANK_HISTORY_REQ = auto()
    GQ_DOJO_BANK_ZENNY_UPDATE_REQ = auto()

    GQ_WORLD_SCHEDULE_SET_REQ = auto()

    GQ_SWITCH_CHILD_ADULT = auto()
    GQ_SET_CHANGE_CLASS_AUTHORITY = auto()
    GQ_ITEM_CHANGE_ATTRIBUTE_REQ = auto()

    GQ_CHANGE_NETP_REQ = auto()

    GQ_ITEM_CHANGE_DURATIONTIME_REQ = auto()

    GQ_SHOP_NETPYITEM_BUY_REQ = auto()

    GQ_GM_COMMAND_LOG_REQ = auto()

    GQ_DURATION_ITEM_BUY_REQ = auto()
    GQ_DURATION_RENEW_REQ = auto()

    GQ_CASHITEM_HLSHOP_REFRESH_REQ = auto()
    GQ_CASHITEM_INFO_REQ = auto()
    GQ_CASHITEM_MOVE_REQ = auto()  # 인벤으로 이동
    GQ_CASHITEM_DEL_REQ = auto()  # 사용시 삭제
    GQ_CASHITEM_UNPACK_REQ = auto()  # 한개가 여러개의 정보로 변경
    GQ_CASHITEM_BUY_REQ = auto()  # 아이템 추가

    GQ_GMT_UPDATE_REQ = auto()

    GQ_PC_DATA_LOAD_REQ = auto()
    GQ_PC_ITEM_LOAD_REQ = auto()
    GQ_PC_SKILL_LOAD_REQ = auto()
    GQ_PC_BUFF_LOAD_REQ = auto()
    GQ_PC_HTB_LOAD_REQ = auto()
    GQ_PC_QUEST_ITEM_LOAD_REQ = auto()
    GQ_PC_QUEST_COMPLETE_LOAD_REQ = auto()
    GQ_PC_QUEST_PROGRESS_LOAD_REQ = auto()
    GQ_PC_QUICK_SLOT_LOAD_REQ = auto()
    GQ_PC_SHORTCUT_LOAD_REQ = auto()
    GQ_PC_ITEM_RECIPE_LOAD_REQ = auto()
    GQ_PC_GMT_LOAD_REQ = auto()

    GQ_TENKAICHIDAISIJYOU_SERVERDATA_REQ = auto()
    GQ_TENKAICHIDAISIJYOU_PERIODEND_REQ = auto()
    GQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ = auto()
    GQ_TENKAICHIDAISIJYOU_BUY_REQ = auto()

    GQ_QUICK_TELEPORT_INFO_LOAD_REQ = auto()
    GQ_QUICK_TELEPORT_UPDATE_REQ = auto()
    GQ_QUICK_TELEPORT_DEL_REQ = auto()
    GQ_QUICK_TELEPORT_USE_REQ = auto()

    GQ_PC_ITEM_COOL_TIME_LOAD_REQ = auto()
    GQ_SAVE_ITEM_COOL_TIME_DATA_REQ = auto()

    GQ_ACCOUNT_BANN = auto()

    GQ_CHARTITLE_SELECT_REQ = auto()
    GQ_CHARTITLE_ADD_REQ = auto()
    GQ_CHARTITLE_DELETE_REQ = auto()

    GQ_CASHINFOREFRESH_REQ = auto()
    GQ_CASHITEM_SEND_GIFT_REQ = auto()

    GQ_PC_MASCOT_LOAD_REQ = auto()
    GQ_MASCOT_REGISTER_REQ = auto()
    GQ_MASCOT_DELETE_REQ = auto()
    GQ_MASCOT_SKILL_ADD_REQ = auto()
    GQ_MASCOT_SKILL_UPDATE_REQ = auto()
    GQ_MASCOT_SKILL_UPGRADE_REQ = auto()
    GQ_MASCOT_FUSION_REQ = auto()
    GQ_MASCOT_SAVE_DATA_REQ = auto()

    GQ_MATERIAL_DISASSEMBLE_REQ = auto()

    GQ_INVISIBLE_COSTUME_UPDATE_REQ = auto()

    GQ_ITEM_SOCKET_INSERT_BEAD_REQ = auto()
    GQ_ITEM_SOCKET_DESTROY_BEAD_REQ = auto()

    GQ_CASHITEM_PUBLIC_BANK_ADD_REQ = auto()
    GQ_ITEM_EXCHANGE_REQ = auto()
    GQ_EVENT_COIN_ADD_REQ = auto()
    GQ_WAGUWAGUMACHINE_COIN_INCREASE_REQ = auto()
    GQ_CHARACTER_RENAME_REQ = auto()
    GQ_ITEM_CHANGE_OPTION_REQ = auto()
    GQ_ITEM_UPGRADE_WORK_REQ = auto()
    GQ_DYNAMIC_FIELD_SYSTEM_COUNTING_REQ = auto()

    GQ_ITEM_SEAL_REQ = auto()
    GQ_ITEM_SEAL_EXTRACT_REQ = auto()

    GQ_DRAGONBALL_SCRAMBLE_NFY = auto()

    GQ_ITEM_UPGRADE_BY_COUPON_REQ = auto()
    GQ_ITEM_GRADEINIT_BY_COUPON_REQ = auto()

    GQ_EVENT_REWARD_LOAD_REQ = auto()
    GQ_EVENT_REWARD_SELECT_REQ = auto()
    GQ_MASCOT_SEAL_SET_REQ = auto()
    GQ_MASCOT_SEAL_CLEAR_REQ = auto()

    GQ_GM_LOG = auto()

    GQ_INVENTORY_SORT_REQ = auto()

    GQ_SKY_DUNGEON_LIMITED_UPDATE_REQ = auto()

    GQ_DWC_LIMITED_UPDATE_REQ = auto()
    GQ_DWC_SCENARIO_UPDATE_REQ = auto()

    GQ_EVENT_REWARD_ADD_REQ = auto()

    GQ_OPCCODE_END_DUMMY = auto()
    GQ_OPCODE_END = GQ_OPCCODE_END_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_GQ(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(push, 1)
#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    byServerChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
dwConnectingUserKey: "DWORD" = None
#char			achAuthKey[NTL_MAX_SIZE_AUTH_KEY];
startResetQID: "QUESTID" = None
endResetQID: "QUESTID" = None
dwGMTCurTime: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
srcItemId: "ITEMID" = None
dstItemId: "ITEMID" = None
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
charId: "CHARACTERID" = None
srcItemId: "ITEMID" = None
dstItemId: "ITEMID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
byStackCount1: "BYTE" = None
byStackCount2: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
npcHandle: "HOBJECT" = None
charId: "CHARACTERID" = None
byCount: "BYTE" = None
dwZenny: "DWORD" = None
asItemData = [None] * EQUIP_SLOT_TYPE_COUNT  # was sITEM_REPAIR[EQUIP_SLOT_TYPE_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
npcHandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
sItemData: "sITEM_REPAIR" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byDur = [None] * NTL_MAX_EQUIP_ITEM_SLOT  # was BYTE[NTL_MAX_EQUIP_ITEM_SLOT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
itemhandle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
byDur: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
hItem: "HOBJECT" = None
itemId: "ITEMID" = None
byStack: "BYTE" = None
dwItemUseEventId: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None  # CHARID
itemID: "ITEMID" = None  # 업그레이드 할 아이템의 아이디		-> Grade 업데이트
stonitemID: "ITEMID" = None  # 스톤 아이디							-> 삭제,스택변경
byStack: "BYTE" = None  # 스톤 사용후 스택갯수					-> 변경될 스택
byGrade: "BYTE" = None  # 변경될 그레이드						-> 변경될 그레이드
byItemPlace: "BYTE" = None  # 업그레이드 할 아이템의 컨테이너 위치
byItemPos: "BYTE" = None  # 업그레이드 할 아이템의 위치
byStonPlace: "BYTE" = None  # 호이포이스톤 컨테이너 위치
byStonPos: "BYTE" = None  # 호이포이스톤 위치
bType: "bool" = None  # true 삭제 false 업그레이드
byBattleAttribute: "BYTE" = None  # 업데이트 할 속성
idCoreItem: "ITEMID" = None
byCorePlace: "BYTE" = None
byCorePos: "BYTE" = None
byCoreStack: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
itemId: "ITEMID" = None
dwZeni: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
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
byRequestType: "BYTE" = None  # 아이템 생성 타입 eITEM_CREATE_TYPE
uSubData: "uITEM_DELETE_SUB_DATA" = None  # 추가 정보
byItemCount: "BYTE" = None  # 아이템 갯수
aItem = [None] * 1  # was sITEM_DELETE_DATA[1]  # 아이템 정보
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sTSMSerial: "sTSM_SERIAL" = None
sItem: "sITEM_AUTO_EQUIP_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sTSMSerial: "sTSM_SERIAL" = None
sItem: "sITEM_AUTO_EQUIP_ROLLBACK_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
bIsNew: "bool" = None  # 1: 생성 0: 업데이트(겹치기)
sItemData: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None  #dwOrgZenny + dwBonusZenny
dwOrgZenny: "DWORD" = None  #원래 받을 Zenny
dwBonusZenny: "DWORD" = None  #추가 획득 Zenny
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bySlot: "BYTE" = None
skillId: "TBLIDX" = None
byRpBonusType: "BYTE" = None
byNewClass: "BYTE" = None
dwZenny: "DWORD" = None
dwSP: "DWORD" = None
bySkillFrom: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
bySkillIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sSkill: "sSKILL_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
oldSkillId: "TBLIDX" = None
newSkillId: "TBLIDX" = None
bySlot: "BYTE" = None
byRpBonusType: "BYTE" = None
bIsRpBonusAuto: "bool" = None
dwSP: "DWORD" = None
bForced: "bool" = None
bForMax: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
skillId: "TBLIDX" = None
bySkillSlotIndex: "BYTE" = None
byRpBonusType: "BYTE" = None
bIsRpBonusAuto: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
sBuff: "sBUFF_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
buffIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
sourceTblidx: "TBLIDX" = None
sBuff: "sBUFF_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
skillId: "TBLIDX" = None
skillIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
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
charId: "CHARACTERID" = None
dwEXP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwLP: "DWORD" = None
dwEP: "DWORD" = None
dwRP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byLevel: "BYTE" = None
dwEXP: "DWORD" = None
dwSP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sPcData: "sPC_DATA" = None
serverChangeInfo: "sDBO_SERVER_CHANGE_INFO" = None
dwAddPlayTime: "DWORD" = None
IP = [None] * NTL_MAX_LENGTH_OF_IP_ADDRESS  # was char[NTL_MAX_LENGTH_OF_IP_ADDRESS]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bySkillCount: "BYTE" = None
asSkill = [None] * NTL_MAX_PC_HAVE_SKILL  # was sSKILL_DATA[NTL_MAX_PC_HAVE_SKILL]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bySkillCount: "BYTE" = None
asHTBSkill = [None] * NTL_HTB_MAX_PC_HAVE_HTB_SKILL  # was sHTB_SKILL_DATA[NTL_HTB_MAX_PC_HAVE_HTB_SKILL]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byBuffCount: "BYTE" = None
asBuff = [None] * DBO_MAX_BUFF_CHARACTER_HAS  # was sBUFF_DATA[DBO_MAX_BUFF_CHARACTER_HAS]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
eCharLeavingType: "eCHARLEAVING_TYPE" = None
lastServerFarmId: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    # BEGIN_PROTOCOL(GQ_MAKE_AUTH_KEY_REQ)
    # HOBJECT					handle;
    # ACCOUNTID				accountId;
    # CHARACTERID				charId;
    # BYTE					byNewState;
    # char					achAuthKey[NTL_MAX_SIZE_AUTH_KEY];
    # END_PROTOCOL()
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpchandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwMoney: "DWORD" = None
byBuyCount: "BYTE" = None
sInven = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_INVEN[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpchandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwMoney: "DWORD" = None
bySellCount: "BYTE" = None
sInven = [None] * NTL_MAX_SELL_SHOPPING_CART  # was sSHOP_SELL_INVEN[NTL_MAX_SELL_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
npchandle: "HOBJECT" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
srcItemId: "ITEMID" = None
dstItemId: "ITEMID" = None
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
charId: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
srcItemID: "ITEMID" = None
dstItemID: "ITEMID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
byStackCount1: "BYTE" = None
byStackCount2: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
npchandle: "HOBJECT" = None  # NpcHandle
charId: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
dwZenny: "DWORD" = None  # 빼거나 넣을 액수
bIsSave: "bool" = None  # 1 은 넣을 경우 0 은 빼는경우
dwPlayerZeni: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
npchandle: "HOBJECT" = None
accountID: "ACCOUNTID" = None
byMerchantTab: "BYTE" = None
byMerchantPos: "BYTE" = None
dwZenny: "DWORD" = None
itemNo: "TBLIDX" = None  # Template Number
charId: "CHARACTERID" = None  # Owner Serial
byPlace: "BYTE" = None  # eCONTAINER_TYPE
byPosition: "BYTE" = None
byRank: "BYTE" = None  # 0 1 2 3 //창고종류로 쓸것임
byDurationType: "BYTE" = None
nUseStartTime: "DBOTIME" = None
nUseEndTime: "DBOTIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemNo: "TBLIDX" = None  # Template Number
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
hItem: "HOBJECT" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        # The item owner can be found out with using 'sItemData.charId'.
        # 아이템을 가질 플레이어는 'sItemData.charId'로 알아낼 수 있다.
        # by YOSHIKI(2007-03-09)
        itemhandle: "HOBJECT" = None
bIsNew: "bool" = None  # 1: 생성 0: 업데이트(겹치기)
sItemData: "sITEM_DATA" = None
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
charId: "CHARACTERID" = None
byBindType: "BYTE" = None
bindWorldId: "WORLDID" = None
bindObjectTblidx: "TBLIDX" = None
vBindLoc: "sVECTOR3" = None
vBindDir: "sVECTOR3" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byClass: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
byGender: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
bIsNew: "bool" = None
byStuffUpdateType: "BYTE" = None
byZennyChangeType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwPoints: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwPoints: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byRequestType: "BYTE" = None
uSubData: "uQUEST_ITEM_UPDATE_SUB_DATA" = None
byItemCount: "BYTE" = None
aItems: "sQUEST_ITEM_UPDATE_DATA" = None

def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byRequestType: "BYTE" = None
uSubData: "uQUEST_ITEM_UPDATE_SUB_DATA" = None
byItemCount: "BYTE" = None
aItems: "sQUEST_ITEM_UPDATE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwSrcTblidx: "TBLIDX" = None  # 아이템이 없을 경우 INVALID_TBLIDX
bySrcPos: "BYTE" = None  # 이동되기 전의 원본의 위치
dwDestTblidx: "TBLIDX" = None  # 아이템이 없을 경우 INVALID_TBLIDX
byDestPos: "BYTE" = None  # 이동되기 전의 목적지의 위치
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
progressInfo: "sPROGRESS_QUEST_INFO" = None
bIsComplete: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
questID: "QUESTID" = None  # 퀘스트 아이디
bySlotId: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
questID: "QUESTID" = None
byCompleteStatus: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
bCompleteQuestData: "bool" = None  # 완료 정보 삭제 여부
bProgressQuestData: "bool" = None  # 진행 정보 삭제 여부
startResetQID: "QUESTID" = None  # 삭제 범위
endResetQID: "QUESTID" = None  # 삭제 범위
byCount: "BYTE" = None  # Data갯수
asData = [None] * eCOMPLETE_QUEST_QUEST_STRUCT_COUNT  # was sCOMPLETE_QUEST_BIT_INFO[eCOMPLETE_QUEST_QUEST_STRUCT_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 상태의 변경
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
wTSState: "WORD" = None  # 변경 할 상태 값
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # TS 포인터의 변경
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
sMainTSP: "sMAIN_TSP" = None  # TS 포인터
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 예외 타이머의 업데이트
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
sExceptTimerSlot: "sEXCEPT_TIMER_SLOT" = None  # 예외 타이머 정보
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 메모리 슬롯의 업데이트
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
byIdx: "BYTE" = None
dwValue: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 서버 이벤트 데이터의 업데이트
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
sSvrEvt: "sSTOC_EVT_DB_DATA" = None  # Server Event Data
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 강제 이동 포인터의 업데이트
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
tgExcCGroup: "NTL_TS_TG_ID" = None  # 실행할 클라이언트 그룹 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 퀘스트 정보 출력 데이터의 업데이트
        handle: "HOBJECT" = None
dwTimeStamp: "DWORD" = None
charId: "CHARACTERID" = None
qId: "QUESTID" = None  # Trigger ID(Quest ID)
tcId: "NTL_TS_TC_ID" = None  # Trigger Container ID
taId: "NTL_TS_TA_ID" = None  # Trigger Action ID
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
tblidx: "TBLIDX" = None
bySlotID: "BYTE" = None  # QuickSlot 아이디
byType: "BYTE" = None  # 아이템인가 스킬인가 소셜액숀인가?
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemID: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bySlotID: "BYTE" = None  # QuickSlot 아이디
bIsServer: "bool" = None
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
byPetIndex: "BYTE" = None
byAvatarType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
byPetIndex: "BYTE" = None
byAvatarType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
ownerCharId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
byQueryType: "BYTE" = None
charTargetID: "CHARACTERID" = None  # target CharID
AccountTargetID: "ACCOUNTID" = None  # Target AccountID
byPunishType: "BYTE" = None  # Punish Type
dwPunishAmount: "DWORD" = None  # How Many Day or Minutes
awchGMCharName = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]  # GM Char Name
bDateOption: "bool" = None  # 0: Day 1: Minutes
bIsOn: "bool" = None
serverFarmID: "SERVERFARMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
charID: "CHARACTERID" = None
dstcharID: "CHARACTERID" = None  # 옮겨질 캐릭터 아이디
byGiveCount: "BYTE" = None
byTakeCount: "BYTE" = None
asGiveData = [None] * TRADE_INVEN_MAX_COUNT  # was sTRADE_INVEN[TRADE_INVEN_MAX_COUNT]
asTakeData = [None] * TRADE_INVEN_MAX_COUNT  # was sTRADE_INVEN[TRADE_INVEN_MAX_COUNT]
dwGiveZenny: "DWORD" = None  # 줄 제니
dwTakeZenny: "DWORD" = None  # 받을 제니
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
dwTutorialHint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
aBallIdx = [None] * NTL_ITEM_MAX_DRAGONBALL  # was TBLIDX[NTL_ITEM_MAX_DRAGONBALL]
junkBallIdx: "TBLIDX" = None
sItemData: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
itemhandle: "HOBJECT" = None
aBallIdx = [None] * NTL_ITEM_MAX_DRAGONBALL  # was TBLIDX[NTL_ITEM_MAX_DRAGONBALL]
junkBallIdx: "TBLIDX" = None
partyID: "PARTYID" = None
byCount: "BYTE" = None
aCharID = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
asEmpty = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sEMPTY_INVEN[NTL_MAX_MEMBER_IN_PARTY]
sItemData: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None  # Object Handle
charID: "CHARACTERID" = None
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
charID_From: "CHARACTERID" = None
charID_To: "CHARACTERID" = None
dwAllZenny: "DWORD" = None
byCount: "BYTE" = None
asPrivateShopItemPos = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sPRIVATESHOP_ITEM_POS_DATA[NTL_MAX_BUY_SHOPPING_CART]
asEmpty = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sINVEN_ITEM_POS_DATA[NTL_MAX_BUY_SHOPPING_CART]
byPrivateShopState: "BYTE" = None  #샵 상태에 따라 후처리가 달라진다(아이템 사기, 흥정 즉시 아이템 사기)
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
sPrivateShopEmpty: "sPRIVATESHOP_ITEM_POS_DATA" = None
sInventoryItemPos: "sINVEN_ITEM_POS_DATA" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
sItemPos: "sPRIVATESHOP_ITEM_POS_DATA" = None
sInventoryEmpty: "sINVEN_ITEM_POS_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
dwAfterZenny: "DWORD" = None
dwBeforeZenny: "DWORD" = None
byFromPos: "BYTE" = None
byToPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
nCashShopStartTime: "__int64" = None  #유료 샵이 된 날짜
nCashShopEndTime: "__int64" = None  #유료 샵 만료일
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
wcPrivateShopName = [None] * NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1]
wcNotice = [None] * NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1]
bIsOwnerEmpty: "bool" = None  #true이면 주인이 자리를 비운것
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
byBattleMode: "BYTE" = None  # eRANKBATTLE_MODE 0:개인 1:파티
sScoreInfo: "sRANKBATTLE_SCORE_INFO" = None
dwMudosaPoint: "DWORD" = None  # 무도사 포인트 : update 값이 MAX_MUDOSA_POINT 보다 클 경우 무도사 포인트 값을 MAX_MUDOSA_POINT로 설정한다.
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bTutorialFlag: "bool" = None  # 튜토리얼 플래그 값
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwDay: "DWORD" = None  # 년월일 (ex.20071116) 과 같이 전송됨
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None  # eTIMEQUEST_DIFFICULTY
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        worldId: "WORLDID" = None  # res 에서 TMQ 에 재 접근 하기 위함
partyId: "PARTYID" = None  # res 에서 TMQ 에 재 접근 및 확인을 하기 위함
tmqTblidx: "TBLIDX" = None  # tmq tblidx
byDifficult: "BYTE" = None  # difficult
dwClearTime: "DWORD" = None  # Clear Time
byMode: "BYTE" = None  # eTIMEQUEST_MODE
wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
byMemberCount: "BYTE" = None
asMemberId = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
tmqTblidx: "TBLIDX" = None
byDifficult: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        tmqTblidx: "TBLIDX" = None
roomId: "ROOMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
wszName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 받을 캐릭 이름
byMailType: "BYTE" = None  # eMAIL_TYPE
sItemData: "sINVEN_ITEM_POS_DATA" = None  # 아이템정보
dwZenny: "DWORD" = None  # Req or Give Zenny
byDay: "BYTE" = None  # Valid expiration date up to 10 days
wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 받을 캐릭 이름
byTextSize: "BYTE" = None
wszText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]  # 메일내용
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
bIsSchedule: "bool" = None  # 스케줄에 의한 리로드 인가 유저 요청인가? 0:User 1:스케줄
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
byCount: "BYTE" = None
aMailID = [None] * NTL_MAX_MAIL_SLOT_COUNT  # was MAILID[NTL_MAX_MAIL_SLOT_COUNT]  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None
charID: "CHARACTERID" = None
mailID: "MAILID" = None
sInven: "sEMPTY_INVEN" = None
byMailType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
mailID: "MAILID" = None  # 메일 아이디
bIsLock: "bool" = None  # Lock 1: Unlock: 0
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
targetCharID: "CHARACTERID" = None
byMailType: "BYTE" = None  # eMAIL_TYPE
bySenderType: "BYTE" = None
sItemData: "sITEM_DATA" = None  # 아이템정보
dwZenny: "DWORD" = None  # Req or Give Zenny
byDay: "BYTE" = None  # 유효만료날짜 최대 10일
wszSenderName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 캐릭 이름
byTextSize: "BYTE" = None
wszText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]  # 메일내용
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
charID: "CHARACTERID" = None
byCount: "BYTE" = None
aMailID = [None] * NTL_MAX_COUNT_OF_MULTI_DEL  # was MAILID[NTL_MAX_COUNT_OF_MULTI_DEL]  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
bIsAway: "bool" = None  # AwayOn 1: Off: 0
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
accountID: "ACCOUNTID" = None
byCount: "BYTE" = None
asData = [None] * NTL_SHORTCUT_MAX_COUNT  # was sSHORTCUT_UPDATE_DATA[NTL_SHORTCUT_MAX_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
charID: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
charID: "CHARACTERID" = None
PortalID: "PORTALID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        contentsTblidx: "TBLIDX" = None
charID: "CHARACTERID" = None
sInfo: "sCHAR_WAR_FOG_FLAG" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
aItemID = [None] * NTL_ITEM_UPGRADE_EQUIP_COUNT  # was ITEMID[NTL_ITEM_UPGRADE_EQUIP_COUNT]
abyGrade = [None] * NTL_ITEM_UPGRADE_EQUIP_COUNT  # was BYTE[NTL_ITEM_UPGRADE_EQUIP_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
dwReputation: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charID: "CHARACTERID" = None
guildID: "GUILDID" = None
hNpcHandle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hNpcHandle: "HOBJECT" = None
guildID: "GUILDID" = None
charId: "CHARACTERID" = None
srcItemID: "ITEMID" = None
dstItemId: "ITEMID" = None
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
charId: "CHARACTERID" = None
guildID: "GUILDID" = None
srcItemID: "ITEMID" = None
dstItemID: "ITEMID" = None
hSrcItem: "HOBJECT" = None
hDstItem: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDstPlace: "BYTE" = None
byDstPos: "BYTE" = None
byStackCount1: "BYTE" = None
byStackCount2: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
npchandle: "HOBJECT" = None  # NpcHandle
charId: "CHARACTERID" = None
guildID: "GUILDID" = None
dwZenny: "DWORD" = None  # 빼거나 넣을 액수
bIsSave: "bool" = None  # 1 은 넣을 경우 0 은 빼는경우
byType: "BYTE" = None  # eDBO_GUILD_ZENNY_UPDATE_TYPE 변경주체
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                bIsFirstUpdate: "bool" = None  # true : 서버를 처음 가동하여 DB에 데이타가 없는 경우, false : 새로운 시즌을 시작하게된 경우
sInitData: "sBUDOKAI_UPDATEDB_INITIALIZE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Main State
        sStateData: "sBUDOKAI_STATE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 개인전 및 팀전 State
        byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
sStateData: "sBUDOKAI_MATCHSTATE_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byMinLevel: "BYTE" = None
byMaxLevel: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bAllow: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bAllow: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
fPoint: "float" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        # pc의 진행 상태를 업데이트 하기 위한 정보
        byWinnerJoinResult: "BYTE" = None  # = BUDOKAI_JOIN_RESULT_MINORMATCH
byLoserResultCondition: "BYTE" = None  # JoinResult 값이 byLoserResultCondition인 모든 레코드의 JoinState를 byLoserJoinState로 바꾼는다.
byLoserJoinState: "BYTE" = None  # = BUDOKAI_JOIN_STATE_DROPOUT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wJoinId: "WORD" = None
byMatchIndex: "BYTE" = None

# pc의 진행 상태를 업데이트 하기 위한 정보
byWinnerJoinResult: "BYTE" = None  # = BUDOKAI_JOIN_RESULT_ENTER_32
byLoserResultCondition: "BYTE" = None  # JoinResult 값이 byLoserResultCondition인 모든 레코드의 JoinState를 byLoserJoinState로 바꾼는다.
byLoserJoinState: "BYTE" = None  # = BUDOKAI_JOIN_STATE_DROPOUT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                sMatchData: "sBUDOKAI_TOURNAMENT_MATCH_DATA" = None

# pc의 진행 상태를 업데이트 하기 위한 정보
byWinnerJoinResult: "BYTE" = None  # eBUDOKAI_JOIN_RESULT
byLoserResultCondition: "BYTE" = None  # JoinResult 값이 byLoserResultCondition인 모든 레코드의 JoinState를 byLoserJoinState로 바꾼는다.
byLoserJoinState: "BYTE" = None  # = BUDOKAI_JOIN_STATE_DROPOUT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                bAllow: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
byMemberCount: "BYTE" = None
aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
fPoint: "float" = None
aTeamInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TEAM_POINT_INFO[NTL_MAX_MEMBER_IN_PARTY]  # 게임서버에서 사용하기 위한 정보
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 팀 리더의 취소
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 팀 멤버의 취소
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
fPoint: "float" = None  # 삭제 포인트
wszMemberName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        # pc의 진행 상태를 업데이트 하기 위한 정보
        byWinnerJoinResult: "BYTE" = None  # = BUDOKAI_JOIN_RESULT_MINORMATCH
byLoserResultCondition: "BYTE" = None  # JoinResult 값이 byLoserResultCondition인 모든 레코드의 JoinState를 byLoserJoinState로 바꾼는다.
byLoserJoinState: "BYTE" = None  # = BUDOKAI_JOIN_STATE_DROPOUT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wJoinId: "WORD" = None
byMatchIndex: "BYTE" = None

# pc의 진행 상태를 업데이트 하기 위한 정보
byWinnerJoinResult: "BYTE" = None  # = BUDOKAI_JOIN_RESULT_ENTER16
byLoserResultCondition: "BYTE" = None  # JoinResult 값이 byLoserResultCondition인 모든 레코드의 JoinState를 byLoserJoinState로 바꾼는다.
byLoserJoinState: "BYTE" = None  # = BUDOKAI_JOIN_STATE_DROPOUT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                sMatchData: "sBUDOKAI_TOURNAMENT_MATCH_DATA" = None

# pc의 진행 상태를 업데이트 하기 위한 정보
byWinnerJoinResult: "BYTE" = None  # eBUDOKAI_JOIN_RESULT
byLoserResultCondition: "BYTE" = None  # JoinResult 값이 byLoserResultCondition인 모든 레코드의 JoinState를 byLoserJoinState로 바꾼는다.
byLoserJoinState: "BYTE" = None  # = BUDOKAI_JOIN_STATE_DROPOUT
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                handle: "HOBJECT" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bIsClientReq: "bool" = None  # true : 클라이언트의 요청(res 전송), false : 게임 서버의 요청(nfy 전송)
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byBudokaiType: "BYTE" = None
byMatchType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wSeasonCount: "WORD" = None  # 해당 season 의 player info 요청
byBudokaiType: "BYTE" = None  # eBUDOKAI_TYPE
byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
byJoinResult: "BYTE" = None  # JoinResult 보다 크거나 같은 값만 로드한다.
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byState: "BYTE" = None  # eBUDOKAI_STATE
tmOpenTime: "BUDOKAITIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hPc: "HOBJECT" = None
charId: "CHARACTERID" = None
byReqType: "BYTE" = None
dwMudosaPoint: "DWORD" = None  # plus point
byItemCount: "BYTE" = None  # create count Max Count 3EA
aItems = [None] * MAX_BUDOKAI_MATCH_REWARD_ITEM_COUNT  # was sITEM_DATA[MAX_BUDOKAI_MATCH_REWARD_ITEM_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwZenny: "DWORD" = None
itemId: "ITEMID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [7/14/2008 SGpro]
        handle: "HOBJECT" = None
hNpchandle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwMudosaPoint: "DWORD" = None
byBuyCount: "BYTE" = None
byDeleteItemCount: "BYTE" = None
sInven = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_INVEN[NTL_MAX_BUY_SHOPPING_CART]
asDeleteItem = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sITEM_DELETE_DATA[NTL_MAX_BUY_SHOPPING_CART]
byUpdateCount: "BYTE" = None
aUpdateItem = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sITEM_BASIC_DATA[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [7/14/2008 SGpro]
        handle: "HOBJECT" = None
hNpchandle: "HOBJECT" = None
charId: "CHARACTERID" = None
bIsZeni: "bool" = None
dwPoint: "DWORD" = None
sInven: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
dwMudosaPoint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [7/23/2008 SGpro]
        byItemProcessType: "BYTE" = None  #eITEM_PROCESS_TYPE
handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sDeleteItem: "sITEM_DELETE_DATA" = None
sCreateItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dwSpPoint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
#	sMARKING				sMarking;
byContentsType: "BYTE" = None  # eMARKING_CONTENTS_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
hNpchandle: "HOBJECT" = None
bySellType: "BYTE" = None
skillId: "TBLIDX" = None
bySlot: "BYTE" = None
byRpBonusType: "BYTE" = None
byNewClass: "BYTE" = None
dwZenny: "DWORD" = None
dwSP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
dwSP: "DWORD" = None
dwZenny: "DWORD" = None
bySkillResetMethod: "BYTE" = None  # 0 = init by npc / 1 = init by item / 2 = init by class change
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
skillIndex: "BYTE" = None
dwAddSP: "DWORD" = None
newSkillTblidx: "TBLIDX" = None
itemId: "ITEMID" = None
byRpBonusType: "BYTE" = None
bRpBonusAuto: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
hNpchandle: "HOBJECT" = None
byRecipeType: "BYTE" = None
dwZeni: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
hNpchandle: "HOBJECT" = None
byRecipeType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 아이템 만들기
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
objHandle: "HOBJECT" = None
recipeTblidx: "TBLIDX" = None
dwMixExp: "DWORD" = None  # Subject to change Exp
byMixLevel: "BYTE" = None  # Level changed
bIsNew: "bool" = None  # If the item is true if the nested generate false
dwSpendZenny: "DWORD" = None
sCreateData: "sITEM_DATA" = None  # Produced item
byCount: "BYTE" = None
asData = [None] * DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM  # was sITEM_BASIC_DATA[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]
dwExpGained: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charID: "CHARACTERID" = None
dwExp: "DWORD" = None
worldTblidx: "TBLIDX" = None
worldId: "WORLDID" = None
vLoc: "sVECTOR3" = None
vDir: "sVECTOR3" = None
dwAddPlayTime: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
hItem: "HOBJECT" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
byStackCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
guildId: "GUILDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        guildId: "GUILDID" = None
dwZenny: "DWORD" = None  # 빼거나 넣을 액수
bIsSave: "bool" = None  # 1 은 넣을 경우 0 은 빼는경우
byType: "BYTE" = None  # eDBO_GUILD_ZENNY_UPDATE_TYPE 변경주체
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sInfo: "sSCHEDULE_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
hSubject: "HOBJECT" = None
bIsAdult: "bool" = None
sTSMSerial: "sTSM_SERIAL" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
hSubject: "HOBJECT" = None
bCanChangeClass: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
byBattleAttribute: "BYTE" = None
dwZeni: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountID: "ACCOUNTID" = None
charId: "CHARACTERID" = None
handle: "HOBJECT" = None
netP: "NETP" = None
byUpdateType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
netpyPoint: "NETP" = None
byBuyCount: "BYTE" = None
sInven = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_INVEN[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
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
accountId: "ACCOUNTID" = None
byPayType: "BYTE" = None
dwPayAmount: "DWORD" = None
hItemHandle: "HOBJECT" = None
sData: "sITEM_DURATION" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        serverFarmId: "SERVERFARMID" = None
szAccountID = [None] * NTL_MAX_SIZE_USERID + 1  # was char[NTL_MAX_SIZE_USERID + 1]
szCommand = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was char[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
szTargetCharName = [None] * NTL_MAX_SIZE_MOB_NAME + 1  # was char[NTL_MAX_SIZE_MOB_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
qwProductId: "QWORD" = None
sData: "sSHOP_BUY_INVEN" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
qwProductId: "QWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
qwProductId: "QWORD" = None
byCount: "BYTE" = None  # UnPack해서 넣어줄 아이템 숫자
asInfo = [None] * 1  # was sCASHITEM_BRIEF[1]  # UnPack해서 나올 CASHITEM
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
accountId: "ACCOUNTID" = None
characterId: "CHARACTERID" = None
HLSitemTblidx: "TBLIDX" = None
byCount: "BYTE" = None  # UnPack해서 넣어줄 아이템 숫자
dwPrice: "DWORD" = None
dwDuration: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
hPc: "HOBJECT" = None
sUpdateData: "sGAME_MANIA_TIME_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
dwGMTCurTime: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------


    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bDBConnect: "BOOL" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
awchItemName = [None] * DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1]
byClassType: "BYTE" = None
byTabType: "BYTE" = None
byItemType: "BYTE" = None
byMinLevel: "BYTE" = None
byMaxLevel: "BYTE" = None
byRank: "BYTE" = None
uiPage: "int" = None
bySortType: "BYTE" = None
bIsSystem: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
nItem: "QWORD" = None
bySenderType: "BYTE" = None
byMailType: "BYTE" = None
chSystem = [None] * 70 + 1  # was char[70 + 1]
chText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was char[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
nExpiredMinutes: "int" = None
nFee: "int" = None
nHandle: "HOBJECT" = None
bList: "BOOL" = None
itemId: "ITEMID" = None
dwPrice: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
nItem: "QWORD" = None
itemId: "ITEMID" = None
#	BYTE			byMailType;
#	BYTE			bySenderType;
#	char			chSystem[70 + 1];
#	char			chText[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1];
#	long long		nExpiredMinutes;
#	HOBJECT			nHandle;
#	unsigned int	nFee;
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byServerChannelIndex: "BYTE" = None
byServerIndex: "BYTE" = None
charId: "CHARACTERID" = None
accountId: "ACCOUNTID" = None
nItem: "QWORD" = None
itemId: "ITEMID" = None
dwZeni: "DWORD" = None  #zeni from player
def END_PROTOCOL():
    #------------------------------------------------------------------

    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
asData: "sQUICK_TELEPORT_INFO" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
bySlot: "BYTE" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
bySlot: "BYTE" = None
sData: "sSHOP_SELL_INVEN" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
charId: "CHARACTERID" = None
byItemCoolTimeCount: "BYTE" = None
aItemCoolTimeData = [None] * NTL_MAX_ITEM_COOL_DOWN  # was sDBO_ITEM_COOL_TIME[NTL_MAX_ITEM_COOL_DOWN]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        gmAccountID: "ACCOUNTID" = None
targetAccountID: "ACCOUNTID" = None
szReason = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was char[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
byDuration: "BYTE" = None  #in days. 255 = perma
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
charTitle: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
charTitle: "TBLIDX" = None
TitleIndexFlag = [None] * NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG  # was BYTE[NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
charTitle: "TBLIDX" = None
TitleIndexFlag = [None] * NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG  # was BYTE[NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
SenderCharId: "CHARACTERID" = None
SenderAccountId: "ACCOUNTID" = None
SenderServerFarmId: "BYTE" = None
wchSenderName = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
wchDestName = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
DestServerFarmId: "SERVERFARMID" = None
dwIdxHlsTable: "TBLIDX" = None
byCount: "BYTE" = None
dwDuration: "DWORD" = None
dwPrice: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
tblidx: "TBLIDX" = None
slotId: "SLOTID" = None
byRank: "BYTE" = None
dwVP: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
slotId: "SLOTID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
slotId: "SLOTID" = None
skillTblidx: "TBLIDX" = None
byMascotIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
slotId: "SLOTID" = None
skillTblidx: "TBLIDX" = None
byMascotIndex: "BYTE" = None
byItemCount: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
slotId: "SLOTID" = None
skillTblidx: "TBLIDX" = None
byMascotIndex: "BYTE" = None
byItemPos: "BYTE" = None
byItemPlace: "BYTE" = None
itemID: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bIsSuccess: "bool" = None
byNewRank: "BYTE" = None
dwMaxVP: "DWORD" = None
nextMascotTblidx: "TBLIDX" = None
byMascotIndex: "BYTE" = None
byOfferingMascotIndex: "BYTE" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byItemCount: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
byCount: "BYTE" = None
slotId = [None] * GMT_MAX_PC_HAVE_MASCOT  # was SLOTID[GMT_MAX_PC_HAVE_MASCOT]
dwVp = [None] * GMT_MAX_PC_HAVE_MASCOT  # was DWORD[GMT_MAX_PC_HAVE_MASCOT]
dwExp = [None] * GMT_MAX_PC_HAVE_MASCOT  # was DWORD[GMT_MAX_PC_HAVE_MASCOT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
sDeleteItem: "sITEM_DELETE_DATA" = None
byCount: "BYTE" = None
asCreateItem = [None] * ITEM_DISASSEMBLE_MAX_RESULT  # was sITEM_DATA[ITEM_DISASSEMBLE_MAX_RESULT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
bInvisibleCostume: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
        accountID: "ACCOUNTID" = None
charId: "CHARACTERID" = None
handle: "HOBJECT" = None
dwProductId: "ITEMID" = None
hlsItemNo: "TBLIDX" = None
itemNo: "TBLIDX" = None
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
        hPc: "HOBJECT" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
byIncreaseCoin: "BYTE" = None
spellCastingInfoId: "ITEMID" = None
byCoinType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
accountId: "ACCOUNTID" = None
characterId: "CHARACTERID" = None
qwProductId: "QWORD" = None
wWaguCoin: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
byPlace: "BYTE" = None
byPos: "BYTE" = None
itemId: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
bIsSuccessful: "bool" = None
bNeedToDestroyItem: "bool" = None
bCoreItemUse: "bool" = None
itemId: "ITEMID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byItemGrade: "BYTE" = None
stoneId: "ITEMID" = None
byStonePlace: "BYTE" = None
byStonePos: "BYTE" = None
byStoneStack: "BYTE" = None
coreId: "ITEMID" = None
byCorePlace: "BYTE" = None
byCorePos: "BYTE" = None
byCoreStack: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        ServerFarmId: "SERVERFARMID" = None
byChannelId: "SERVERCHANNELID" = None
tblidx: "TBLIDX" = None
nAddCount: "int" = None
dwSettingCount: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
itemId: "ITEMID" = None
byRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bStart: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None
couponId: "ITEMID" = None
byGrade: "BYTE" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byCouponPlace: "BYTE" = None
byCouponPos: "BYTE" = None
byDurationType: "BYTE" = None
nUseStartTime: "DBOTIME" = None
nUseEndTime: "DBOTIME" = None
byRestrictState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
eventTblidx: "TBLIDX" = None
sItem: "sITEM_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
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
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
itemId: "ITEMID" = None  # sealed mascot item, deleted
sMascotData: "sMASCOT_DATA_EX" = None  # the mascot it held, byIndex = new mascot slot
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byLogType: "BYTE" = None
charId: "CHARACTERID" = None
wchBuffer = [None] * 1024  # was WCHAR[1024]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
charId: "CHARACTERID" = None
byInventoryType: "BYTE" = None
byCount: "BYTE" = None
aItem = [None] * NTL_MAX_SORT_ITEM  # was sITEM_SORT_DATA[NTL_MAX_SORT_ITEM]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
byEnterCount: "BYTE" = None
dwEnterDay: "DWORD" = None  # YYYYMMDD of the daily period (resets at 04:00)
def END_PROTOCOL():

    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
byEnterCount: "BYTE" = None
dwEnterDay: "DWORD" = None  # YYYYMMDD of the daily period
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
dwcTblidx: "TBLIDX" = None
byMissionIndex: "BYTE" = None
byRewardGrade: "BYTE" = None
wClearCount: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hGm: "HOBJECT" = None  # the gm that gets the answer, INVALID_HOBJECT: no answer
gmCharId: "CHARACTERID" = None
byTarget: "BYTE" = None  # eEVENT_REWARD_ADD_TARGET
eventTblidx: "TBLIDX" = None
accountId: "ACCOUNTID" = None  # EVENT_REWARD_ADD_TARGET_CHAR: INVALID_ACCOUNTID looks awchCharName up
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this

    # #pragma pack(pop)
