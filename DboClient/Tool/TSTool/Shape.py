# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Shape.cpp` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Shape import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSView import *  # noqa: F403 (it is fine)
from TSFrame import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


#////////////////////////////////////////////////////////////////////////
#
#	CShape
#
#////////////////////////////////////////////////////////////////////////


def IMPLEMENT_SERIAL(arg0, arg1):


    def GetDoc(self) -> "CTSDoc":
        return CTSDoc.GetInstance()

def GetActiveView(self) -> "CTSView":
    return CTSView( CTSFrame(AfxGetApp().m_pMainWnd).GetActiveView() )

def __init__(self):
    m_bDragging = False
    m_bZombie = False

def GetHandleAt(self, point) -> "HSHAPE":
    nHandleSize = GetDoc().GetTheme().GetHandleSize()

    for i in range(0, GetHandlesCount()):
        CRect rt( GetHandlePoint(i), CSize(0, 0) )
        rt.InflateRect( nHandleSize, nHandleSize )

        if rt.PtInRect( point ):
            return i

    return -1

def GetHandleCursor(self, handle) -> "HCURSOR":
    return AfxGetApp().LoadStandardCursor(IDC_ARROW)

def GetHandlePoint(self, handle) -> "CPoint":
    ASSERT(False)
    return CPoint()

def Intersects(self, point) -> "bool":
    CRect rt( point, CSize(0, 0) )
    rt.InflateRect( 1, 1 )
    return Intersects( rt )

def BeginDrag(self, point, handle=-1*/) -> None:
    ASSERT( not m_bDragging )

    m_ptDragPoint = point
    m_hDragHandle = handle
    m_ptLastPoint = point
    m_bDragging = True

def Drag(self, point) -> None:
    ASSERT( m_bDragging )

    if -1 == m_hDragHandle:
        delta = point - m_ptLastPoint
        m_ptOrigin += delta

    m_ptLastPoint = point

    GetDoc().OnShapeChange( self )

def EndDrag(self) -> None:
    ASSERT( m_bDragging )

    m_bDragging = False

def RenderTracker(self, pDC) -> None:
    nHandleSize = GetDoc().GetTheme().GetHandleSize()

    for i in range(0, GetHandlesCount()):
        CRect rt( GetHandlePoint( i ), CSize(0, 0) )
        rt.InflateRect( nHandleSize, nHandleSize )
        pDC.InvertRect( rt )

def OnMouseMove(self, point, nFlags) -> "HCURSOR":
    return AfxGetApp().LoadStandardCursor( IDC_ARROW )

def Serialize(self, ar) -> None:
    CObject.Serialize( ar )

    if ar.IsStoring():
        ar << m_ptOrigin
    else:
        ar >> m_ptOrigin
