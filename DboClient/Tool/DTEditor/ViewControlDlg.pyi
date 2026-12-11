# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ViewControlDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/ViewControlDlg.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)

from resource import *  # noqa: F403 (it is fine)

class EViewerControlType(IntEnum):
    EWORLD_CREATE = auto()
    EWORLD_CHANGE = auto()
    EAVATAR_RACE = auto()
    EAVATAR_TELEPORT = auto()
    EAVATAR_SPEED = auto()

# CViewControlDlg 대화 상자입니다.

class CViewControlDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_eType: "EViewerControlType" = None

    def InitRace(self) -> None: ...
    def InitClass(self, byRace, bySelClass) -> None: ...
    def InitGender(self, byRace, bySelGender) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1208(IntEnum):
        IDD = IDD_VIEWER_CONTROL

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnEnChangeEditTeleportX(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_comboWorld: "CComboBox" = None
    # public:  (we are all consenting adults here)
    self.m_comboRace: "CComboBox" = None
    # public:  (we are all consenting adults here)
    self.m_comboClass: "CComboBox" = None
    # public:  (we are all consenting adults here)
    self.m_comboGender: "CComboBox" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_fTeleportX: "float" = None
    self.m_fTeleportZ: "float" = None
    self.m_fAvatarSpeed: "float" = None
    self.m_fWorldMinX: "float" = None
    self.m_fWorldMinZ: "float" = None
    self.m_fWorldMaxX: "float" = None
    self.m_fWorldMaxZ: "float" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeComboAvatarRace(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCancel(self) -> "afx_msg void": ...
