# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/EffectPropPopup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/EffectPropPopup.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from checkcombobox import *  # noqa: F403 (it is fine)

# CEffectPropPopup 대화 상자입니다.

class CEffectPropPopup(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7696(IntEnum):
        IDD = IDD_EFFECT_PROP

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

    # public:  (we are all consenting adults here)
    self.m_strVisibleDist: "CString" = None
    self.m_strName: "CString" = None

    self.m_cbMinimapLayer: "CCheckComboBox" = None
