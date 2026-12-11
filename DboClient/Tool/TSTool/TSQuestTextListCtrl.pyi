# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSQuestTextListCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSQuestTextListCtrl.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSToolDefine import *  # noqa: F403 (it is fine)


# CTSQuestTextListCtrl 뷰입니다.

class CTSQuestTextListCtrl(CListCtrl):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sENTITY:
        self.strTblIdx: "CString" = None
        self.strQText: "CString" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    CArray< sENTITY, const sENTITY& > m_aStringList

    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def ClearAll(self) -> None: ...

    def AddEntity(self, uiTableIndex, strQText) -> None: ...

    # public:  (we are all consenting adults here)
