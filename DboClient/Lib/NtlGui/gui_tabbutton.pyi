# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tabbutton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tabbutton.h` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CTabButton
# Desc: Tab형식의 버튼 관리. 임의의 수의 Button을 포함, 관리함.
#
#
# 2006.03.28 Peessi@hitel.net
# 2007.04.04 Peessi@hitel.net
#		- 동적 크기변환 갯수 변환 가능.
# 2008.03.03 Peessi@hitel.net
#		- 탭버튼 최대폭 이상 늘어나지 않음. 비선택사이즈 * 갯수가 탭버튼 전체폭 초과시 Assert
#      - 탭버튼 사이즈 부족으로 미표시인 경우 자동으로 툴팁을 띄운다.
#
# Use : 1. SetTabSurface를 사용, Surface를 등록하기 전에 Add한 경우 꼭 Refresh할 것.
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_TABBUTTON_H__  (preprocessor? i barely know her)
__GUI_TABBUTTON_H__ = True

START_GUI

CTabButton_Generic = object  # forward declaration (python: "what is a forward declaration")

class CTabButton(CComponent):
    # public:  (we are all consenting adults here)
    #! Constructors:
    def __init__(self, pParent, pSurfaceManager): ...
    def __init__(self, rtRect, pParent, pSurfaceManager): ...
    #! Destructor:
    def __del__(self, arg1): ...

    # public:  (we are all consenting adults here)
    #! Attributes:
    def GetButtonCount(self, arg1) -> "INT": ...
    def GetSelectedButtonIndex(self, arg1) -> "INT": ...

    def SetTabSurface(self, left, center, right, selectedleft, selectedcenter, selectedright, focusleft, focuscenter, focusright, line) -> "VOID": ...

    #//////////////////////////////////////////////////////////////////////////
    # 이 단락의 속성은 Tab을 Add하기 전에 세팅한다. Tab이 있으면 Clear후.
    # 그 이외의 경우는 적용 후 ApplyAttribute()함수를 호출한다.
    def SetTextColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...
    def SetTextSelectedColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...
    def SetTextFocusedColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...
    def SetTextDisabledColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...
    def SetTextAlpha(self, ucAlpha) -> "VOID": ...
    def SetTextSelectedAlpha(self, ucAlpha) -> "VOID": ...
    def SetTextFocusedAlpha(self, ucAlpha) -> "VOID": ...
    def SetTextDisabledAlpha(self, ucAlpha) -> "VOID": ...
    def SetFont(self, pFaceName, nHeight, nAttributes) -> "VOID": ...
    def SetTextAlign(self, dwAlign) -> "VOID": ...
    def SetTabTextMargin(self, nMarginX, nMarginY) -> "VOID": ...
    #//////////////////////////////////////////////////////////////////////////
    # ApplyAttribute 호출시 이전의 탭선택은 유지된다.
    def ApplyAttribute(self, arg1) -> "VOID": ...

    def SetUnselTabWidth(self, nWidth, bRedraw=True) -> "VOID": ...
    def SetOrient(self, bLeft, bRedraw=True) -> "VOID": ...

    def AddTab(self, strTabText, bRedraw=True) -> "INT": ...
    def AddTab(self, wstrTabText, bRedraw=True) -> "INT": ...
    def ClearTab(self, arg1) -> "VOID": ...

    def SetClickSound(self, szClickSoundFilename) -> "VOID": ...
    def SetFocusSound(self, szFocusSoundFIlename) -> "VOID": ...

    #! Operations:
    def SelectTab(self, nIndex, bDoCallBack=False) -> "VOID": ...

    def EnableTab(self, nIndex, bEnable=True) -> "VOID": ...
    def ChangeTabText(self, nIndex, strText) -> "VOID": ...
    def ChangeTabText(self, nIndex, wstrText) -> "VOID": ...

    #! Signals:
    def SigSelected(self, arg1) -> "CSignal_v1<INT>": ...
    def SigSelectChanged(self, arg1) -> "CSignal_v2<INT,INT>": ...

    # private:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    #! Variables:
    self.m_pImpl: "CTabButton_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc:
    def __init__(self, copy): ...  # prevent construction by copy construction
    # friend class CTabButton_Generic  (python has no friends)

END_GUI

# #endif//__GUI_TABBUTTON_H__
