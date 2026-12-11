# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/AnimationSetDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/AnimationSetDialog.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from PropertyListCtrl import *  # noqa: F403 (it is fine)
from PropertyAnimData import *  # noqa: F403 (it is fine)
from ToolData import *  # noqa: F403 (it is fine)

# CAnimAssetAnimSetDlg 대화 상자입니다.

class CAnimationSetDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8465(IntEnum):
        IDD = IDD_ANIMASSETANIMSETDLG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_propertyControl: "CPropertyListCtrl" = None

    self.m_propertyAnimData: "CPropertyAnimData" = None
    self.m_propertyAnimDataManager: "CAnimAdaptablePropertyItemManager" = None
    def OnInitDialog(self) -> "BOOL": ...
    def UpdateTree(self) -> None: ...
    def SetAnimDataInfoChange(self, pToolAnimData) -> None: ...
    def SetAnimationFileOpen(self, pToolAnimData) -> None: ...
