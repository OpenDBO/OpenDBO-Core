# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeItemStatic.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeItemStatic.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeItemStatic.cpp
#
#  Copyright (C) 1998-2001 Scott Ramsay
#	sramsay@gonavi.com
#	http://www.gonavi.com
#
#  This material is provided "as is", with absolutely no warranty expressed
#  or implied. Any use is at your own risk.
#
#  Permission to use or copy this software for any purpose is hereby granted
#  without fee, provided the above notices are retained on all copies.
#  Permission to modify the code and to distribute modified code is granted,
#  provided the above notices are retained, and a notice that the code was
#  modified is included with the above copyright notice.
#
#	If you use this code, drop me an email.  I'd like to know if you find the code
#	useful.

from stdafx import *  # noqa: F403 (it is fine)
from PropTree import *  # noqa: F403 (it is fine)

from PropTreeItemStatic import *  # noqa: F403 (it is fine)


def __init__(self):
    m_sAttribute(_T(""))


def __del__(self):
    pass  # TODO(snake): port the rest of this


def DrawAttribute(self, pDC, rc) -> None:
    ASSERT(m_pProp!=None)

    pDC.SelectObject(m_pProp.GetNormalFont())
    pDC.SetTextColor(RGB(0,0,0))
    pDC.SetBkMode(TRANSPARENT)

    r = rc
    pDC.DrawText(m_sAttribute, r, DT_SINGLELINE|DT_VCENTER)


def GetItemValue(self) -> "LPARAM":
    return m_sAttribute


def SetItemValue(self, lParam) -> None:
    if lParam==0:
        TRACE0("CPropTreeItemStatic::SetItemValue() - Invalid lParam value\n")
        return

    m_sAttribute = lParam
