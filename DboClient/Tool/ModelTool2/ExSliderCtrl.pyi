# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ExSliderCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ExSliderCtrl.h` (198 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI
from NtlAnimEventData import *  # noqa: F403 (it is fine)
from GDIPlusDBuffer import *  # noqa: F403 (it is fine)

#/ 슬라이더에 사용되는 마커 구조체
@dataclass  # was a struct
class SSliderMarker:
    self.m_nPoint: "int" = None  #/< 마커가 가르키는 위치
    self.m_rt: "CRect" = None  #/< 마커의 영역
    self.m_pAnimEvent: "SEventAnim" = None  #/< 마커와 매칭될 데이터

VMarker = list

# 메시지 정의
EXSM_MARKER_ADD = (WM_USER + 100)
EXSM_MARKER_REMOVE = (WM_USER + 101)
EXSM_MARKER_SELECT = (WM_USER + 102)
EXSM_POS_CHANGED = (WM_USER + 103)
EXSM_MARKER_POS_CHANGED = (WM_USER + 104)
EXSM_MARKER_POS_CHANGE_END = (WM_USER + 105)
EXSM_MARKER_COPY = (WM_USER + 106)
EXSM_MARKER_PASTE = (WM_USER + 107)

class CExSliderCtrl(CSliderCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)
    #/ Bar 높이
    self.m_nBarHeight: "int" = None

    #/ Tick 너비
    self.m_nTickWidth: "int" = None

    #/ Point 너비
    self.m_nPntWidth: "int" = None

    #/ 포인트 높이
    self.m_nPntHeight: "int" = None

    #/ 전체 영역
    self.m_rtWnd: "CRect" = None

    self.m_rtMarkerSpace: "CRect" = None  #/< 마커 영역
    #/ Bar 영역
    self.m_rtBar: "CRect" = None

    #/ 시작 점 영역
    self.m_rtStart: "CRect" = None

    #/ 종료 점 영역
    self.m_rtEnd: "CRect" = None

    #/ Tick 영역
    self.m_rtTick: "CRect" = None

    #/ 시작점 값
    self.m_nStartPnt: "int" = None

    #/ 종료점 값
    self.m_nEndPnt: "int" = None

    self.m_bClickMarker: "BOOL" = None  #/< 마커가 클릭되었는지 여부
    self.m_nClickMarkerID: "int" = None  #/< 클릭된 마커의 ID

    #/ 시작 점이 클릭되었는지 여부
    self.m_bClickStart: "BOOL" = None

    #/ 종료 점이 클릭되었는지 여부
    self.m_bClickEnd: "BOOL" = None

    #/ Tick이 클릭되었는지 여부
    self.m_bClickTick: "BOOL" = None

    #/ 설정 점이 클릭되었을 당시 마우스 좌표
    self.m_ptClick: "CPoint" = None

    #/ 툴팁 컨트롤
    self.m_ctrTip: "CToolTipCtrl" = None

    #/ 범위 설정을 수행했는지 여부
    self.m_bSetRange: "BOOL" = None

    self.m_vMarker: "VMarker" = None  #/< 마커들의 벡터
    self.m_eEventMode: "EAnimEventType" = None  #/< 슬라이드에 설정된 Anim EventMode

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    #
    # 범위를 설정한다. 범위를 설정하게 되면 Start Point와 End Point도
    # Min값과 Max값에 따라 재 설정된다.
    #
    # @ param nMin		최소 값
    # @ param nMax		최대 값
    # @ param bRedraw	다시 그리기 여부
    def SetRange(self, nMin, nMax, bRedraw=False) -> None: ...
    def SetRangeMin(self, nMin, bRedraw=False) -> None: ...
    def SetRangeMax(self, nMax, bRedraw=False) -> None: ...

    #
    # 시작점의 값을 얻어온다.
    #
    # @ return 시작점 값
    def GetStartPnt(self) -> "int":
        return m_nStartPnt

    #
    # 시작점 값을 설정한다. 값은 최소 값보다 작을 수 없고, 종료 점 값보다 클 수 없다.
    # 최소 값보다 작은 경우 = 최소 값으로 설정
    # 종료 값보다 큰   경우 = 종료 값으로 설정
    #
    # @ param nVal 설정 값
    def SetStartPnt(self, nVal) -> None: ...

    #
    # 종료점의 값을 얻어온다.
    #
    # @ return 설정 값
    def GetEndPnt(self) -> "int":
        return m_nEndPnt



    #
    # 종료 값을 설정한다. 값은 최대 값보다 클 수 없고, 시작점 값보다 작을 수 없다.
    # 최대 값보다 큰 경우 = 최대 값으로 설정
    # 시작점 값보다 작은 경우 = 시작점 값으로 설정
    #
    # @ param nVal 설정 값
    def SetEndPnt(self, nVal) -> None: ...

    def GetSelectMarker(self) -> "SSliderMarker": ...  #/< 현재 선택된 마커를 반환한다.
    def SelectMarker(self, nPos) -> None: ...  #/< 마커를 선택한다.
    def AddMarker(self, nPos, pEventAnim=None) -> None: ...  #/< 마커를 추가한다.
    def RemoveMarker(self, nPos) -> None: ...  #/< 기존에 있던 마커를 제거한다.
    def ClearMarker(self) -> None: ...  #/< 모든 마커를 삭제한다.
    def SetSelectMarkerPos(self, nPos) -> None: ...  #/< 선택된 마커의 위치를 변경한다.
    def SetEventMode(self, eMode) -> None: ...  #/< 어떤 마커를 표시할지 모드를 선택한다.
    def GetEventMode(self) -> "EAnimEventType":  #/< 현재 어떤 이벤트 모드인지를 반환한다.
        return m_eEventMode

    # protected:  (we are all consenting adults here)
    #
    # 슬라이더 컨트롤의 각 구성요소(틱, 바, 설정 포인트 등)의 영역을 계산한다.
    # 프로그램 중간중간에 이 함수가 자주 불리우는데, 아무래도 개선의 여지가
    # 필요할듯 싶다. 컨트롤의 사이즈가 변경되지 않는 이상 몇몇 값들은 변경되지
    # 않기 때문이다.
    def CalcLayout(self) -> None: ...

    #
    # Pos의 값이 Bar 영역의 어떤곳에 위치하는지 알기 위해 사용하는 함수이다.
    #
    # @ param rtBar Bar 영역
    # @ param nPos	Pos 값
    # @ return		Bar 영역의 X좌표(좌표 기준은 전체 클라이언트 영역이다.)
    def PosToPixel(self, rtBar, nPos) -> "int": ...

    #
    # PosToPixel의 반대 개념이다. Bar 영역의 X좌표 값을 주면 이를 Pos 값으로 환산한다.
    #
    # @ param rtBar		Bar 영역
    # @ param nPixel	X좌표
    # @ return			Pos 값
    def PixelToPos(self, rtBar, nPixel) -> "int": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...

    # protected:  (we are all consenting adults here)
    def OnNeedText(self, pnmh, pResult) -> None: ...
    def PreSubclassWindow(self) -> None: ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
