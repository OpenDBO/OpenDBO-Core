# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/SequenceGraphDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/SequenceGraphDlg.cpp` (992 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SequenceGraphDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from SequenceGraphDlg import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)


# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)


DEF_RULER_GRID = 20
DEF_RULER_TIME = 0.5



def BEGIN_MESSAGE_MAP(CSequenceEditView, arg1):
    def ON_WM_PAINT():
        def ON_WM_SIZE():
            def ON_WM_CREATE():
                def ON_WM_DESTROY():
                    def END_MESSAGE_MAP():

                        def GetRulerGrid(self) -> "int":
                            return DEF_RULER_GRID

def GetRulerTime(self) -> "float":
    return DEF_RULER_TIME

def CalcSeqCtrl(self) -> None:
    SEQ_RECT_OFFSET = 5

    DeleteSeqCtrl()

    pDTSpline = GetActiveDTProp()
    if pDTSpline == None:
        return

    pSplineProp = pDTSpline.GetSplineProp()
    pCtrlPt = pDTSpline.GetSplineControlPoint()

    nPointNum = pSplineProp.iCtrlNum

    fSumTime = pCtrlPt[0].fTime
    fGroupTime = pCtrlPt[0].fTime

    pCtrlInfo: "SSeqCtrlInfo" = None

    for i in range(1, nPointNum):
        if fabs(fGroupTime - pCtrlPt[i].fTime) > 0.001:
            pCtrlInfo = SSeqCtrlInfo
            pCtrlInfo.nIdx = i
            pCtrlInfo.pt = GetSeqPosition(i, fSumTime)
            pCtrlInfo.rt.SetRect(pCtrlInfo.pt.x-SEQ_RECT_OFFSET, pCtrlInfo.pt.y-SEQ_RECT_OFFSET, pCtrlInfo.pt.x+SEQ_RECT_OFFSET, pCtrlInfo.pt.y+SEQ_RECT_OFFSET)

            m_listSeqCtrl.push_back(pCtrlInfo)

            fGroupTime = pCtrlPt[i].fTime

        fSumTime += pCtrlPt[i].fTime

    # end point는 무조건 추가한다.
    pCtrlInfo = SSeqCtrlInfo
    pCtrlInfo.nIdx = nPointNum
    pCtrlInfo.pt = GetSeqPosition(pCtrlInfo.nIdx, fSumTime)
    pCtrlInfo.rt.SetRect(pCtrlInfo.pt.x-SEQ_RECT_OFFSET, pCtrlInfo.pt.y-SEQ_RECT_OFFSET, pCtrlInfo.pt.x+SEQ_RECT_OFFSET, pCtrlInfo.pt.y+SEQ_RECT_OFFSET)

    m_listSeqCtrl.push_back(pCtrlInfo)


def DeleteSeqCtrl(self) -> None:
    pCtrlInfo: "SSeqCtrlInfo" = None

    it: "ListSeqCtrl.iterator" = None
    for it in range(m_listSeqCtrl.begin(), m_listSeqCtrl.end()):
        pCtrlInfo = (*it)
        del pCtrlInfo

    m_listSeqCtrl.clear()

def PrevSeqCtrl(self, pCtrlInfo) -> "SSeqCtrlInfo":
    pPrevCtrlInfo = None

    it: "ListSeqCtrl.iterator" = None
    for it in range(m_listSeqCtrl.begin(), m_listSeqCtrl.end()):
        if pCtrlInfo == (*it):
            return pPrevCtrlInfo

        pPrevCtrlInfo = (*it)

    return None

def NextSeqCtrl(self, pCtrlInfo) -> "SSeqCtrlInfo":
    it: "ListSeqCtrl.iterator" = None
    for it in range(m_listSeqCtrl.begin(), m_listSeqCtrl.end()):
        if pCtrlInfo == (*it):
            it += 1

            if it == m_listSeqCtrl.end():
                return None

            return (*it)

    return None


def GetSeqCtrl(self, pt) -> "SSeqCtrlInfo":
    pt += m_ptScrollOffset

    it: "ListSeqCtrl.iterator" = None
    for it in range(m_listSeqCtrl.begin(), m_listSeqCtrl.end()):
        if (*it).rt.PtInRect(pt):
            return (*it)

    return None


def GetSeqTime(self, pt) -> "float":
    rt: "CRect" = None
    GetClientRect(rt)

    return (rt.bottom - pt.y - m_ptScrollOffset.y)/GetRulerGrid()*GetRulerTime()

def GetSeqTime(self, pCtrlInfo) -> "float":
    rt: "CRect" = None
    GetClientRect(rt)

    return (rt.bottom - pCtrlInfo.pt.y)/GetRulerGrid()*GetRulerTime()


def GetSeqPosition(self, nIdx, fTime) -> "CPoint":
    rt: "CRect" = None
    GetClientRect(rt)

    pt: "CPoint" = None
    pt.x = rt.left+nIdx*GetRulerGrid()
    pt.y = rt.bottom-((fTime/GetRulerTime())*GetRulerGrid())

    return pt

def OnSelPropPoint(self, point) -> "SSeqCtrlInfo":
    m_pCurrCtrlSel = None
    m_pPrevCtrlSel = None
    m_pNextCtrlSel = None

    rt: "CRect" = None

    it: "ListSeqCtrl.iterator" = None
    for it in range(m_listSeqCtrl.begin(), m_listSeqCtrl.end()):
        rt = (*it).rt
        rt.OffsetRect(-m_ptScrollOffset)

        if rt.PtInRect(point):
            m_pCurrCtrlSel = (*it)
            m_pPrevCtrlSel = PrevSeqCtrl(m_pCurrCtrlSel)
            m_pNextCtrlSel = NextSeqCtrl(m_pCurrCtrlSel)

    return m_pCurrCtrlSel

def OnSelPropPointClear(self) -> None:
    m_pCurrCtrlSel = None
    m_pPrevCtrlSel = None
    m_pNextCtrlSel = None

def OnScrollPositionClear(self) -> None:
    m_ptScrollOffset.SetPoint(0, 0)

def OnGridPaint(self, dc) -> None:
    rt: "CRect" = None
    GetClientRect(rt)

    nGridCx = rt.Width()/GetRulerGrid() + 1
    nGridCy = rt.Width()/GetRulerGrid() + 1

    nOffsetX = (m_ptScrollOffset.x % GetRulerGrid())
    nOffsetY = m_ptScrollOffset.y % GetRulerGrid()

    nStartX = m_ptScrollOffset.x/GetRulerGrid()
    nStartY = abs(m_ptScrollOffset.y)/GetRulerGrid()

    # 가로
    for i in range(0, nGridCy):
        if nStartY % 10:
            dc.SelectObject(m_penGrid)
        else:
            dc.SelectObject(m_penBlockGrid)

        nStartY += 1

        dc.MoveTo(rt.left, rt.bottom - nOffsetY - i*GetRulerGrid())
        dc.LineTo(rt.right,rt.bottom - nOffsetY - i*GetRulerGrid())

    # 세로.

    for i in range(0, nGridCx):
        if nStartX % 10:
            dc.SelectObject(m_penGrid)
        else:
            dc.SelectObject(m_penBlockGrid)

        nStartX += 1

        dc.MoveTo(rt.left - nOffsetX + i*GetRulerGrid(), rt.top)
        dc.LineTo(rt.left - nOffsetX + i*GetRulerGrid(), rt.bottom)


def OnProPointPaint(self, dc) -> None:
    if GetActiveDTProp() == None:
        return

    dc.SelectObject(m_penPropPoint)

    pCtrlInfo: "SSeqCtrlInfo" = None

    rtClient: "CRect" = None
    GetClientRect(rtClient)

    ptPrev = -m_ptScrollOffset
    ptPrev.y += rtClient.bottom

    ptCurr: "CPoint" = None
    rt: "CRect" = None

    it: "ListSeqCtrl.iterator" = None
    for it in range(m_listSeqCtrl.begin(), m_listSeqCtrl.end()):
        pCtrlInfo = (*it)

        ptCurr = pCtrlInfo.pt - m_ptScrollOffset

        rt = pCtrlInfo.rt
        rt.OffsetRect(-m_ptScrollOffset)

        dc.MoveTo(ptPrev.x, ptPrev.y)
        dc.LineTo(ptCurr.x, ptCurr.y)

        dc.FillSolidRect(rt, RGB(170, 13, 60))
        dc.Draw3dRect(rt, RGB(232, 17, 82), RGB(87, 6, 31))

        ptPrev = pCtrlInfo.pt - m_ptScrollOffset

    dc.RestoreDC(-1)

def OnPaneMove(self, nDeltaX, nDeltaY) -> None:
    m_ptScrollOffset.x += nDeltaX
    m_ptScrollOffset.y += nDeltaY

    if m_ptScrollOffset.x < 0:
        m_ptScrollOffset.x = 0

    if m_ptScrollOffset.y > 0:
        m_ptScrollOffset.y = 0

def OnPropPointMove(self, point, pDTSpilne) -> None:
    # position 구하기.
    CPoint ptPrev, ptNext

    if m_pPrevCtrlSel == None:
        ptPrev = GetSeqPosition(0, 0.0)
    else:
        ptPrev = m_pPrevCtrlSel.pt

    if m_pNextCtrlSel != None:
        ptNext = m_pNextCtrlSel.pt

    ptPrev -= m_ptScrollOffset
    ptNext -= m_ptScrollOffset

    if point.y >= ptPrev.y:
        return

    if m_pNextCtrlSel and point.y <= ptNext.y:
        return

    # time data change
    int nSx, nEx
    float fSumTime, fNextSumTime, fCurrSumTime, fTime
    if m_pNextCtrlSel:
        if m_pPrevCtrlSel == None:
            nSx = 0
        else:
            nSx = m_pPrevCtrlSel.nIdx

        nEx = m_pCurrCtrlSel.nIdx

        fSumTime = pDTSpilne.GetSumPointTime(0, nSx)
        fNextSumTime = pDTSpilne.GetSumPointTime(0, m_pNextCtrlSel.nIdx)
        fCurrSumTime = GetSeqTime(point)

        fTime = (fCurrSumTime - fSumTime)/(nEx-nSx)
        if fTime < 0.0001:
            fTime = 0.0

        pDTSpilne.ChangeControlPointTime(nSx, nEx, fTime)

        nSx = m_pCurrCtrlSel.nIdx
        nEx = m_pNextCtrlSel.nIdx

        fTime = (fNextSumTime - fCurrSumTime)/(nEx-nSx)
        if fTime < 0.0001:
            fTime = 0.0

        pDTSpilne.ChangeControlPointTime(nSx, nEx, fTime)
    else:  # 맨끝점일 경우.
        if m_pPrevCtrlSel == None:
            nSx = 0
            fSumTime = 0.0
        else:
            nSx = m_pPrevCtrlSel.nIdx
            fSumTime = pDTSpilne.GetSumPointTime(0, nSx)

        nEx = m_pCurrCtrlSel.nIdx

        fEndTime = GetSeqTime(point)
        #		fTime = (fEndTime - fSumTime)/(nEx-nSx);
        #		pDTSpilne->ChangeControlPointTime(nSx, nEx, fTime);

        pDTSpilne.ChangeControlPointTime(fEndTime)

    # graphic 위치 다시 계산.
    fSumTime = pDTSpilne.GetSumPointTime(0, m_pCurrCtrlSel.nIdx)
    ptNewPosition = GetSeqPosition(m_pCurrCtrlSel.nIdx, fSumTime)
    m_pCurrCtrlSel.pt.y = ptNewPosition.y
    m_pCurrCtrlSel.rt.SetRect(m_pCurrCtrlSel.pt.x-SEQ_RECT_OFFSET, m_pCurrCtrlSel.pt.y-SEQ_RECT_OFFSET, m_pCurrCtrlSel.pt.x+SEQ_RECT_OFFSET, m_pCurrCtrlSel.pt.y+SEQ_RECT_OFFSET)

def OnProPointUpdate(self) -> None:
    DeleteSeqCtrl()
    CalcSeqCtrl()

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # 그리기 메시지에 대해서는 CStatic::OnPaint()을(를) 호출하지 마십시오.

    dc.SaveDC()

    rt: "CRect" = None
    GetClientRect(rt)
    dc.FillSolidRect(rt, RGB(10, 10, 10))

    OnGridPaint(dc)
    OnProPointPaint(dc)

    dc.RestoreDC(-1)




def OnSize(self, nType, cx, cy) -> None:
    CStatic.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    OnProPointUpdate()

def OnCreate(self, lpCreateStruct) -> "int":
    if CStatic.OnCreate(lpCreateStruct) == -1:
        return -1

    # TODO:  여기에 특수화된 작성 코드를 추가합니다.

    m_pPrevCtrlSel = None
    m_pNextCtrlSel = None
    m_pCurrCtrlSel = None

    m_ptScrollOffset.SetPoint(0, 0)

    m_penGrid.CreatePen(PS_SOLID, 0, RGB(70, 70, 70))
    m_penBlockGrid.CreatePen(PS_SOLID, 0, RGB(120, 120, 120))
    m_penPropPoint.CreatePen(PS_SOLID, 0, RGB(240, 47, 105))

    return 0

def OnDestroy(self) -> None:
    CStatic.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    DeleteSeqCtrl()

    m_penGrid.DeleteObject()
    m_penBlockGrid.DeleteObject()
    m_penPropPoint.DeleteObject()

# CSequenceGraphDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSequenceGraphDlg::IDD, pParent)
        m_pDTSpilne = None
        m_pSplineProp = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def ActiveSplineProp(self, pDTProp, pPropData) -> None:
    m_pDTSpilne = pDTProp
    m_pSplineProp = pPropData

    m_nCurrGridX = 0
    m_nCurrGridY = 0
    m_SeqEditView.OnScrollPositionClear()
    m_SeqEditView.OnProPointUpdate()
    m_SeqEditView.Invalidate(False)
    Invalidate(True)

def DeActiveSplineProp(self) -> None:
    m_pDTSpilne = None
    m_pSplineProp = None

    m_bSelPoint = False

    m_nCurrGridX = 0
    m_nCurrGridY = 0
    m_SeqEditView.OnScrollPositionClear()
    m_SeqEditView.OnProPointUpdate()
    m_SeqEditView.Invalidate(False)
    Invalidate(True)

def DeleteSplineProp(self, pDTProp) -> None:
    if m_pDTSpilne == pDTProp:
        m_pDTSpilne = None
        m_pSplineProp = None

        m_nCurrGridX = 0
        m_nCurrGridY = 0
        m_SeqEditView.OnScrollPositionClear()
        m_SeqEditView.OnProPointUpdate()
        m_SeqEditView.Invalidate(False)
        Invalidate(True)

def RebuildProp(self) -> None:
    m_nCurrGridX = 0
    m_nCurrGridY = 0
    m_SeqEditView.OnScrollPositionClear()
    m_SeqEditView.OnProPointUpdate()
    m_SeqEditView.Invalidate(False)
    Invalidate(True)

def ChangeControlPointTime(self) -> None:
    m_SeqEditView.OnProPointUpdate()
    m_SeqEditView.Invalidate(False)



def CalcSeqEditView(self) -> None:
    rt: "CRect" = None
    GetClientRect(rt)

    m_rtSeqEdit.SetRect(rt.left + 40, rt.top + 25, rt.right - 30, rt.bottom - 30)

    m_rtWndZoomInOut.SetRect(rt.right-20, rt.bottom-20, rt.right, rt.bottom)

def GetLocalEditView(self, point) -> "CPoint":
    ptMouseScreen: "POINT" = None
    ptMouseScreen.x = point.x
    ptMouseScreen.y = point.y

    ptViewScreen: "POINT" = None
    ptViewScreen.x = m_rtSeqEdit.left
    ptViewScreen.y = m_rtSeqEdit.top

    ClientToScreen(ptMouseScreen)
    ClientToScreen(ptViewScreen)

    ptViewPoint: "CPoint" = None
    ptViewPoint.SetPoint(ptMouseScreen.x - ptViewScreen.x, ptMouseScreen.y - ptViewScreen.y)

    return ptViewPoint



def DrawAxis(self, dc) -> None:
    # ruler time
    nTimeNum = m_rtSeqEdit.Height()/m_nRulerSize
    nPointNum = m_rtSeqEdit.Width()/m_nRulerSize

    dc.SelectObject(m_penRuler)

    for i in range(1, nTimeNum):
        if i%2:
            dc.MoveTo(m_rtSeqEdit.left-6, m_rtSeqEdit.bottom-i*m_nRulerSize)
            dc.LineTo(m_rtSeqEdit.left, m_rtSeqEdit.bottom-i*m_nRulerSize)
        else:
            dc.MoveTo(m_rtSeqEdit.left-10, m_rtSeqEdit.bottom-i*m_nRulerSize)
            dc.LineTo(m_rtSeqEdit.left, m_rtSeqEdit.bottom-i*m_nRulerSize)

    for i in range(1, nPointNum):
        if i%5 == 0:
            dc.MoveTo(m_rtSeqEdit.left+i*m_nRulerSize, m_rtSeqEdit.bottom)
            dc.LineTo(m_rtSeqEdit.left+i*m_nRulerSize, m_rtSeqEdit.bottom+10)
        else:
            dc.MoveTo(m_rtSeqEdit.left+i*m_nRulerSize, m_rtSeqEdit.bottom)
            dc.LineTo(m_rtSeqEdit.left+i*m_nRulerSize, m_rtSeqEdit.bottom+5)


    # ruler time number

    dc.SetBkMode(TRANSPARENT)
    dc.SetTextColor(RGB(50, 50, 200))

    str: "CString" = None

    for i in range(1, nTimeNum):
        if i%2 == 0:
            str.Format("%.1f", m_fRulderTime*(i+m_nCurrGridY))
            dc.TextOut(m_rtSeqEdit.left-25, m_rtSeqEdit.bottom-i*m_nRulerSize -15, str)

    for i in range(1, nPointNum):
        if i%5 == 0:
            str.Format("%d", (i+m_nCurrGridX))
            dc.TextOut(m_rtSeqEdit.left+i*m_nRulerSize, m_rtSeqEdit.bottom+5, str)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CONTROL_POINT_TIME_INFO, m_ctrlTimeInfo)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_LBUTTONDOWN():
        def ON_WM_LBUTTONUP():
            def ON_WM_MOUSEMOVE():
                def ON_WM_SIZE():
                    def ON_WM_SHOWWINDOW():
                        def ON_WM_PAINT():
                            def ON_WM_DESTROY():
                                def ON_WM_RBUTTONDOWN():
                                    def ON_WM_RBUTTONUP():
                                        def ON_BN_CLICKED(arg0, OnBnClickedSequenceGraphCenter):
                                            def END_MESSAGE_MAP():


                                                # CSequenceGraphDlg 메시지 처리기입니다.

                                                def OnLButtonDown(self, nFlags, point) -> None:
                                                    m_bSelPoint = False
                                                    m_bWndZoomInOut = False

                                                    if m_rtSeqEdit.PtInRect(point):
                                                        ptViewPoint = GetLocalEditView(point)
                                                        if m_SeqEditView.OnSelPropPoint(ptViewPoint):
                                                            m_bSelPoint = True
                                                            SetCapture()

                                                    elif m_rtWndZoomInOut.PtInRect(point):
                                                        m_ptOldWndZoomInOut = point
                                                        m_bWndZoomInOut = True
                                                        SetCapture()


                                                    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

                                                    CDialog.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    if m_bSelPoint:
        m_SeqEditView.OnSelPropPointClear()
        ReleaseCapture()

    if m_bWndZoomInOut:
        ReleaseCapture()

    m_bSelPoint = False
    m_bWndZoomInOut = False

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnLButtonUp(nFlags, point)

def OnRButtonDown(self, nFlags, point) -> None:
    if m_rtSeqEdit.PtInRect(point):
        m_bPanMove = True
        m_ptOldPane = point
        SetCapture()

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnRButtonDown(nFlags, point)

def OnRButtonUp(self, nFlags, point) -> None:
    if m_bPanMove:
        ReleaseCapture()

    m_bPanMove = False

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnRButtonUp(nFlags, point)


def OnMouseMove(self, nFlags, point) -> None:
    ptViewPoint = GetLocalEditView(point)

    if m_bSelPoint:
        m_SeqEditView.OnPropPointMove(ptViewPoint, m_pDTSpilne)
        m_SeqEditView.InvalidateRect(False)

        pMainFrame = AfxGetMainWnd()
        pPropertyPane = pMainFrame.GetPropertyPane()
        pPropertyPane.RefreshSplineProp()

    #
    # if(m_bSelPoint)
    # {
    # SSeqCtrlInfo *pPrevCtrlSel = m_SeqEditView.GetPrevSeqCtrl();
    # SSeqCtrlInfo *pCurrCtrlSel = m_SeqEditView.GetCurrSeqCtrl();
    # SSeqCtrlInfo *pNextCtrlSel = m_SeqEditView.GetNextSeqCtrl();
    # // position 구하기.
    # CPoint ptPrev, ptNext;
    #
    # if(pPrevCtrlSel == NULL)
    # ptPrev = GetSeqPosition(0, 0.0f);
    # else
    # ptPrev = pPrevCtrlSel->pt;
    #
    # if(pNextCtrlSel != NULL)
    # ptNext = pNextCtrlSel->pt;
    #
    # if(point.y >= ptPrev.y)
    # return CDialog::OnMouseMove(nFlags, point);
    #
    # if(pNextCtrlSel &&  point.y <= ptNext.y)
    # return CDialog::OnMouseMove(nFlags, point);
    #
    #
    # // time data change
    #
    # int nSx, nEx;
    # float fSumTime, fNextSumTime, fCurrSumTime, fTime;
    # if(pNextCtrlSel)
    # {
    # if(pPrevCtrlSel == NULL)
    # nSx = 0;
    # else
    # nSx = pPrevCtrlSel->nIdx;
    #
    # nEx = pCurrCtrlSel->nIdx;
    #
    # fSumTime = m_pDTSpilne->GetSumPointTime(0, nSx);
    # fNextSumTime = m_pDTSpilne->GetSumPointTime(0, pNextCtrlSel->nIdx);
    # fCurrSumTime = GetSeqTime(point);
    #
    # fTime = (fCurrSumTime - fSumTime)/(nEx-nSx);
    # if(fTime < 0.0001f)
    # fTime = 0.0f;
    #
    # m_pDTSpilne->ChangeControlPointTime(nSx, nEx, fTime);
    #
    # nSx = pCurrCtrlSel->nIdx;
    # nEx = pNextCtrlSel->nIdx;
    #
    # fTime = (fNextSumTime - fCurrSumTime)/(nEx-nSx);
    # if(fTime < 0.0001f)
    # fTime = 0.0f;
    #
    # m_pDTSpilne->ChangeControlPointTime(nSx, nEx, fTime);
    # }
    # else // 맨끝점일 경우.
    # {
    # if(pPrevCtrlSel == NULL)
    # {
    # nSx = 0;
    # fSumTime = 0.0f;
    # }
    # else
    # {
    # nSx = pPrevCtrlSel->nIdx;
    # fSumTime = m_pDTSpilne->GetSumPointTime(0, nSx);
    # }
    #
    # nEx = pCurrCtrlSel->nIdx;
    #
    # float fEndTime = GetSeqTime(point);
    # fTime = (fEndTime - fSumTime)/(nEx-nSx);
    # m_pDTSpilne->ChangeControlPointTime(nSx, nEx, fTime);
    # }
    #
    # CalcRulerTime();
    #
    # // graphic 위치 다시 계산.
    # pCurrCtrlSel->pt.y = point.y;
    # pCurrCtrlSel->rt.SetRect(pCurrCtrlSel->pt.x-SEQ_RECT_OFFSET, pCurrCtrlSel->pt.y-SEQ_RECT_OFFSET, pCurrCtrlSel->pt.x+SEQ_RECT_OFFSET, pCurrCtrlSel->pt.y+SEQ_RECT_OFFSET);
    #
    # CMainFrame* pMainFrame = (CMainFrame*)AfxGetMainWnd();
    # CPropertyPane *pPropertyPane = pMainFrame->GetPropertyPane();
    # pPropertyPane->RefreshSplineProp();
    #
    # m_SeqEditView.InvalidateRect(FALSE);
    # }

    if m_bWndZoomInOut:
        ptDelta = point - m_ptOldWndZoomInOut

        rtWindow: "CRect" = None
        GetWindowRect(rtWindow)

        rtWindow.right += ptDelta.x
        rtWindow.bottom += ptDelta.y

        MoveWindow(rtWindow.left, rtWindow.top, rtWindow.Width(), rtWindow.Height())

        m_ptOldWndZoomInOut = point

        Invalidate(True)
    elif m_bPanMove:
        ptDelta = m_ptOldPane - point
        m_SeqEditView.OnPaneMove(ptDelta.x, ptDelta.y)
        m_SeqEditView.Invalidate(False)

        m_ptOldPane = point

        ptScroll = m_SeqEditView.GetScrollPosition()
        nGridX = ptScroll.x / m_nRulerSize
        nGridY = abs(ptScroll.y) / m_nRulerSize

        if m_nCurrGridX != nGridX or m_nCurrGridY != nGridY:
            m_nCurrGridX = nGridX
            m_nCurrGridY = nGridY
            Invalidate(True)
    else:
        if m_rtSeqEdit.PtInRect(ptViewPoint):
            # 정보 윈도우.
            pSeqCtrl = m_SeqEditView.GetSeqCtrl(ptViewPoint)
            if pSeqCtrl:
                fTime = m_SeqEditView.GetSeqTime(pSeqCtrl)
                str: "CString" = None
                str.Format("%.2f",fTime)
                SetDlgItemText(IDC_CONTROL_POINT_TIME_INFO, str)
                rt: "CRect" = None
                m_ctrlTimeInfo.GetClientRect(rt)
                m_ctrlTimeInfo.MoveWindow(point.x+20, point.y+5, rt.Width(), rt.Height())
                m_ctrlTimeInfo.ShowWindow(SW_SHOW)
            else:
                m_ctrlTimeInfo.ShowWindow(SW_HIDE)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnMouseMove(nFlags, point)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    m_bSelPoint = False
    m_bWndZoomInOut = False
    m_bPanMove = False

    m_nRulerSize = DEF_RULER_GRID
    m_fRulderTime = DEF_RULER_TIME

    m_nCurrGridX = 0
    m_nCurrGridY = 0

    CalcSeqEditView()

    m_ctrlTimeInfo.ShowWindow(SW_HIDE)

    m_SeqEditView.Create("", WS_CLIPCHILDREN|WS_CLIPSIBLINGS|WS_VISIBLE, m_rtSeqEdit, self, IDC_SEQUENCEEDIT_VIEW)
    m_SeqEditView.ModifyStyleEx(0, WS_EX_CLIENTEDGE)
    m_SeqEditView.MoveWindow(m_rtSeqEdit)
    m_SeqEditView.Invalidate(True)

    m_penRuler.CreatePen(PS_SOLID, 0, RGB(100, 100, 255))

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    if m_SeqEditView.GetSafeHwnd():
        CalcSeqEditView()

        m_SeqEditView.MoveWindow(m_rtSeqEdit)
        m_SeqEditView.Invalidate(True)

def OnShowWindow(self, bShow, nStatus) -> None:
    CDialog.OnShowWindow(bShow, nStatus)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # 그리기 메시지에 대해서는 CDialog::OnPaint()을(를) 호출하지 마십시오.

    dc.SaveDC()

    DrawAxis(dc)

    dc.FillSolidRect(m_rtWndZoomInOut, RGB(170, 60, 60))

    dc.RestoreDC(-1)

def OnDestroy(self) -> None:
    CDialog.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    m_penRuler.DeleteObject()

def OnBnClickedSequenceGraphCenter(self) -> None:
    m_SeqEditView.OnScrollPositionClear()
    m_nCurrGridX = 0
    m_nCurrGridY = 0

    Invalidate(True)
