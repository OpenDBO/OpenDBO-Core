# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/EntityRegisterDiag.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/EntityRegisterDiag.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from OptionSheet import *  # noqa: F403 (it is fine)


CAttr_Page = object  # forward declaration (python: "what is a forward declaration")


# CEntityRegisterDiag 대화 상자입니다.

class CEntityRegisterDiag(COptionSheet):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_pEditedPage: "CAttr_Page" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def GetEditedAttrPage(self) -> "CAttr_Page": ...
    def AddAttrPage(self, pPage) -> None: ...
    def ClearAttrPage(self) -> None: ...

    def DoModal(self) -> "INT_PTR": ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    # protected:  (we are all consenting adults here)
    def OnCommand(self, wParam, lParam) -> "BOOL": ...
