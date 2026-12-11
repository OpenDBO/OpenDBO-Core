# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BroadCastGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/BroadCastGui.h` (158 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: BroadCastGui.h
# Author		: Haesung Cho
# Copyright		: (주)NTL
# Date			: 2008. 10. 27
# Abstract		:
#
# Desc			: 게임 TS message, Server emergency, Mini narration을 담당하는 GUI

# #ifndef __BROAD_CAST_GUI_H__  (preprocessor? i barely know her)
__BROAD_CAST_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Client UI Config
from DBOUIConfig import *  # noqa: F403 (it is fine)

# BroadCast
from BroadCastUnit import *  # noqa: F403 (it is fine)
from NtlPLAccelController import *  # noqa: F403 (it is fine)

# Client gui
from SurfaceGui import *  # noqa: F403 (it is fine)

dBROAD_BALLOON_SHAPE_NUMS = 3
dBROAD_BALLOON_BTS_DEFAULT_IMG = "BTS_Default.png"
dBROAD_BALLOON_BE_DEFAULT_IMG = "BE_Default.png"
dBROAD_HTML_TEXT_STANDARD = 33
dBROAD_HTML_TEXT_LARGE_WIDTH = 286
dBROAD_HTML_TEXT_SMALL_WIDTH = 143
dBROAD_HTML_TEXT_HEIGHT = 55
dBROAD_HTML_TEXT_LARGE_POSITION_X = -325
dBROAD_HTML_TEXT_SMALL_POSITION_X = -185
dBROAD_HTML_TEXT_POSITION_Y = 60

# 전방 선언
CNtlPLAccelController = object  # forward declaration (python: "what is a forward declaration")
CBroadCastUnit = object  # forward declaration (python: "what is a forward declaration")

# unit deque define
deqBroadUnit = list

#
# \ingroup client
class CBroadCastGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    # 브로드캐스트 GUI의 상태
    class eBroadState(IntEnum):
        STATE_DIRECTION_IN_START = auto()  # 나탄나는 연출 시작
        STATE_DIRECTION_IN = auto()  # 나타나는 연출 중
        STATE_DIRECTION_IN_END = auto()  # 나타나는 연출 끝			- 슬라이드의 경우 말풍선을 띄워준다.
        STATE_OPEN = auto()  # 열린 상태
        STATE_DIRECTION_OUT_START = auto()  # 사라지는 연출 시작		- 슬라이드의 경우 말풍선을 닫는다.
        STATE_DIRECTION_OUT = auto()  # 사라지는 연출 중
        STATE_DIRECTION_OUT_END = auto()  # 사라지는 연출 끝
        STATE_CLOSE = auto()  # 닫힌 상태

        STATE_NUMS = auto()
        INVALID_STATE = 0xFF

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # Updates
    def Update(self, fElapsed) -> "VOID": ...
    def UpdateDirectionInStart(self, fElapsed) -> "VOID": ...
    def UpdateDirectionIn(self, fElapsed) -> "VOID": ...
    def UpdateDirectionInEnd(self, fElapsed) -> "VOID": ...
    def UpdateOpen(self, fElapsed) -> "VOID": ...
    def UpdateDirectionOutStart(self, fElapsed) -> "VOID": ...
    def UpdateDirectionOut(self, fElapsed) -> "VOID": ...
    def UpdateDirectionOutEnd(self, fElapsed) -> "VOID": ...
    def UpdateClose(self, fElapsed) -> "VOID": ...

    # HandleEvents
    def HandleEvents(self, msg) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # Interfaces
    def SetState(self, byState) -> "VOID": ...
    def SetCurUnitData(self, byMsgType, vecList) -> "VOID": ...
    def SetCurMsgData(self, unit) -> "VOID": ...
    def SetHtmlString(self, pString, nSize) -> "VOID": ...
    def SaveCurUnitData(self) -> "VOID": ...
    def DeleteDeqUnit(self, byMsgType) -> "VOID": ...
    def DeleteDeqUnitAll(self) -> "VOID": ...
    def ShowBalloon(self, byBalloonShape, bSmall=False, bShow=True) -> "VOID": ...
    def HideAllBalloon(self) -> "VOID": ...

    def SetIllust(self, pIllustName) -> "VOID": ...
    def SetIllust(self, uiOwnerTblIdx, uiOwnerCondition) -> "VOID": ...
    def SetillustPos(self, nX, nY) -> "VOID": ...

    def Play(self, bPlay) -> "VOID": ...
    def IsPlay(self) -> "RwBool": ...

    # Signal back
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...


    # Gui
    # protected:  (we are all consenting adults here)
    self.m_pPnlBack: "gui.CPanel" = None
    self.m_pStbName: "gui.CStaticBox" = None
    self.m_paFlaBalloon = [None] * dBROAD_BALLOON_SHAPE_NUMS  # was gui.CFlash[dBROAD_BALLOON_SHAPE_NUMS]
    self.m_paFlaBalloonSmall = [None] * dBROAD_BALLOON_SHAPE_NUMS  # was gui.CFlash[dBROAD_BALLOON_SHAPE_NUMS]
    self.m_pHtmlText: "gui.CHtmlBox" = None
    self.m_pPnlIllust: "gui.CPanel" = None
    self.m_surIllust: "CSurfaceGui" = None

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    # protected:  (we are all consenting adults here)
    # 업데이트 함수의 함수 포인터
    # typedef				VOID (CBroadCastGui::*UpdateState)( RwReal )
    self.m_aCallUpdateState = [None] * STATE_NUMS  # was UpdateState[STATE_NUMS]  #/< Update 함수 포인터

    self.m_byState: "RwUInt8" = None  #/< UI의 현재 상태
    self.m_deqUnit: "deqBroadUnit" = None  #/< Unit의 대기열

    self.m_CurUnit: "CBroadCastUnit" = None  #/< 현재 출력중인 Unit의 Data
    self.m_bCurUnit: "RwBool" = None  #/< 현재 출력중인 Unit의 데이타 유효/무효 여부

    self.m_sCurData: "sBROAD_MSG_DATA" = None  #/< 현재 출력되고 있는 Data ( Setting )
    self.m_uSlidingFadeAlpha: "RwUInt8" = None  #/< 현재의 Alpha ( Sliding/Fade 일 때만 쓰임 )
    self.m_bSmallText: "RwBool" = None  #/< 현재 출력되고 있는 Text가 Large인지의 여부

    self.m_fElapsed: "RwReal" = None  #/< 현재 GUI에서 소모되고 있는 time

    self.m_fShakeTime: "RwReal" = None  #/< Illust Shake에 쓰이는 타임 변수
    self.m_rectBackIllust: "CRectangle" = None  #/< 일러스트의 흔들림 중심 좌표

    self.m_conAccel: "CNtlPLAccelController" = None  #/< AccelController
    self.m_conAlpha: "CNtlPLAccelController" = None  #/< Alpha AccelController

    self.m_bPlay: "RwBool" = None  #/< 현재 플레이 되고 있는가?

    self.m_pBroadCastConfig: "SUIConfigBroadCast" = None  #/< Broad Cast 연출 관련 옵션들

# #endif//__BROAD_CAST_GUI_H__
