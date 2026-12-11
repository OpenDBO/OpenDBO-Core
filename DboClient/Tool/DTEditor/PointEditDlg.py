# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PointEditDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/PointEditDlg.cpp` (1372 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PointEditDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from PointEditDlg import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)
from ControlPointView import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)

POINT_EDIT_VIEW_TYPE_FRONT = 0
POINT_EDIT_VIEW_TYPE_TOP = 1
POINT_EDIT_VIEW_TYPE_SIDE = 2
POINT_EDIT_VIEW_TYPE_RESERVED = 3

POINT_EDIT_VIEW_SPACE = 4
POINT_EDIT_GRID_SIZE = 20
POINT_EDIT_GRID_BLOCK_NUM = 10
POINT_EDIT_GRID_RULER_SHAPE_NUM = 10



def BEGIN_MESSAGE_MAP(CPointEditView, arg1):
    def ON_WM_PAINT():
        def ON_WM_SIZE():
            def ON_WM_CREATE():
                def ON_WM_DESTROY():
                    def ON_WM_MOUSEWHEEL():
                        def END_MESSAGE_MAP():

                            def CalcBackgourndSize(self) -> None:
                                GetClientRect(m_rtBackground)
                                m_rtBackground.left = POINT_EDIT_VIEW_SPACE/2
                                m_rtBackground.top = POINT_EDIT_VIEW_SPACE/2
                                m_rtBackground.right = m_rtBackground.right - POINT_EDIT_VIEW_SPACE/2
                                m_rtBackground.bottom = m_rtBackground.bottom - POINT_EDIT_VIEW_SPACE/2

def CalcGridNum(self) -> None:
    m_nGridXNum = m_rtBackground.Width()/POINT_EDIT_GRID_SIZE/2 +1
    m_nGridYNum = m_rtBackground.Height()/POINT_EDIT_GRID_SIZE/2 +1

    m_ptGridCenter.x = m_rtBackground.left+m_rtBackground.Width()/2
    m_ptGridCenter.y = m_rtBackground.top+m_rtBackground.Height()/2

def CaleScale(self) -> "RwReal":
    if m_fScale < 0.0:
        return 1.0 / fabs(m_fScale - 1.0)

    return m_fScale

def CalePropPoint(self) -> None:
    m_listPropPoint.clear()

    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    pProp = pDTSplineProp.GetSplineProp()
    pCtrlPt = pDTSplineProp.GetSplineControlPoint()

    pPos: "RwV3d" = None
    int nViewX, nViewY

    if m_nViewType == POINT_EDIT_VIEW_TYPE_FRONT:
        nScrollOffsetX = m_nGridScrollOffsetX%m_nGridRulerSize
        nScrollOffsetY = m_nGridScrollOffsetY%m_nGridRulerSize

        ptCenter = m_ptGridCenter
        ptCenter.x += nScrollOffsetX
        ptCenter.y += nScrollOffsetY

        fScaleRate = CaleScale()

        for i in range(0, pProp.iCtrlNum):
            pPos = pCtrlPt[i].vPos
            nViewX = -(pPos.x * POINT_EDIT_GRID_SIZE*fScaleRate)
            nViewY = -(pPos.y * POINT_EDIT_GRID_SIZE*fScaleRate)

            nViewX += m_ptGridCenter.x + m_nGridScrollOffsetX
            nViewY += m_ptGridCenter.y + m_nGridScrollOffsetY

            sPoint: "SPropPointInfo" = None
            sPoint.nIndex = i
            sPoint.bSelect = False
            sPoint.pt.SetPoint(nViewX, nViewY)
            m_listPropPoint.push_back(sPoint)
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_TOP:
        nScrollOffsetX = m_nGridScrollOffsetX%m_nGridRulerSize
        nScrollOffsetY = m_nGridScrollOffsetY%m_nGridRulerSize

        ptCenter = m_ptGridCenter
        ptCenter.x += nScrollOffsetX
        ptCenter.y += nScrollOffsetY

        fScaleRate = CaleScale()

        for i in range(0, pProp.iCtrlNum):
            pPos = pCtrlPt[i].vPos
            nViewX = -(pPos.x * POINT_EDIT_GRID_SIZE*fScaleRate)
            nViewY = -(pPos.z * POINT_EDIT_GRID_SIZE*fScaleRate)

            nViewX += m_ptGridCenter.x + m_nGridScrollOffsetX
            nViewY += m_ptGridCenter.y + m_nGridScrollOffsetY

            sPoint: "SPropPointInfo" = None
            sPoint.nIndex = i
            sPoint.bSelect = False
            sPoint.pt.SetPoint(nViewX, nViewY)
            m_listPropPoint.push_back(sPoint)

    elif m_nViewType == POINT_EDIT_VIEW_TYPE_SIDE:
        nScrollOffsetX = m_nGridScrollOffsetX%m_nGridRulerSize
        nScrollOffsetY = m_nGridScrollOffsetY%m_nGridRulerSize

        ptCenter = m_ptGridCenter
        ptCenter.x += nScrollOffsetX
        ptCenter.y += nScrollOffsetY

        fScaleRate = CaleScale()

        for i in range(0, pProp.iCtrlNum):
            pPos = pCtrlPt[i].vPos
            nViewX = (pPos.z * POINT_EDIT_GRID_SIZE*fScaleRate)
            nViewY = -(pPos.y * POINT_EDIT_GRID_SIZE*fScaleRate)

            nViewX += m_ptGridCenter.x + m_nGridScrollOffsetX
            nViewY += m_ptGridCenter.y + m_nGridScrollOffsetY

            sPoint: "SPropPointInfo" = None
            sPoint.nIndex = i
            sPoint.bSelect = False
            sPoint.pt.SetPoint(nViewX, nViewY)
            m_listPropPoint.push_back(sPoint)

def CalcPropPointOne(self, iIdx) -> "CPoint":
    pt: "CPoint" = None
    pt.SetPoint(0, 0)

    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return pt

    pProp = pDTSplineProp.GetSplineProp()
    pCtrlPt = pDTSplineProp.GetSplineControlPoint()

    if m_nViewType == POINT_EDIT_VIEW_TYPE_FRONT:
        nScrollOffsetX = m_nGridScrollOffsetX%m_nGridRulerSize
        nScrollOffsetY = m_nGridScrollOffsetY%m_nGridRulerSize

        ptCenter = m_ptGridCenter
        ptCenter.x += nScrollOffsetX
        ptCenter.y += nScrollOffsetY

        fScaleRate = CaleScale()

        pPos = &pCtrlPt[iIdx].vPos
        pt.x = -(pPos.x * POINT_EDIT_GRID_SIZE*fScaleRate)
        pt.y = -(pPos.y * POINT_EDIT_GRID_SIZE*fScaleRate)

        pt.x += m_ptGridCenter.x + m_nGridScrollOffsetX
        pt.y += m_ptGridCenter.y + m_nGridScrollOffsetY

        return pt

    elif m_nViewType == POINT_EDIT_VIEW_TYPE_TOP:
        nScrollOffsetX = m_nGridScrollOffsetX%m_nGridRulerSize
        nScrollOffsetY = m_nGridScrollOffsetY%m_nGridRulerSize

        ptCenter = m_ptGridCenter
        ptCenter.x += nScrollOffsetX
        ptCenter.y += nScrollOffsetY

        fScaleRate = CaleScale()

        pPos = &pCtrlPt[iIdx].vPos
        pt.x = -(pPos.x * POINT_EDIT_GRID_SIZE*fScaleRate)
        pt.y = -(pPos.z * POINT_EDIT_GRID_SIZE*fScaleRate)

        pt.x += m_ptGridCenter.x + m_nGridScrollOffsetX
        pt.y += m_ptGridCenter.y + m_nGridScrollOffsetY

        return pt

    elif m_nViewType == POINT_EDIT_VIEW_TYPE_SIDE:
        nScrollOffsetX = m_nGridScrollOffsetX%m_nGridRulerSize
        nScrollOffsetY = m_nGridScrollOffsetY%m_nGridRulerSize

        ptCenter = m_ptGridCenter
        ptCenter.x += nScrollOffsetX
        ptCenter.y += nScrollOffsetY

        fScaleRate = CaleScale()

        pPos = &pCtrlPt[iIdx].vPos
        pt.x = (pPos.z * POINT_EDIT_GRID_SIZE*fScaleRate)
        pt.y = -(pPos.y * POINT_EDIT_GRID_SIZE*fScaleRate)

        pt.x += m_ptGridCenter.x + m_nGridScrollOffsetX
        pt.y += m_ptGridCenter.y + m_nGridScrollOffsetY

        return pt

def OnBackgroundPaint(self, dc) -> None:
    if m_bActive:
        dc.FillSolidRect(m_rtBackground, RGB(40, 40, 40))
    else:
        dc.FillSolidRect(m_rtBackground, RGB(10, 10, 10))

def OnGridPaint(self, dc) -> None:
    nScrollOffsetX = m_nGridScrollOffsetX%m_nGridRulerSize
    nScrollOffsetY = m_nGridScrollOffsetY%m_nGridRulerSize

    nCenterOffsetX = -(m_nGridScrollOffsetX/m_nGridRulerSize)
    nCenterOffsetY = -m_nGridScrollOffsetY/m_nGridRulerSize

    ptCenter = m_ptGridCenter
    ptCenter.x += nScrollOffsetX
    ptCenter.y += nScrollOffsetY

    # 가로
    nStartGridY = ptCenter.y - (m_nGridYNum + 1)*m_nGridRulerSize
    nCenterOffsetY -= (m_nGridYNum + 1)

    for i in range(0, (m_nGridYNum + 1)*2):
        if nCenterOffsetY == 0:
            dc.SelectObject(m_penCenter)
        else:
            if nCenterOffsetY % POINT_EDIT_GRID_BLOCK_NUM == 0:
                dc.SelectObject(m_penBlock)
            else:
                dc.SelectObject(m_penElement)

        dc.MoveTo(m_rtBackground.left, nStartGridY + i*m_nGridRulerSize)
        dc.LineTo(m_rtBackground.right, nStartGridY + i*m_nGridRulerSize)

        nCenterOffsetY += 1

    # 세로.

    nStartGridX = ptCenter.x - (m_nGridXNum + 1)*m_nGridRulerSize
    nCenterOffsetX -= (m_nGridXNum + 1)

    for i in range(0, (m_nGridXNum + 1)*2):
        if nCenterOffsetX == 0:
            dc.SelectObject(m_penCenter)
        else:
            if nCenterOffsetX % POINT_EDIT_GRID_BLOCK_NUM == 0:
                dc.SelectObject(m_penBlock)
            else:
                dc.SelectObject(m_penElement)

        dc.MoveTo(nStartGridX + i*m_nGridRulerSize, m_rtBackground.top)
        dc.LineTo(nStartGridX + i*m_nGridRulerSize, m_rtBackground.bottom)

        nCenterOffsetX += 1


    #



def OnNumberPaint(self, dc) -> None:
    # name 출력.
    dc.SetBkMode(TRANSPARENT)
    if m_bActive:
        dc.SetTextColor(RGB(50, 50, 200))
    else:
        dc.SetTextColor(RGB(200, 200, 200))

    fScaleRate = CaleScale()

    strPos: "CString" = None
    strPos.Format(" - ( %f , %f )", m_nGridScrollOffsetX /POINT_EDIT_GRID_SIZE*fScaleRate , m_nGridScrollOffsetY /POINT_EDIT_GRID_SIZE*fScaleRate)

    strText = m_strViewName + strPos

    dc.TextOut(5, 5, strText)

    if m_nViewType == POINT_EDIT_VIEW_TYPE_RESERVED:
        dc.SetTextColor(RGB(200, 200, 10))
        dc.TextOut(5, 25, "(By Jang, Hyung Suk)")

def OnPropPointPaint(self, dc) -> None:
    rtFill: "CRect" = None
    ptLineStart: "CPoint" = None

    dc.SelectObject(m_penPropPoint)

    it: "ListPropPoint.iterator" = None
    for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
        if (*it).nIndex > 0:
            dc.MoveTo(ptLineStart.x, ptLineStart.y)
            dc.LineTo((*it).pt.x, (*it).pt.y)

        ptLineStart = (*it).pt

        if (*it).bSelect:
            rtFill.SetRect(ptLineStart.x-5, ptLineStart.y-5, ptLineStart.x+5, ptLineStart.y+5)
            dc.FillSolidRect(rtFill, RGB(170, 60, 60))
            dc.Draw3dRect(rtFill, RGB(232, 82, 82), RGB(87, 31, 31))
        else:
            rtFill.SetRect(ptLineStart.x-3, ptLineStart.y-3, ptLineStart.x+3, ptLineStart.y+3)

            if (*it).nIndex == 0:
                dc.FillSolidRect(rtFill, RGB(90, 90, 170))
                dc.Draw3dRect(rtFill, RGB(140, 140, 232), RGB(50, 50, 87))
            else:
                dc.FillSolidRect(rtFill, RGB(170, 170, 60))
                dc.Draw3dRect(rtFill, RGB(232, 232, 82), RGB(87, 87, 31))

def OnFocusPropPointPaint(self, dc) -> None:
    if m_nFocusPropPoint < 0:
        return

    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    pCtrlPt = pDTSplineProp.GetSplineControlPoint()

    str: "CString" = None

    if m_nViewType == POINT_EDIT_VIEW_TYPE_FRONT:
        str.Format("(%f , %f)", pCtrlPt[m_nFocusPropPoint].vPos.x, pCtrlPt[m_nFocusPropPoint].vPos.y)
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_TOP:
        str.Format("(%f , %f)", pCtrlPt[m_nFocusPropPoint].vPos.x, pCtrlPt[m_nFocusPropPoint].vPos.z)
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_SIDE:
        str.Format("(%f , %f)", pCtrlPt[m_nFocusPropPoint].vPos.y, pCtrlPt[m_nFocusPropPoint].vPos.z)

    dc.SetBkMode(TRANSPARENT)
    dc.SetTextColor(RGB(200, 200, 250))
    dc.TextOut(m_ptFocusPropPoint.x + 10, m_ptFocusPropPoint.y - 20, str)

def OnSelectCursorPaint(self, dc) -> None:
    dc.Draw3dRect(m_rtSelectCursor, RGB(10, 255, 10), RGB(10, 255, 10))

def IncScale(self) -> None:
    m_fScale += 1.0

    if m_fScale == 0.0:
        m_fScale = 1.0

    m_nGridRulerIndex -= 1

    nValue = abs(m_nGridRulerIndex)%POINT_EDIT_GRID_RULER_SHAPE_NUM
    m_nGridRulerSize = POINT_EDIT_GRID_SIZE*(nValue+1)

    CalePropPoint()

def DecScale(self) -> None:
    m_fScale -= 1.0

    if m_fScale == 0.0:
        m_fScale = -1.0

    m_nGridRulerIndex += 1

    nValue = abs(m_nGridRulerIndex)%POINT_EDIT_GRID_RULER_SHAPE_NUM
    m_nGridRulerSize = POINT_EDIT_GRID_SIZE*(nValue+1)

    CalePropPoint()

def GetScale(self) -> "float":
    return m_fScale

def OnPaneMove(self, nDeltaX, nDeltaY) -> None:
    #
    # #define POINT_EDIT_VIEW_TYPE_FRONT		0
    # #define POINT_EDIT_VIEW_TYPE_TOP		1
    # #define POINT_EDIT_VIEW_TYPE_SIDE		2
    # #define POINT_EDIT_VIEW_TYPE_RESERVED	3

    m_nGridScrollOffsetX += nDeltaX
    m_nGridScrollOffsetY += nDeltaY

    fScale = m_fScale
    if fScale < 0.0:
        fScale = 1.0 / fabs(fScale - 1.0)

    if m_nViewType == POINT_EDIT_VIEW_TYPE_FRONT:
        m_fCameraCenterX = (fScale*nDeltaX)/POINT_EDIT_GRID_SIZE
        m_fCameraCenterY = (fScale*nDeltaY)/POINT_EDIT_GRID_SIZE
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_TOP:
        m_fCameraCenterX = (fScale*nDeltaX)/POINT_EDIT_GRID_SIZE
        m_fCameraCenterY = (fScale*nDeltaY)/POINT_EDIT_GRID_SIZE
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_SIDE:
        m_fCameraCenterX = (fScale*nDeltaX)/POINT_EDIT_GRID_SIZE
        m_fCameraCenterY = (fScale*nDeltaY)/POINT_EDIT_GRID_SIZE

    CalePropPoint()
    OnSelectCursorClear()

def OnPaneCenter(self) -> None:
    m_nGridScrollOffsetX = 0
    m_nGridScrollOffsetY = 0

    m_fCameraCenterX = 0.0
    m_fCameraCenterY = 0.0

    CalePropPoint()

def OnPaneSerachPoint(self, nIdx) -> None:
    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    if m_nViewType == POINT_EDIT_VIEW_TYPE_RESERVED:
        return

    pProp = pDTSplineProp.GetSplineProp()
    pCtrlPt = pDTSplineProp.GetSplineControlPoint()

    pPos = &pCtrlPt[nIdx].vPos

    fScaleRate = CaleScale()

    if m_nViewType == POINT_EDIT_VIEW_TYPE_FRONT:
        m_nGridScrollOffsetX = -(pPos.x * POINT_EDIT_GRID_SIZE*fScaleRate)
        m_nGridScrollOffsetY = -(pPos.y * POINT_EDIT_GRID_SIZE*fScaleRate)
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_TOP:
        m_nGridScrollOffsetX = -(pPos.x * POINT_EDIT_GRID_SIZE*fScaleRate)
        m_nGridScrollOffsetY = -(pPos.z * POINT_EDIT_GRID_SIZE*fScaleRate)
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_SIDE:
        m_nGridScrollOffsetX = (pPos.z * POINT_EDIT_GRID_SIZE*fScaleRate)
        m_nGridScrollOffsetY = -(pPos.y * POINT_EDIT_GRID_SIZE*fScaleRate)

    m_nGridScrollOffsetX = -m_nGridScrollOffsetX
    m_nGridScrollOffsetY = -m_nGridScrollOffsetY

    CalePropPoint()

def OnFocusPropPoint(self, point) -> None:
    nFocusProPoint = -1
    rt: "CRect" = None
    it: "ListPropPoint.iterator" = None
    for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
        rt.SetRect((*it).pt.x - 3, (*it).pt.y - 3, (*it).pt.x + 3, (*it).pt.y + 3)
        if rt.PtInRect(point):
            if m_nFocusPropPoint != (*it).nIndex:
                m_nFocusPropPoint = (*it).nIndex
                m_ptFocusPropPoint = (*it).pt
                Invalidate(False)

            nFocusProPoint = (*it).nIndex

            return

    if nFocusProPoint < 0 and m_nFocusPropPoint >= 0:
        m_nFocusPropPoint = -1
        Invalidate(False)

def OnSelectPoint(self, rt, listSelPoint) -> None:
    nSx = 10000
    nEx = -1

    sPoint: "SPropPointInfo" = None
    it: "ListPropPoint.iterator" = None
    for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
        pt = (*it).pt

        if rt.PtInRect(pt):
            if (*it).nIndex < nSx:
                nSx = (*it).nIndex

            if (*it).nIndex > nEx:
                nEx = (*it).nIndex

            listSelPoint.push_back((*it).nIndex)

    for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
        (*it).bSelect = False
        if (*it).nIndex >= nSx and (*it).nIndex <= nEx:
            (*it).bSelect = True

def OnSelectPoint(self, nSx, nEx) -> None:
    sPoint: "SPropPointInfo" = None
    it: "ListPropPoint.iterator" = None
    for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
        (*it).bSelect = False

    if nSx < 0 or nEx < 0:
        return

    for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
        if (*it).nIndex >= nSx and (*it).nIndex < nEx:
            (*it).bSelect = True

def OnSelectCursor(self, rt) -> None:
    m_rtSelectCursor = rt

def OnSelectCursorClear(self) -> None:
    m_rtSelectCursor.SetRect(0, 0, 0, 0)

def OnSelectPointClear(self) -> None:
    it: "ListPropPoint.iterator" = None
    for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
        (*it).bSelect = False

def OnPropPointMove(self, nDeltaX, nDeltaY) -> None:
    pDTSplineProp = GetActiveDTProp()
    if pDTSplineProp == None:
        return

    if m_nViewType == POINT_EDIT_VIEW_TYPE_FRONT:
        fScaleRate = CaleScale()
        it: "ListPropPoint.iterator" = None
        for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
            if (*it).bSelect:
                vAddPos: "RwV3d" = None

                vAddPos.x = nDeltaX/(POINT_EDIT_GRID_SIZE*fScaleRate)
                vAddPos.y = nDeltaY/(POINT_EDIT_GRID_SIZE*fScaleRate)
                vAddPos.z = 0.0

                pDTSplineProp.AddControlPointPosition((*it).nIndex, (*it).nIndex+1, vAddPos)

                (*it).pt = CalcPropPointOne((*it).nIndex)
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_TOP:
        fScaleRate = CaleScale()
        it: "ListPropPoint.iterator" = None
        for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
            if (*it).bSelect:
                vAddPos: "RwV3d" = None

                vAddPos.x = nDeltaX/(POINT_EDIT_GRID_SIZE*fScaleRate)
                vAddPos.y = 0.0
                vAddPos.z = nDeltaY/(POINT_EDIT_GRID_SIZE*fScaleRate)

                pDTSplineProp.AddControlPointPosition((*it).nIndex, (*it).nIndex+1, vAddPos)

                (*it).pt = CalcPropPointOne((*it).nIndex)
    elif m_nViewType == POINT_EDIT_VIEW_TYPE_SIDE:
        fScaleRate = CaleScale()
        it: "ListPropPoint.iterator" = None
        for it in range(m_listPropPoint.begin(), m_listPropPoint.end()):
            if (*it).bSelect:
                vAddPos: "RwV3d" = None

                vAddPos.x = 0.0
                vAddPos.y = nDeltaY/(POINT_EDIT_GRID_SIZE*fScaleRate)
                vAddPos.z = -nDeltaX/(POINT_EDIT_GRID_SIZE*fScaleRate)

                pDTSplineProp.AddControlPointPosition((*it).nIndex, (*it).nIndex+1, vAddPos)

                (*it).pt = CalcPropPointOne((*it).nIndex)

def OnRecalcPropPoint(self) -> None:
    CalePropPoint()

def SetViewType(self, nType) -> None:
    m_nViewType = nType

def SetViewName(self, pViewName) -> None:
    m_strViewName = pViewName

def SetActive(self, bActive) -> None:
    m_bActive = bActive

def OnCreate(self, lpCreateStruct) -> "int":
    if CStatic.OnCreate(lpCreateStruct) == -1:
        return -1

    # TODO:  여기에 특수화된 작성 코드를 추가합니다.

    m_bActive = False
    m_fScale = 1.0
    m_nGridRulerIndex = 0
    m_nGridRulerSize = POINT_EDIT_GRID_SIZE

    m_nGridScrollOffsetX = 0
    m_nGridScrollOffsetY = 0
    m_fCameraCenterX = 0.0
    m_fCameraCenterY = 0.0

    m_nFocusPropPoint = -1
    m_rtSelectCursor.SetRect(0, 0, 0, 0)

    m_penCenter.CreatePen(PS_SOLID, 0, RGB(255, 255, 255))
    m_penBlock.CreatePen(PS_SOLID, 0, RGB(120, 120, 120))
    m_penElement.CreatePen(PS_SOLID, 0, RGB(70, 70, 70))
    m_penPropPoint.CreatePen(PS_SOLID, 0, RGB(80, 80, 30))

    return 0


def OnDestroy(self) -> None:
    CStatic.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    m_penCenter.DeleteObject()
    m_penBlock.DeleteObject()
    m_penElement.DeleteObject()
    m_penPropPoint.DeleteObject()

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # 그리기 메시지에 대해서는 CStatic::OnPaint()을(를) 호출하지 마십시오.

    dc.SaveDC()

    CalcBackgourndSize()
    OnBackgroundPaint(dc)
    OnGridPaint(dc)
    OnNumberPaint(dc)
    OnPropPointPaint(dc)
    OnFocusPropPointPaint(dc)
    OnSelectCursorPaint(dc)

    dc.RestoreDC(-1)

def OnSize(self, nType, cx, cy) -> None:
    CStatic.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    CalcBackgourndSize()
    CalcGridNum()
    CalePropPoint()

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    return CStatic.OnMouseWheel(nFlags, zDelta, pt)


# CPointEditDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPointEditDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_LBUTTONDOWN():
            def ON_WM_LBUTTONDBLCLK():
                def ON_WM_MOUSEWHEEL():
                    def ON_WM_MOUSEMOVE():
                        def ON_WM_RBUTTONDOWN():
                            def ON_WM_RBUTTONUP():
                                def ON_BN_CLICKED(arg0, OnBnClickedPointeditCenterMove):
                                    def ON_WM_LBUTTONUP():
                                        def ON_WM_SHOWWINDOW():
                                            def ON_WM_PAINT():
                                                def ON_BN_CLICKED(arg0, OnBnClickedPointeditSearchMove):
                                                    def END_MESSAGE_MAP():


                                                        def CalcViewSize(self) -> None:
                                                            GetClientRect(m_rtFullView)

                                                            rtToolBar: "CRect" = None
                                                            GetDlgItem(IDC_POINTEDIT_CENTER_MOVE).GetClientRect(rtToolBar)

                                                            m_rtFullView.top = rtToolBar.Height()
                                                            m_rtFullView.bottom -= rtToolBar.Height()

                                                            m_rtView[0].SetRect(m_rtFullView.left, m_rtFullView.top, m_rtFullView.right/2, m_rtFullView.bottom/2)
                                                            m_rtView[1].SetRect(m_rtFullView.right/2, m_rtFullView.top, m_rtFullView.right, m_rtFullView.bottom/2)
                                                            m_rtView[2].SetRect(m_rtFullView.left, m_rtFullView.bottom/2, m_rtFullView.right/2, m_rtFullView.bottom)
                                                            m_rtView[3].SetRect(m_rtFullView.right/2, m_rtFullView.bottom/2, m_rtFullView.right, m_rtFullView.bottom)

def CalcSelectDrag(self, point) -> "CRect":
    rt: "CRect" = None
    rt.SetRect(m_ptSelectPoint.x, m_ptSelectPoint.y, point.x, point.y)
    rt.NormalizeRect()

    rtView: "CRect" = None
    if m_bQuaterView:
        rtView = m_rtView[m_nActiveView]
    else:
        rtView = m_rtFullView

    ClientToScreen(rt)
    ClientToScreen(rtView)

    rtView.left = rt.left - rtView.left
    rtView.top = rt.top - rtView.top
    rtView.right = rtView.left + rt.Width()
    rtView.bottom = rtView.top + rt.Height()

    return rtView


def SelectView(self, point) -> "int":
    nSelIdx = -1

    if m_bQuaterView:
        for i in range(0, 4):
            if m_rtView[i].PtInRect(point):
                nSelIdx = i
                m_nActiveView = i

                fScale = m_EditView[i].GetScale()
                VisibleScale(fScale)

                break
    else:
        if m_rtFullView.PtInRect(point):
            return m_nActiveView

    if nSelIdx >= 0:
        for i in range(0, 4):
            if i == nSelIdx:
                m_EditView[i].SetActive(True)
            else:
                m_EditView[i].SetActive(False)

            m_EditView[i].Invalidate(True)

    return nSelIdx

def VisibleScale(self, fScale) -> None:
    str: "CString" = None
    if fScale < 0:
        fScale -= 1.0
        fScale = 1.0 / fabs(fScale)

    str.Format("%.1f (m)", fScale)
    SetDlgItemText(IDC_POINTEDIT_SCALE_INFO, str)

def VisibleWorldCenter(self, f1, f2) -> None:
    pass  # TODO(snake): port the rest of this

def CalcControlPosition(self, nCx, nCy) -> None:
    m_rtWndZoomInOut.SetRect(nCx-20, nCy-20, nCx, nCy)

    GetDlgItem(IDC_POINTEDIT_SCALE_INFO).MoveWindow(nCx-110, nCy-20, 80, 20)
    GetDlgItem(IDC_STATIC_SCALE_INFO).MoveWindow(nCx-150, nCy-20, 40, 20)

def OnPropUpdate(self) -> None:
    for i in range(0, 4):
        m_EditView[i].OnRecalcPropPoint()
        m_EditView[i].Invalidate(False)

def OnPropSelectUpdate(self, nSx, nEx) -> None:
    for i in range(0, 4):
        m_EditView[i].OnSelectPoint(nSx, nEx)
        m_EditView[i].Invalidate(False)


# CPointEditDlg 메시지 처리기입니다.

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    m_bQuaterView = True
    m_nActiveView = POINT_EDIT_VIEW_TYPE_FRONT

    m_bPaneActive = False
    m_bSelectActive = False
    m_bPointMove = False
    m_bWndZoomInOut = False

    CalcViewSize()

    m_EditView[0].Create("", WS_CLIPCHILDREN|WS_CLIPSIBLINGS|WS_VISIBLE, m_rtView[0], self, IDC_POINTEDIT_EDITVIEW0)
    m_EditView[0].ModifyStyleEx(0, WS_EX_CLIENTEDGE)
    m_EditView[0].SetViewType(POINT_EDIT_VIEW_TYPE_FRONT)
    m_EditView[0].SetViewName("Front( X - Y )")
    m_EditView[0].SetActive(True)
    m_EditView[0].MoveWindow(m_rtView[0])
    m_EditView[0].Invalidate(True)

    m_EditView[1].Create("", WS_CLIPCHILDREN|WS_CLIPSIBLINGS|WS_VISIBLE, m_rtView[1], self, IDC_POINTEDIT_EDITVIEW1)
    m_EditView[1].ModifyStyleEx(0, WS_EX_CLIENTEDGE)
    m_EditView[1].SetViewType(POINT_EDIT_VIEW_TYPE_TOP)
    m_EditView[1].SetViewName("Top( X - Z )")
    m_EditView[1].MoveWindow(m_rtView[1])
    m_EditView[1].Invalidate(True)

    m_EditView[2].Create("", WS_CLIPCHILDREN|WS_CLIPSIBLINGS|WS_VISIBLE, m_rtView[2], self, IDC_POINTEDIT_EDITVIEW2)
    m_EditView[2].ModifyStyleEx(0, WS_EX_CLIENTEDGE)
    m_EditView[2].SetViewType(POINT_EDIT_VIEW_TYPE_SIDE)
    m_EditView[2].SetViewName("Side( Z - Y )")
    m_EditView[2].MoveWindow(m_rtView[2])
    m_EditView[2].Invalidate(True)

    m_EditView[3].Create("", WS_CLIPCHILDREN|WS_CLIPSIBLINGS|WS_VISIBLE, m_rtView[3], self, IDC_POINTEDIT_EDITVIEW3)
    m_EditView[3].ModifyStyleEx(0, WS_EX_CLIENTEDGE)
    m_EditView[3].SetViewType(POINT_EDIT_VIEW_TYPE_RESERVED)
    m_EditView[3].SetViewName("Reserved")
    m_EditView[3].MoveWindow(m_rtView[3])
    m_EditView[3].Invalidate(True)

    rtClient: "CRect" = None
    GetClientRect(rtClient)
    CalcControlPosition(rtClient.right, rtClient.bottom)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    if m_EditView[0].GetSafeHwnd():
        CalcViewSize()

        if m_bQuaterView:
            m_EditView[0].MoveWindow(m_rtView[0])
            m_EditView[1].MoveWindow(m_rtView[1])
            m_EditView[2].MoveWindow(m_rtView[2])
            m_EditView[3].MoveWindow(m_rtView[3])
        else:
            m_EditView[m_nActiveView].MoveWindow(m_rtFullView)

        CalcControlPosition(cx, cy)


def OnLButtonDown(self, nFlags, point) -> None:
    if not (nFlags & MK_CONTROL):
        nSelectView = SelectView(point)
        if nSelectView >= 0:
            m_bSelectActive = True
            m_ptSelectPoint = point
        else:
            if m_rtWndZoomInOut.PtInRect(point):
                m_bWndZoomInOut = True
                m_ptOldWndZoomInOut = point
                SetCapture()

    if nFlags & MK_CONTROL:
        m_bPointMove = True
        m_ptOldPointMove = point

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    if m_bSelectActive:
        listSelPoint: "list" = None
        rtSelect = CalcSelectDrag(point)
        m_EditView[m_nActiveView].OnSelectPoint(rtSelect, listSelPoint)
        m_EditView[m_nActiveView].OnSelectCursor(rtSelect)
        m_EditView[m_nActiveView].OnSelectCursorClear()

        nSx = -1, nEx = -1

        if listSelPoint.size() > 0:
            itbegin = listSelPoint.begin()
            itend = listSelPoint.end()
            itend -= 1

            nSx = (*itbegin)
            nEx = (*itend)

        for i in range(0, 4):
            if i != m_nActiveView:
                m_EditView[i]. OnSelectPoint(nSx, nEx+1)

            m_EditView[i].Invalidate(False)

        pMainFrame = AfxGetMainWnd()
        pControlPane = pMainFrame.GetControlPane()

        pCtrlPointView = pControlPane.GetControlPointView()
        pCtrlPointView.SetSelectPoint(nSx, nEx+1)
        pCtrlPointView.Invalidate(True)

    if m_bWndZoomInOut:
        ReleaseCapture()

    m_bSelectActive = False
    m_bPointMove = False
    m_bWndZoomInOut = False

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnLButtonUp(nFlags, point)


def OnLButtonDblClk(self, nFlags, point) -> None:
    if not m_bQuaterView:
        for i in range(0, 4):
            if i == m_nActiveView:
                m_EditView[i].SetActive(True)

            m_EditView[i].MoveWindow(m_rtView[i])
            m_EditView[i].ShowWindow(SW_SHOW)
            m_EditView[i].Invalidate(True)

        m_bQuaterView = True
        m_nActiveView = 0

        Invalidate(True)
        return

    nSelIdx = -1
    for i in range(0, 4):
        if m_rtView[i].PtInRect(point):
            nSelIdx = i
            m_bQuaterView = False
            m_nActiveView = i
            break

    if nSelIdx >= 0:
        for i in range(0, 4):
            if i == nSelIdx:
                m_EditView[i].SetActive(True)
                m_EditView[i].MoveWindow(m_rtFullView)
                m_EditView[i].ShowWindow(SW_SHOW)
                m_EditView[i].Invalidate(True)
            else:
                m_EditView[i].SetActive(False)
                m_EditView[i].ShowWindow(SW_HIDE)

        Invalidate(True)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnLButtonDblClk(nFlags, point)


def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    if zDelta > 0:
        m_EditView[m_nActiveView].DecScale()
    else:
        m_EditView[m_nActiveView].IncScale()

    m_EditView[m_nActiveView].Invalidate(False)

    fScale = m_EditView[m_nActiveView].GetScale()
    VisibleScale(fScale)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    return CDialog.OnMouseWheel(nFlags, zDelta, pt)

def OnMouseMove(self, nFlags, point) -> None:
    if m_bPaneActive:
        ptDelta = point - m_ptOldPane

        m_EditView[m_nActiveView].OnPaneMove(ptDelta.x, ptDelta.y)

        m_ptOldPane = point

        m_EditView[m_nActiveView].Invalidate(False)

    if m_bWndZoomInOut:
        ptDelta = point - m_ptOldWndZoomInOut

        rtWindow: "CRect" = None
        GetWindowRect(rtWindow)

        rtWindow.right += ptDelta.x
        rtWindow.bottom += ptDelta.y

        MoveWindow(rtWindow.left, rtWindow.top, rtWindow.Width(), rtWindow.Height())

        m_ptOldWndZoomInOut = point

        Invalidate(True)
    else:
        if m_bSelectActive:
            rtSelect = CalcSelectDrag(point)
            m_EditView[m_nActiveView].OnSelectCursor(rtSelect)
            m_EditView[m_nActiveView].Invalidate(False)
        else:
            if nFlags & MK_CONTROL and m_bPointMove:
                ptDelta = m_ptOldPointMove - point
                m_EditView[m_nActiveView].OnPropPointMove(ptDelta.x, ptDelta.y)
                for i in range(0, 4):
                    if i != m_nActiveView:
                        m_EditView[i].OnRecalcPropPoint()

                    m_EditView[i].Invalidate(False)

                m_ptOldPointMove = point
            else:
                if m_bQuaterView:
                    for i in range(0, 4):
                        if m_rtView[i].PtInRect(point):
                            ptMouseScreen: "POINT" = None
                            ptMouseScreen.x = point.x
                            ptMouseScreen.y = point.y

                            ptViewScreen: "POINT" = None
                            ptViewScreen.x = m_rtView[i].left
                            ptViewScreen.y = m_rtView[i].top

                            ClientToScreen(ptMouseScreen)
                            ClientToScreen(ptViewScreen)

                            m_EditView[i].OnFocusPropPoint(CPoint(ptMouseScreen.x - ptViewScreen.x, ptMouseScreen.y - ptViewScreen.y))
                else:
                    if m_rtFullView.PtInRect(point):
                        ptMouseScreen: "POINT" = None
                        ptMouseScreen.x = point.x
                        ptMouseScreen.y = point.y

                        ptViewScreen: "POINT" = None
                        ptViewScreen.x = m_rtFullView.left
                        ptViewScreen.y = m_rtFullView.top

                        ClientToScreen(ptMouseScreen)
                        ClientToScreen(ptViewScreen)

                        m_EditView[m_nActiveView].OnFocusPropPoint(CPoint(ptMouseScreen.x - ptViewScreen.x, ptMouseScreen.y - ptViewScreen.y))
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnMouseMove(nFlags, point)

def OnRButtonDown(self, nFlags, point) -> None:
    nSelIdx = SelectView(point)

    if nSelIdx >= 0:
        m_bPaneActive = True
        m_ptOldPane = point

        SetCapture()

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnRButtonDown(nFlags, point)

def OnRButtonUp(self, nFlags, point) -> None:
    if m_bPaneActive:
        ReleaseCapture()

    m_bPaneActive = False

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnRButtonUp(nFlags, point)

def OnBnClickedPointeditCenterMove(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    m_EditView[m_nActiveView].OnPaneCenter()
    m_EditView[m_nActiveView].Invalidate(False)

def OnBnClickedPointeditSearchMove(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    m_EditView[m_nActiveView].OnPaneSerachPoint(0)
    m_EditView[m_nActiveView].Invalidate(False)

def OnShowWindow(self, bShow, nStatus) -> None:
    CDialog.OnShowWindow(bShow, nStatus)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    if bShow:
        OnPropUpdate()

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # 그리기 메시지에 대해서는 CDialog::OnPaint()을(를) 호출하지 마십시오.

    dc.FillSolidRect(m_rtWndZoomInOut, RGB(170, 60, 60))
