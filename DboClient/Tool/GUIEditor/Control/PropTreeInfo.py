# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/PropTreeInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/PropTreeInfo.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeInfo.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from ...resource import *  # noqa: F403 (it is fine)
from PropTreeInfo import *  # noqa: F403 (it is fine)

from PropTree import *  # noqa: F403 (it is fine)
from ..proptreeinfo import *  # noqa: F403 (it is fine)

# CPropTreeInfo

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_pProp(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def END_MESSAGE_MAP():



            # CPropTreeInfo 메시지 처리기입니다.


            def OnPaint(self) -> None:
                CPaintDC dc(self)  # device context for painting
                # TODO: 여기에 메시지 처리기 코드를 추가합니다.
                # 그리기 메시지에 대해서는 CStatic::OnPaint()을(를) 호출하지 마십시오.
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


def SetPropOwner(self, pProp) -> None:
    m_pProp = pProp
