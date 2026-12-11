# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/GamePropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/GamePropDlg.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CGamePropDlg 대화 상자입니다.

class CGamePropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7039(IntEnum):
        IDD = IDD_ATTR_GAMEPROP

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    self.m_btnCheckProp1: "CButton" = None
    self.m_btnCheckProp2: "CButton" = None
    self.m_btnCheckProp3: "CButton" = None
    self.m_btnCheckProp4: "CButton" = None
    self.m_btnCheckProp5: "CButton" = None
    self.m_btnCheckProp6: "CButton" = None
    self.m_btnCheckProp7: "CButton" = None
    self.m_btnCheckProp8: "CButton" = None
    self.m_btnCheckProp9: "CButton" = None
    self.m_btnCheckProp10: "CButton" = None
    self.m_btnCheckProp11: "CButton" = None
    self.m_btnCheckProp12: "CButton" = None
    self.m_btnCheckProp13: "CButton" = None
    self.m_btnCheckProp14: "CButton" = None
    self.m_btnCheckProp15: "CButton" = None
    self.m_btnCheckProp16: "CButton" = None

    # protected:  (we are all consenting adults here)
    def SetPropertyData(self, uiProperty) -> None: ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...
