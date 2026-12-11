# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NumberGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/NumberGui.h` (301 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CNumberGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 9. 4
# Abstract		:
#
# Desc			: GUI단에서 이미지로 구성된 숫자로 표시하기 위한 클래스
# m_rtRect의 영역이 실제로 표시되는 공간을 가리키는 것이 아니다
# m_rtRect의 구성요소중 left, top(이미지의 최상단)은 숫자가
# 표시되는 부모로부터의 정렬에 따른 기준 좌표 right, bottom은
# 정렬방법에 상관없이 left, top에서부터 무조건 넓이와 높이를 가리킨다
#
# 이미지의 넓이, 높이는 모두 같다고 가정한다

# pragma once: Python only imports a module once, so this is now a feature

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)


dMAX_CHPHER = 10 ///< 숫자를 표시할 수 있는 최대 자릿수

dNCFLAG_NONE = 0x00
dNCFLAG_MINUS = 0x01
dNCFLAG_PLUS = 0x02

class eNumberContent(IntEnum):
    NC_0 = auto()
    NC_1 = auto()
    NC_2 = auto()
    NC_3 = auto()
    NC_4 = auto()
    NC_5 = auto()
    NC_6 = auto()
    NC_7 = auto()
    NC_8 = auto()
    NC_9 = auto()
    NC_PLUS = auto()
    NC_MINUS = auto()

    NUM_NC = auto()

class eNumberHoriDirection(IntEnum):
    ND_LEFT = auto()
    ND_CENTER = auto()
    ND_RIGHT = auto()

class eNumberVertDirection(IntEnum):
    NVD_TOP = auto()
    NVD_CENTER = auto()
    NVD_BOTTOM = auto()


class CNumberGui:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sEffectRate:
        self.bEnable: "RwBool" = None
        self.fStartRate: "RwReal" = None
        self.fEndRate: "RwReal" = None
        self.fRemainTime: "RwReal" = None
        self.fElapsed: "RwReal" = None

        self.pCallback: "CNtlCallbackParam0" = None

        def __init__(self):
            super().__init__()  # was a C++ initializer list: bEnable(false)
            ,fStartRate(0.)
        ,fEndRate(0.)
        ,fRemainTime(0.)
        ,fElapsed(0.)
        ,pCallback(None)

    # typedef VOID* EndEffectRateCallBack()

    def __init__(self): ...
    def __del__(self): ...

    # byHoriAlign		: 주어진 좌표에서 숫자 및 표식이 정렬되는 좌우 방향
    # byVertAlign		: 주어진 좌표에서 숫자 및 표식이 정렬되는 상하 방향
    # byNumGap		: 숫자 및 표식간의 간격
    # byFlag			: 숫자 외의 사용할 표식의 플래그를 등록
    # byRemainCipher	: 반드시 표시해야 할 숫자의 자릿수
    # 예) byRemainCipher = 2 일 때 SetNumber(1) 이면 01을 표시
    # byRemainCipher = 4 일 때 SetNumber(1) 이면 0001을 표시
    def Create(self, byHoriAlign=ND_LEFT, byVertAlign=NVD_TOP, iNumGap=0, byFlag=dNCFLAG_NONE, byRemainCipher=1) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SetNumber(self, iNumber) -> "VOID": ...
    def SetSurface(self, byIndex, surface) -> "VOID": ...
    def SetPosition(self, iPosX, iPosY) -> "VOID": ...
    def SetParentPos(self, iParentX, iParentY) -> "VOID": ...
    def SetColor(self, byRed, byGreen, byBlue, byAlpha) -> "VOID": ...
    def SetColorOnly(self, byRed, byGreen, byBlue) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...
    def SetNumGap(self, iGap) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...
    def SetHoriDirection(self, byHoriDirection) -> "VOID": ...
    def SetVertDirection(self, byVertDirection) -> "VOID": ...
    def SetRate(self, fRate) -> "VOID": ...

    def GetNumber(self) -> "RwInt64": ...
    def GetWidth(self) -> "RwInt32": ...
    def GetContentWidth(self, byIndex) -> "RwInt32": ...
    def GetHeight(self) -> "RwInt32": ...
    def GetPosition(self) -> "CRectangle": ...
    def GetParentPos(self) -> "CPos": ...
    def GetRect(self) -> "CRectangle": ...
    def GetScreenRect(self) -> "CRectangle": ...
    def GetRate(self) -> "RwReal": ...

    # CNumberGui_ZoomHelper 클래스를 이용하세요. 이 함수는 차후 지울 예정입니다
    def EffectRate(self, fStartRate, fEndRate, fRemainTime) -> "VOID": ...

    def UnsetSurface(self, byIndex) -> "VOID": ...
    def UnsetAll(self) -> "VOID": ...

    def PtInRect(self, iPosX, iPosY) -> "RwBool": ...
    def IsShow(self) -> "RwBool": ...
    def IsEffectRate(self) -> "RwBool": ...

    def Render(self, bRenderTop=False) -> "VOID": ...


    # when finish rate effect
    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkRateEffect(self, cbclass, callback) -> "VOID":
        if m_EffectRate.pCallback:
            NTL_DELETE(m_EffectRate.pCallback)

        m_EffectRate.pCallback = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)

    # protected:  (we are all consenting adults here)
    def CalcWidth(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_srfNumber = [None] * NUM_NC  # was CSurfaceGui[NUM_NC]  #/< 전투력을 표시하는 숫자

    self.m_byFlag: "RwUInt8" = None
    self.m_byHoriDirection: "RwUInt8" = None
    self.m_byVertDirection: "RwUInt8" = None

    self.m_iNumGap: "RwInt32" = None
    RwInt32 m_iX_fromParent, m_iY_fromParent
    RwInt32 m_iWidth, m_iHeight
    self.m_ParentPos: "CPos" = None
    self.m_fRate: "RwReal" = None

    self.m_byCurCipher: "RwUInt8" = None  #/< 현재 자릿수
    self.m_byCipher = [None] * dMAX_CHPHER  # was RwUInt8[dMAX_CHPHER]  #/< 각 자릿수별 숫자
    self.m_byRemainCipher: "RwUInt8" = None  #/< 유지되야할 최소 자릿수
    self.m_i64Number: "RwInt64" = None  #/< 입력받은 숫자

    self.m_EffectRate: "sEffectRate" = None



def SetSurface(self, byIndex, surface) -> "VOID":
    m_srfNumber[byIndex].SetSurface(surface)

def SetParentPos(self, iParentX, iParentY) -> "VOID":
    m_ParentPos.x = iParentX
    m_ParentPos.y = iParentY

def SetColor(self, byRed, byGreen, byBlue, byAlpha) -> "VOID":
    for i in range(0, NUM_NC):
        m_srfNumber[i].SetColor(byRed, byGreen, byBlue, byAlpha)

def SetColorOnly(self, byRed, byGreen, byBlue) -> "VOID":
    for i in range(0, NUM_NC):
        m_srfNumber[i].SetColorOnly(byRed, byGreen, byBlue)

def SetAlpha(self, byAlpha) -> "VOID":
    for i in range(0, NUM_NC):
        m_srfNumber[i].SetAlpha(byAlpha)

def SetNumGap(self, iGap) -> "VOID":
    m_iNumGap = iGap

def Show(self, bShow) -> "VOID":
    for i in range(0, NUM_NC):
        m_srfNumber[i].Show(bShow)

def SetHoriDirection(self, byHoriDirection) -> "VOID":
    m_byHoriDirection = byHoriDirection

def SetVertDirection(self, byVertDirection) -> "VOID":
    m_byVertDirection = byVertDirection

def GetNumber(self) -> "RwInt64":
    return m_i64Number

def GetWidth(self) -> "RwInt32":
    return m_iWidth

def GetContentWidth(self, byIndex) -> "RwInt32":
    return m_srfNumber[byIndex].GetWidth()

def GetHeight(self) -> "RwInt32":
    return m_iHeight

def GetPosition(self) -> "CRectangle":
    # 부모로부터의 기준 좌표와 넓이, 높이만을 참고하자
    rtRect: "CRectangle" = None

    rtRect.left = m_iX_fromParent
    rtRect.top = m_iY_fromParent
    rtRect.right = rtRect.left + m_iX_fromParent
    rtRect.bottom = rtRect.top + m_iY_fromParent

    return rtRect

def GetParentPos(self) -> "CPos":
    return m_ParentPos

def UnsetSurface(self, byIndex) -> "VOID":
    m_srfNumber[byIndex].UnsetTexture()

def UnsetAll(self) -> "VOID":
    for i in range(0, NUM_NC):
        m_srfNumber[i].UnsetTexture()

def PtInRect(self, iPosX, iPosY) -> "RwBool":
    # 화면 좌표가 아닌 부모로부터의 좌표를 입력해야 한다
    rtRect = GetRect()

    return rtRect.PtInRect(iPosX, iPosY)

def IsShow(self) -> "RwBool":
    return m_srfNumber[NC_0].IsShow()

def IsEffectRate(self) -> "RwBool":
    return m_EffectRate.bEnable

def GetRate(self) -> "RwReal":
    return m_fRate
