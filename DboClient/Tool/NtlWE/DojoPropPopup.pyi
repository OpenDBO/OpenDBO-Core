# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/DojoPropPopup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/DojoPropPopup.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from afxwin import *  # noqa: F403 (it is fine)
from NtlPLDojo import *  # noqa: F403 (it is fine)

# CDojoPropPopup 대화 상자입니다.

class CDojoPropPopup(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4335(IntEnum):
        IDD = IDD_ORNAMENT_DOJO_POPUP

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnBnClickedButtonLoadObject(self) -> "afx_msg void": ...
    def OnBnClickedButtonLoadEffectUp(self) -> "afx_msg void": ...
    def OnBnClickedButtonLoadEffectDown(self) -> "afx_msg void": ...
    def OnBnClickedButtonReset(self) -> "afx_msg void": ...
    def OnBnClickedButtonDelEffectUp(self) -> "afx_msg void": ...
    def OnBnClickedButtonDelEffectDown(self) -> "afx_msg void": ...
    def OnCbnSelchangeComboLevel(self) -> "afx_msg void": ...
    def OnCbnEditchangeComboLevel(self) -> "afx_msg void": ...
    def OnBnClickedCheckFadeUse(self) -> "afx_msg void": ...
    def OnBnClickedCheckFadeUse2(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def GetDojoProp(self, pPLDojo) -> None: ...
    def SetDojoProp(self, pPLDojo) -> None: ...

    def SetDojoLevel(self, iLevel) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_strDojoID: "CString" = None
    self.m_btnFadeInUse: "CButton" = None
    self.m_strFadeInTime: "CString" = None
    self.m_btnFadeOutUse: "CButton" = None
    self.m_strFadeOutTime: "CString" = None
    self.m_cbDojoLevel: "CComboBox" = None
    self.m_strNameObject: "CString" = None
    self.m_strNameEffectUp: "CString" = None
    self.m_strNameEffectDown: "CString" = None

    self.m_astrNameObject = [None] * dPL_DOJO_MAX_LEVEL  # was CString[dPL_DOJO_MAX_LEVEL]
    self.m_astrNameEffectUp = [None] * dPL_DOJO_MAX_LEVEL  # was CString[dPL_DOJO_MAX_LEVEL]
    self.m_astrNameEffectDown = [None] * dPL_DOJO_MAX_LEVEL  # was CString[dPL_DOJO_MAX_LEVEL]
