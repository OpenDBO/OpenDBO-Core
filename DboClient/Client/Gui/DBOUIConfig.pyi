# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBOUIConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DBOUIConfig.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlXMLDoc import *  # noqa: F403 (it is fine)

# 말풍선 구조체
@dataclass  # was a struct
class STeleCastBalloon:
    self.v2dOffset: "RwV2d" = None
    self.v2dSize: "RwV2d" = None
    self.strFileName: "str" = None

    def __init__(self):
        ZeroMemory(v2dOffset, len(RwV2d))
        ZeroMemory(v2dSize, len(RwV2d))

# 어느 타입의 방송창을 부를지 설정
class TELECAST_TYPE(IntEnum):
    TELECAST_TYPE_TMQ = auto()
    TELECAST_TYPE_TUTORIAL = auto()
    TELECAST_TYPE_SERVER_NOTIFY = auto()

#/ Telecast관련 UIConfig 구조체
@dataclass  # was a struct
class SUIConfigTeleCast:
    self.m_eTelecastType: "TELECAST_TYPE" = None  #/< 이전에 설정한 방송창 타입
    self.nYPos: "RwInt32" = None  #/< Y 위치
    self.v2dSize: "RwV2d" = None  #/< 크기
    self.fFadeTime: "RwReal" = None  #/< Fade 연출에 걸리는 Time
    self.strFadeFlashFile: "str" = None  #/< Fade 연출 플래시 파일명
    self.strOpeningFlashFile: "str" = None  #/< Open 연출 플래시 파일명
    self.strClosingFlashFile: "str" = None  #/< Close 연출 플래시 파일명
    self.strBackNormalFlashFile: "str" = None  #/< 일반상태 배경 플래시 파일명
    self.strBackWarnFlashFile: "str" = None  #/< 경고/위험 상태 배경 플래시 파일명
    self.fShakeFreq: "RwReal" = None  #/< Shake 연출시 초당 진동수
    self.nShakeAmp: "RwInt32" = None  #/< Shake 연출시 진폭 (픽셀 단위)
    dict mapBalloonRes  #/< 말풍선 리소스 파일명 맵
    self.fSlideStartVel: "RwReal" = None  #/< 슬라이드 시작 속도
    self.fSlideAccel: "RwReal" = None  #/< 슬라이드 가속도

    self.uiNPCID: "RwUInt32" = None  #/< NPC 테이블 ID (서버 알림창에서만 사용)
    self.fShowTime: "RwReal" = None  #/< 표시될 시간 (서버 알림창에서만 사용)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: fShakeFreq(0), nShakeAmp(0), nYPos(578), fFadeTime(5.0f), m_eTelecastType(TELECAST_TYPE_TMQ)
        v2dSize.x = 235.0
        v2dSize.y = 176.0
        fSlideStartVel = 50.0
        fSlideAccel = 20.0

dBROADCAST_SHAKE_TYPE_NUMS = 3

#
# \brief BroadCast UIConfig
@dataclass  # was a struct
class SUIConfigBroadCast:
    self.fPosXRate: "RwReal" = None  #/< X Pos Rate
    self.fPosYRate: "RwReal" = None  #/< Y Pos Rate
    self.fSlideStartVel: "RwReal" = None  #/< Sliding : 시작 속도
    self.fSlideAccelVel: "RwReal" = None  #/< Sliding : 가속도
    self.fBlendStartVel: "RwReal" = None  #/< UI Blending : 시작 속도
    self.fBlendAccelVel: "RwReal" = None  #/< UI Blending : 가속도
    self.fBlendTextStartVel: "RwReal" = None  #/< Blend text 텍스트 : 시작 속도
    self.fBlendTextAccelVel: "RwReal" = None  #/< Blend text : 가속도
    self.fIntervalTextTime: "RwReal" = None  #/< Line : 업데이트 타임
    self.fIntervalPresNum: "RwReal" = None  #/< Line : 한번에 나타날 글자 수
    self.fFadeSlidePos: "RwReal" = None  #/< Fade-Slide : 시작 OffsetX
    self.fFadeSlideStartVel: "RwReal" = None  #/< Fade-Slide : 시작 속도
    self.fFadeSlideAccelVel: "RwReal" = None  #/< Fade-Slide : 가속도
    self.fShakeXAmp = [None] * dBROADCAST_SHAKE_TYPE_NUMS  # was RwReal[dBROADCAST_SHAKE_TYPE_NUMS]  #/< ShakeX : 떨리는 폭
    self.fShakeXFreq = [None] * dBROADCAST_SHAKE_TYPE_NUMS  # was RwReal[dBROADCAST_SHAKE_TYPE_NUMS]  #/< ShakeX : 떨리는 속도
    self.fShakeYAmp = [None] * dBROADCAST_SHAKE_TYPE_NUMS  # was RwReal[dBROADCAST_SHAKE_TYPE_NUMS]  #/< ShakeY : 떨리는 폭
    self.fShakeYFreq = [None] * dBROADCAST_SHAKE_TYPE_NUMS  # was RwReal[dBROADCAST_SHAKE_TYPE_NUMS]  #/< ShakeY : 떨리는 속도

# Notify 관련 구조체
@dataclass  # was a struct
class SUIConfigNotifyPosition:
    def __init__(self, arg1):
        fActionNotify_YPosRate = 0.215
        fPublicNotify_YPosRate = 0.123
        fTerritoryNotify_YPosRate = 0.345
        fCautionNotiry_YPosRate = 0.293
        fGroupNotiry_YPosRate = .7f
        fNameNotiry_YPosRate = .6f
        fBroadcastNotiry_YPosRate = 0.345

    self.fActionNotify_YPosRate: "RwReal" = None  #/< YPos / 768;
    self.fPublicNotify_YPosRate: "RwReal" = None
    self.fTerritoryNotify_YPosRate: "RwReal" = None
    self.fCautionNotiry_YPosRate: "RwReal" = None
    self.fGroupNotiry_YPosRate: "RwReal" = None
    self.fNameNotiry_YPosRate: "RwReal" = None
    self.fBroadcastNotiry_YPosRate: "RwReal" = None

@dataclass  # was a struct
class SUIConfigLoginTerrain:
    self.bIsEnable: "RwBool" = None
    self.strTerrainName: "str" = None
    self.strTerrainFolder: "str" = None
    self.vAvatarPos: "RwV3d" = None
    self.vCameraPos: "RwV3d" = None
    self.vCameraPosAt: "RwV3d" = None
    self.fFov: "RwReal" = None

    def __init__(self, f):
        ZeroMemory(vAvatarPos, len(RwV3d))
        ZeroMemory(vCameraPos, len(RwV3d))
        ZeroMemory(vCameraPosAt, len(RwV3d))

#/ /script/UIConfig.XML 로부터 UI 설정들을 읽어와서 보관하고 있는 싱글톤 클래스
class CDBOUIConfig(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self) -> "RwBool": ...  #/< Read Config information from XML file.
    def Reflash(self) -> "RwBool": ...  #/< Reloads the information from the XML file.

    def LoadTeleCast(self, eType) -> "RwBool": ...  #/< TeleCast용 정보들을 로딩한다.
    def LoadBroadCast(self) -> "RwBool": ...  #/< BroadCast용 정보 로딩
    def LoadNotify(self) -> "RwBool": ...
    def LoadLoginTerrain(self) -> "RwBool": ...

    def GetTeleCastConfig(self) -> "SUIConfigTeleCast":  #/< TeleCast용 Config 정보를 반환한다.
        return &m_TeleCast
    def GetBroadCastConfig(self) -> "SUIConfigBroadCast":
        return &m_BroadCast
    def GetNotifyConfig(self) -> "SUIConfigNotifyPosition":
        return &m_Notify

    def GetLoginTerrain(self) -> "SUIConfigLoginTerrain":
        return &m_LoginTerrain

    # protected:  (we are all consenting adults here)
    def LoadTest(self) -> "RwBool": ...  #/< 테스트용 데이터들을 로딩한다.

    # protected:  (we are all consenting adults here)
    self.szBuf = [None] * 64  # was char[64]  #/< 사용 버퍼

    self.m_TeleCast: "SUIConfigTeleCast" = None  #/< Telecast용 설정 객체
    self.m_BroadCast: "SUIConfigBroadCast" = None  #/< BroadCast
    self.m_Notify: "SUIConfigNotifyPosition" = None  #/< Notify
    self.m_LoginTerrain: "SUIConfigLoginTerrain" = None  #/< LoginTerrain

    self.m_fCameraTargetRatio: "RwReal" = None  #/< Follow Camera의 타겟 높이 비율 (캐릭터의 키에 대한 비율) - 테스트용
