# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/AnimToolView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/AnimToolView.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from ExSliderCtrl import *  # noqa: F403 (it is fine)


# CAnimToolView form view

class CAnimToolView(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum3463(IntEnum):
        IDD = IDD_ANIMTOOLVIEW
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CAnimToolView": ...  #/< 싱글톤 반환함수

    def SetInit(self, pCharacter, pAnimData) -> None: ...
    def SetAnimTime(self, fCurrentTime, fTotalTime) -> None: ...  #/< 애니메이션의 시간을 설정한다.
    def SetEnable(self, bEnable) -> None: ...  #/< 활성화 유무를 설정한다.
    def Update(self) -> None: ...  #/< 플레이 타임을 업데이트 한다.
    def SetMarkerPos(self, pEventAnim) -> None: ...  #/< 마커의 위치를 변경한다.
    def ChangeAnimPlay(self) -> None: ...  #/< 애니메이션 플레이 상태를 변경한다.

    # protected:  (we are all consenting adults here)
    def InitMarker(self) -> None: ...  #/< 슬라이드 뷰의 마커표시를 설정한다.
    def PosToTime(self, nPos) -> "RwReal": ...  #/< 위치값을 시간값으로 변경한다.
    def TimeToPos(self, fTime) -> "int": ...  #/< Time값을 Pos위치로 변환한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CAnimToolView" = None

    self.m_pCharacter: "CMTCharacter" = None  #/< 애니메이션 시간 업데이트시에 사용할 캐릭터 객체
    self.m_pAnimData: "STypeAnimData" = None  #/< Anim Data 포인터
    self.m_bUpdate: "BOOL" = None  #/< Update 유무

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # protected:  (we are all consenting adults here)
    self.m_sAnimTime: "CString" = None
    self.m_slideAnimTime: "CExSliderCtrl" = None
    self.m_btAnimPlay: "CButton" = None
    self.m_btAnimStop: "CButton" = None
    self.m_edAnimSpeed: "CEdit" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedButton2(self) -> "afx_msg void": ...
    def OnBnClickedButton1(self) -> "afx_msg void": ...
    def OnSlidePosChanged(self) -> "afx_msg void": ...
    def OnSlideMarkerSelect(self) -> "afx_msg void": ...
    def OnSlideMarkerMove(self) -> "afx_msg void": ...
    def OnSlideMarkerChanged(self) -> "afx_msg void": ...
    def OnSlideMarkerRemove(self, pRemovedMarker) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def OnWndMsg(self, message, wParam, lParam, pResult) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def OnDeltaposSpinAnimSpeed(self, pNMHDR, pResult) -> "afx_msg void": ...
    # protected:  (we are all consenting adults here)
    self.m_spinAnimSpeed: "CSpinButtonCtrl" = None
    # public:  (we are all consenting adults here)
    def OnEnChangeEdit2(self) -> "afx_msg void": ...
