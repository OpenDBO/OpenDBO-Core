# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/InPlaceEdit.py

Python module, lovingly hand-ported from `DboClient/Tool/NaviTool/InPlaceEdit.cpp` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from InPlaceEdit import *  # noqa: F403 (it is fine)
# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif
#///////////////////////////////////////////////////////////////////////////
# CInPlaceEdit
def __init__(self, iItem, iSubItem, sInitText):
    m_iItem = iItem
    m_iSubItem = iSubItem
    m_bESC = False
def __del__(self):
    pass  # TODO(snake): port the rest of this
def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CInPlaceEdit)
    def ON_WM_KILLFOCUS():
        def ON_WM_NCDESTROY():
            def ON_WM_CHAR():
                def ON_WM_CREATE():
                    #}}AFX_MSG_MAP
                    def END_MESSAGE_MAP():
                        #///////////////////////////////////////////////////////////////////////////
                        # CInPlaceEdit message handlers
                        def PreTranslateMessage(self, pMsg) -> "BOOL":
                            if pMsg.message == WM_KEYDOWN:
                                if pMsg.wParam == VK_RETURN or pMsg.wParam == VK_DELETE or pMsg.wParam == VK_ESCAPE or GetKeyState( VK_CONTROL):
                                    .TranslateMessage(pMsg)
                                    .DispatchMessage(pMsg)
                                    return True
                            return CEdit.PreTranslateMessage(pMsg)
def OnKillFocus(self, pNewWnd) -> None:
    CEdit.OnKillFocus(pNewWnd)
    str: "CString" = None
    GetWindowText(str)
    dispinfo: "LV_DISPINFO" = None
    dispinfo.hdr.hwndFrom = GetParent().m_hWnd
    dispinfo.hdr.idFrom = GetDlgCtrlID()
    dispinfo.hdr.code = LVN_ENDLABELEDIT
    dispinfo.item.mask = LVIF_TEXT
    dispinfo.item.iItem = m_iItem
    dispinfo.item.iSubItem = m_iSubItem
    dispinfo.item.pszText = m_bESC ? None : LPTSTR(str)
    dispinfo.item.cchTextMax = str.GetLength()
    GetParent().SendMessage(WM_NOTIFY,GetParent().GetDlgCtrlID(),(LPARAM)&dispinfo)
    DestroyWindow()

def OnNcDestroy(self) -> None:
    CEdit.OnNcDestroy()
    del self
def OnChar(self, nChar, nRepCnt, nFlags) -> None:
    if nChar == VK_ESCAPE or nChar == VK_RETURN:
        if nChar == VK_ESCAPE:
            m_bESC = True
        GetParent().SetFocus()
        return
    CEdit.OnChar(nChar, nRepCnt, nFlags)
    # 필요하다면 에디트컨트롤의 크기를 변경한다.
    # 문자열의 크기를 알아낸다.
    str: "CString" = None
    GetWindowText( str )
    CWindowDC dc(self)
    pFont = GetParent().GetFont()
    pFontDC = dc.SelectObject( pFont )
    size = dc.GetTextExtent( str )
    dc.SelectObject( pFontDC )
    size.cx += 5  # 여분의 버퍼를 추가한다.
    # 클라이언트 사격형 크기를 알아낸다.
    CRect rect, parentrect
    GetClientRect( rect )
    GetParent().GetClientRect( parentrect )
    # 부모의 좌표로 사각형을 변환한다.
    ClientToScreen( rect )
    GetParent().ScreenToClient( rect )
    # 컨트롤이 크기변경될 필요가 있느지 체크하고
    # 늘어날 공간이 있는지 체크
    if size.cx > rect.Width():
        if size.cx + rect.left < parentrect.right:
            rect.right = rect.left + size.cx
        else:
            rect.right = parentrect.right
        MoveWindow( rect )
def OnCreate(self, lpCreateStruct) -> "int":
    if CEdit.OnCreate(lpCreateStruct) == -1:
        return -1
    # 적당한 폰트를 지정
    font = GetParent().GetFont()
    SetFont(font)
    SetWindowText( m_sInitText )
    SetFocus()
    SetSel( 0, -1 )
    return 0
