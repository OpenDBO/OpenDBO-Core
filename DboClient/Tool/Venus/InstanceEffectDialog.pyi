# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/InstanceEffectDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/InstanceEffectDialog.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CInstanceEffectDialog 대화 상자입니다.

from Resource import *  # noqa: F403 (it is fine)

class CInstanceEffectDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def GetInstance(self) -> "CInstanceEffectDialog": ...

    def BuildInstanceEffect(self) -> None: ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7892(IntEnum):
        IDD = IDD_INSTANCE_EFFECT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    self.m_EffectList: "CListBox" = None
    def OnLbnSelchangeEffectList(self) -> "afx_msg void": ...
