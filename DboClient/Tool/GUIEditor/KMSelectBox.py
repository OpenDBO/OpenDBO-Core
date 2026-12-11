# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/KMSelectBox.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/KMSelectBox.cpp` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from StdAfx import *  # noqa: F403 (it is fine)

from KMSelectBox import *  # noqa: F403 (it is fine)


#@@---------------------------------------------------------------------------
def InitMember(self) -> None:
    m_hWnd = None
    m_pDC = None

    #// point, rect
    m_ptCrossCur.x = m_ptCrossCur.y = 0
    m_ptCrossOld.x = m_ptCrossOld.y = 0

    SetRectEmpty( m_rcSelectCur )
    SetRectEmpty( m_rcSelectOld )

    m_czClient.cx = m_czClient.cy = 0

    #// pen, brush
    m_crCross = RGB(0,0,0)
    m_crSelect = RGB(0,0,0)

    m_penCross = None
    m_penSelect = None
    m_brSelect = None

    # is...
    m_bUseCrossMode = True
    m_bInBoxMode = False
    m_bIsOneClick = False

# end of InitMember()


#@@---------------------------------------------------------------------------
def Create(self, hWnd, bUseCross) -> None:
    m_hWnd = hWnd
    m_pDC = None

    #// point, rect
    m_ptCrossCur.x = m_ptCrossCur.y = 0
    m_ptCrossOld.x = m_ptCrossOld.y = 0

    SetRectEmpty( m_rcSelectCur )
    SetRectEmpty( m_rcSelectOld )

    m_czClient.cx = m_czClient.cy = 0

    #// pen, brush
    m_crCross = RGB(0,0,0)
    m_crSelect = RGB(0,0,0)

    m_penCross = GetStockObject(WHITE_PEN)
    m_penSelect = GetStockObject(WHITE_PEN)
    m_brSelect = GetStockObject(NULL_BRUSH)

    # is...
    m_bUseCrossMode = bUseCross
    m_bInBoxMode = False
    m_bIsOneClick = False

# end of Create()


#@@---------------------------------------------------------------------------
def Delete(self) -> None:
    #
    InitMember()

# end of Delete()


###Cross
#@@---------------------------------------------------------------------------
def DrawXORCross(self, point) -> None:
    if m_bUseCrossMode == False:
        return

    SelectObject( m_pDC.GetSafeHdc(), m_penCross )
    SetROP2( m_pDC.GetSafeHdc(), R2_XORPEN )

    # h
    MoveToEx( m_pDC.GetSafeHdc(), 0, point.y, None)
    LineTo ( m_pDC.GetSafeHdc(), m_czClient.cx, point.y)

    # v
    MoveToEx( m_pDC.GetSafeHdc(), point.x, 0, None )
    LineTo ( m_pDC.GetSafeHdc(), point.x, m_czClient.cy )

# end of DrawXORCross()


#@@---------------------------------------------------------------------------
def CrossDraw(self, ptMove) -> None:
    m_ptCrossCur.x = ptMove.x
    m_ptCrossCur.y = ptMove.y

    DrawXORCross( m_ptCrossOld )
    DrawXORCross( m_ptCrossCur )

    m_ptCrossOld.x = m_ptCrossCur.x
    m_ptCrossOld.y = m_ptCrossCur.y

# end of CrossDraw()


#@@---------------------------------------------------------------------------
def CrossErase(self) -> None:
    DrawXORCross( m_ptCrossOld )
# end of CrossErase()


###Box
#@@---------------------------------------------------------------------------
def DrawXORBox(self, rect) -> None:
    SelectObject( m_pDC.GetSafeHdc(), m_brSelect )
    SelectObject( m_pDC.GetSafeHdc(), m_penSelect )
    SetROP2( m_pDC.GetSafeHdc(), R2_XORPEN )

    Rectangle( m_pDC.GetSafeHdc(), rect.left, rect.top, rect.right, rect.bottom )

# end of DrawXORBox()


#@@---------------------------------------------------------------------------
def BoxDraw(self, ptMoveBR) -> None:
    # out of Client Area
    if ptMoveBR.x > m_czClient.cx:
        ptMoveBR.x = m_czClient.cx
    if ptMoveBR.y > m_czClient.cy:
        ptMoveBR.y = m_czClient.cy

    if ptMoveBR.x < 0:
        ptMoveBR.x = 0
    if ptMoveBR.y < 0:
        ptMoveBR.y = 0

    m_rcSelectCur.right = ptMoveBR.x
    m_rcSelectCur.bottom = ptMoveBR.y

    DrawXORBox( m_rcSelectOld )
    DrawXORBox( m_rcSelectCur )

    CopyRect( m_rcSelectOld, m_rcSelectCur )

# end of BoxDraw()


#@@---------------------------------------------------------------------------
def BoxErase(self) -> None:
    DrawXORBox( m_rcSelectOld )
# end of BoxErase()


#@@---------------------------------------------------------------------------
def NormalizeRect(self, rect) -> None:
    temp = 0

    if rect.left > rect.right:
        temp = rect.right
        rect.right = rect.left
        rect.left = temp

    if rect.top > rect.bottom:
        temp = rect.bottom
        rect.bottom = rect.top
        rect.top = temp

# end of NormalizeRect()


#@@---------------------------------------------------------------------------
def UpdateClientSize(self, nWidth, nHeight) -> None:
    m_czClient.cx = nWidth
    m_czClient.cy = nHeight

# end of UpdateClientSize()


#@@---------------------------------------------------------------------------
def Draw(self, ptCur) -> None:
    if m_bInBoxMode == False:
        CrossDraw( ptCur )
    else:
        BoxDraw( ptCur )


# end of Draw()


#@@---------------------------------------------------------------------------
def Erase(self) -> None:
    CrossErase()
    BoxErase()
# end of Update()


#@@---------------------------------------------------------------------------
def BoxBegin(self, ptStart) -> None:
    if m_bInBoxMode == True:
        return

    CrossErase()

    if m_czClient.cx < ptStart.x:
        m_rcSelectCur.left = m_czClient.cx
    else:
        m_rcSelectCur.left = ptStart.x
    if m_czClient.cy < ptStart.y:
        m_rcSelectCur.top = m_czClient.cy
    else:
        m_rcSelectCur.top = ptStart.y

    m_bInBoxMode = True

    SetCapture( m_hWnd )

# end of BoxBegin()


#@@---------------------------------------------------------------------------
def BoxEnd(self) -> None:
    if m_bInBoxMode == False:
        return

    CrossErase()

    m_bInBoxMode = False

    ReleaseCapture()

    # re-arrange rect structure
    NormalizeRect( m_rcSelectCur )

# end of BoxEnd()


#@@---------------------------------------------------------------------------
# Append by Peessi
def ClearRects(self) -> None:
    m_rcSelectCur.bottom = 0
    m_rcSelectCur.right = 0
    m_rcSelectCur.left = 0
    m_rcSelectCur.top = 0

    m_rcSelectOld.bottom = 0
    m_rcSelectOld.right = 0
    m_rcSelectOld.left = 0
    m_rcSelectOld.top = 0
