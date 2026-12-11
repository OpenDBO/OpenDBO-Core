# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketGN.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketGN.h` (535 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPacketGN.h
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

from NtlPacketGU import *  # noqa: F403 (it is fine)


#------------------------------------------------------------------
#	Protocol enumeration
#------------------------------------------------------------------
class eOPCODE_GN(IntEnum):
    GN_OPCODE_BEGIN = 36000

    GN_GAME_DATA_RES = GN_OPCODE_BEGIN  # 현재까지의 게임 데이타 전송
    GN_CHAR_SPAWN_REQ = auto()  # 오브젝트 생성 요청 : ex) 동적 캐릭터등 게임서버의 필요한 캐릭터 생성 요청

    GN_WORLD_CREATED_NFY = auto()  # 월드 생성 알림
    GN_WORLD_DESTROYED_NFY = auto()  # 월드 삭제 알림
    GN_OBJECT_CREATED_NFY = auto()  # 오브젝트 생성 알림
    GN_OBJECT_DESTROYED_NFY = auto()  # 오브젝트 삭제 알림
    GN_OBJECT_WORLD_ENTERED = auto()  # 오브젝트 월드 진입 알림
    GN_OBJECT_WORLD_LEAVED = auto()  # 오브젝트 월드 삭제 알림

    GN_PREPARE_ENTER_GAME = auto()  # 오브젝트 생성을 요청하라고 지시
    GN_ENTER_GAME_RES = auto()  # 오브젝트 진입 응답
    GN_LEAVE_GAME_RES = auto()  # 게임 진입 요청
    GN_ENTER_WORLD_RES = auto()  # 오브젝트 월드 진입 응답
    GN_LEAVE_WORLD_RES = auto()  # 오브젝트 월드 진입 요청

    GN_CHAR_MOVE = auto()  # 이동
    GN_CHAR_DEST_MOVE = auto()  # 목적지이동
    GN_CHAR_CHANGE_HEADING = auto()  # 방향 회전
    GN_CHAR_FOLLOW_MOVE = auto()  # 따라가기
    GN_CHAR_JUMP = auto()  # 점프
    GN_CHAR_JUMP_END = auto()  # 점프 끝
    GN_CHAR_FIGHTMODE = auto()  # 공격모드
    GN_CHAR_MOVE_SYNC = auto()  # 이동 동기화 ( PUSH등에 의한 이동 위치 변경에 사용 )
    GN_CHAR_CHANGE_DIRECTION_ON_FLOATING = auto()  # 캐릭터 점프/falling 때의 바라보는 방향

    GN_CHAR_ACTION_ATTACK = auto()  # 액션 결과
    GN_CHAR_ACTION_SKILL = auto()  # 스킬 결과
    GN_CHAR_ACTION_ITEM = auto()  # 아이템 사용 결과
    GN_CHAR_ACTION_HTB = auto()  # HTB
    GN_CHAR_TARGET_SELECT = auto()  # 타겟 설정 ( Game -> NPC )
    GN_CHAR_TARGET_FACING = auto()  # 타겟 설정 ( Game -> NPC )
    GN_CHAR_TARGET_LOST_NFY = auto()
    GN_CHAR_KEEP_AGGRO = auto()  # 도발
    GN_CHAR_CHANGE_AGGRO = auto()  # Aggro 강제 조작
    GN_CHAR_ERASE_AGGRO_AROUND_ME = auto()  # 자기 주위의 NPC/Mob에서 자신의 aggro 정보를 삭제
    GN_CHAR_START_ESCORT_REQ = auto()  # 에스코트 시작
    GN_CHAR_STOP_ESCORT_NFY = auto()  # 에스코트 종료 ( 포기등에 의해 )

    GN_BUFF_REGISTERED = auto()  # 버프 생성
    GN_BUFF_DROPPED = auto()  # 버프 소멸
    GN_EFFECT_AFFECTED = auto()  # DoT, HoT 등

    GN_UPDATE_CHAR_STATE = auto()  # 오브젝트 상태 업데이트
    GN_UPDATE_CHAR_ASPECT_STATE = auto()  # 오브젝트 특수 상태 업데이트
    GN_UPDATE_CHAR_CONDITION = auto()  # 오브젝트
    GN_UPDATE_CHAR_LEVEL = auto()  # 오브젝트 레벨 업데이트
    GN_UPDATE_CHAR_LP = auto()  # LP 업데이트
    GN_UPDATE_CHAR_EP = auto()  # EP 업데이트
    GN_UPDATE_CHAR_LP_EP = auto()  # LP/EP 업데이트
    GN_UPDATE_CHAR_SPEED = auto()  # 스피드 업데이트
    GN_UPDATE_CHAR_SCALE = auto()  # 오브젝트 scale 업데이트

    GN_SERVER_COMMAND = auto()  # 서버 커맨드
    GN_TS_SERVER_EVENT = auto()  # TS 서버 이벤트
    GN_TQS_SERVER_EVENT = auto()

    GN_BOT_SKILL_RES = auto()  # 스킬 사용 [2/12/2008 SGpro]

    GN_SKILL_TARGET_LIST_REQ = auto()
    GN_SKILL_COOL_TIME_STARTED_NFY = auto()  # 스킬의 cool time이 시작되었음을 알림
    GN_SKILL_CONFUSE_TARGET_NFY = auto()  # Confuse 상태일 때의 공격 대상 알림
    GN_SKILL_TERROR_COURSE_CHANGE_NFY = auto()  # Terror 상태일 때 방향 전환 알림

    GN_CHAR_TELEPORT_RES = auto()  # [8/4/2008 SGpro]

    GN_WPS_SERVER_EVENT = auto()  # deprecate
    GN_SEND_TQS_EVENT = auto()
    GN_SEND_WPS_EVENT = auto()

    GN_MONSTER_TRANSFORMED_NFY = auto()

    GN_SCRIPT_ITEM_USE = auto()  # 스크립 관련 아이템을 사용함

    GN_CHANGE_SPS_SCENE_REQ = auto()

    GN_WORLD_ADD_BOT_NFY = auto()

    GN_PET_ATTACK_TARGET_NFY = auto()  # 펫의 전투 참여

    GN_CHAR_TARGET_CHANGED_NFY = auto()  # 타겟 변경 알림

    GN_UPDATE_CHAR_MAX_LP = auto()
    GN_UPDATE_CHAR_MAX_EP = auto()

    GN_OPCODE_DUMMY = auto()
    GN_OPCODE_END = GN_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_GN(wOpCode) -> "char": ...
#------------------------------------------------------------------


#------------------------------------------------------------------
#	Define protocol structure
#------------------------------------------------------------------
# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySpawnType: "BYTE" = None  # mob, npc ?
tblidx: "TBLIDX" = None
worldID: "WORLDID" = None
vLoc: "sVECTOR3" = None
vDir: "sVECTOR3" = None
byMoveType: "BYTE" = None
pathTblidx: "TBLIDX" = None
fPathPointRange: "float" = None
fMoveRange: "float" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sWorldInfo: "sWORLD_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        worldID: "WORLDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
worldID: "WORLDID" = None
sObjectInfo: "sOBJECT_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
worldID: "WORLDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
worldID: "WORLDID" = None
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
objType: "BYTE" = None
union
    struct
        sNpcProfile: "sNPC_PROFILE" = None
        sNpcState: "sCHARSTATE" = None
    struct
        sMobProfile: "sMOB_PROFILE" = None
        sMobState: "sCHARSTATE" = None
    struct
        sPetProfile: "sPET_PROFILE" = None
        sPetState: "sCHARSTATE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
worldID: "WORLDID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):

        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                def END_PROTOCOL_IDENTITY():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                        def END_PROTOCOL_IDENTITY():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                                def END_PROTOCOL_IDENTITY():
                                    #------------------------------------------------------------------
                                    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                                        def END_PROTOCOL_IDENTITY():
                                            #------------------------------------------------------------------
                                            def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                                                def END_PROTOCOL_IDENTITY():
                                                    #------------------------------------------------------------------
                                                    def BEGIN_PROTOCOL(arg0):
                                                        handle: "HOBJECT" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
vCurLoc: "sVECTOR3" = None
vCurDir: "sVECTOR3" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

        def END_PROTOCOL_IDENTITY():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                def END_PROTOCOL_IDENTITY():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        handle: "HOBJECT" = None
hSubject: "HOBJECT" = None
hTarget: "HOBJECT" = None
byAttackResult: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
dwLpEpEventId: "DWORD" = None
skillId: "TBLIDX" = None
byRpBonusType: "BYTE" = None  # eDBO_RP_BONUS_TYPE
hAppointedTarget: "HOBJECT" = None
bIsSkillHarmful: "bool" = None
bySkillResultCount: "BYTE" = None
aSkillResult = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was sSKILL_RESULT[NTL_MAX_NUMBER_OF_SKILL_TARGET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
itemTblidx: "TBLIDX" = None
bySkillResultCount: "BYTE" = None
aSkillResult = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was sSKILL_RESULT[NTL_MAX_NUMBER_OF_SKILL_TARGET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

        def END_PROTOCOL_IDENTITY():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hSubject: "HOBJECT" = None
hTarget: "HOBJECT" = None
wResultValue: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
hProvoker: "HOBJECT" = None
wAggroValue: "WORD" = None
effectCode: "eSYSTEM_EFFECT_CODE" = None  # 추가 [4/1/2008 SGpro]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
hProvoker: "HOBJECT" = None
byAggroChangeType: "BYTE" = None  # eDBO_AGGRO_CHANGE_TYPE
wValue: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
hSource: "HOBJECT" = None
byEscortType: "BYTE" = None
bShared: "bool" = None
partyID: "PARTYID" = None
byTriggerType: "BYTE" = None
tid: "NTL_TS_T_ID" = None
sTSMSerial: "sTSM_SERIAL" = None  # TSM을 접근하기 위한 키값
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
hSource: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
hCaster: "HOBJECT" = None
wEffectCode: "WORD" = None
wResultCode: "WORD" = None
fActualArgument1: "float" = None
fActualArgument2: "float" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hHandle: "HOBJECT" = None
hCaster: "HOBJECT" = None
bySourceType: "BYTE" = None
tblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

        def END_PROTOCOL_IDENTITY():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                def END_PROTOCOL_IDENTITY():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                        def END_PROTOCOL_IDENTITY():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

                                def END_PROTOCOL_IDENTITY():
                                    #------------------------------------------------------------------
                                    def BEGIN_PROTOCOL(arg0):
                                        hSubject: "HOBJECT" = None
byLevel: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wCurLP: "WORD" = None
wMaxLP: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wCurEP: "WORD" = None
wMaxEP: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
wCurLp: "WORD" = None
wMaxLp: "WORD" = None
wCurEp: "WORD" = None
wMaxEp: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

        def END_PROTOCOL_IDENTITY():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hSubject: "HOBJECT" = None
fScale: "float" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
wCommandLen: "WORD" = None
achCommand = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was CHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
hTarget: "HOBJECT" = None
byTriggerType: "BYTE" = None
teid: "NTL_TS_EVENT_ID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
eventID: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL_IDENTITY(arg0, arg1):

        def END_PROTOCOL_IDENTITY():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hSubject: "HOBJECT" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
hAttacker: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # [8/4/2008 SGpro]
        handle: "HOBJECT" = None
wResultCode: "WORD" = None
vNewLoc: "sVECTOR3" = None
vNewDir: "sVECTOR3" = None
# NPC의 Bot은 다른 World로 이동하지 않는다.
# 그래서 sWORLD_INFO를 Game->Npc로 보내지 않는다[8/5/2008 SGpro]
# sWORLD_INFO				sWorldInfo;
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byEvtType: "BYTE" = None  # eWPS_EVENT_TYPE
hTarget: "HOBJECT" = None  # 추후 삭제
byObjType: "BYTE" = None  # eOBJTYPE
targetTblidx: "TBLIDX" = None
eventID: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byEventType: "BYTE" = None  # eSSD_SCRIPT_TYPE : SSD_SCRIPT_TYPE_SPS | SSD_SCRIPT_TYPE_AIS 만 사용
worldId: "WORLDID" = None
hTarget: "HOBJECT" = None
byTargetType: "BYTE" = None
targetTblidx: "TBLIDX" = None
eventId: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byEventType: "BYTE" = None  # eSSD_SCRIPT_TYPE : SSD_SCRIPT_TYPE_SPS | SSD_SCRIPT_TYPE_AIS 만 사용
hTarget: "HOBJECT" = None
eventId: "DWORD" = None

# 추가 정보 : 필요에 따라 사용
worldId: "WORLDID" = None
wpsTblidx: "TBLIDX" = None
byTargetType: "BYTE" = None
targetTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
newTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None  # target object
hPc: "HOBJECT" = None
itemTblidx: "TBLIDX" = None
byScriptType: "BYTE" = None  # eSSD_SCRIPT_TYPE : sps or sps
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
targetTblidx: "TBLIDX" = None
dwPlayScript: "DWORD" = None
dwPlayScene: "DWORD" = None
worldId: "WORLDID" = None
wpsTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        worldID: "WORLDID" = None
byObjectType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
wMaxLp: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
wMaxEp: "WORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
