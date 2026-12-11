# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_Link.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Shape_Link.cpp` (688 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from Shape_Link import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSView import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI
from EntityRegisterDiag import *  # noqa: F403 (it is fine)
from Attr_Link import *  # noqa: F403 (it is fine)
from OptionListBox import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


#////////////////////////////////////////////////////////////////////////
#
#	계산 함수
#
#////////////////////////////////////////////////////////////////////////


def s_CalcSafeBox(p1, p2, nWidth, p) -> None:
    dx = p1.x - p2.x
    dy = p1.y - p2.y
    diag = .sqrt( dx * dx + dy * dy )

    ox = 0
    oy = 0

    if 0 != diag:
        rx = dx / diag
        ry = dy / diag
        ox = (nWidth * ry)
        oy = (nWidth * rx)

    p[0] = p1 + CSize(-ox, oy)
    p[1] = p1 + CSize(ox, -oy)
    p[2] = p2 + CSize(ox, -oy)
    p[3] = p2 + CSize(-ox, oy)


def s_Transform(p, nCount, A, B, R) -> None:
    dx = B.x - A.x
    dy = B.y - A.y
    dLength = .sqrt( dx * dx + dy * dy )

    if 0 == dLength:
        for i in range(0, nCount):
            p[i] = CPoint( 0, 0 )
        return

    rx = dx / dLength
    ry = dy / dLength

    ox = dx > 0 ? R.right - A.x : R.left - A.x
    oy = ox * (dy / dx)

    if A.y + oy > R.bottom or A.y + oy < R.top:
        oy = dy > 0 ? R.bottom - A.y : R.top - A.y
        ox = oy * (dx / dy)

    CPoint O( (A.x + ox), (A.y + oy) )

    for i in range(0, nCount):
        ax = p[i].x
        ay = p[i].y
        p[i].x = O.x + (rx * ax - ry * ay)
        p[i].y = O.y + (ry * ax + rx * ay)

#////////////////////////////////////////////////////////////////////////
#
#	CShape_Link
#
#////////////////////////////////////////////////////////////////////////


def IMPLEMENT_SERIAL(arg0, arg1):


    def UpdatePoint(self) -> None:
        ASSERT( dRx >= 0 and dRx <= 1 )
        ASSERT( dRy >= 0 and dRy <= 1 )

        rt = pShape.GetBoundBox()

        m_point.x = ( rt.left + rt.Width() * dRx )
        m_point.y = ( rt.top + rt.Height() * dRy )


def MovePoint(self, point) -> None:
    dRx = (point.x - pShape.GetBoundBox().left) / pShape.GetBoundBox().Width()
    dRy = (point.y - pShape.GetBoundBox().top) / pShape.GetBoundBox().Height()

    if dRx < 0:
        dRx = 0
    if dRx > 1:
        dRx = 1
    if dRy < 0:
        dRy = 0
    if dRy > 1:
        dRy = 1

    UpdatePoint()

def __init__(self, point, pShape):
    m_ptOrigin = point
    m_ptTempEnd = point

    m_bCreated = False

    m_SrcAnchor.pShape = pShape
    m_SrcAnchor.MovePoint( point )

    m_DestAnchor.pShape = None

    m_eBranchType = eBRANCH_TYPE_DEFAULT

    m_bShowBranchName = True
    m_strBranchName = _T("")
    m_BranchNameOffset = CSize( 0, 10 )

    m_nPenStyle = PS_SOLID

    SetupTheme()

def GetHandlesCount(self) -> "int":
    return 2 + m_NodeList.GetSize()

def GetHandlePoint(self, handle) -> "CPoint":
    ASSERT( handle >= 0 and handle < GetHandlesCount() )

    match handle:
        case 0:
            return m_SrcAnchor.GetPoint()
        case 1:
            return m_DestAnchor.GetPoint()
        case _:
            return m_NodeList[handle - 2]

    return CPoint()

def GetHandleAt(self, point) -> "HSHAPE":
    handle = CShape.GetHandleAt( point )
    return handle != -1 ? handle : (CShape.Intersects( point ) ? NEW_NODE : -1)

def Intersects(self, rect) -> "bool":
    if m_bShowBranchName and GetBranchNameRect().PtInRect( rect.TopLeft() ):
        return True

    for i in range(0, m_NodeList.GetSize() + 1):
        if IntersectsSeg( rect, i ):
            return True

    return False

def Activate(self, point) -> None:
    if m_bShowBranchName and GetBranchNameRect().PtInRect(point):
        if GetAsyncKeyState( VK_LCONTROL ) & 0x8000:
            EditBranchName()
        else:
            strData: "CString" = None
            strData.Format( _T("%d"), m_eBranchType )

            AttrPage: "CAttr_Link" = None
            AttrPage.AddAttr( _T("lnktype"), strData )
            AttrPage.AddAttr( _T("branchname"), m_strBranchName )

            clListBox: "COptionListBox" = None
            clDiag: "CEntityRegisterDiag" = None
            clDiag.SetListControl( clListBox )

            clDiag.AddAttrPage( AttrPage )

            if IDOK == clDiag.DoModal() and clDiag.GetEditedAttrPage():
                strValue: "CString" = None

                strValue = AttrPage.GetAttr( _T("lnktype") )
                if strValue.GetLength() != 0:
                    m_eBranchType = atoi( strValue.GetString() )

                m_strBranchName = AttrPage.GetAttr( _T("branchname") )

                GetDoc().OnShapeChange( self )

def Update(self) -> None:
    if m_bCreated:
        ptOldSrcPoint = m_SrcAnchor.GetPoint()
        ptOldDestPoint = m_DestAnchor.GetPoint()

        m_SrcAnchor.UpdatePoint()
        m_DestAnchor.UpdatePoint()

        srcDelta = m_SrcAnchor.GetPoint() - ptOldSrcPoint
        destDelta = m_DestAnchor.GetPoint() - ptOldDestPoint

        i = 0
        while True:  # was: for(; i < m_NodeList.GetSize() / 2; ++i)  TODO(snake): figure out what this loop does
            m_NodeList[i] += srcDelta
        while True:  # was: for(; i < m_NodeList.GetSize(); ++i)  TODO(snake): figure out what this loop does
            m_NodeList[i] += destDelta

        if m_SrcAnchor.pShape.IsZombie() or m_DestAnchor.pShape.IsZombie():
            MakeZombie()

def BeginDrag(self, point, handle=-1*/) -> None:
    CShape.BeginDrag( point, handle )

    if NEW_NODE == handle:
        i: "int" = None
        CRect rt( point, CSize(0, 0) )
        rt.InflateRect( 1, 1 )

        if m_bShowBranchName and GetBranchNameRect().PtInRect(point):
            m_hDragHandle = HANDLE_DRAG_TEXT
            return

        for i in range(0, m_NodeList.GetSize() + 1):
            if IntersectsSeg( rt, i ):
                break

        m_hDragHandle = BreakSeg( i, point )

def Drag(self, point) -> None:
    if HANDLE_DRAG_TEXT == m_hDragHandle:
        delta = point - m_ptLastPoint
        m_BranchNameOffset += delta
        m_ptLastPoint = point

        GetDoc().OnShapeChange( self )
        return

    if 0 == m_hDragHandle:
        m_SrcAnchor.MovePoint( point )
    elif 1 == m_hDragHandle:
        m_DestAnchor.MovePoint( point )
    elif 1 < m_hDragHandle:
        m_NodeList[m_hDragHandle - 2] = point

    CShape.Drag( point )

def EndDrag(self) -> None:
    CShape.EndDrag()

    if OptimizeSeg():
        GetDoc().OnShapeChange( self )

def Render(self, pDC) -> None:
    CShape.Render( pDC )

    if m_bCreated:
        CPen pen( m_nPenStyle, 0, m_LineColor ), *pOldPen
        pOldPen = pDC.SelectObject( pen )

        # Shape
        pDC.MoveTo( m_SrcAnchor.GetPoint() )
        for i in range(0, m_NodeList.GetSize()):
            pDC.LineTo( m_NodeList[i] )
        pDC.LineTo( m_DestAnchor.GetPoint() )

        # Arrow
        p = [ CPoint(16, 8), CPoint(0, 0), CPoint(16, -8), ]

            DestTransform( p, 3 )

            CPen pen( PS_SOLID, 0, m_LineColor ), *pOldPen
            pOldPen = pDC.SelectObject( pen )
            pDC.Polyline( p, 3 )
            pDC.SelectObject( pOldPen )

        # BranchName
        if m_bShowBranchName:
            strBranchInfo: "CString" = None
            match m_eBranchType:
                case eBRANCH_TYPE_DEFAULT:
                    strBranchInfo = _T("[DEFAULT] ")
                strBranchInfo += m_strBranchName
                break
                case eBRANCH_TYPE_YES:
                    strBranchInfo = _T("[YES] ")
                break
                case eBRANCH_TYPE_NO:
                    strBranchInfo = _T("[NO] ")
                break
                case eBRANCH_TYPE_ERROR:
                    strBranchInfo = _T("[ERROR] ")
                break
                case eBRANCH_TYPE_LOGIN:
                    strBranchInfo = _T("[LogIn] ")
                break

            pOldFont = pDC.SelectObject( m_pBranchNameFont )
            pDC.SetTextColor( m_LineColor )
            pDC.SetBkMode( TRANSPARENT )
            pDC.DrawText( strBranchInfo, GetBranchNameRect(), DT_CENTER | DT_SINGLELINE | DT_VCENTER | DT_END_ELLIPSIS | DT_NOPREFIX )
            pDC.SelectObject( pOldFont )

        pDC.SelectObject( pOldPen )

def RenderTracker(self, pDC) -> None:
    nHandleSize = GetDoc().GetTheme().GetHandleSize()

    CPen pen( PS_DOT, 0, m_LineColor ), *pOldPen
    CPen handlePen( PS_SOLID, 0, RGB(100, 100, 255) )
    pOldBrush: "CBrush" = None

    pOldPen = pDC.SelectObject( pen )
    pOldBrush = pDC.SelectStockObject( NULL_BRUSH )
    pDC.SetBkMode( TRANSPARENT )

    if m_bCreated:
        i: "int" = None
        rt: "CRect" = None

        pDC.MoveTo( m_SrcAnchor.GetPoint() )
        for i in range(0, m_NodeList.GetSize()):
            pDC.LineTo( m_NodeList[i] )
        pDC.LineTo( m_DestAnchor.GetPoint() )

        pDC.SelectObject( handlePen )

        rt = CRect( m_SrcAnchor.GetPoint(), CSize(0, 0) )
        rt.InflateRect( nHandleSize, nHandleSize )
        pDC.Rectangle( rt )

        rt = CRect( m_DestAnchor.GetPoint(), CSize(0, 0) )
        rt.InflateRect( nHandleSize, nHandleSize )
        pDC.Rectangle( rt )

        for i in range(0, m_NodeList.GetSize()):
            rt = CRect( m_NodeList[i], CSize(0, 0) )
            rt.InflateRect( nHandleSize, nHandleSize )
            pDC.Ellipse( rt )

        if m_bShowBranchName:
            rtSelBox = GetBranchNameRect()
            CBrush rectBrush( RGB(100, 100, 255) ), *pOldBrush
            pOldBrush = pDC.SelectObject( rectBrush )
            pDC.FrameRect( rtSelBox, rectBrush )
            pDC.SelectObject( pOldBrush )

    else:
        pDC.MoveTo( m_SrcAnchor.GetPoint() )
        pDC.LineTo( m_ptTempEnd )

    pDC.SelectObject( pOldPen )
    pDC.SelectObject( pOldBrush )

def Serialize(self, ar) -> None:
    CShape.Serialize( ar )

    if ar.IsStoring():
        ar << m_SrcAnchor.pShape
        ar << m_SrcAnchor.dRx
        ar << m_SrcAnchor.dRy

        ar << m_DestAnchor.pShape
        ar << m_DestAnchor.dRx
        ar << m_DestAnchor.dRy

        ar << m_strBranchName
        ar << m_BranchNameOffset
        ar << m_bShowBranchName

        ar << m_eBranchType
    else:
        nFlag: "int" = None

        ar >> m_SrcAnchor.pShape
        ar >> m_SrcAnchor.dRx
        ar >> m_SrcAnchor.dRy

        ar >> m_DestAnchor.pShape
        ar >> m_DestAnchor.dRx
        ar >> m_DestAnchor.dRy

        ar >> m_strBranchName
        ar >> m_BranchNameOffset
        ar >> nFlag
        m_bShowBranchName = nFlag ? True : False

        ar >> nFlag
        m_eBranchType = nFlag

        m_SrcAnchor.UpdatePoint()
        m_DestAnchor.UpdatePoint()
        m_bCreated = True

    m_NodeList.Serialize( ar )
    m_SegTypeList.Serialize( ar )

    SetupTheme()

def DragTemp(self, point) -> None:
    ASSERT( not m_bCreated )
    m_ptTempEnd = point

def Finish(self, point, pShape) -> None:
    ASSERT( not m_bCreated )

    m_DestAnchor.pShape = pShape
    m_DestAnchor.MovePoint( point )
    m_bCreated = True

    if m_DestAnchor.pShape == m_SrcAnchor.pShape:
        BreakSeg( 0, CPoint(m_SrcAnchor.GetPoint().x - 30, m_SrcAnchor.pShape.GetBoundBox().top - 40) )
        BreakSeg( 1, CPoint(m_SrcAnchor.GetPoint().x + 0, m_SrcAnchor.pShape.GetBoundBox().top - 40) )

    GetDoc().OnShapeChange( self )

def EditBranchName(self) -> None:
    GetActiveView().BeginEditText( m_strBranchName, GetBranchNameRect(), m_pBranchNameFont, ES_CENTER )

def SetupTheme(self) -> None:
    CShape.SetupTheme()

    match m_eBranchType:
        case eBRANCH_TYPE_DEFAULT:
            m_LineColor = GetDoc().GetTheme().GetLineColor_Def()
        break
        case eBRANCH_TYPE_YES:
            m_nPenStyle = PS_DASH
        m_LineColor = GetDoc().GetTheme().GetLineColor_Yes()
        break
        case eBRANCH_TYPE_NO:
            m_nPenStyle = PS_DASH
        m_LineColor = GetDoc().GetTheme().GetLineColor_No()
        break
        case eBRANCH_TYPE_ERROR:
            m_nPenStyle = PS_DOT
        m_LineColor = GetDoc().GetTheme().GetLineColor_Error()
        break
        case eBRANCH_TYPE_LOGIN:
            m_nPenStyle = PS_DOT
        m_LineColor = GetDoc().GetTheme().GetLineColor_LogIn()
        break
        case _:
            m_LineColor = GetDoc().GetTheme().GetLineColor()
        break

    m_pBranchNameFont = GetDoc().GetTheme().GetBranchNameFont()

def GetSegLength(self, nIndex) -> "double":
    ASSERT( nIndex >= 0 and nIndex <= m_NodeList.GetSize() )

    p1 = nIndex == 0 ? m_SrcAnchor.GetPoint() : m_NodeList[nIndex - 1]
    p2 = nIndex == m_NodeList.GetSize() ? m_DestAnchor.GetPoint() : m_NodeList[nIndex]
    dx = p1.x - p2.x
    dy = p1.y - p2.y

    return .sqrt( dx * dx + dy * dy )

def GetSegAngle(self, nIndex) -> "double":
    ASSERT(nIndex >= 0 and nIndex <= m_NodeList.GetSize())

    p1 = nIndex == 0 ? m_SrcAnchor.GetPoint() : m_NodeList[nIndex - 1]
    p2 = nIndex == m_NodeList.GetSize() ? m_DestAnchor.GetPoint() : m_NodeList[nIndex]
    dx = p2.x - p1.x
    dy = p2.y - p1.y
    length = .sqrt( dx * dx + dy * dy )

    if 0 == length:
        return 0

    return dy > 0 ? .acos(dx / length) : 2 * 3.141 - .acos(dx / length)

def IntersectsSeg(self, rect, nIndex) -> "bool":
    if None == m_DestAnchor.pShape:
        return False

    nNumNodes = m_NodeList.GetSize()
    ASSERT( nIndex >= 0 and nIndex <= nNumNodes )

    nnHandleSize = GetDoc().GetTheme().GetHandleSize()

    rgn: "CRgn" = None
    p = [None] * 4  # was CPoint[4]
    p1 = nIndex == 0 ? m_SrcAnchor.GetPoint() : m_NodeList[nIndex - 1]
    p2 = nIndex == nNumNodes ? m_DestAnchor.GetPoint() : m_NodeList[nIndex]

    s_CalcSafeBox( p1, p2, nnHandleSize, p )
    rgn.CreatePolygonRgn( p, 4, ALTERNATE )
    return rgn.RectInRegion( rect ) ? True : False

def BreakSeg(self, nIndex, point) -> "int":
    m_NodeList.InsertAt( nIndex, point )
    return nIndex + 2

def RemoveSeg(self, nIndex) -> None:
    ASSERT( nIndex >= 0 and nIndex <= m_NodeList.GetSize() )

    if nIndex == m_NodeList.GetSize():
        m_NodeList.RemoveAt( nIndex - 1 )
    else:
        m_NodeList.RemoveAt( nIndex )

def OptimizeSeg(self) -> "bool":
    nMinLength = GetDoc().GetTheme().GetGridX()
    dMinAngle = 0.12
    i: "int" = None

    if m_NodeList.GetSize() == 0:
        return False

    for i in range(0, m_NodeList.GetSize() + 1):
        if GetSegLength(i) < nMinLength:
            RemoveSeg(i)

    for i in range(0, m_NodeList.GetSize()):
        relAngle = .fabs( GetSegAngle(i) - GetSegAngle(i + 1) )
        relAngle = relAngle > 3.14 ? (3.14 * 2 - relAngle) : relAngle

        if relAngle < dMinAngle:
            RemoveSeg( i )
            i -= 1

    return True

def SrcTransform(self, p, nCount) -> None:
    ASSERT( m_bCreated )

    nIndex = 0
    A = m_SrcAnchor.GetPoint()
    B = nIndex == m_NodeList.GetSize() ? m_DestAnchor.GetPoint() : m_NodeList[nIndex]
    R = m_SrcAnchor.pShape.GetBoundBox()

    s_Transform( p, nCount, A, B, R )

def DestTransform(self, p, nCount) -> None:
    ASSERT( m_bCreated )

    nIndex = m_NodeList.GetSize()
    B = nIndex == 0 ? m_SrcAnchor.GetPoint() : m_NodeList[nIndex - 1]
    A = m_DestAnchor.GetPoint()
    R = m_DestAnchor.pShape.GetBoundBox()

    s_Transform( p, nCount, A, B, R )

def GetCenterPoint(self) -> "CPoint":
    ASSERT( m_bCreated )

    if m_NodeList.GetSize() % 2 == 0:
        nIndex = m_NodeList.GetSize() / 2
        p1 = nIndex == 0 ? m_SrcAnchor.GetPoint() : m_NodeList[nIndex - 1]
        p2 = nIndex == m_NodeList.GetSize() ? m_DestAnchor.GetPoint() : m_NodeList[nIndex]
        return CPoint( (p1.x + p2.x) / 2, (p1.y + p2.y) / 2 )
    else:
        return m_NodeList[m_NodeList.GetSize() / 2]

def GetBranchNameRect(self) -> "CRect":
    ASSERT( m_bCreated )

    CRect rt( GetCenterPoint() + m_BranchNameOffset, CSize(0, 0) )
    rt.InflateRect( 100, 8 )
    return rt
