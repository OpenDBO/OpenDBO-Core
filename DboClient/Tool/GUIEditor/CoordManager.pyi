# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/CoordManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/CoordManager.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# Name: class CCoordManager
# Desc: View의 확대 축소시 마우스 포인터 및 Draw될 영역을 조절한다.
#
#
# 2006.01.20 Peessi@hitel.net
#
#-----------------------------------------------------------------------------
# pragma once: Python only imports a module once, so this is now a feature

import afxwin  # surely this is on PyPI

class CCoordManager:
    # public:  (we are all consenting adults here)
    class MARGINRECT(IntEnum):
        CENTER = 0
        LEFT = auto()
        LEFTUP = auto()
        UP = auto()
        RIGHTUP = auto()
        RIGHT = auto()
        RIGHTDOWN = auto()
        DOWN = auto()
        LEFTDOWN = auto()

    def __init__(self): ...
    def __del__(self): ...

    def InitMember(self) -> None: ...  # 모든멤버의 초기화.
    def Reset(self) -> None: ...  # 그림이 다시 로드될때.

    def Create(self, pView, nMargin) -> None: ...  # OnCreate에서 한번만 호출한다.
    def Destroy(self) -> None:
        InitMember()

    def FixMousePt(self, point) -> "CPoint": ...
    def GetSrcRect(self) -> "CRect": ...
    def GetDestRect(self) -> "CRect": ...

    def GetScaleFactor(self) -> "FLOAT":
        return m_fScaleFactor
    def GetFixXScaleFactor(self) -> "FLOAT":
        return m_fFixXScaleFactor
    def GetFixYScaleFactor(self) -> "FLOAT":
        return m_fFixYScaleFactor
    def GetMargin(self) -> "INT":
        return m_nMargin
    def GetOffset(self) -> "CPoint":
        return m_ptOffset
    def GetViewRect(self) -> "CRect":
        return m_rcView

    def SetMargin(self, nMargin) -> None: ...  # 마진을 변경할때 호출.
    def SetMouseDelta(self, nDelta) -> None: ...  # WM_MOUSEWHEEL에서 호출

    def SetClientRect(self, cx, cy) -> None: ...  # WM_SIZE에서 호출.
    def SetImageRect(self, rcImage) -> None:  # 그림 로드시 호출.
        m_rcImage = rcImage

    def ResetOffset(self) -> None:
        m_ptOffset = CPoint( 0, 0 )
    def SetOffset(self, point) -> None: ...  # 옵셋의 위치를 point로 이동시킨다.
    def MoveOffset(self, point) -> None: ...  # 옵셋의 위치를 point'만큼' 이동시킨다.

    def PtInMargin(self, point) -> "MARGINRECT": ...
    def MarginMove(self, eMarginRect) -> None: ...

    def SetPtToCenter(self, point) -> None: ...

    def IsScrollNeed(self) -> "BOOL": ...
    def IsHScrollNeed(self) -> "BOOL": ...
    def IsVScrollNeed(self) -> "BOOL": ...
    def FixOffset(self) -> None: ...

    # private:  (we are all consenting adults here)
    def SetViewRect(self) -> None: ...  # 반드시 마진, Client영역 지정후에 사용.
    def SetFixScaleFactor(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_rcImage: "CRect" = None  # 로드된 그림의 크기.
    self.m_rcView: "CRect" = None  # 찍히는 영역의 크기.	( 윈도우 영역 - 여백 )
    self.m_rcClient: "CRect" = None  # 윈도우 영역의 크기.
    self.m_ptOffset: "CPoint" = None  # 그림의 출력 옵셋.( 오리지널이미지 기준 )

    self.m_nMargin: "INT" = None  # 여백 ( 윈도우 픽셀 )
    self.m_nMouseDelta: "INT" = None

    self.m_fScaleFactor: "FLOAT" = None  # 확대 축소 비율.
    self.m_fFixXScaleFactor: "FLOAT" = None  # 수정된 X축 비율.
    self.m_fFixYScaleFactor: "FLOAT" = None  # 수정된 Y축 비율.

    self.m_pView: "CScrollView" = None
