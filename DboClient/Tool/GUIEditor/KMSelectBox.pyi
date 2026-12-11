# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/KMSelectBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/KMSelectBox.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# KMSelectBox
# =========
# - Win32 API 기반. MFC에서도 사용가능.
# - XOR 모드를 이용한 좌표표시선/선택영역 그리기
# - 선택영역(RECT) 얻기
#
# Update
#
# 2003.03.20 / klayman@gameschool.co.kr
# - 최초작업
#
# 2005.06.01 / thkim@mcres.co.kr
# - 파일이름, 인터페이스 이름 수정.
#
# 2006.01.19 / peessi@ntl-inc
# - 확대, 축소를 위해 CDC를 받아 그 위에 그리도록 수정.
#
#
# To Do
# - 특정 픽셀단위로 선택영역 그리기.
#

# #ifndef __KM_SELECT_BOX__  (preprocessor? i barely know her)
__KM_SELECT_BOX__ = True

import afxwin  # surely this is on PyPI

class CKMSelectBox:
    # public:  (we are all consenting adults here)
    def __init__(self):
        InitMember()
    def __del__(self):
        Delete()

    def InitMember(self) -> None: ...
    def Create(self, hWnd, bUseCross) -> None: ...
    def Delete(self) -> None: ...

    #
    def Draw(self, ptCur) -> None: ...
    def Erase(self) -> None: ...

    #
    def BoxBegin(self, ptStart) -> None: ...
    def BoxEnd(self) -> None: ...

    #
    def UpdateClientSize(self, nWidth, nHeight) -> None: ...

    #
    def SetDC(self, pDC) -> None:
        m_pDC = pDC
    inline
    def GetCurRect(self) -> "RECT":
        return m_rcSelectCur
    inline
    def GetOldRect(self) -> "RECT":
        return m_rcSelectOld

    def ClearRects(self) -> None: ...


    # protected:  (we are all consenting adults here)

    self.m_hWnd: "HWND" = None
    self.m_pDC: "CDC" = None

    #// point, rect
    self.m_ptCrossCur: "POINT" = None
    self.m_ptCrossOld: "POINT" = None

    self.m_rcSelectCur: "RECT" = None
    self.m_rcSelectOld: "RECT" = None

    self.m_czClient: "SIZE" = None

    #// pen, brush

    self.m_crCross: "COLORREF" = None
    self.m_crSelect: "COLORREF" = None

    self.m_penCross: "HPEN" = None
    self.m_penSelect: "HPEN" = None
    self.m_brSelect: "HBRUSH" = None

    # is...
    self.m_bUseCrossMode: "BOOL" = None
    self.m_bInBoxMode: "BOOL" = None
    self.m_bIsOneClick: "BOOL" = None


    # protected:  (we are all consenting adults here)
    #public:

    #
    def CrossDraw(self, ptMove) -> None: ...
    def CrossErase(self) -> None: ...

    #
    def BoxDraw(self, ptMoveBR) -> None: ...
    def BoxErase(self) -> None: ...

    #
    def DrawXORCross(self, point) -> None: ...
    def DrawXORBox(self, rect) -> None: ...

    def NormalizeRect(self, rect) -> None: ...


# #endif//__KM_SELECT_BOX__
