# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/property/PropTreeItemColor.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/property/PropTreeItemColor.cpp` (370 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeItemColor.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from PropTreeItemColor import *  # noqa: F403 (it is fine)

from PropTree import *  # noqa: F403 (it is fine)


# CPropTreeItemColor

@dataclass  # was a struct
class _ColorTableEntry:
    self.color: "COLORREF" = None
    self.rcSpot: "RECT" = None

static ColorTableEntry _crColors[] =





def ColorBox(pDC, pt, clr, bHover) -> None:
    CBrush br(clr)

    obr = pDC.SelectObject(br)

    pDC.PatBlt(pt.x, pt.y, 13, 13, PATCOPY)
    pDC.SelectObject(obr)

    rc: "CRect" = None
    rc.SetRect(pt.x - 2, pt.y - 2, pt.x + 15, pt.y + 15)

    pDC.DrawEdge(rc, (bHover) ? BDR_SUNKENOUTER : BDR_RAISEDINNER, BF_RECT)



def FindSpot(point) -> "LONG":
    for i in range(0, 40):
        if PtInRect(_crColors[i].rcSpot, point):
            return i

    return -1

COLORREF* CPropTreeItemColor.s_pColors = None


def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_cColor(0),
m_cPrevColor(0),
m_nSpot(-1),
m_bButton(False),
m_bInDialog(False)
    m_ControlType = _XPTI_ControlType_Color

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_KILLFOCUS():
        def ON_WM_PAINT():
            def ON_WM_CLOSE():
                def ON_WM_MOUSEMOVE():
                    def ON_WM_SETCURSOR():
                        def ON_WM_LBUTTONDOWN():
                            def END_MESSAGE_MAP():



                                # CPropTreeItemColor 메시지 처리기입니다.


                                def OnKillFocus(self, pNewWnd) -> None:
                                    CWnd.OnKillFocus(pNewWnd)

                                    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
                                    if not m_bInDialog:
                                        CommitChanges()

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # 그리기 메시지에 대해서는 CWnd::OnPaint()을(를) 호출하지 마십시오.
    pt: "CPoint" = None

    for i in range(0, 40):
        pt.x = (i & 7) * 18 + 3
        pt.y = (i >> 3) * 18 + 3
        ColorBox(dc, pt, _crColors[i].color, m_nSpot==i)
        SetRect(_crColors[i].rcSpot, pt.x, pt.y, pt.x + 13, pt.y + 13)

    ASSERT(m_pProp!=None)

    dc.SelectObject(m_pProp.GetNormalFont())

    CString s(_T("Color picker"))

    dc.SetBkMode(TRANSPARENT)
    dc.SetTextColor(GetSysColor(COLOR_BTNTEXT))
    dc.DrawText(s, m_rcButton, DT_SINGLELINE|DT_VCENTER|DT_CENTER)

    dc.DrawEdge(m_rcButton, m_bButton ? BDR_SUNKENOUTER : BDR_RAISEDINNER, BF_RECT)

def OnClose(self) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    CommitChanges()
    #	CWnd::OnClose();

def OnMouseMove(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    bButton: "BOOL" = None
    nSpot: "LONG" = None

    nSpot = FindSpot(point)
    if nSpot!=m_nSpot:
        Invalidate(False)
        m_nSpot = nSpot

    bButton = m_rcButton.PtInRect(point)

    if bButton!=m_bButton:
        m_bButton = bButton
        Invalidate(False)
    #	CWnd::OnMouseMove(nFlags, point);

def OnSetCursor(self, pWnd, nHitTest, message) -> "BOOL":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if nHitTest==HTCLIENT:
        point: "CPoint" = None

        GetCursorPos(point)
        ScreenToClient(point)

        if FindSpot(point)!=-1 or m_rcButton.PtInRect(point):
            #SetCursor(AfxGetApp()->LoadCursor(MAKEINTRESOURCE(IDC_FPOINT)));
            return True

    return CWnd.OnSetCursor(pWnd, nHitTest, message)

def OnLButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if m_nSpot!=-1:
        m_cColor = _crColors[m_nSpot].color
        CommitChanges()
    else:
        if m_rcButton.PtInRect(point):
            #
            # CHOOSECOLOR cc;
            # COLORREF clr[16];
            #
            # ZeroMemory(&cc, sizeof(CHOOSECOLOR));
            # cc.Flags = CC_FULLOPEN|CC_ANYCOLOR|CC_RGBINIT;
            # cc.lStructSize = sizeof(CHOOSECOLOR);
            # cc.hwndOwner = m_hWnd;
            # cc.rgbResult = m_cColor;
            # cc.lpCustColors = s_pColors ? s_pColors : clr;
            #
            # memset(clr, 0xff, sizeof(COLORREF) * 16);
            # clr[0] = m_cColor;
            #
            # m_bInDialog = TRUE;
            #
            # ASSERT(m_pProp!=NULL);
            # m_pProp->DisableInput();
            #
            # ShowWindow(SW_HIDE);
            #
            # if (ChooseColor(&cc))
            # m_cColor = cc.rgbResult;
            #
            # m_pProp->DisableInput(FALSE);
            # CommitChanges();

            CColorDialog dlg(m_cColor)

            m_bInDialog = True

            ASSERT(m_pProp!=None)
            m_pProp.DisableInput()

            ShowWindow(SW_HIDE)

            if dlg.DoModal() == IDOK:
                m_cColor = dlg.GetColor()

            m_pProp.DisableInput(False)

            m_bInDialog = False

            CommitChanges()
    #	CWnd::OnLButtonDown(nFlags, point);

def SetDefaultColorsList(self, pColors) -> None:
    s_pColors = pColors


def DrawAttribute(self, pDC, rc) -> None:
    ASSERT(m_pProp!=None)

    CRect r(rc)

    pDC.SelectObject(IsReadOnly() ? m_pProp.GetNormalFont() : m_pProp.GetBoldFont())

    if not m_pProp.IsWindowEnabled():
        pDC.SetTextColor(GetSysColor(COLOR_GRAYTEXT))
    else:
        pDC.SetTextColor(RGB(0,0,0))

    r.top += 1
    r.right = r.left + r.Height() - 1

    CBrush br(m_cColor)
    pold = pDC.SelectObject(br)
    pDC.PatBlt(r.left, r.top, r.Width(), r.Height(), PATCOPY)
    pDC.SelectObject(pold)

    pDC.DrawEdge(r, EDGE_SUNKEN, BF_RECT)

    s: "CString" = None

    r = rc
    r.left += r.Height()
    s.Format(_T("R=%d,G=%d,B=%d"), GetRValue(m_cColor),GetGValue(m_cColor), GetBValue(m_cColor))
    pDC.DrawText(s, r, DT_SINGLELINE|DT_VCENTER)


def GetItemValue(self) -> "LPARAM":
    return m_cColor


def SetItemValue(self, lParam) -> None:
    m_cColor = lParam


def OnMove(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnRefresh(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnCommit(self) -> None:
    ShowWindow(SW_HIDE)


def OnActivate(self) -> None:
    r: "CRect" = None

    m_cPrevColor = m_cColor

    r = m_rc
    r.right = r.left + 150
    r.bottom = r.top + 120

    ASSERT(m_pProp!=None)
    m_pProp.GetCtrlParent().ClientToScreen(r)

    if not IsWindow(m_hWnd):
        pszClassName: "LPCTSTR" = None

        pszClassName = AfxRegisterWndClass(CS_VREDRAW|CS_HREDRAW, LoadCursor(None, IDC_ARROW), (COLOR_BTNFACE + 1))

        dwStyle = WS_POPUP|WS_DLGFRAME

        CreateEx(0, pszClassName, _T(""), dwStyle, r, m_pProp.GetCtrlParent(), 0)
        m_rcButton.SetRect(40, 94, 110, 114)

    SetWindowPos(None, r.left, r.top, r.Width() + 1, r.Height(), SWP_NOZORDER|SWP_SHOWWINDOW)
    SetFocus()
