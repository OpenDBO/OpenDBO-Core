# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EffectListDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/EffectListDialog.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CEffectListDialog 대화 상자입니다.

from EffectListCtrl import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

class CEffectListDialog(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_Initialized: "BOOL" = None
    self.m_List: "CEffectListCtrl" = None

    # public:  (we are all consenting adults here)
    def ResetTreeItemName(self, strName) -> None: ...
    def RebuildResourceEffect(self) -> None: ...
    def SaveXMLTree(self, szFileName) -> "RwBool": ...


    # 대화 상자 데이터입니다.
    class AnonymousEnum2706(IntEnum):
        IDD = IDD_EFFECT_LIST

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    self.m_EffectFrame: "CStatic" = None  #/ 내부의 리스트 컨트롤 위치를 잡기위한 더미 컨트롤
