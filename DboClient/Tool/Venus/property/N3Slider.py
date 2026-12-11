# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/property/N3Slider.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/property/N3Slider.cpp` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# N3Slider.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from N3Slider import *  # noqa: F403 (it is fine)
from ..n3slider import *  # noqa: F403 (it is fine)


# N3SlierFrame

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def END_MESSAGE_MAP():



            # N3SlierFrame 메시지 처리기입니다.


            def OnPaint(self) -> None:
                CPaintDC dc(self)  # device context for painting
                # TODO: 여기에 메시지 처리기 코드를 추가합니다.
                # 그리기 메시지에 대해서는 CStatic::OnPaint()을(를) 호출하지 마십시오.
                CBrush brush(m_clrColor)
                rc: "CRect" = None
                GetClientRect(rc)
                dc.FillRect(rc,brush)
                brush.DeleteObject()

def SetColor(self, color) -> None:
    m_clrColor = color
    Invalidate()

def GetColor(self) -> "COLORREF":
    return m_clrColor



# N3Slider

CX = 6 // In fact it's a half of width
CY = 6 // but it's a real height

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_iPos = 0
        m_iMin = 0
        m_iMax = 0
        m_clrFrom = 0
        m_clrTo = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_MOUSEMOVE():
            def ON_WM_LBUTTONDOWN():
                def ON_WM_LBUTTONUP():
                    def ON_WM_KEYDOWN():
                        def END_MESSAGE_MAP():



                            # N3Slider 메시지 처리기입니다.

                            # D:\WorkNet\Tool\Venus\N3Slider.cpp : 구현 파일입니다.
                            #


                            def OnPaint(self) -> None:
                                #	CPaintDC dc(this); // device context for painting
                                CPaintDC dcPaint(self)  # device context for painting
                                # TODO: 여기에 메시지 처리기 코드를 추가합니다.
                                # 그리기 메시지에 대해서는 CWnd::OnPaint()을(를) 호출하지 마십시오.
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

                                x =CX+( (rc.Width()-CX*2)*GetPos())/GetRangeSize()
                                y = rc.bottom-(CY+1)

                                dc.MoveTo(x,y)
                                dc.LineTo(x-CX,y+CY)
                                dc.LineTo(x+CX,y+CY)
                                dc.LineTo(x,y);/*


                                rect: "CRect" = None
                                rect.top = CY
                                rect.left = CX
                                rect.right = CX+1
                                rect.bottom = rc.bottom-CY

                                iWidth = rc.Width()-CX*2

                                # ----> //
                                R1 = GetRValue(m_clrFrom); int R2=GetRValue(m_clrTo)
                                G1 = GetGValue(m_clrFrom); int G2=GetGValue(m_clrTo)
                                B1 = GetBValue(m_clrFrom); int B2=GetBValue(m_clrTo)

                                for i in range(1, iWidth):
                                    dc.FillSolidRect(rect, RGB( R2-MulDiv(i, R1-R2, iWidth), G2-MulDiv(i, G1-G2, iWidth), B2-MulDiv(i, B1-B2, iWidth) ) )
                                    # MulDev(n1,n2,n3) = (n1*n2)/n3
                                    rect.OffsetRect(1,0)


                                x = CX+( (rc.Width()-CX*2)*GetPos())/GetRangeSize()
                                y = 0

                                OldR2 = dc.SetROP2(R2_NOT)
                                dc.MoveTo(x-1,y)
                                dc.LineTo(x-1,y+rc.Height() )
                                dc.MoveTo(x+1,y)
                                dc.LineTo(x+1,y+rc.Height() )
                                dc.SetROP2(OldR2)
                                dc.Draw3dRect( CRect(rc.left+CX,rc.top+CY,rc.right-CX,rc.bottom-CY),0x0,0xffffff);*/

def OnMouseMove(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if GetCapture() == self:
        rc: "CRect" = None
        GetClientRect(rc)
        if point.x < CX:
            point.x = CX
        if point.x > rc.Width()-CX:
            point.x = rc.Width() - CX
        point.x -= CX
        m_iPos = ( GetRangeSize()*point.x ) / (rc.Width()-CX*2)
        GetParent().SendMessage( WM_HSCROLL)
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

    GetParent().SendMessage( WM_HSCROLL)
    Invalidate(0)
    CWnd.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    ReleaseCapture()
    CWnd.OnLButtonUp(nFlags, point)

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    b = False
    if nChar==37:  # Left
    elif nChar==38:  # Up
    elif nChar==39:  # Right
    elif nChar==40:  # Down

    if b:
        GetParent().SendMessage( WM_HSCROLL)
        Invalidate(0)
    CWnd.OnKeyDown(nChar, nRepCnt, nFlags)


def SetRange(self, iMin, iMax) -> None:
    m_iMin = min(iMin,iMax)
    m_iMax = max(iMin,iMax)
def SetColors(self, From, To) -> None:
    m_clrFrom = From
    m_clrTo = To
    Invalidate(0)
