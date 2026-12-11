# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_sliderbar.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_sliderbar.cpp` (482 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_sliderbar import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_sliderbar_generic import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager), m_pImpl(0)

    m_pImpl = NTL_NEW CSliderBar_Generic(self, 0, 100, 0, False, False)

    #----------------------
    # signal call function

    m_SlotSetOption = SigSetOptions().Connect( self, CSliderBar.OnSetOptions)

    m_SlotPaint = SigPaint().Connect( self, CSliderBar.OnPaint)

    m_SlotResize = SigResize().Connect( self,CSliderBar.OnResize)

    m_SlotMove = SigMove().Connect( self,CSliderBar.OnMove)


def __init__(self, rtPos, nMin, nMax, bOrientation, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(rtPos, pParent,pSurfaceManager), m_pImpl(0)
    m_pImpl = NTL_NEW CSliderBar_Generic(self, nMin, nMax, 0, bOrientation, False)

    #----------------------
    # signal call function

    m_SlotSetOption = SigSetOptions().Connect( self, CSliderBar.OnSetOptions)

    m_SlotPaint = SigPaint().Connect( self, CSliderBar.OnPaint)

    m_SlotResize = SigResize().Connect( self,CSliderBar.OnResize)

    m_SlotMove = SigMove().Connect( self,CSliderBar.OnMove)

def __init__(self, ptPos, bOrientation, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(ptPos, pParent,pSurfaceManager), m_pImpl(0)
    m_pImpl = NTL_NEW CSliderBar_Generic(self, 0, 100, 0, bOrientation, False)

    #----------------------
    # signal call function

    m_SlotSetOption = SigSetOptions().Connect( self, CSliderBar.OnSetOptions)

    m_SlotPaint = SigPaint().Connect( self, CSliderBar.OnPaint)

    m_SlotResize = SigResize().Connect( self,CSliderBar.OnResize)

    m_SlotMove = SigMove().Connect( self,CSliderBar.OnMove)

def __del__(self):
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

    return GetPosition()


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

#: Returns slider surface
def GetSurfaceSlider(self, arg1) -> "list":
    return &m_pImpl.m_stlSliderSurface

#: Returns layout surface
def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_stlSurface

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

def SetValue(self, nValue) -> "VOID":
    m_pImpl.SetValue(nValue)

    rtSlider = CalculateSliderPaint()

    the: "list.iterator" = None
    stlPSurface = GetSurfaceSlider()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        (*the).m_SnapShot.rtRect = rtSlider

def Increase(self, nStep) -> "VOID":
    m_pImpl.SetValue(m_pImpl.m_nCurValue + nStep)

    rtSlider = CalculateSliderPaint()

    the: "list.iterator" = None
    stlPSurface = GetSurfaceSlider()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        (*the).m_SnapShot.rtRect = rtSlider

def Decrease(self, nStep) -> "VOID":
    m_pImpl.SetValue(m_pImpl.m_nCurValue - nStep)

    rtSlider = CalculateSliderPaint()

    the: "list.iterator" = None
    stlPSurface = GetSurfaceSlider()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        (*the).m_SnapShot.rtRect = rtSlider

def SetFixedLengthMode(self, bEnable) -> "VOID":
    m_pImpl.m_bFixedLength = bEnable

def SetSliderSize(self, nWidth, nHeight) -> "VOID":
    m_pImpl.SetSliderSize(nWidth,nHeight)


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

def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect

    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurface.push_back(surface)



def ResizeSurfaceSlider(self, arg1) -> "VOID":
    rtSlider = CalculateSliderPaint()

    pSurface: "CSurface" = None
    the: "list.iterator" = None

    for the in range(m_pImpl.m_stlSliderSurface.begin(), m_pImpl.m_stlSliderSurface.end()):
        pSurface = &(*the)
        pSurface.m_SnapShot.rtRect = rtSlider

def ResizeSurface(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    the: "list.iterator" = None

    for the in range(m_pImpl.m_stlSurface.begin(), m_pImpl.m_stlSurface.end()):
        pSurface = &(*the)

        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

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

    #-------------------------------------------------------------------
    # scrollbar position

    nX = 0,nY=0,nWidth=0,nHeight=0

    if options.Exists("x"):
        nX = options.GetValueAsInt("x")
    if options.Exists("y"):
        nY = options.GetValueAsInt("y")
    if options.Exists("width"):
        nWidth = options.GetValueAsInt("width")
    if options.Exists("height"):
        nHeight = options.GetValueAsInt("height")

    SetPosition(CRectangle(nX,nY,nX+nWidth,nY+nHeight))

    #-------------------------------------------------------------------
    # surface position

    if options.Exists("surface_file"):
        file = options.GetValue("surface_file")
        pSurfaceManager = GetSurfaceManager()
        if pSurfaceManager:
            int i,nCount

            if options.Exists("surface"):
                nCount = options.Count("surface")
                for i in range(0, nCount):
                    AddSurface(pSurfaceManager.GetSurface(file,options.GetValue("surface",i)))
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

    return rect


def OnPaint(self, arg1) -> "VOID":
    surface: "CSurface" = None
    the: "list.iterator" = None
    stlPSurface: "list" = None

    stlPSurface = GetSurface()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pass  # TODO(snake): port the rest of this
        #				g_Renderer.RenderPlane((*the).m_hTexture ,&((*the).m_SnapShot),GetRenderTop());

    stlPSurface = GetSurfaceSlider()
    for the in range(stlPSurface.begin(), stlPSurface.end()):
        surface = *the
        #				g_Renderer.RenderPlane((*the).m_hTexture ,&((*the).m_SnapShot),GetRenderTop());

#///////////////////////////////////////////////////////////////////////////////////
#: thumb track or slider bar를 잡고 이동했을 경우 호출되는 function

def SliderMovePaint(self, arg1) -> "VOID":
    rtSlider = CalculateSliderPaint()

    the: "list.iterator" = None
    stlPSurface = GetSurfaceSlider()

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        (*the).m_SnapShot.rtRect = rtSlider


def OnResize(self, nOldWidth, nOldHeight) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnMove(self, nX, nY) -> "VOID":
    ResizeSurface()
    ResizeSurfaceSlider()

END_GUI
