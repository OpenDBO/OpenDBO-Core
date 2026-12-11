# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EnemyPropertyDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/EnemyPropertyDialog.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CEnemyPropertyDialog 대화 상자입니다.
from PropTree import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)

class CEnemyPropertyDialog(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def ResetProperties(self, nCurrentPoint=0) -> None: ...
    def ApplyProperties(self, pItem) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_Initialized: "BOOL" = None
    self.m_PropertyTree: "CPropTree" = None

    class TIME_TYPE(IntEnum):
        TIME_TYPE_RESET_PROPERTIES = 0x00
    class _PROPERTY_CONTROL_ID(IntEnum):
        _PROPERTY_CONTROL_NONE = 0x00

        _PROPERTY_CONTROL_CLUMP_NAME = auto()
        _PROPERTY_CONTROL_IDLE_ANIMATION_NAME = auto()
        _PROPERTY_CONTROL_DAMAGE_ANIMATION_NAME = auto()

        _PROPERTY_CONTROL_EFFECT_NAME = auto()

        _PROPERTY_CONTROL_ID_MAX_COUNT = auto()
    # 대화 상자 데이터입니다.
    class AnonymousEnum3164(IntEnum):
        IDD = IDD_ENEMY_PROPERTY

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    def OnItemChanged(self, pNotifyStruct, plResult) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
