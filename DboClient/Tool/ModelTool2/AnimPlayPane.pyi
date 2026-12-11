# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/AnimPlayPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/AnimPlayPane.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature



from ExSliderCtrl import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

# CAnimPlayPane form view
class EAnimPlayPaneState(IntEnum):
    ANIMPLAYPANE_CHARACTER = auto()
    ANIMPLAYPANE_OBJECT = auto()

class CAnimPlayPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum1523(IntEnum):
        IDD = IDD_ANIMPLAYPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CAnimPlayPane":
        return m_pIntance

    def SetAnimData(self, pCharacter, pAnimData) -> None: ...
    def SetTriggerObjectAnimData(self, pObject, pAnimData) -> None: ...
    def SetAnimTime(self, fCurrentTime, fTotalTime) -> None: ...  #/< 애니메이션의 시간을 설정한다.
    def Update(self) -> None: ...  #/< 플레이 타임을 업데이트 한다.
    def SetMarkerPos(self, pEventAnim) -> None: ...  #/< 마커의 위치를 변경한다.
    def ChangeAnimPlay(self) -> None: ...  #/< 현재 애니메이션 플레이상태를 토글한다.

    # protected:  (we are all consenting adults here)
    def SetEnable(self, bEnable) -> None: ...  #/< 활성화 유무를 설정한다.
    def InitMarker(self) -> None: ...  #/< 슬라이드 뷰의 마커표시를 설정한다.
    def PosToTime(self, nPos) -> "RwReal": ...  #/< 위치값을 시간값으로 변경한다.
    def TimeToPos(self, fTime) -> "int": ...  #/< Time값을 Pos위치로 변환한다.
    def UpdateEventComboBox(self) -> None: ...  #/< Event Comobo Box Setup
    def CheckSkillCancel(self, fTime) -> "RwBool": ...  #/< Skill Cancel 이벤트를 추가할수 있는지 확인한다.

    # protected:  (we are all consenting adults here)
    self.m_pIntance: "CAnimPlayPane" = None

    self.m_pCharacter: "CMTCharacter" = None  #/< 애니메이션 시간 업데이트시에 사용할 캐릭터 객체
    self.m_pObject: "CMTObject" = None  #/< 오브젝트 애니메이션시 사용할 오브젝트 객체
    self.m_pAnimData: "STypeAnimData" = None  #/< Anim Data 포인터
    self.m_pEventHit: "SEventAnim" = None  #/< 현재 Hit 표시를 하고 있는 이벤트 객체
    self.m_pEventSound: "SEventAnim" = None  #/< 현재 Sound를 플레이하고 있는 이벤트 객체
    self.m_pEventClipBoard: "SEventAnim" = None  #/< copy&paste용 event

    self.m_eAnimPlayPaneState: "EAnimPlayPaneState" = None  #/< 현재 상태

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    # public:  (we are all consenting adults here)
    self.m_slideAnimTime: "CExSliderCtrl" = None
    self.m_btAnimPlay: "CButton" = None
    self.m_btAnimStop: "CButton" = None
    self.m_edAnimSpeed: "CEdit" = None
    self.m_spinAnimSpeed: "CSpinButtonCtrl" = None
    self.m_edAnimTime: "CEdit" = None
    self.m_cbEvent: "CComboBox" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedBtAnimPlay(self) -> "afx_msg void": ...
    def OnBnClickedBtAnimStop(self) -> "afx_msg void": ...
    def OnSlidePosChanged(self) -> "afx_msg void": ...
    def OnSlideMarkerAdd(self, pSliderMarker) -> "afx_msg void": ...
    def OnSlideMarkerSelect(self) -> "afx_msg void": ...
    def OnSlideMarkerMove(self) -> "afx_msg void": ...
    def OnSlideMarkerChanged(self) -> "afx_msg void": ...
    def OnSlideMarkerRemove(self, pRemovedMarker) -> "afx_msg void": ...
    def OnSlideMarkerCopy(self) -> "afx_msg void": ...
    def OnSlideMarkerPaste(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def OnWndMsg(self, message, wParam, lParam, pResult) -> "BOOL": ...
    def OnDeltaposSpinAnimSpeed(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnEnChangeEdSpeed(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeCbEvent(self) -> "afx_msg void": ...
