# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ExSliderCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ExSliderCtrl.cpp` (728 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ExSliderCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from MTDef import *  # noqa: F403 (it is fine)
from ExSliderCtrl import *  # noqa: F403 (it is fine)

COLOR_MARKER_HIT = Color(255, 50, 50)
COLOR_MARKER_HIT_LINE = Color(255, 128, 128)
COLOR_MARKER_EFFECT = Color(50, 255, 50)
COLOR_MARKER_EFFECT_LINE = Color(0, 0, 0)
COLOR_MARKER_SOUND = Color(255, 255, 50)
COLOR_MARKER_SOUND_LINE = Color(0, 0, 0)
COLOR_MARKER_FOOT = Color(128, 255, 255)
COLOR_MARKER_FOOT_LINE = Color(0, 0, 0)
COLOR_MARKER_SLOW = Color(128, 128, 255)
COLOR_MARKER_SLOW_LINE = Color(0, 0, 0)
COLOR_MARKER_TRACE = Color(55, 128, 128, 128)
COLOR_MARKER_TRACE_LINE = Color(0, 0, 0)
COLOR_MARKER_SUB_WEAPON = Color(255, 128, 128)
COLOR_MARKER_POST_EFFECT = Color(255, 0, 0)
COLOR_MARKER_SUMMON_PET = Color(0, 255, 255)
COLOR_MARKER_TMQ = Color(255, 255, 255)
COLOR_MARKER_TMQ_LINE = Color(0, 255, 0)
COLOR_MARKER_ALPHA = Color(0, 0, 255)
COLOR_MARKER_ALPHA_LINE = Color(255, 255, 128)
COLOR_MARKER_EXPLO = Color(128, 0, 0)
COLOR_MARKER_EXPLO_LINE = Color(255, 255, 255)
COLOR_MARKER_DIRECT = Color(128, 0, 0)
COLOR_MARKER_DIRECT_LINE = Color(0, 0, 0)
COLOR_MARKER_COLOR = Color(255, 50, 50)
COLOR_MARKER_COLOR_LINE = Color(255, 128, 50)
COLOR_MARKER_STRETCH = Color(128, 255, 128)
COLOR_MARKER_STRETCH_LINE = Color(255, 255, 128)
COLOR_MARKER_TRIGGER = Color(128, 128, 100)
COLOR_MARKER_TRIGGER_LINE = Color(0, 0, 0)
COLOR_MARKER_SKILL_CANCLE = Color(255, 50, 50)
COLOR_MARKER_SKILL_CANCLE_LINE = Color(255, 128, 128)


# 메뉴 처리를 위해 사용되는 아이디
ID_SET_RANGE = 31244
ID_SET_START = 31245
ID_SET_END = 31246

CASE_COLOR = lambda event, color, colorLine: None
case event:
    \
{\
SolidBrush brOut(color);\
Pen penOut(colorLine);\
pGrp.FillPolygon(brOut, pntLine, 3);\
pGrp.DrawPolygon(penOut, pntLine, 3);\
\
break

# CExSliderCtrl

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_nBarHeight = 12
        m_nTickWidth = 10
        m_nPntWidth = 10
        m_nPntHeight = 12
        m_nClickMarkerID = -1

        m_bClickStart = False
        m_bClickEnd = False
        m_bClickTick = False
        m_bClickMarker = False

        m_nStartPnt = 0
        m_nEndPnt = 0
        m_eEventMode = EVENT_ANIM_NONE

        m_bSetRange = False
        m_vMarker.clear()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_MOUSEMOVE():
            def ON_WM_MOUSEWHEEL():
                def ON_WM_LBUTTONDOWN():
                    def ON_WM_LBUTTONUP():
                        def ON_WM_LBUTTONDBLCLK():
                            def ON_WM_KILLFOCUS():
                                def ON_WM_RBUTTONDOWN():
                                    def ON_WM_CREATE():

                                        def ON_NOTIFY(arg0, arg1, arg2):
                                            def ON_WM_ERASEBKGND():
                                                def ON_WM_KEYDOWN():
                                                    def ON_WM_SIZE():
                                                        def END_MESSAGE_MAP():

                                                            # CExSliderCtrl 메시지 처리기입니다.

                                                            def SetRange(self, nMin, nMax, bRedraw=False */) -> None:
                                                                CSliderCtrl.SetRange(nMin, nMax, bRedraw)

                                                                m_nStartPnt = nMin
                                                                m_nEndPnt = nMax

                                                                m_bSetRange = True

def SetRangeMin(self, nMin, bRedraw=False */) -> None:
    CSliderCtrl.SetRangeMin(nMin, bRedraw)
    m_nStartPnt = nMin

    m_bSetRange = True

def SetRangeMax(self, nMax, bRedraw=False */) -> None:
    CSliderCtrl.SetRangeMax(nMax, bRedraw)
    m_nEndPnt = nMax

    m_bSetRange = True

def PosToPixel(self, rtBar, nPos) -> "int":
    nMax = 0
    nMin = 0
    GetRange(nMin, nMax)

    return (rtBar.left + ((rtBar.Width()) * (nPos / (nMax - nMin))))

def PixelToPos(self, rtBar, nPixel) -> "int":
    nMax = 0
    nMin = 0
    GetRange(nMin, nMax)

    nPos = 0

    if nPixel < m_rtBar.left:
        return nMin

    if nPixel > m_rtBar.right:
        return nMax

    nPos = (nMin + ((nMax - nMin) * ((nPixel - m_rtBar.left) / m_rtBar.Width())))

    #TRACE("POS = %d\n", nPos);

    return nPos

def CalcLayout(self) -> None:
    # Tick 영역 구하기
    m_rtTick.left = PosToPixel(m_rtBar, GetPos()) - (m_nTickWidth / 2)
    m_rtTick.right = m_rtTick.left + m_nTickWidth
    m_rtTick.top = m_rtBar.top - 2
    m_rtTick.bottom = m_rtBar.bottom + 2

    # 마커들의 영역 구하기
    for i in range(0, m_vMarker.size()):
        m_vMarker[i].m_rt.left = PosToPixel(m_rtBar, m_vMarker[i].m_nPoint) - (m_nPntWidth / 2)
        m_vMarker[i].m_rt.right = m_vMarker[i].m_rt.left + m_nPntWidth
        m_vMarker[i].m_rt.top = m_rtBar.top - m_nPntHeight - 5
        m_vMarker[i].m_rt.bottom = m_rtBar.top - 5



def OnPaint(self) -> None:
    CPaintDC dc(self)

    # 더블 버퍼링 객체를 생성한다
    CGDIPlusDBuffer dbGraphics(self.GetSafeHwnd())
    # 더블 버퍼링 객체에서 Graphics 포인터를 얻는다
    pGrp = dbGraphics.GetGraphics()

    CalcLayout()

    #---------------------------------------------------------
    # 전체 배경 그리기
    #---------------------------------------------------------
    if True:  # scoped block (python does not have those, so here is an if)
        LinearGradientBrush linerUp(Point(m_rtWnd.left, m_rtWnd.top - 1), Point(m_rtWnd.left, m_rtWnd.bottom - m_rtTick.Height()), Color(255, 230, 238, 248), Color(255, 184, 203, 230))
        pGrp.FillRectangle(linerUp, m_rtWnd.left, m_rtWnd.top, m_rtWnd.Width(), m_rtWnd.bottom - m_rtTick.Height())

        LinearGradientBrush linerDown(Point(m_rtWnd.left, m_rtWnd.bottom - m_rtTick.Height() - 1), Point(m_rtWnd.left, m_rtWnd.bottom), Color(255, 131, 166, 212), Color(255, 207, 220, 240))
        pGrp.FillRectangle(linerDown, m_rtWnd.left, m_rtWnd.bottom - m_rtTick.Height() - 1, m_rtWnd.Width(), m_rtTick.Height())

        Pen penTickOut(Color(255, 183, 201, 230))
        pGrp.DrawRectangle(penTickOut, m_rtWnd.left, m_rtWnd.top, m_rtWnd.Width() - 1, m_rtWnd.Height() - 1)

    #---------------------------------------------------------
    # 현재 진행된 영역 그리기: 초록색으로,,,
    #---------------------------------------------------------
    if True:  # scoped block (python does not have those, so here is an if)
        nWidth = PosToPixel(m_rtBar, m_nStartPnt)

        rt: "CRect" = None
        rt.left = nWidth + 1
        rt.right = m_rtTick.left - 1
        rt.top = m_rtBar.top + 2
        rt.bottom = m_rtBar.bottom - 2

        # 와곽선 그리기
        Pen penOut(Color(255, 29, 168, 0))
        pGrp.DrawRectangle(penOut, rt.left, rt.top, rt.Width(), rt.Height())

        # 안쪽 채우기
        LinearGradientBrush linerBr(Point(rt.left, rt.bottom), Point(rt.left, rt.top), Color(255, 68, 184, 0), Color(255, 135, 210, 0))
        pGrp.FillRectangle(linerBr, rt.left + 1, rt.top + 1, rt.Width() - 1, rt.Height() - 1)

    #---------------------------------------------------------
    # 마커들 그리기
    #---------------------------------------------------------
    for i in range(0, m_vMarker.size()):
        # 모드가 같은 이벤트들만 찍어준다.
        if m_vMarker[i].m_pAnimEvent and m_vMarker[i].m_pAnimEvent.eEventID == m_eEventMode:
            pntLine = [Point(m_vMarker[i].m_rt.left, m_vMarker[i].m_rt.top),
            Point(m_vMarker[i].m_rt.right, m_vMarker[i].m_rt.top),
            Point(m_vMarker[i].m_rt.left + m_vMarker[i].m_rt.Width() / 2, m_vMarker[i].m_rt.bottom)}

            if i == m_nClickMarkerID:  # 선택된 마커는 다르게 그려준다.
                # 안쪽 칠하기
                SolidBrush brOut(Color(255, 50, 50, 255))
                pGrp.FillPolygon(brOut, pntLine, 3)

                # 외곽선 그리기
                Pen penOut(Color(255, 128, 128, 255))
                pGrp.DrawPolygon(penOut, pntLine, 3)
            else:
                match m_eEventMode:
                    CASE_COLOR(EVENT_ANIM_HIT, COLOR_MARKER_HIT, COLOR_MARKER_HIT_LINE)
                    CASE_COLOR(EVENT_ANIM_VISUAL_EFFECT, COLOR_MARKER_EFFECT, COLOR_MARKER_EFFECT_LINE)
                    CASE_COLOR(EVENT_ANIM_VISUAL_SOUND, COLOR_MARKER_SOUND, COLOR_MARKER_SOUND_LINE)
                    CASE_COLOR(EVENT_ANIM_FOOT_STEP , COLOR_MARKER_FOOT, COLOR_MARKER_FOOT_LINE)
                    CASE_COLOR(EVENT_ANIM_WEIGHT_TIME, COLOR_MARKER_SLOW, COLOR_MARKER_SLOW_LINE)
                    CASE_COLOR(EVENT_ANIM_TRACE_EFFECT, COLOR_MARKER_TRACE, COLOR_MARKER_TRACE_LINE)
                    CASE_COLOR(EVENT_ANIM_SUB_WEAPON, COLOR_MARKER_SUB_WEAPON, COLOR_MARKER_TRACE_LINE)
                    CASE_COLOR(EVENT_ANIM_POST_EFFECT, COLOR_MARKER_POST_EFFECT, COLOR_MARKER_TRACE_LINE)
                    CASE_COLOR(EVENT_ANIM_SUMMON_PET, COLOR_MARKER_SUMMON_PET, COLOR_MARKER_POST_EFFECT)
                    CASE_COLOR(EVENT_ANIM_TMQ, COLOR_MARKER_TMQ, COLOR_MARKER_TMQ_LINE)
                    CASE_COLOR(EVENT_ANIM_ALPHA, COLOR_MARKER_ALPHA, COLOR_MARKER_ALPHA_LINE)
                    CASE_COLOR(EVENT_ANIM_EXPLOSION, COLOR_MARKER_EXPLO, COLOR_MARKER_EXPLO_LINE)
                    CASE_COLOR(EVENT_ANIM_DIRECT, COLOR_MARKER_DIRECT, COLOR_MARKER_DIRECT_LINE)
                    CASE_COLOR(EVENT_ANIM_COLOR_CHANGE, COLOR_MARKER_COLOR, COLOR_MARKER_COLOR_LINE)
                    CASE_COLOR(EVENT_ANIM_STRETCH, COLOR_MARKER_STRETCH, COLOR_MARKER_STRETCH_LINE)
                    CASE_COLOR(EVENT_ANIM_TRIGGER, COLOR_MARKER_TRIGGER , COLOR_MARKER_TRIGGER_LINE)
                    CASE_COLOR(EVENT_ANIM_SKILL_CANCEL, COLOR_MARKER_SKILL_CANCLE, COLOR_MARKER_SKILL_CANCLE_LINE)

    #---------------------------------------------------------
    # Tick 그리기. 가장 마지막에 그려져야 한다.
    #---------------------------------------------------------
    if True:  # scoped block (python does not have those, so here is an if)
        # Tick 위쪽 칠하기
        LinearGradientBrush linerUp(Point(m_rtTick.left, m_rtTick.top - 1), Point(m_rtTick.left, m_rtTick.top + m_rtTick.Height() / 2), Color(255, 246, 248, 252), Color(255, 172, 184, 225))
        pGrp.FillRectangle(linerUp, m_rtTick.left, m_rtTick.top, m_rtTick.Width(), m_rtTick.Height() / 2)

        # Tick 아래쪽 칠하기
        LinearGradientBrush linerDown(Point(m_rtTick.left, m_rtTick.top + m_rtTick.Height() / 2), Point(m_rtTick.left, m_rtTick.bottom), Color(255, 172, 184, 225), Color(255, 246, 248, 252))
        pGrp.FillRectangle(linerDown, m_rtTick.left, m_rtTick.top + m_rtTick.Height() / 2, m_rtTick.Width(), m_rtTick.Height() / 2)

        # Tick 외곽선 그리기
        Pen penTickOut(Color(255, 41, 92, 164))
        pGrp.DrawRectangle(penTickOut, m_rtTick.left, m_rtTick.top, m_rtTick.Width(), m_rtTick.Height())


def OnMouseMove(self, nFlags, point) -> None:
    if m_bClickMarker and m_nClickMarkerID != -1:
        nPos = PixelToPos(m_rtBar, point.x)
        nMin = 0, nMax = 0
        GetRange(nMin, nMax)
        if nPos < nMin:
            nPos = nMin
        elif nPos > nMax:
            nPos = nMax

        m_vMarker[m_nClickMarkerID].m_nPoint = nPos
        .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_POS_CHANGED, None, None)

    elif m_bClickTick:
        nPos = PixelToPos(m_rtTick, point.x)

        if nPos == 100:
            TRACE("Pos = %d\n", nPos)

        # Pos 값은 Start Point ~ End Point 사이에만 존재해야 한다.
        if nPos < m_nStartPnt:
            nPos = m_nStartPnt

        if nPos > m_nEndPnt:
            nPos = m_nEndPnt

        SetPos(nPos)

        .SendMessage(GetParent().GetSafeHwnd(), EXSM_POS_CHANGED, None, None)
    else:
        return

    Invalidate()



def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    nPos = GetPos()

    #---------------------------------------------------------
    # zDelta: 휠을 위로 올리면 -120, 아래로 내리면 120이다.
    #---------------------------------------------------------
    if zDelta < 0:
        nPos += 1
        if nPos > m_nEndPnt:
            nPos = m_nEndPnt
    else:
        nPos -= 1
        if nPos < m_nStartPnt:
            nPos = m_nStartPnt

    SetPos(nPos)

    Invalidate()
    .SendMessage(GetParent().GetSafeHwnd(), EXSM_POS_CHANGED, None, None)

    return True

def OnLButtonDown(self, nFlags, point) -> None:
    SetCapture()  # 마우스 이벤트 처리 위해
    SetFocus()  # 마우스 휠 처리를 위해

    m_ptClick = point

    m_bClickMarker = False

    # 마커를 클릭했을때 마커를 선택한다.
    for i in range(0, m_vMarker.size()):
        if m_vMarker[i].m_pAnimEvent and m_vMarker[i].m_pAnimEvent.eEventID == m_eEventMode and m_vMarker[i].m_rt.PtInRect(point):
            m_bClickMarker = True
            m_nClickMarkerID = i
            .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_SELECT, i, None)
            return

    if not m_bClickMarker:
        if m_rtTick.PtInRect(point):
            m_bClickTick = True
        elif m_rtBar.PtInRect(point):
            #---------------------------------------------------------
            # Bar의 빈 부분을 클릭했을 경우, 그곳이 이동 가능한 곳이면
            # 바로 이동을 시키고, 그렇지 않고 이동할 수 없는 영역이면
            # 왕 무시한다.
            #---------------------------------------------------------
            nWhere = PixelToPos(m_rtBar, point.x)
            if nWhere >= m_nStartPnt and nWhere <= m_nEndPnt:
                m_bClickTick = True

                SetPos(nWhere)
                Invalidate()
                .SendMessage(GetParent().GetSafeHwnd(), EXSM_POS_CHANGED, None, None)
        elif m_rtMarkerSpace.PtInRect(point):
            # 마커 영역 부분을 클릭했을때 그자리에 마커를 추가한다.
            nPos = PixelToPos(m_rtMarkerSpace, point.x)
            if nPos >= m_nStartPnt and nPos <= m_nEndPnt:
                AddMarker(nPos)
                Invalidate()

def OnLButtonUp(self, nFlags, point) -> None:
    ReleaseCapture()

    if m_bClickMarker:
        .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_POS_CHANGE_END, None, None)

    m_bClickMarker = False
    m_bClickStart = False
    m_bClickEnd = False
    m_bClickTick = False

def OnLButtonDblClk(self, nFlags, point) -> None:
    CalcLayout()

    if not m_bSetRange:
        return

def OnRButtonDown(self, nFlags, point) -> None:
    # 우측 버튼을 클릭하면 마커를 지운다.
    for i in range(0, m_vMarker.size()):
        if m_vMarker[i].m_pAnimEvent and m_vMarker[i].m_pAnimEvent.eEventID == m_eEventMode and m_vMarker[i].m_rt.PtInRect(point):
            RemoveMarker(m_vMarker[i].m_nPoint)
            break

    CSliderCtrl.OnRButtonDown(nFlags, point)

def OnKillFocus(self, pNewWnd) -> None:
    CSliderCtrl.OnKillFocus(pNewWnd)

    m_bClickStart = False
    m_bClickEnd = False
    m_bClickTick = False
    m_bClickMarker = False

def PreSubclassWindow(self) -> None:
    dwStyle = .GetClassLong(GetSafeHwnd(), GCL_STYLE)
    dwStyle |= CS_DBLCLKS
    .SetClassLong(GetSafeHwnd(), GCL_STYLE, dwStyle)

    CSliderCtrl.PreSubclassWindow()

    m_ctrTip.Create(self, TTS_ALWAYSTIP)
    m_ctrTip.AddTool(self)
    m_ctrTip.Activate(True)

def SetStartPnt(self, nVal) -> None:
    nMax = 0
    nMin = 0
    GetRange(nMin, nMax)

    if nVal < nMin:
        m_nStartPnt = nMin
    elif nVal >= m_nEndPnt:
        m_nStartPnt = m_nEndPnt - 1
    else:
        m_nStartPnt = nVal

def SetEndPnt(self, nVal) -> None:
    nMax = 0
    nMin = 0
    GetRange(nMin, nMax)

    if nVal > nMax:
        m_nEndPnt = nMax
    elif nVal <= m_nStartPnt:
        m_nEndPnt = m_nStartPnt + 1
    else:
        m_nEndPnt = nVal

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message== WM_LBUTTONDOWN or pMsg.message== WM_LBUTTONUP or pMsg.message== WM_MOUSEMOVE:
        m_ctrTip.RelayEvent(pMsg)

    return CSliderCtrl.PreTranslateMessage(pMsg)

def OnNeedText(self, pnmh, pResult) -> None:
    *pResult = 0

def OnEraseBkgnd(self, pDC) -> "BOOL":
    #---------------------------------------------------------
    # 깜박거림을 없애기 위해서 배경을 지우지 않는다.
    #---------------------------------------------------------
    return True

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    if not m_bSetRange:
        return

    if .GetKeyState(VK_LEFT) < 0 or .GetKeyState(VK_UP) < 0:
        #---------------------------------------------------------
        # 감소
        #---------------------------------------------------------
        nPos = GetPos()
        nPos -= 1
        if nPos < m_nStartPnt:
            nPos = m_nStartPnt

        SetPos(nPos)
        Invalidate()
        .SendMessage(GetParent().GetSafeHwnd(), EXSM_POS_CHANGED, None, None)
    elif .GetKeyState(VK_RIGHT) < 0 or .GetKeyState(VK_DOWN) < 0:
        #---------------------------------------------------------
        # 증가
        #---------------------------------------------------------
        nPos = GetPos()
        nPos += 1
        if nPos > m_nEndPnt:
            nPos = m_nEndPnt

        SetPos(nPos)
        Invalidate()
        .SendMessage(GetParent().GetSafeHwnd(), EXSM_POS_CHANGED, None, None)

    if nChar == 'c' or nChar == 'C':
        # Hit Event Copy
        .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_COPY, None, None)
    elif nChar == 'v' or nChar == 'V':
        # Hit Event Paste
        .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_PASTE, None, None)

def GetSelectMarker(self) -> "SSliderMarker":
    if m_nClickMarkerID == -1:
        return None

    return &m_vMarker[m_nClickMarkerID]

def SelectMarker(self, nPos) -> None:
    for i in range(0, m_vMarker.size()):
        if m_vMarker[i].m_pAnimEvent and m_vMarker[i].m_pAnimEvent.eEventID == m_eEventMode and m_vMarker[i].m_nPoint == nPos:
            m_nClickMarkerID = i
            .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_SELECT, None, None)
            break

def AddMarker(self, nPos, pEventAnim) -> None:
    if nPos <= m_nStartPnt:
        return

    #if(m_vMarker.size() >= MAX_HIT_EVENT_COUNT)
    #{
    #    MessageBox("Can't Insert Hit Event More");
    #    return;
    #}

    sliderMarker: "SSliderMarker" = None
    sliderMarker.m_nPoint = nPos
    sliderMarker.m_pAnimEvent = pEventAnim

    m_vMarker.push_back(sliderMarker)

    .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_ADD, None, (LPARAM)&m_vMarker[m_vMarker.size() - 1])

    SelectMarker(nPos)

def RemoveMarker(self, nPos) -> None:
    it: "VMarker.iterator" = None
    for it in range(m_vMarker.begin(), m_vMarker.end()):
        marker = *it
        if marker.m_pAnimEvent and marker.m_pAnimEvent.eEventID == m_eEventMode and marker.m_nPoint == nPos:
            .SendMessage(GetParent().GetSafeHwnd(), EXSM_MARKER_REMOVE, None, (LPARAM)&marker)
            m_vMarker.erase(it)
            break

    m_nClickMarkerID = -1

    Invalidate()


def ClearMarker(self) -> None:
    m_vMarker.clear()

def SetSelectMarkerPos(self, nPos) -> None:
    if m_nClickMarkerID != -1:
        m_vMarker[m_nClickMarkerID].m_nPoint = nPos

def SetEventMode(self, eMode) -> None:
    m_eEventMode = eMode

def OnSize(self, nType, cx, cy) -> None:
    CSliderCtrl.OnSize(nType, cx, cy)

    GetClientRect(m_rtWnd)

    # Bar 영역 구하기
    m_rtBar.left = m_rtWnd.left + 7
    m_rtBar.right = m_rtWnd.right - 8
    m_rtBar.top = m_rtWnd.bottom - m_nBarHeight - 3
    m_rtBar.bottom = m_rtWnd.bottom - 3

    # 마커 영역 구하기
    m_rtMarkerSpace.left = m_rtWnd.left + 7
    m_rtMarkerSpace.right = m_rtWnd.right - 8
    m_rtMarkerSpace.top = m_rtWnd.top + 3
    m_rtMarkerSpace.bottom = m_rtBar.top
