# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_Note.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Shape_Note.cpp` (239 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Shape_Note import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSView import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


#////////////////////////////////////////////////////////////////////////
#
#	CShape_Note
#
#////////////////////////////////////////////////////////////////////////


def IMPLEMENT_SERIAL(arg0, arg1):


    def __init__(self, point):
        m_ptOrigin = point

        m_strNote = _T("New note")

        m_nWidth = 150
        m_nHeight = 75

        SetupTheme()

def GetBoundBox(self) -> "CRect":
    CRect rt( m_ptOrigin, CSize( m_nWidth, m_nHeight ) )
    return rt

def GetHandlePoint(self, handle) -> "CPoint":
    ASSERT( handle >= 0 and handle < 4 )

    match handle:
        case 0:
            return CPoint( m_ptOrigin )
        case 1:
            return CPoint( m_ptOrigin + CSize( 0, m_nHeight ) )
        case 2:
            return CPoint( m_ptOrigin + CSize( m_nWidth, m_nHeight ) )
        case 3:
            return CPoint( m_ptOrigin + CSize( m_nWidth, 0 ) )

    return CPoint()

def Intersects(self, rect) -> "bool":
    rgn: "CRgn" = None

    p = [None] * 5  # was CPoint[5]
    p[0] = m_ptOrigin
    p[1] = m_ptOrigin + CSize( 0, m_nHeight )
    p[2] = m_ptOrigin + CSize( m_nWidth, m_nHeight )
    p[3] = m_ptOrigin + CSize( m_nWidth, m_nCornerHeight )
    p[4] = m_ptOrigin + CSize( m_nWidth - m_nCornerWidth, 0 )

    rgn.CreatePolygonRgn( p, 5, WINDING )
    return rgn.RectInRegion( rect ) ? True : False

def Activate(self, point) -> None:
    if GetTextRect().PtInRect( point ):
        EditText()

def Drag(self, point) -> None:
    nMinWidth = m_nCornerWidth + 65
    nMinHeight = m_nCornerHeight + 10

    p: "CPoint" = None

    match m_hDragHandle:
        case 0:
            p = GetHandlePoint( 2 )
        m_nWidth = p.x - point.x
        m_nHeight = p.y - point.y
        if m_nWidth < nMinWidth:
            m_nWidth = nMinWidth
        if m_nHeight < nMinHeight:
            m_nHeight = nMinHeight
        m_ptOrigin = p - CSize(m_nWidth, m_nHeight)
        break

        case 1:
            p = GetHandlePoint( 3 )
        m_nWidth = p.x - point.x
        m_nHeight = point.y - p.y
        if m_nWidth < nMinWidth:
            m_nWidth = nMinWidth
        if m_nHeight < nMinHeight:
            m_nHeight = nMinHeight
        m_ptOrigin = p - CSize(m_nWidth, 0)
        break

        case 2:
            p = GetHandlePoint( 0 )
        m_nWidth = point.x - p.x
        m_nHeight = point.y - p.y
        if m_nWidth < nMinWidth:
            m_nWidth = nMinWidth
        if m_nHeight < nMinHeight:
            m_nHeight = nMinHeight
        break

        case 3:
            p = GetHandlePoint( 1 )
        m_nWidth = point.x - p.x
        m_nHeight = p.y - point.y
        if m_nWidth < nMinWidth:
            m_nWidth = nMinWidth
        if m_nHeight < nMinHeight:
            m_nHeight = nMinHeight
        m_ptOrigin = p - CSize(0, m_nHeight)
        break

    CShape.Drag( point )

def Render(self, pDC) -> None:
    CShape.Render( pDC )

    CPen pen( PS_SOLID, 0, m_LineColor )
    pOldPen: "CPen" = None
    CBrush brush( m_FillColor )
    CBrush shadowBrush( m_ShadowColor )
    pOldBrush: "CBrush" = None
    pOldFont: "CFont" = None

    pOldPen = pDC.SelectStockObject( NULL_PEN )
    pOldBrush = pDC.SelectObject(shadowBrush)
    pOldFont = pDC.SelectObject(m_pTextFont)

    # shadow
    sp = [None] * 5  # was CPoint[5]
    sp[0] = m_ptOrigin + CSize( 5, 5 )
    sp[1] = m_ptOrigin + CSize( 5, m_nHeight + 5 )
    sp[2] = m_ptOrigin + CSize( m_nWidth + 5, m_nHeight + 5 )
    sp[3] = m_ptOrigin + CSize( m_nWidth + 5, m_nCornerHeight + 5 )
    sp[4] = m_ptOrigin + CSize( m_nWidth - m_nCornerWidth + 5, 5 )
    pDC.Polygon( sp, 5 )

    # shape
    p = [None] * 6  # was CPoint[6]
    p[0] = m_ptOrigin
    p[1] = m_ptOrigin + CSize( 0, m_nHeight )
    p[2] = m_ptOrigin + CSize( m_nWidth, m_nHeight )
    p[3] = m_ptOrigin + CSize( m_nWidth, m_nCornerHeight )
    p[4] = m_ptOrigin + CSize( m_nWidth - m_nCornerWidth, 0 )
    p[5] = m_ptOrigin + CSize( m_nWidth - m_nCornerWidth, m_nCornerHeight )
    pDC.SelectObject( pen )
    pDC.SelectObject( brush )
    pDC.Polygon( p, 5 )
    pDC.MoveTo( p[3] )
    pDC.LineTo( p[5] )
    pDC.LineTo( p[4] )

    # text
    pDC.SetTextColor( m_TextColor )
    pDC.SetBkMode( TRANSPARENT )
    pDC.DrawText( m_strNote, GetTextRect(), DT_WORDBREAK | DT_NOPREFIX )

    pDC.SelectObject( pOldPen )
    pDC.SelectObject( pOldBrush )
    pDC.SelectObject( pOldFont )

def RenderTracker(self, pDC) -> None:
    CPen pen( PS_DOT, 0, m_LineColor ), *pOldPen
    pOldPen = pDC.SelectObject( pen )
    pDC.SetBkMode( TRANSPARENT )

    p = [None] * 6  # was CPoint[6]
    p[0] = m_ptOrigin
    p[1] = m_ptOrigin + CSize( 0, m_nHeight )
    p[2] = m_ptOrigin + CSize( m_nWidth, m_nHeight )
    p[3] = m_ptOrigin + CSize( m_nWidth, m_nCornerHeight )
    p[4] = m_ptOrigin + CSize( m_nWidth - m_nCornerWidth, 0 )
    p[5] = m_ptOrigin
    pDC.Polyline( p, 6 )

    pDC.SelectObject( pOldPen )

    CShape.RenderTracker( pDC )

def Serialize(self, ar) -> None:
    CShape.Serialize( ar )

    if ar.IsStoring():
        ar << m_strNote
        ar << m_nWidth
        ar << m_nHeight
    else:
        ar >> m_strNote
        ar >> m_nWidth
        ar >> m_nHeight

def SetupTheme(self) -> None:
    CShape.SetupTheme()

    m_nCornerWidth = GetDoc().GetTheme().GetCornerSize()
    m_nCornerHeight = GetDoc().GetTheme().GetCornerSize()

    m_pTextFont = GetDoc().GetTheme().GetNoteFont()

    m_TextColor = GetDoc().GetTheme().GetNoteTextColor()
    m_FillColor = GetDoc().GetTheme().GetNoteBackgroundColor()
    m_LineColor = GetDoc().GetTheme().GetLineColor()
    m_ShadowColor = GetDoc().GetTheme().GetNoteShadowColor()

def GetTextRect(self) -> "CRect":
    CRect rt( m_ptOrigin, CSize(m_nWidth - m_nCornerWidth, m_nHeight) )
    rt.DeflateRect( 8, 4, 3, 3 )
    return rt

def EditText(self) -> None:
    GetActiveView().BeginEditText( m_strNote, GetTextRect(), m_pTextFont, ES_MULTILINE )
