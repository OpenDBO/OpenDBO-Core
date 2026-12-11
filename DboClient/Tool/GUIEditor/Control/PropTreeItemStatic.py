# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/PropTreeItemStatic.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/PropTreeItemStatic.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ..proptreeitemstatic import *  # noqa: F403 (it is fine)

from PropTree import *  # noqa: F403 (it is fine)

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
