# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeInfo.cpp` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeInfo.cpp : implementation file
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
from Resource import *  # noqa: F403 (it is fine)
from PropTreeInfo import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CPropTreeInfo

def __init__(self):
    m_pProp(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CPropTreeInfo)
    def ON_WM_PAINT():
        #}}AFX_MSG_MAP
        def END_MESSAGE_MAP():

            #///////////////////////////////////////////////////////////////////////////
            # CPropTreeInfo message handlers

            def SetPropOwner(self, pProp) -> None:
                m_pProp = pProp

def OnPaint(self) -> None:
    CPaintDC dc(self)
    rc: "CRect" = None

    GetClientRect(rc)

    dc.SelectObject(GetSysColorBrush(COLOR_BTNFACE))
    dc.PatBlt(rc.left, rc.top, rc.Width(), rc.Height(), PATCOPY)

    dc.DrawEdge(rc, BDR_SUNKENOUTER, BF_RECT)
    rc.DeflateRect(4, 4)

    ASSERT(m_pProp!=None)

    pItem = m_pProp.GetFocusedItem()

    if not m_pProp.IsWindowEnabled():
        dc.SetTextColor(GetSysColor(COLOR_GRAYTEXT))
    else:
        dc.SetTextColor(GetSysColor(COLOR_BTNTEXT))

    dc.SetBkMode(TRANSPARENT)
    dc.SelectObject(m_pProp.GetBoldFont())

    txt: "CString" = None

    if not pItem:
        txt.LoadString(IDS_NOITEMSEL)
    else:
        txt = pItem.GetLabelText()

    ir: "CRect" = None
    ir = rc

    # draw label
    dc.DrawText(txt, ir, DT_SINGLELINE|DT_CALCRECT)
    dc.DrawText(txt, ir, DT_SINGLELINE)

    ir.top = ir.bottom
    ir.bottom = rc.bottom
    ir.right = rc.right

    if pItem:
        txt = pItem.GetInfoText()
    else:
        txt.LoadString(IDS_SELFORINFO)

    dc.SelectObject(m_pProp.GetNormalFont())
    dc.DrawText(txt, ir, DT_WORDBREAK)
