# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/OutputBox.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/OutputBox.cpp` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# OutputBox.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from OutputBox import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# COutputBox

def __init__(self):
    m_bIsLog = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(COutputBox)
    def ON_WM_CTLCOLOR_REFLECT():
        #}}AFX_MSG_MAP
        def END_MESSAGE_MAP():

            #///////////////////////////////////////////////////////////////////////////
            # COutputBox message handlers

            def CtlColor(self, pDC, nCtlColor) -> "HBRUSH":
                # TODO: Change any attributes of the DC here

                # TODO: Return a non-NULL brush if the parent's handler should not be called

                pDC.SetBkMode(TRANSPARENT)
                if m_bIsLog:
                    pDC.SetTextColor(RGB(255, 128, 128))
                else:
                    pDC.SetTextColor(RGB(255, 255, 255))
                return GetStockObject(NULL_BRUSH)
                #return NULL;

def EraseBack(self, pDlg) -> None:
    if not pDlg:
        return

    CRect rectDlg, rectStatic, rect
    pDlg.GetWindowRect(rectDlg)
    GetWindowRect(rectStatic)
    rect.left = rectStatic.left - rectDlg.left
    rect.top = rectStatic.top - rectDlg.top
    rect.right = rect.left + rectStatic.Width()
    rect.bottom = rect.top + rectStatic.Height()
    pDlg.InvalidateRect(rect)
