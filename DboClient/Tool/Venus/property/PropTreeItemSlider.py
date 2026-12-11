# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/property/PropTreeItemSlider.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/property/PropTreeItemSlider.cpp` (414 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeItemSlider.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from PropTreeItemSlider import *  # noqa: F403 (it is fine)

from proptree import *  # noqa: F403 (it is fine)


# CPropTreeItemSlider

CX = 6 // In fact it's a half of width
CY = 6 // but it's a real height

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_FloatingPointMode = False
        m_FloatingData = 0

        m_ValueString = _T("0")

        m_iPos=0
        m_iMin=0
        m_iMax=255
        m_clrFrom=0x00000000
        m_clrTo=0xFFFFFFFF

        m_ControlType = _XPTI_ControlType_Slider

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_MOUSEMOVE():
            def ON_WM_LBUTTONDOWN():
                def ON_WM_LBUTTONUP():
                    def ON_WM_KEYDOWN():
                        def ON_WM_KILLFOCUS():
                            def ON_WM_CLOSE():
                                def END_MESSAGE_MAP():



                                    # CPropTreeItemSlider 메시지 처리기입니다.


                                    def OnPaint(self) -> None:
                                        CPaintDC dcPaint(self)  # device context for painting
                                        #	CPaintDC dc(this); // device context for painting
                                        # TODO: 여기에 메시지 처리기 코드를 추가합니다.
                                        # 그리기 메시지에 대해서는 __super::OnPaint()을(를) 호출하지 마십시오.
                                        dc: "CBitmapDC" = None
                                        rc: "CRect" = None
                                        rect: "CRect" = None
                                        rcFrame: "CRect" = None
                                        x: "int" = None
                                        y: "int" = None

                                        GetClientRect(rc)
                                        dc.Create(dcPaint,rc.Width(),rc.Height(),GetSysColor(COLOR_BTNFACE))

                                        rcFrame.SetRect(rc.left+CX,rc.top,rc.right-CX,rc.bottom-CY)
                                        dc.Draw3dRect( rcFrame,0x0,0xffffff)

                                        rect.top = 1
                                        rect.left = CX
                                        rect.right = CX+1
                                        rect.bottom = rc.bottom-(CY+2)

                                        iWidth = rc.Width()-CX*2

                                        # ----> //
                                        R1 = GetRValue(m_clrFrom); int R2=GetRValue(m_clrTo)
                                        G1 = GetGValue(m_clrFrom); int G2=GetGValue(m_clrTo)
                                        B1 = GetBValue(m_clrFrom); int B2=GetBValue(m_clrTo)

                                        for i in range(1, iWidth):
                                            dc.FillSolidRect(rect, RGB( R2-MulDiv(i, R1-R2, iWidth), G2-MulDiv(i, G1-G2, iWidth), B2-MulDiv(i, B1-B2, iWidth) ) )
                                            # MulDev(n1,n2,n3) = (n1*n2)/n3
                                            rect.OffsetRect(1,0)

                                        if GetRangeSize():
                                            x =CX+( (rc.Width()-CX*2)*GetPos())/GetRangeSize()
                                        else:
                                            x = 0

                                        y = rc.bottom-(CY+1)

                                        dc.MoveTo(x,y)
                                        dc.LineTo(x-CX,y+CY)
                                        dc.LineTo(x+CX,y+CY)
                                        dc.LineTo(x,y)

                                        dc.SelectObject(m_pProp.GetNormalFont())
                                        dc.SetTextColor(RGB(255,255,64))
                                        dc.SetBkMode(TRANSPARENT)
                                        r = rc
                                        r.bottom-=7
                                        dc.DrawText(m_ValueString, r, DT_SINGLELINE|DT_VCENTER|DT_CENTER); }

                                        def OnMouseMove(self, nFlags, point) -> None:
                                            # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
                                            if nFlags & MK_LBUTTON:
                                                rc: "CRect" = None
                                                GetClientRect(rc)
                                                if point.x < CX:
                                                    point.x = CX
                                                if point.x > rc.Width()-CX:
                                                    point.x = rc.Width() - CX
                                                point.x -= CX
                                                m_iPos = ( GetRangeSize()*point.x ) / (rc.Width()-CX*2)
                                                m_pProp.GetCtrlParent().SendMessage( WM_HSCROLL)

                                                if m_FloatingPointMode:
                                                    m_ValueString.Format("%4.4f",(GetValue() / 1000.0) )
                                                else:
                                                    m_ValueString.Format("%d", GetValue() )

                                                Invalidate(0)
                                            CWnd.OnMouseMove(nFlags, point)

                                        def OnLButtonDown(self, nFlags, point) -> None:
                                            # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
                                            SetCapture()

                                            rc: "CRect" = None
                                            GetClientRect(rc)
                                            if point.x < CX:
                                                point.x = CX
                                            if point.x > rc.Width()-CX:
                                                point.x = rc.Width() - CX
                                            point.x -= CX
                                            m_iPos = ( GetRangeSize()*point.x ) / (rc.Width()-(CX*2))

                                            m_pProp.GetCtrlParent().SendMessage( WM_HSCROLL)
                                            Invalidate(0)

                                            CWnd.OnLButtonDown(nFlags, point)

                                        def OnLButtonUp(self, nFlags, point) -> None:
                                            # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
                                            ReleaseCapture()

                                            CWnd.OnLButtonUp(nFlags, point)

                                            CommitChanges()

                                            #	CWnd::OnLButtonUp(nFlags, point);

                                        def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
                                            # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
                                            b = False
                                            if nChar==37:  # Left
                                            elif nChar==38:  # Up
                                            elif nChar==39:  # Right
                                            elif nChar==40:  # Down

                                            if b:
                                                m_pProp.GetCtrlParent().SendMessage( WM_HSCROLL)
                                                Invalidate(0)

                                            if nChar==VK_ESCAPE:
                                                CommitChanges()
                                            CWnd.OnKeyDown(nChar, nRepCnt, nFlags)

                                        def OnKillFocus(self, pNewWnd) -> None:
                                            CWnd.OnKillFocus(pNewWnd)

                                            # TODO: 여기에 메시지 처리기 코드를 추가합니다.
                                            CommitChanges()

                                        def OnClose(self) -> None:
                                            # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
                                            CommitChanges()
                                            #	CWnd::OnClose();

                                        def DrawAttribute(self, pDC, rc) -> None:
                                            ASSERT(m_pProp!=None)

                                            #
                                            # pDC->SelectObject(IsReadOnly() ? m_pProp->GetNormalFont() : m_pProp->GetBoldFont());
                                            # pDC->SetTextColor(RGB(0,0,0));
                                            # pDC->SetBkMode(TRANSPARENT);
                                            #
                                            # CRect r = rc;
                                            #
                                            # pDC->DrawText(m_ValueString, r, DT_SINGLELINE|DT_VCENTER);

                                            CRect crc(rc)
                                            rect: "CRect" = None
                                            rcFrame: "CRect" = None
                                            x: "int" = None
                                            y: "int" = None

                                            pDC.FillSolidRect(crc, GetSysColor(COLOR_BTNFACE) )

                                            rect.top = 1
                                            rect.left = crc.left+CX
                                            rect.right = crc.left+CX+1
                                            rect.bottom = crc.bottom-(CY+2)

                                            iWidth = crc.Width()-CX*2

                                            # ----> //
                                            R1 = GetRValue(m_clrFrom)
                                            R2 = GetRValue(m_clrTo)
                                            G1 = GetGValue(m_clrFrom)
                                            G2 = GetGValue(m_clrTo)
                                            B1 = GetBValue(m_clrFrom)
                                            B2 = GetBValue(m_clrTo)

                                            for i in range(1, iWidth):
                                                pDC.FillSolidRect(rect, RGB( R2-MulDiv(i, R1-R2, iWidth), G2-MulDiv(i, G1-G2, iWidth), B2-MulDiv(i, B1-B2, iWidth) ) )
                                                rect.OffsetRect(1,0)

                                            rcFrame.SetRect(crc.left+CX,crc.top,crc.right-CX,crc.bottom-CY)
                                            pDC.Draw3dRect( rcFrame,0x0,0xffffff)

                                            if GetRangeSize():
                                                x = crc.left+CX+( (crc.Width()-CX*2)*GetPos())/GetRangeSize()
                                            else:
                                                x = crc.left

                                            y = crc.top+(crc.bottom-crc.top)-(CY+1)

                                            CPen pn1(PS_SOLID, 1,RGB(0,0,0) )
                                            pOld: "CPen" = None
                                            pOld = pDC.SelectObject(pn1)

                                            pDC.MoveTo(x,y)
                                            pDC.LineTo(x-CX,y+CY)
                                            pDC.LineTo(x+CX,y+CY)
                                            pDC.LineTo(x,y)

                                            pDC.SelectObject(pOld)

                                            pDC.SelectObject(m_pProp.GetNormalFont())
                                            pDC.SetTextColor(RGB(255,255,64))
                                            pDC.SetBkMode(TRANSPARENT)
                                            r = crc
                                            r.bottom-=7

                                            pDC.DrawText(m_ValueString, r, DT_SINGLELINE|DT_VCENTER|DT_CENTER)


                                        def GetItemValue(self) -> "LPARAM":
                                            if m_FloatingPointMode:
                                                m_FloatingData = ((m_iPos + m_iMin) / 1000.0)
                                                return (LPARAM)&m_FloatingData
                                            else:
                                                return (m_iPos + m_iMin)


                                        def SetItemValue(self, lParam) -> None:
                                            value: "int" = None
                                            if m_FloatingPointMode:
                                                value = ((*lParam) * 1000.0)
                                                m_ValueString.Format("%4.4f",*lParam)
                                            else:
                                                value = lParam
                                                m_ValueString.Format("%d",value)

                                            SetPos( value )


                                        def OnMove(self) -> None:
                                            if IsWindow(m_hWnd):
                                                SetWindowPos(None, m_rc.left, m_rc.top, m_rc.Width(), m_rc.Height(), SWP_NOZORDER|SWP_NOACTIVATE)


                                        def OnRefresh(self) -> None:
                                            if IsWindow(m_hWnd):
                                                pass  # TODO(snake): port the rest of this
                                                #SetPos( m_Value );


                                        def OnCommit(self) -> None:
                                            pt: "POINT" = None
                                            rc: "CRect" = None
                                            GetCursorPos( pt )
                                            GetWindowRect( rc )


                                            #if( !rc.PtInRect(pt) )
                                            if True:  # scoped block (python does not have those, so here is an if)
                                                ShowWindow(SW_HIDE)


                                        def OnActivate(self) -> None:
                                            if not IsWindow(m_hWnd):
                                                pszClassName: "LPCTSTR" = None

                                                pszClassName = AfxRegisterWndClass(CS_VREDRAW|CS_HREDRAW, LoadCursor(None, IDC_ARROW), (COLOR_BTNFACE + 1))

                                                dwStyle = WS_CHILD

                                                CreateEx(0, pszClassName, _T(""), dwStyle, m_rc, m_pProp.GetCtrlParent(), 0)

                                                SendMessage(WM_SETFONT, m_pProp.GetNormalFont().m_hObject)

                                            SetWindowPos(None, m_rc.left, m_rc.top, m_rc.Width(), m_rc.Height(), SWP_NOZORDER|SWP_SHOWWINDOW)
                                            SetFocus()


                                        def SetRange(self, fMin, fMax) -> None:
                                            if m_FloatingPointMode:
                                                m_iMin = (min(fMin,fMax) * 1000.0)
                                                m_iMax = (max(fMin,fMax) * 1000.0)
                                            else:
                                                m_iMin = min(fMin,fMax)
                                                m_iMax = max(fMin,fMax)

                                        def SetRange(self, iMin, iMax) -> None:
                                            if m_FloatingPointMode:
                                                m_iMin = (min(iMin,iMax) * 1000.0)
                                                m_iMax = (max(iMin,iMax) * 1000.0)
                                            else:
                                                m_iMin = min(iMin,iMax)
                                                m_iMax = max(iMin,iMax)


                                        def SetColors(self, From, To) -> None:
                                            m_clrFrom = From
                                            m_clrTo = To
                                            #	Invalidate(0);


                                        def SetPos(self, nPos) -> None:
                                            if nPos>= m_iMin and nPos<=m_iMax:
                                                m_iPos = nPos
                                                if IsWindow(m_hWnd):
                                                    Invalidate(False)
