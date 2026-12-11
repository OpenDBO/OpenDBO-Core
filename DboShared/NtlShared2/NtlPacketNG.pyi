# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketNG.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketNG.h` (367 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPacketNG.h
#
#	Begin		:	2006-05-12
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlActionPattern import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)

from NtlPacketUG import *  # noqa: F403 (it is fine)


#------------------------------------------------------------------
#	Protocl enumeration
#------------------------------------------------------------------
class eOPCODE_NG(IntEnum):
    NG_OPCODE_BEGIN = 37000
    NG_HEARTBEAT = NG_OPCODE_BEGIN

    NG_GAME_DATA_REQ = auto()  # 현재 게임 데이타 전송 요청
    NG_ENTER_GAME_REQ = auto()  # 게임 진입 요청
    NG_LEAVE_GAME_REQ = auto()  # 게임 진입 요청
    NG_ENTER_WORLD_REQ = auto()  # 오브젝트 월드 진입 요청
    NG_LEAVE_WORLD_REQ = auto()  # 오브젝트 월드 진입 요청
    NG_SPS_SERVER_EVENT = auto()

    #NG_CHAR_SPAWN_RES, // 캐릭터 스폰 응답
    NG_CHAR_READY = auto()  # 캐릭터 준비 완료
    NG_CHAR_MOVE = auto()  # 캐릭터 이동
    NG_CHAR_DESTMOVE = auto()  # 캐릭터 목적지 이동
    NG_CHAR_FOLLOWMOVE = auto()  # 캐릭터 목표 이동
    NG_CHAR_CHANGE_HEADING = auto()  # 캐릭터 방향 회전

    NG_CHAR_TARGET_SELECT = auto()  # 타겟 선택
    NG_CHAR_TOGG_FIGHT = auto()  # 전투 모드
    NG_CHAR_TOGG_RUN = auto()  # 전투 모드
    NG_CHAR_TOGG_ATTACK = auto()  # 공격 시작
    NG_CHAR_TOGG_SITDOWN = auto()  # 않기

    NG_CHAR_DIALOG = auto()  # 캐릭터 대화
    NG_CHAR_DIRECT_PLAY = auto()  # 캐릭터 연출
    NG_CHAR_DIRECT_TURNING = auto()  # 탈것 turing
    NG_CHAR_SET_CONDITION = auto()  # 캐릭터 컨디션 변경
    NG_CHAR_BATTLE_MODE_NFY = auto()  # character의 battle의 시작과 종료를 알린다.

    NG_CHAR_START_ESCORT_RES = auto()
    NG_CHAR_INITIALIZE = auto()  # 캐릭터를 초기화한다 [12/13/2007 SGpro]
    NG_CHAR_SETSPEEDPERCENT = auto()  #캐릭터에 속도를 퍼센트 만큼 조정한다 [12/13/2007 SGpro]

    NG_BOT_SKILL_REQ = auto()  # 스킬 사용 [2/4/2008 SGpro]
    NG_SKILL_TARGET_LIST = auto()  # 스킬 타겟 목록 알림

    NG_BOT_BOTCAUTION_NFY = auto()  # Bot 경고 [2/20/2008 SGpro]

    NG_BOT_BOTCAUTION_HELPME_NFY = auto()  # Bot Help Me 경고 [5/27/2008 SGpro]

    NG_CHAR_DESPAWN = auto()  # Bot 디스폰 요청 [7/28/2008 SGpro]
    NG_CHAR_TELEPORT_REQ = auto()  # Bot 텔레포트 요청 [7/28/2008 SGpro]
    NG_CHAR_READY_TO_SPAWN = auto()  # [8/4/2008 SGpro]

    NG_CHAR_CHANGE_NICKNAME = auto()  # [11/6/2008 SGpro]

    NG_CHAR_MOB_ROLE_CHANGED_NFY = auto()  # [11/10/2008 SGpro]

    NG_CHAR_NONBATTLEACTIONPATTERNSET_UNITIDX_NFY = auto()

    NG_SEND_SPS_EVENT = auto()
    NG_SEND_AIS_EVENT = auto()

    NG_CHANGE_SPS_SCENE_RES = auto()

    NG_CHAR_LOC_AFTER_KNOCKDOWN_NFY = auto()
    NG_CHAR_LOC_AFTER_SLIDING_NFY = auto()
    NG_CHAR_LOC_AFTER_PUSH_NFY = auto()

    NG_OPCODE_DUMMY = auto()
    NG_OPCODE_END = NG_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_NG(wOpCode) -> "char": ...
#------------------------------------------------------------------


#------------------------------------------------------------------
#	Define protocol structure
#------------------------------------------------------------------
# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    def END_PROTOCOL():
        #------------------------------------------------------------------
        def BEGIN_PROTOCOL(arg0):
            objType: "BYTE" = None  # eOBJTYPE
union
    sNpcData: "sNPC_DATA" = None  # npc
    sMobData: "sMOB_DATA" = None  # mob
    sPetData: "sPET_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None  # 받을 캐릭터 핸들
byEventType: "BYTE" = None  # eSPS_EVENT_TYPE
byTriggerType: "BYTE" = None  # Trigger Type
eventID: "DWORD" = None  # event id
def END_PROTOCOL():
    #------------------------------------------------------------------
    #BEGIN_PROTOCOL( NG_CHAR_SPAWN_RES )
    #END_PROTOCOL()
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
vCurLoc: "sVECTOR3" = None
vCurDir: "sVECTOR3" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bHaveSecondDestLoc: "bool" = None
vSecondDestLoc: "sVECTOR3" = None
byDestLocCount: "BYTE" = None
avDestLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
fDistance: "float" = None
byMovementReason: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
vCurDir: "sVECTOR3" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bFightMode: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bRunFlag: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bAttackProgress: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bSitDown: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None  # 대화 하는 캐릭터 핸들
byDialogType: "BYTE" = None  # 대화 종류 ( eCHAR_DIALOG_TYPE )
textTblidx: "TBLIDX" = None  # 대화 내용 테이블 번호 ( INVALID 가 아니면 해당 텍스트를 찾아 출력하고, INVALID면 아래의 텍스트를 출력해 줄 것)
bIsRefSpeechTable: "bool" = None  # 스피치 테이블을 참조할 것인지
wTextLen: "WORD" = None  # 대화내용의 길이
awchText = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]  # 대화내용
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None  # 대화 하는 캐릭터 핸들
directionTblidx: "TBLIDX" = None  # 연출 테이블 인덱스
byDirectPlayType: "BYTE" = None  # 연출 타입
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None  # 탈것 handle
directionTblidx: "TBLIDX" = None  # 연출 테이블 인덱스
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None  # 대화 하는 캐릭터 핸들
dwAddCharConditionFlag: "DWORD" = None  # 추가할 캐릭터 컨디션
dwRemoveCharConditionFlag: "DWORD" = None  # 제거할 캐릭터 컨디션
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
bIsBattle: "bool" = None  # 전투중인가?
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None  # 에스코트 주체 캐릭터 ( PC )
hSource: "HOBJECT" = None  # 에스코트 대상 캐릭터 ( NPC )
wResultCode: "WORD" = None  # 응답 코드
byTriggerType: "BYTE" = None  # 트리거 타입
tid: "NTL_TS_T_ID" = None  # 실행시킬 trigger id
sTSMSerial: "sTSM_SERIAL" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [12/13/2007 SGpro]
        hSubject: "HOBJECT" = None  # 초기화하는 캐릭터 핸들
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [12/13/2007 SGpro]
        hSubject: "HOBJECT" = None  # 초기화하는 캐릭터 핸들
fPercentRunSpeed: "float" = None  # 달리는 속도 (백분률)
fPercentWalkSpeed: "float" = None  # 걷는 속도 (백분률)
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [2/4/2008 SGpro]
        handle: "HOBJECT" = None
byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
tblidxSkill: "TBLIDX" = None
hTarget: "HOBJECT" = None
# If skill effect should be applied on a target character, too, the target character must be included in both byApplyTargetCount and ahApplyTarget.
# 스킬의 타겟 캐릭터가 스킬 적용 대상인 경우에는 타겟 캐릭터도 byApplyTargetCount와 ahApplyTarget에 포함되어야 한다.
# by YOSHIKI(2007-01-12)
byApplyTargetCount: "BYTE" = None
ahApplyTarget = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was HOBJECT[NTL_MAX_NUMBER_OF_SKILL_TARGET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
# If skill effect should be applied on a target character, too, the target character must be included in both byApplyTargetCount and ahApplyTarget.
# 스킬의 타겟 캐릭터가 스킬 적용 대상인 경우에는 타겟 캐릭터도 byApplyTargetCount와 ahApplyTarget에 포함되어야 한다.
# by YOSHIKI(2007-02-22)
byApplyTargetCount: "BYTE" = None
ahApplyTarget = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was HOBJECT[NTL_MAX_NUMBER_OF_SKILL_TARGET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  #  [2/20/2008 SGpro]
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [5/27/2008 SGpro]
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
bIsRequester: "bool" = None  # true : SOS를 요청한 자
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Bot 디스폰 요청 [7/28/2008 SGpro]
        handle: "HOBJECT" = None
byTeleportType: "BYTE" = None  # 텔레포트타입
worldId: "WORLDID" = None
worldTblidx: "TBLIDX" = None
vTeleportLoc: "CNtlVector" = None
vTeleportDir: "CNtlVector" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Bot 텔레포트 요청 [7/28/2008 SGpro]
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [8/4/2008 SGpro]
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [11/6/2008 SGpro]
        handle: "HOBJECT" = None
tblidxNickName: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [11/10/2008 SGpro]
        handle: "HOBJECT" = None
byBotRoleType: "BYTE" = None  # eBOTROLETYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
unitIdx: "ACTIONPATTERN_FIELD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byEventType: "BYTE" = None  # eSSD_SCRIPT_TYPE : SSD_SCRIPT_TYPE_TS | SSD_SCRIPT_TYPE_TQS | SSD_SCRIPT_TYPE_WPS 만 사용
hSender: "HOBJECT" = None
bySenderType: "BYTE" = None  # eOBJTYPE : OBJTYPE_NPC | OBJTYPE_MOB
senderTblidx: "TBLIDX" = None
# escort event
hPc: "HOBJECT" = None
teId: "NTL_TS_EVENT_ID" = None
# tqs, wps event
worldId: "WORLDID" = None
wpsTblidx: "TBLIDX" = None
eventId: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byEventType: "BYTE" = None  # eSSD_SCRIPT_TYPE : SSD_SCRIPT_TYPE_TQS | SSD_SCRIPT_TYPE_WPS 만 사용
hSender: "HOBJECT" = None
bySenderType: "BYTE" = None  # eOBJTYPE : OBJTYPE_NPC | OBJTYPE_MOB
senderTblidx: "TBLIDX" = None
worldId: "WORLDID" = None
wpsTblidx: "TBLIDX" = None  # only wps
eventId: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None

hTarget: "HOBJECT" = None
targetTblidx: "TBLIDX" = None
dwPlayScript: "DWORD" = None
dwPlayScene: "DWORD" = None
worldId: "WORLDID" = None
wpsTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
vCurLoc: "sVECTOR3" = None
vCurDir: "sVECTOR2" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
vCurLoc: "sVECTOR3" = None
vCurDir: "sVECTOR2" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
vCurLoc: "sVECTOR3" = None
vCurDir: "sVECTOR2" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
