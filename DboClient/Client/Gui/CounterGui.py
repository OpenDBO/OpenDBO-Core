# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CounterGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CounterGui.cpp` (445 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)

dNUMBER_SIZE_1 = 0.5
dNUMBER_SIZE_2 = 0.7
dNUMBER_SIZE_3 = 1.0


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pflashBackground(None)
,m_fElapsed(0.)
,m_fUsableAlarmTime(0.)
,m_fSizeRate(dNUMBER_SIZE_3)
,m_iAlarmElapsed(0)
,m_byDisplayFlag(0)
,m_eQuadrant(COUNTER_QUADRANT_4)
,m_bPause(False)
,m_bAlarmSound(False)
,m_bRender(False)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, eDisplayType, fSecond, eQuadrant=COUNTER_QUADRANT_4 */) -> "RwBool":
    NTL_FUNCTION( "CCounterGui::Create" )

    CRectangle rect(0, 0, 0, 0)

    m_pThis = NTL_NEW gui.CDialog( rect, CNtlPLGuiManager.GetInstance().GetGuiManager(), GetNtlGuiManager().GetSurfaceManager() )

    NTL_ASSERT(eDisplayType <= COUNTER_DISPLAY_2, "CCounterGui::Create, Invalid display type")
    m_eDisplayType = eDisplayType

    match eDisplayType:
        case COUNTER_DISPLAY_1:
            LoadSurface_1()
        break
        case COUNTER_DISPLAY_2:
            LoadSurface_2()
        break
        case _:
            DBO_FAIL("Wrong counter display type")
            NTL_RETURN(False)

    SetQuadrant(eQuadrant)

    m_fElapsed = fSecond
    m_iAlarmElapsed = fSecond
    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotMove = m_pThis.SigMove().Connect( self, CCounterGui.OnMove )

    if m_eDisplayType == COUNTER_DISPLAY_1:
        m_slotPaintDisplay_1 = m_pThis.SigPaint().Connect( self, CCounterGui.OnPaintDisplay_1 )

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CCounterGui::Destroy")

    if m_pflashBackground:
        m_pflashBackground.Unload()

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    # 나중에 m_pThis를 스크립트를 사용해서 생성하면 이 코드의 주석을 풀자
    #CNtlPLGui::DestroyComponents();
    #CNtlPLGui::Destroy();

    if m_pThis:
        NTL_DELETE(m_pThis)

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    if m_bPause:
        return

    if m_pflashBackground:
        m_pflashBackground.Update(fElapsed)

    m_fElapsed -= fElapsed

    if m_fElapsed < 0.:
        m_fElapsed = 0.


    # 매 초마다 째깍 소리를 내기 위하여
    if m_bAlarmSound:
        if m_fElapsed < m_fUsableAlarmTime:
            if m_iAlarmElapsed != m_fElapsed:
                m_iAlarmElapsed = m_fElapsed

                Logic_PlayGUISound(GSD_GENERAL_CLOCK_SECOND)


    # 필요한 이펙트가 있는지 검사
    if m_eDisplayType == COUNTER_DISPLAY_1:
        if BIT_FLAG_TEST(m_byDisplayFlag, dCOUNTER_DISPLAY_FLAG_BIGGER):
            if m_fElapsed >= 300.:
                if m_fSizeRate != dNUMBER_SIZE_1:
                    SetSizeRate(dNUMBER_SIZE_1)
            elif m_fElapsed >= 60.:
                if m_fSizeRate != dNUMBER_SIZE_2:
                    SetSizeRate(dNUMBER_SIZE_2)
            else:
                if m_fSizeRate != dNUMBER_SIZE_3:
                    SetSizeRate(dNUMBER_SIZE_3)


    # 현재 남은 시간을 설정
    if m_fElapsed >= 60.:
        m_MinuteNumberGui.SetNumber(m_fElapsed)
    else:
        m_SecondNumberGui.SetNumber(m_fElapsed)

def SetQuadrant(self, eQuadrantType) -> "VOID":
    if eQuadrantType > COUNTER_QUADRANT_4:
        DBO_FAIL("Invalid quadrant type")
        return

    m_eQuadrant = eQuadrantType

    match m_eDisplayType:
        case COUNTER_DISPLAY_1:
            RelocatePosition_1()
            break
        case COUNTER_DISPLAY_2:
            RelocatePosition_2()
            break
        case _:
            DBO_FAIL("Invalid display type")
            return

def SetSizeRate(self, fRate) -> "VOID":
    if False == BIT_FLAG_TEST(m_byDisplayFlag, dCOUNTER_DISPLAY_FLAG_BIGGER):
        return

    m_fSizeRate = fRate
    RelocatePosition_1()

def RelocatePosition_1(self) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    RwInt32 iNumX, iNumY

    if m_fSizeRate == dNUMBER_SIZE_1:
        iNumX = 16
        iNumY = 6
    elif m_fSizeRate == dNUMBER_SIZE_2:
        iNumX = 22
        iNumY = 8
    elif m_fSizeRate == dNUMBER_SIZE_3:
        iNumX = 33
        iNumY = 12
    else:
        DBO_FAIL("Wrong number size rate : " << m_fSizeRate)
        return

    m_srfNumberBack.SetSize((m_OriginalNumberBackGuiSize.x*m_fSizeRate), (m_OriginalNumberBackGuiSize.y*m_fSizeRate))

    m_MinuteNumberGui.SetRate(m_fSizeRate)
    m_SecondNumberGui.SetRate(m_fSizeRate)


    match m_eQuadrant:
        case COUNTER_QUADRANT_1:
            iHeight = m_MinuteNumberGui.GetHeight()

            m_MinuteNumberGui.SetPosition(iNumX, iNumY - iHeight)
            m_SecondNumberGui.SetPosition(iNumX, iNumY - iHeight)
            m_srfNumberBack.SetPositionfromParent(0, -iHeight)
            m_srfNumberBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
            break
        case COUNTER_QUADRANT_2:
            iWidth = m_MinuteNumberGui.GetWidth()
            iHeight = m_MinuteNumberGui.GetHeight()

            m_MinuteNumberGui.SetPosition(iNumX - iWidth, iNumY - iHeight)
            m_SecondNumberGui.SetPosition(iNumX - iWidth, iNumY - iHeight)
            m_srfNumberBack.SetPositionfromParent(-iWidth, -iHeight)
            m_srfNumberBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
            break
        case COUNTER_QUADRANT_3:
            iWidth = m_MinuteNumberGui.GetWidth()

            m_MinuteNumberGui.SetPosition(iNumX - iWidth, iNumY)
            m_SecondNumberGui.SetPosition(iNumX - iWidth, iNumY)
            m_srfNumberBack.SetPositionfromParent(-iWidth, 0)
            m_srfNumberBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
            break
        case COUNTER_QUADRANT_4:
            m_MinuteNumberGui.SetPosition(iNumX, iNumY)
            m_SecondNumberGui.SetPosition(iNumX, iNumY)
            m_srfNumberBack.SetPositionfromParent(0, 0)
            m_srfNumberBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
            break

def RelocatePosition_2(self) -> "VOID":
    iX = 60
    iY = 18

    match m_eQuadrant:
        case COUNTER_QUADRANT_1:
            rtFlash = m_pflashBackground.GetFrameResolution()
            iHeight = rtFlash.GetHeight()

            m_MinuteNumberGui.SetPosition(iX, iY - iHeight)
            m_SecondNumberGui.SetPosition(iX, iY - iHeight)
            m_pflashBackground.SetPosition(0, -iHeight)
            break
        case COUNTER_QUADRANT_2:
            rtFlash = m_pflashBackground.GetFrameResolution()
            iWidth = rtFlash.GetWidth()
            iHeight = rtFlash.GetHeight()

            m_MinuteNumberGui.SetPosition(iX - iWidth, iY - iHeight)
            m_SecondNumberGui.SetPosition(iX - iWidth, iY - iHeight)
            m_pflashBackground.SetPosition(-iWidth, -iHeight)
            break
        case COUNTER_QUADRANT_3:
            rtFlash = m_pflashBackground.GetFrameResolution()
            iWidth = rtFlash.GetWidth()

            m_MinuteNumberGui.SetPosition(iX - iWidth, iY)
            m_SecondNumberGui.SetPosition(iX - iWidth, iY)
            m_pflashBackground.SetPosition(-iWidth, 0)
            break
        case COUNTER_QUADRANT_4:
            m_MinuteNumberGui.SetPosition(iX, iY)
            m_SecondNumberGui.SetPosition(iX, iY)
            m_pflashBackground.SetPosition(0, 0)
            break

def LoadSurface_1(self) -> "VOID":
    LoadNumberSurface()

    m_srfNumberBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfNumberBack" ))
    m_OriginalNumberBackGuiSize.x = m_srfNumberBack.GetWidth()
    m_OriginalNumberBackGuiSize.y = m_srfNumberBack.GetHeight()

def LoadSurface_2(self) -> "VOID":
    LoadNumberSurface()

    m_pflashBackground = NTL_NEW gui.CFlash(m_pThis, GetNtlGuiManager().GetSurfaceManager())

    m_slotPaintDisplay_2 = m_pflashBackground.SigPaint().Connect(self, CCounterGui.OnPaintDisplay_2)
    m_slotFrameCallbackDisplay2 = m_pflashBackground.SigFSCallBack().Connect(self, CCounterGui.OnFrameCallback_Display2)

    m_pflashBackground.Load("TMQ_result_limit_time.swf")
    m_pflashBackground.SetFrameCallback(True)

    m_pflashBackground.PlayMovie(True)

    rtFlash = m_pflashBackground.GetFrameResolution()
    m_pflashBackground.SetSize(rtFlash.GetWidth(), rtFlash.GetHeight())

def LoadNumberSurface(self) -> "VOID":
    m_MinuteNumberGui.Create(ND_CENTER)
    m_MinuteNumberGui.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_0" ))
    m_MinuteNumberGui.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_1" ))
    m_MinuteNumberGui.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_2" ))
    m_MinuteNumberGui.SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_3" ))
    m_MinuteNumberGui.SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_4" ))
    m_MinuteNumberGui.SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_5" ))
    m_MinuteNumberGui.SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_6" ))
    m_MinuteNumberGui.SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_7" ))
    m_MinuteNumberGui.SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_8" ))
    m_MinuteNumberGui.SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfMinuteNumber_9" ))
    m_MinuteNumberGui.SetPosition(34, 8)
    m_MinuteNumberGui.SetNumGap(-5)

    m_SecondNumberGui.Create(ND_CENTER)
    m_SecondNumberGui.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_0" ))
    m_SecondNumberGui.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_1" ))
    m_SecondNumberGui.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_2" ))
    m_SecondNumberGui.SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_3" ))
    m_SecondNumberGui.SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_4" ))
    m_SecondNumberGui.SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_5" ))
    m_SecondNumberGui.SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_6" ))
    m_SecondNumberGui.SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_7" ))
    m_SecondNumberGui.SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_8" ))
    m_SecondNumberGui.SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfSecondNumber_9" ))
    m_SecondNumberGui.SetNumGap(-5)

def OnMove(self, iOldX, iOldY) -> "VOID":
    match m_eDisplayType:
        case COUNTER_DISPLAY_1:
            RelocatePosition_1()
            break
        case COUNTER_DISPLAY_2:
            RelocatePosition_2()
            break
        case _:
            DBO_FAIL("Invalid display type")
            return

    rtScreen = m_pThis.GetScreenRect()

    m_MinuteNumberGui.SetParentPos(rtScreen.left, rtScreen.top)
    m_SecondNumberGui.SetParentPos(rtScreen.left, rtScreen.top)

    if m_eDisplayType == COUNTER_DISPLAY_1:
        m_srfNumberBack.SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnPaintDisplay_1(self) -> "VOID":
    m_srfNumberBack.Render()

    if m_fElapsed >= 60.:
        m_MinuteNumberGui.Render()
    else:
        m_SecondNumberGui.Render()

def OnPaintDisplay_2(self) -> "VOID":
    if not m_bRender:
        return

    if m_fElapsed >= 60.:
        m_MinuteNumberGui.Render()
    else:
        m_SecondNumberGui.Render()

def OnFrameCallback_Display2(self, pcParam, pcParam2) -> "VOID":
    m_bRender = True
