# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/AnimationListDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/AnimationListDialog.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CAnimationListDialog 대화 상자입니다.
from DataTreeCtrl import *  # noqa: F403 (it is fine)

class CAnimationListDialog(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def SerializeList(self) -> None: ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9506(IntEnum):
        IDD = IDD_ANIMATION_LIST

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def OnRefresh(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_AnimationList: "CDataTreeCtrl" = None
