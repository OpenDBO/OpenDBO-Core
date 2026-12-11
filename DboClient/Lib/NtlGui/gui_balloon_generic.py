# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_balloon_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_balloon_generic.cpp` (177 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_Balloon_Generic import *  # noqa: F403 (it is fine)
from gui_DynamicOutline import *  # noqa: F403 (it is fine)

START_GUI

BALLOON_MIN_WIDTH = 30

#//////////////////////////////////////////////////////////////////////////////
# Constructor & Destructor

def __init__(self, pSelf, bLeft):
    super().__init__()  # was a C++ initializer list: m_pBalloon( pSelf ), m_pOutline( NULL ), m_nMarginX( 0 ), m_nMarginY( 0 ), m_ptTailLT( 0, 0 )
    m_pOutline = NTL_NEW CDynamicOutline( pSelf, True )

    m_SlotSetOption = m_pBalloon.SigSetOptions().Connect( self, CBalloon_Generic.OnSetOption )
    m_SlotMove = m_pBalloon.SigMove().Connect( self, CBalloon_Generic.OnMove )
    m_SlotPaint = m_pBalloon.SigPaint().Connect( self, CBalloon_Generic.OnPaint )
    m_SlotSetAlpha = m_pBalloon.SigSetAlpha().Connect( self, CBalloon_Generic.OnSetAlpha )
    m_SlotSetColor = m_pBalloon.SigSetColor().Connect( self, CBalloon_Generic.OnSetColor )

    SetOrigin( 0, 0, bLeft )

def __del__(self, arg1):
    NTL_DELETE( m_pOutline )

#//////////////////////////////////////////////////////////////////////////////
# Operations

def SetOrigin(self, nScreenX, nScreenY, bLeft) -> "VOID":
    if bLeft:
        m_ptTailLT.x = nScreenX
        m_fTailFactor = 0.666666
    else:
        m_ptTailLT.x = nScreenX - m_pOutline.GetTailWidth()
        m_fTailFactor = 0.333333

    m_ptTailLT.y = nScreenY - m_pOutline.GetTailHeight()

def SetOriginNow(self, nScreenX, nScreenY, bLeft) -> "VOID":
    nOriTailLT_X = m_ptTailLT.x
    nOriTailLT_Y = m_ptTailLT.y

    SetOrigin( nScreenX, nScreenY, bLeft )

    nDiffX = m_ptTailLT.x - nOriTailLT_X
    nDiffY = m_ptTailLT.y - nOriTailLT_Y

    rect = m_pBalloon.GetScreenRect()
    m_pBalloon.SetPosition( rect.left + nDiffX, rect.top + nDiffY )

def CalcRect(self, arg1) -> "VOID":
    nTailX: "INT" = None
    CRectangle rcInRect, rcOutRect, rcParent, rcTemp

    if m_pBalloon.m_pStaticBox.GetWidth() == 0 or m_pBalloon.m_pStaticBox.GetHeight() == 0:
        m_pBalloon.Show( False )
        return
    else:
        m_pBalloon.Show( True )

    INT nStaticWidth, nStaticHeight
    nStaticWidth = m_pBalloon.m_pStaticBox.GetWidth() + 2 * m_nMarginX
    nStaticHeight= m_pBalloon.m_pStaticBox.GetHeight() + 2 * m_nMarginY

    # 최소폭
    # 일단 시간이 급하므로... 나중에 대폭 수정한다.

    if nStaticWidth + m_pOutline.GetLeftCX() + m_pOutline.GetRightCX() < m_pOutline.GetTailWidth() + m_pOutline.GetLeftCornerCX() + m_pOutline.GetRightCornerCX():
        nBeforeWidth = nStaticWidth
        nStaticWidth = m_pOutline.GetTailWidth() + m_pOutline.GetLeftCornerCX() + m_pOutline.GetRightCornerCX()
        - m_pOutline.GetLeftCX() - m_pOutline.GetRightCX()

        nOffset = ( ( nStaticWidth - nBeforeWidth ) / 2 )

        m_pBalloon.m_pStaticBox.SetPosition( m_pOutline.GetLeftCX() + m_nMarginX + nOffset, m_pOutline.GetTopCY() + m_nMarginY )
        nTailX = m_pOutline.GetLeftCornerCX()
    else:
        m_pBalloon.m_pStaticBox.SetPosition( m_pOutline.GetLeftCX() + m_nMarginX, m_pOutline.GetTopCY() + m_nMarginY )

        nTailX = ( nStaticWidth * m_fTailFactor )

        if nTailX < m_pOutline.GetLeftCornerCX():
            nTailX = m_pOutline.GetLeftCornerCX()

    rcInRect.left = m_ptTailLT.x - ( nTailX + m_nMarginX )
    rcInRect.top = m_ptTailLT.y - nStaticHeight - 1
    rcInRect.right = rcInRect.left + nStaticWidth
    rcInRect.bottom = rcInRect.top + nStaticHeight

    rcOutRect = m_pOutline.SetInScreenRect( rcInRect, nTailX )

    # 부모 좌표의 상대 위치로 좌표 바꿈.
    if m_pBalloon.GetParent():
        rcParent = m_pBalloon.GetParent().GetScreenRect()

        rcTemp.left = rcOutRect.left - rcParent.left
        rcTemp.top = rcOutRect.top - rcParent.top
        rcTemp.right = rcTemp.left + rcOutRect.GetWidth()
        rcTemp.bottom = rcTemp.top + rcOutRect.GetHeight()

        rcOutRect = rcTemp

    m_pBalloon.SetPosition( rcOutRect )

def SetBalloonColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    m_pOutline.SetSurfaceColor( ucRed, ucGreen, ucBlue )

#///////////////////////////////////////////////////////////////////////////
# callback function

def OnPaint(self, arg1) -> "VOID":
    m_pOutline.Paint( m_pBalloon.GetRenderTop() )

def OnSetOption(self, options) -> "VOID":
    if options.Exists( "margin_x" ):
        m_nMarginX = options.GetValueAsInt( "margin_x" )
    if options.Exists( "margin_y" ):
        m_nMarginY = options.GetValueAsInt( "margin_y" )

    # Outline SetOption
    m_pOutline.SetSurfaces( options )

def OnMove(self, nOldX, nOldY) -> "VOID":
    if not m_pBalloon.m_pStaticBox or not m_pOutline or not m_pBalloon:
        return

    rect = m_pBalloon.GetScreenRect()

    # 스크린 좌표를 넘겨준다.
    m_pOutline.SetMove( rect.left, rect.top )

def OnSetAlpha(self, ucAlpha) -> "VOID":
    #
    m_pOutline.SetSurfaceAlpha( ucAlpha )

def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    m_pOutline.SetSurfaceColor( ucRed, ucGreen, ucBlue )


END_GUI
