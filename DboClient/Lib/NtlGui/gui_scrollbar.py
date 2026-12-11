# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_scrollbar.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_scrollbar.cpp` (620 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_scrollbar import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_scrollbar_generic import *  # noqa: F403 (it is fine)
from gui_button import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager), m_pImpl(0),m_pBtnInc(0),m_pBtnDec(0)
    m_pImpl = NTL_NEW CScrollBar_Generic(self, 0, 100, 0, False, False)

    #------------------------------------------
    # decrease and increase button을 생성한다.

    m_pBtnInc = NTL_NEW CButton(CRectangle(0,0,0,0),"",self,pSurfaceManager)
    m_pBtnDec = NTL_NEW CButton(CRectangle(0,0,0,0),"",self,pSurfaceManager)

    #----------------------
    # signal call function

    m_SlotSetOption = SigSetOptions().Connect(self, CScrollBar.OnSetOptions)
    m_SlotPaint = SigPaint().Connect(self, CScrollBar.OnPaint)
    m_SlotResize = SigResize().Connect( self,CScrollBar.OnResize)
    m_SlotMove = SigMove().Connect(self,CScrollBar.OnMove)
    m_SlotIncPressed = m_pBtnInc.SigPressed().Connect(self, CScrollBar.OnStartScroll,1)
    m_SlotDecPressed = m_pBtnDec.SigPressed().Connect(self, CScrollBar.OnStartScroll,-1)
    m_SlotIncReleased = m_pBtnInc.SigReleased().Connect(self, CScrollBar.OnStopScroll)
    m_SlotDecReleased = m_pBtnDec.SigReleased().Connect(self, CScrollBar.OnStopScroll)

def __init__(self, rtPos, nMin, nMax, bOrientation, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(rtPos, pParent,pSurfaceManager), m_pImpl(0),m_pBtnInc(0),m_pBtnDec(0)
    m_pImpl = NTL_NEW CScrollBar_Generic(self, nMin, nMax, 0, bOrientation, False)

    #------------------------------------------
    # decrease and increase button을 생성한다.

    m_pBtnInc = NTL_NEW CButton(CRectangle(0,0,0,0),"",self,pSurfaceManager)
    m_pBtnDec = NTL_NEW CButton(CRectangle(0,0,0,0),"",self,pSurfaceManager)

    #----------------------
    # signal call function

    m_SlotSetOption = SigSetOptions().Connect(self, CScrollBar.OnSetOptions)
    m_SlotPaint = SigPaint().Connect(self, CScrollBar.OnPaint)
    m_SlotResize = SigResize().Connect( self,CScrollBar.OnResize)
    m_SlotMove = SigMove().Connect(self,CScrollBar.OnMove)
    m_SlotIncPressed = m_pBtnInc.SigPressed().Connect(self, CScrollBar.OnStartScroll,1)
    m_SlotDecPressed = m_pBtnDec.SigPressed().Connect(self, CScrollBar.OnStartScroll,-1)
    m_SlotIncReleased = m_pBtnInc.SigReleased().Connect(self, CScrollBar.OnStopScroll)
    m_SlotDecReleased = m_pBtnDec.SigReleased().Connect(self, CScrollBar.OnStopScroll)


def __init__(self, ptPos, bOrientation, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(ptPos, pParent,pSurfaceManager), m_pImpl(0),m_pBtnInc(0),m_pBtnDec(0)
    m_pImpl = NTL_NEW CScrollBar_Generic(self, 0, 100, 0, bOrientation, False)

    #------------------------------------------
    # decrease and increase button을 생성한다.

    m_pBtnInc = NTL_NEW CButton(CRectangle(0,0,0,0),"",self,pSurfaceManager)
    m_pBtnDec = NTL_NEW CButton(CRectangle(0,0,0,0),"",self,pSurfaceManager)

    #----------------------
    # signal call function

    m_SlotSetOption = SigSetOptions().Connect(self, CScrollBar.OnSetOptions)
    m_SlotPaint = SigPaint().Connect(self, CScrollBar.OnPaint)
    m_SlotResize = SigResize().Connect( self,CScrollBar.OnResize)
    m_SlotMove = SigMove().Connect(self,CScrollBar.OnMove)
    m_SlotIncPressed = m_pBtnInc.SigPressed().Connect(self, CScrollBar.OnStartScroll,1)
    m_SlotDecPressed = m_pBtnDec.SigPressed().Connect(self, CScrollBar.OnStartScroll,-1)
    m_SlotIncReleased = m_pBtnInc.SigReleased().Connect(self, CScrollBar.OnStopScroll)
    m_SlotDecReleased = m_pBtnDec.SigReleased().Connect(self, CScrollBar.OnStopScroll)

def __del__(self):
    NTL_DELETE( m_pBtnInc )
    NTL_DELETE( m_pBtnDec )

    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:


def IsVertical(self, arg1) -> "bool":
    return m_pImpl.m_bVertical

def IsTracking(self, arg1) -> "bool":
    return m_pImpl.m_bTracking

def GetSliderPosition(self, arg1) -> "CRectangle":
    return m_pImpl.m_rtRectSlider

def GetLayoutPosition(self, arg1) -> "CRectangle":
    if m_pImpl == None:
        return CRectangle(0,0,0,0)

    rect = GetPosition()
    CRectangle rtInc,rtDec
    if m_pBtnDec == None or m_pBtnInc == None:
        return rect

    rtInc = m_pBtnInc.GetPosition()
    rtDec = m_pBtnDec.GetPosition()

    if IsVertical():
        rect.top += rtDec.bottom
        rect.bottom -= rtInc.GetHeight()
    else:
        rect.left += rtDec.right
        rect.right -= rtInc.GetWidth()

    return rect


def GetMinValue(self, arg1) -> "int":
    return m_pImpl.m_nMinValue

def GetMaxValue(self, arg1) -> "int":
    return m_pImpl.m_nMaxValue

def GetValue(self, arg1) -> "int":
    return m_pImpl.m_nCurValue

def GetRange(self, arg1) -> "int":
    return m_pImpl.GetRange()

def IsDraggingSlider(self, arg1) -> "bool":
    return m_pImpl.m_bDragging

def GetSliderRect(self, arg1) -> "CRectangle":
    return m_pImpl.m_rtRectSlider

def IsFixedLengthSlider(self, arg1) -> "bool":
    return m_pImpl.m_bFixedLength

def GetMinSliderLength(self, arg1) -> "int":
    return m_pImpl.m_nMinSliderLength

#: Returns increase button pointer
def GetIncreaseButton(self, arg1) -> "CButton":
    return m_pBtnInc

#: Returns decrease button pointer
def GetDecreaseButton(self, arg1) -> "CButton":
    return m_pBtnDec

#: Returns slider surface
def GetSurfaceSlider(self, arg1) -> "list":
    return &m_pImpl.m_stlSliderSurface

#: Returns layout surface
def GetSurfaceLayout(self, arg1) -> "list":
    return &m_pImpl.m_stlLayoutSurface

#///////////////////////////////////////////////////////////////////////////
# Operations:

def SetVertical(self, bEnable) -> "VOID":
    m_pImpl.SetVertical(bEnable)

def SetTracking(self, bEnable) -> "VOID":
    m_pImpl.m_bTracking = bEnable

def SetRange(self, nMinValue, nMaxValue) -> "VOID":
    m_pImpl.SetRange(nMinValue, nMaxValue)

def SetMinValue(self, nValue) -> "VOID":
    m_pImpl.SetMinValue(nValue)

def SetMaxValue(self, nValue) -> "VOID":
    m_pImpl.SetMaxValue(nValue)

def SetValue(self, nValue, bDoCallBack=True */) -> "VOID":
    m_pImpl.SetValue(nValue, False, bDoCallBack)

    rtSlider = CalculateSliderPaint()

    the: "list.iterator" = None
    stlPSurface = GetSurfaceSlider()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        (*the).m_SnapShot.rtRect = rtSlider

def Increase(self, nStep) -> "VOID":
    m_pImpl.SetValue(m_pImpl.m_nCurValue + nStep)

def Decrease(self, nStep) -> "VOID":
    m_pImpl.SetValue(m_pImpl.m_nCurValue - nStep)

def SetFixedLengthMode(self, bEnable) -> "VOID":
    m_pImpl.m_bFixedLength = bEnable

def SetSliderSize(self, nWidth, nHeight) -> "VOID":
    m_pImpl.SetSliderSize(nWidth,nHeight)

def SetButtonSize(self, nWidth, nHeight) -> "VOID":
    m_pImpl.m_nButtonWidth = nWidth
    m_pImpl.m_nButtonHeight = nHeight

    ResizeButton()
    ResizeSurfaceLayout()
    ResizeSurfaceSlider()

def SetSliderLength(self, nLength) -> "VOID":
    m_pImpl.m_nFixedSliderLength = nLength

def SetMinSliderLength(self, nLength) -> "VOID":
    m_pImpl.m_nMinSliderLength = nLength

#///////////////////////////////////////////////////////////////
# slider surface를 추가한다.
#///////////////////////////////////////////////////////////////

def AddSurfaceSlider(self, surface) -> "VOID":
    rtSlider = CalculateSliderPaint()

    surface.m_SnapShot.rtRect = rtSlider

    m_pImpl.m_stlSliderSurface.push_back(surface)



#///////////////////////////////////////////////////////////////
# layout surface를 추가한다.
#///////////////////////////////////////////////////////////////

def AddSurfaceLayout(self, surface) -> "VOID":
    rect = GetScreenRect()
    rtInc = m_pBtnInc.GetScreenRect()
    rtDec = m_pBtnDec.GetScreenRect()

    if not IsVertical():
        surface.m_SnapShot.rtRect.left = rtDec.right
        surface.m_SnapShot.rtRect.top = rect.top
        surface.m_SnapShot.rtRect.right = rtInc.left
        surface.m_SnapShot.rtRect.bottom = rect.bottom
    else:
        surface.m_SnapShot.rtRect.left = rect.left
        surface.m_SnapShot.rtRect.top = rtDec.bottom
        surface.m_SnapShot.rtRect.right = rect.right
        surface.m_SnapShot.rtRect.bottom = rtInc.top

    m_pImpl.m_stlLayoutSurface.push_back(surface)



def ResizeSurfaceSlider(self, arg1) -> "VOID":
    rtSlider = CalculateSliderPaint()

    pSurface: "CSurface" = None
    the: "list.iterator" = None

    for the in range(m_pImpl.m_stlSliderSurface.begin(), m_pImpl.m_stlSliderSurface.end()):
        pSurface = &(*the)

        pSurface.m_SnapShot.rtRect.left = pSurface.m_Original.rtRect.left + rtSlider.left
        pSurface.m_SnapShot.rtRect.top = pSurface.m_Original.rtRect.top + rtSlider.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_Original.rtRect.left + rtSlider.right
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_Original.rtRect.top + rtSlider.bottom

def ResizeSurfaceLayout(self, arg1) -> "VOID":
    rect = GetScreenRect()
    rtInc = m_pBtnInc.GetScreenRect()
    rtDec = m_pBtnDec.GetScreenRect()

    pSurface: "CSurface" = None
    the: "list.iterator" = None

    for the in range(m_pImpl.m_stlLayoutSurface.begin(), m_pImpl.m_stlLayoutSurface.end()):
        pSurface = &(*the)

        if not IsVertical():
            pSurface.m_SnapShot.rtRect.left = pSurface.m_Original.rtRect.left + rtDec.right
            pSurface.m_SnapShot.rtRect.top = pSurface.m_Original.rtRect.top + rect.top
            pSurface.m_SnapShot.rtRect.right = pSurface.m_Original.rtRect.left + rtInc.left
            pSurface.m_SnapShot.rtRect.bottom = pSurface.m_Original.rtRect.top + rect.bottom
        else:
            pSurface.m_SnapShot.rtRect.left = pSurface.m_Original.rtRect.left + rect.left
            pSurface.m_SnapShot.rtRect.top = pSurface.m_Original.rtRect.top + rtDec.bottom
            pSurface.m_SnapShot.rtRect.right = pSurface.m_Original.rtRect.left + rect.right
            pSurface.m_SnapShot.rtRect.bottom = pSurface.m_Original.rtRect.top + rtInc.top

def ResizeButton(self, arg1) -> "VOID":
    rtScrollBar = GetPosition()
    rect: "CRectangle" = None
    nButtonWidth = m_pImpl.m_nButtonWidth
    nButtonHeight = m_pImpl.m_nButtonHeight

    if m_pImpl.m_bVertical:
        if nButtonWidth > rtScrollBar.GetWidth():
            nButtonWidth = rtScrollBar.GetWidth()

        rect.left = ( rtScrollBar.GetWidth() - nButtonWidth ) / 2
        rect.top = rtScrollBar.GetHeight() - nButtonHeight
        rect.right = rect.left + nButtonWidth
        rect.bottom = rect.top + nButtonHeight

        m_pBtnInc.SetPosition( rect )

        rect.top = 0
        rect.bottom = nButtonHeight

        m_pBtnDec.SetPosition( rect )
    else:
        if nButtonHeight > rtScrollBar.GetHeight():
            nButtonHeight = rtScrollBar.GetHeight()

        rect.left = rtScrollBar.GetWidth() - nButtonWidth
        rect.top = ( rtScrollBar.GetHeight() - nButtonHeight ) / 2
        rect.right = rect.left + nButtonWidth
        rect.bottom = rect.top + nButtonHeight

        m_pBtnInc.SetPosition( rect )

        rect.left = 0
        rect.right = nButtonWidth

        m_pBtnDec.SetPosition ( rect )

#///////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////
# Signals:

def SigValueChanged(self, arg1) -> "CSignal_v1<int>":
    return m_pImpl.m_SigValueChanged

def SigSliderPressed(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SlgSliderPressed

def SigSliderMoved(self, arg1) -> "CSignal_v1<int>":
    return m_pImpl.m_SigSliderMoved

def SigSliderReleased(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigSliderReleased

def OnSetOptions(self, options) -> "VOID":
    # Button size
    ResizeButton()

    if options.Exists("surface_file"):
        file = options.GetValue("surface_file")
        pSurfaceManager = GetSurfaceManager()
        if pSurfaceManager:
            int i,nCount
            if options.Exists("decrease_surface_up"):
                nCount = options.Count("decrease_surface_up")
                for i in range(0, nCount):
                    m_pBtnDec.AddSurfaceUp(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_up",i)))
            if options.Exists("decrease_surface_down"):
                nCount = options.Count("decrease_surface_down")
                for i in range(0, nCount):
                    m_pBtnDec.AddSurfaceDown(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_down",i)))
            if options.Exists("decrease_surface_focus"):
                nCount = options.Count("decrease_surface_focus")
                for i in range(0, nCount):
                    m_pBtnDec.AddSurfaceFocus(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_focus",i)))
            if options.Exists("decrease_surface_disable"):
                nCount = options.Count("decrease_surface_disable")
                for i in range(0, nCount):
                    m_pBtnDec.AddSurfaceDisabled(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_disable",i)))
            if options.Exists("increase_surface_up"):
                nCount = options.Count("increase_surface_up")
                for i in range(0, nCount):
                    m_pBtnInc.AddSurfaceUp(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_up",i)))
            if options.Exists("increase_surface_down"):
                nCount = options.Count("increase_surface_down")
                for i in range(0, nCount):
                    m_pBtnInc.AddSurfaceDown(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_down",i)))
            if options.Exists("increase_surface_focus"):
                nCount = options.Count("increase_surface_focus")
                for i in range(0, nCount):
                    m_pBtnInc.AddSurfaceFocus(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_focus",i)))
            if options.Exists("increase_surface_disable"):
                nCount = options.Count("increase_surface_disable")
                for i in range(0, nCount):
                    m_pBtnInc.AddSurfaceDisabled(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_disable",i)))
            if options.Exists("layout_surface"):
                nCount = options.Count("layout_surface")
                for i in range(0, nCount):
                    AddSurfaceLayout(pSurfaceManager.GetSurface(file,options.GetValue("layout_surface",i)))
            if options.Exists("slider_surface"):
                nCount = options.Count("slider_surface")
                for i in range(0, nCount):
                    AddSurfaceSlider(pSurfaceManager.GetSurface(file,options.GetValue("slider_surface",i)))

def CalculateSliderPaint(self, arg1) -> "CRectangle":
    rtScreen = GetScreenRect()
    rect: "CRectangle" = None
    rect.left = rtScreen.left + m_pImpl.m_rtRectSlider.left
    rect.top = rtScreen.top + m_pImpl.m_rtRectSlider.top
    rect.right = rect.left + m_pImpl.m_rtRectSlider.GetWidth()
    rect.bottom = rect.top + m_pImpl.m_rtRectSlider.GetHeight()

    CRectangle rtInc,rtDec
    rtInc = m_pBtnInc.GetPosition()
    rtDec = m_pBtnDec.GetPosition()

    if IsVertical():
        rect.top += rtDec.GetHeight()
        rect.bottom = rect.top+m_pImpl.m_rtRectSlider.GetHeight()
    else:
        rect.left += rtDec.GetWidth()
        rect.right = rect.left+m_pImpl.m_rtRectSlider.GetWidth()

    return rect


def OnPaint(self, arg1) -> "VOID":
    pClippingRect = None
    if IsClipped():
        pClippingRect = GetClippingRect()

    surface: "CSurface" = None
    the: "list.iterator" = None
    stlPSurface: "list" = None

    stlPSurface = GetSurfaceLayout()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        g_GuiRenderer.RenderQueue(&(*the).m_SnapShot, (*the).m_pTexture, GetRenderTop(), (*the).m_fAngle, pClippingRect )

    stlPSurface = GetSurfaceSlider()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        surface = *the
        g_GuiRenderer.RenderQueue(&(*the).m_SnapShot, (*the).m_pTexture, GetRenderTop(), (*the).m_fAngle, pClippingRect )

#///////////////////////////////////////////////////////////////////////////////////
#: thumb track or slider bar를 잡고 이동했을 경우 호출되는 function

def SliderMovePaint(self, arg1) -> "VOID":
    rtSlider = CalculateSliderPaint()

    the: "list.iterator" = None
    stlPSurface = GetSurfaceSlider()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        (*the).m_SnapShot.rtRect = rtSlider


def OnStartScroll(self, pComponent, nDelta) -> "VOID":
    m_nScrollDelta = nDelta
    SetValue(GetValue() + m_nScrollDelta)


def OnStopScroll(self, pComponent) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnResize(self, nOldWidth, nOldHeight) -> "VOID":
    ResizeButton()
    ResizeSurfaceLayout()


def OnMove(self, nX, nY) -> "VOID":
    ResizeSurfaceSlider()
    ResizeSurfaceLayout()

END_GUI
