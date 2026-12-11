# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/OutputBox.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/OutputBox.cpp` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: OutputBox.cpp
# Author		:
# Copyright		: (주)NTL
# Date			:
# Abstract		:
#
# Desc          :
#


from stdafx import *  # noqa: F403 (it is fine)
from OutputBox import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif


#////////////////////////////////////////////////////////////////////////
#
# COutputBox
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_bIsLog = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def EraseBack(self, pDlg) -> None:
    if None == pDlg:
        return

    rectDlg: "CRect" = None
    pDlg.GetWindowRect( rectDlg )

    rectStatic: "CRect" = None
    GetWindowRect( rectStatic )

    rect: "CRect" = None
    rect.left = rectStatic.left - rectDlg.left
    rect.top = rectStatic.top - rectDlg.top
    rect.right = rect.left + rectStatic.Width()
    rect.bottom = rect.top + rectStatic.Height()

    pDlg.InvalidateRect( rect )

def CtlColor(self, pDC, nCtlColor) -> "HBRUSH":
    pDC.SetBkMode( TRANSPARENT )

    if m_bIsLog:
        pDC.SetTextColor( RGB( 255, 128, 128 ) )
    else:
        pDC.SetTextColor( RGB( 255, 255, 255 ) )

    return GetStockObject( NULL_BRUSH )

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CTLCOLOR_REFLECT():
        def END_MESSAGE_MAP():
            pass  # TODO(snake): port the rest of this
