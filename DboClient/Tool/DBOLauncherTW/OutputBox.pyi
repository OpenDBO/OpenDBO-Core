# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/OutputBox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/OutputBox.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : OutputBox.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주)NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# COutputBox
#
#////////////////////////////////////////////////////////////////////////


class COutputBox(CStatic):
    # public:  (we are all consenting adults here)
    self.m_clrText: "COLORREF" = None  # 글씨 색 (default white)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def EraseBack(self, pDlg) -> None: ...  # 글씨영역을 지운다.

    # protected:  (we are all consenting adults here)
    def CtlColor(self, pDC, nCtlColor) -> "afx_msg HBRUSH": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
