# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_sliderbar_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_sliderbar_generic.cpp` (494 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_sliderbar_generic import *  # noqa: F403 (it is fine)
from gui_sliderbar import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# Construction:

START_GUI

def __init__(self, pSelf, nMin, nMax, nValue, bOrientation, bTracking):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_bTracking(bTracking),
m_bFixedLength(False),
m_bDragging(False),
m_pSliderBar(pSelf),
m_nCaptureLaseOffset(0),
#	m_TimerScroll(250),
m_bInitialized(False)
    m_bVertical = not bOrientation
    SetMinValue(nMin)
    SetMaxValue(nMax)
    SetValue(nValue)

    #----------------------------------------------------------------------
    # slider bar size 계산
    if m_bVertical:
        SetSliderSize(m_pSliderBar.GetWidth(),m_pSliderBar.GetWidth())
    else:
        SetSliderSize(m_pSliderBar.GetHeight(),m_pSliderBar.GetHeight())

    #----------------------------------------------------------------------
    # signal callback function

    m_SlotSetOptions = m_pSliderBar.SigSetOptions().Connect( self, CSliderBar_Generic.OnSetOptions)

    #	m_SlotTimer = m_TimerScroll.SigTimer().Connect(
    #		this, &CSliderBar_Generic::OnTimerScroll);

    m_SlotMouseMove = m_pSliderBar.SigMouseMove().Connect( self, CSliderBar_Generic.OnMouseMove)

    m_SlotMouseDown = m_pSliderBar.SigMouseDown().Connect( self, CSliderBar_Generic.OnMouseDown)
    m_SlotMouseUp = m_pSliderBar.SigMouseUp().Connect( self, CSliderBar_Generic.OnMouseUp)
    m_SlotChildAdd = m_pSliderBar.SigChildAdd().Connect( self, CSliderBar_Generic.OnChildAdd)
    m_SlotChildRemove = m_pSliderBar.SigChildRemove().Connect( self, CSliderBar_Generic.OnChildRemove)
    m_SlotResize = m_pSliderBar.SigResize().Connect( self, CSliderBar_Generic.OnResize)

    m_bInitialized = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


#///////////////////////////////////////////////////////////////////////////
# Attributes:

def GetRange(self, arg1) -> "int":
    return m_nMaxValue - m_nMinValue + 1

#///////////////////////////////////////////////////////////////////////////
# Operations:

def SetSliderPosition(self, rect) -> "VOID":
    m_rtRectSlider = rect

def SetSliderSize(self, nWidth, nHeight) -> "VOID":
    rect = m_pSliderBar.GetPosition()
    nSliderWidth = nWidth,nSliderHeight=nHeight

    if m_bVertical:
        if nSliderWidth > rect.GetWidth():
            nSliderWidth = rect.GetWidth()

        m_rtRectSlider.left = (rect.GetWidth()-nSliderWidth)/2
        m_rtRectSlider.right = m_rtRectSlider.left+nSliderWidth
        m_rtRectSlider.top = 0
        m_rtRectSlider.bottom = nSliderHeight
    else:
        if nSliderHeight > rect.GetHeight():
            nSliderHeight = rect.GetHeight()

        m_rtRectSlider.left = 0
        m_rtRectSlider.right = nSliderWidth
        m_rtRectSlider.top = (rect.GetHeight()-nSliderHeight)/2
        m_rtRectSlider.bottom = m_rtRectSlider.top+nSliderHeight

    CalculateSlider()


def SetVertical(self, bEnable) -> "VOID":
    pass  # TODO(snake): port the rest of this
    # throw CL_Error("CL_ScrollBar_Generic::set_vertical() is not implemented");

def SetRange(self, nNewMinValue, nNewMaxValue) -> "VOID":
    m_nMinValue = nNewMinValue
    m_nMaxValue = nNewMaxValue

    if m_nMaxValue < m_nMinValue:
        m_nMaxValue = m_nMinValue

    if m_nCurValue < m_nMinValue:
        m_nCurValue = m_nMinValue
    if m_nCurValue > m_nMaxValue:
        m_nCurValue = m_nMaxValue

    CalculateSlider()

def SetMinValue(self, nValue) -> "VOID":
    m_nMinValue = nValue
    if m_nMaxValue < m_nMinValue:
        m_nMaxValue = m_nMinValue

    if m_nCurValue < m_nMinValue:
        m_nCurValue = m_nMinValue

    CalculateSlider()

def SetMaxValue(self, nValue) -> "VOID":
    m_nMaxValue = nValue
    if m_nMaxValue < m_nMinValue:
        m_nMaxValue = m_nMinValue

    if m_nCurValue > m_nMaxValue:
        m_nCurValue = m_nMaxValue

    CalculateSlider()

def SetValue(self, nValue, bUsingSlider) -> "VOID":
    if nValue < m_nMinValue:
        nValue = m_nMinValue
    if nValue >= m_nMaxValue:
        nValue = m_nMaxValue

    if m_nCurValue != nValue:
        m_nCurValue = nValue

        if bUsingSlider:
            m_SigSliderMoved(m_nCurValue)

        if (bUsingSlider and m_bTracking) or bUsingSlider == False:
            m_SigValueChanged(m_nCurValue)

    CalculateSlider()

#///////////////////////////////////////////////////////////////////////////
# Callbacks:

def OnSetOptions(self, options) -> "VOID":
    if options.Exists("orientation"):
        str = options.GetValue("orientation")
        if str == "horizontal" or str == "1":
            m_bVertical = False
        elif str == "vertical" or str == "0":
            m_bVertical = True
        else:
            assert(0 and "scroll bar orientation value error")
    else:
        m_bVertical = False

    #-------------------------------------------------------------------

    if options.Exists("min"):
        SetMinValue(options.GetValueAsInt("min"))
    else:
        SetMinValue(0)

    if options.Exists("max"):
        SetMaxValue(options.GetValueAsInt("max"))
    else:
        SetMaxValue(m_nMinValue)

    if options.Exists("value"):
        SetValue(options.GetValueAsInt("value"))
    else:
        SetValue(m_nMinValue)

    #-------------------------------------------------------------------

    rect = m_pSliderBar.GetPosition()
    nSliderWidth = 0,nSliderHeight=0

    if options.Exists("slider_width"):
        nSliderWidth = options.GetValueAsInt("slider_width")
    if options.Exists("slider_height"):
        nSliderHeight = options.GetValueAsInt("slider_height")

    SetSliderSize(nSliderWidth,nSliderHeight)

def OnChildAdd(self, pChild) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnChildRemove(self, pChild) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnResize(self, nOldWidth, nOldHeight) -> "VOID":
    CalculateSlider()

def OnMouseDown(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    #	if(key.id == CL_MOUSE_WHEELUP)
    #	{
    #		set_value(cur_value - 5);
    #		return;
    #	}

    #	if(key.id == CL_MOUSE_WHEELDOWN)
    #	{
    #		set_value(cur_value + 5);
    #		return;
    #	}

    # Mouse input

    if m_bDragging == False:
        rtPosition = m_pSliderBar.GetPosition()
        rtLayout = m_pSliderBar.GetLayoutPosition()
        rect: "CRectangle" = None
        rect.left = rtLayout.left-rtPosition.left+m_rtRectSlider.left
        rect.top = rtLayout.top-rtPosition.top+m_rtRectSlider.top,
        rect.right = rect.left+m_rtRectSlider.GetWidth()
        rect.bottom = rect.top+m_rtRectSlider.GetHeight()

        if rect.PtInRect(key.m_fX,key.m_fY):
            m_bDragging = True
            m_pSliderBar.CaptureMouse()
            if m_bVertical:
                m_nCaptureLaseOffset = key.m_fY - m_rtRectSlider.top
            else:
                m_nCaptureLaseOffset = key.m_fX - m_rtRectSlider.left
            m_SlgSliderPressed()
        else:
            rect.left = rtLayout.left-rtPosition.left
            rect.top = rtLayout.top-rtPosition.top
            rect.right = rect.left+rtLayout.GetWidth()
            rect.bottom = rect.top+rtLayout.GetHeight()
            if rect.PtInRect(key.m_fX,key.m_fY):
                nThumbDiv = (3*m_nMaxValue/10)
                if nThumbDiv == 0:
                    nThumbDiv = 3
                nValue = m_nCurValue
                nThumb: "int" = None
                if m_nMaxValue>3:
                    nThumb = m_nMaxValue/nThumbDiv
                else:
                    nThumb = m_nMaxValue

                rtTemp: "CRectangle" = None
                if m_bVertical:
                    rtTemp = rect
                    rtTemp.bottom = m_rtRectSlider.top+rtPosition.GetWidth()
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue -= nThumb
                        SetValue(nValue, False)
                        m_pSliderBar.SliderMovePaint()
                        return

                    rtTemp = rect
                    rtTemp.top = m_rtRectSlider.bottom+rtPosition.GetWidth()
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue += nThumb
                        SetValue(nValue, False)
                        m_pSliderBar.SliderMovePaint()
                else:
                    rtTemp = rect
                    rtTemp.right = m_rtRectSlider.left
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue -= nThumb
                        SetValue(nValue, False)
                        m_pSliderBar.SliderMovePaint()
                        return

                    rtTemp = rect
                    rtTemp.left = m_rtRectSlider.right
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue += nThumb
                        SetValue(nValue, False)
                        m_pSliderBar.SliderMovePaint()


def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    if m_bDragging:
        m_pSliderBar.ReleaseMouse()
        m_bDragging = False

        SetValue(m_nCurValue)

        if m_bTracking == False:
            m_SigValueChanged(m_nCurValue)
        m_SigSliderReleased()

def OnMouseMove(self, nKey, nX, nY) -> "VOID":
    if m_bDragging == False:
        return

    if m_bVertical:
        rtLayout = m_pSliderBar.GetLayoutPosition()
        rtPosition = m_pSliderBar.GetPosition()
        rtTemp: "CRectangle" = None
        rtTemp.left = 0
        rtTemp.top = nY-(rtLayout.top-rtPosition.top)-m_nCaptureLaseOffset
        rtTemp.right = rtTemp.left+m_rtRectSlider.GetWidth()
        rtTemp.bottom = rtTemp.top+m_rtRectSlider.GetHeight()

        nCurValue = CalculateSliderPosition(rtTemp)

        if m_nCurValue != nCurValue:
            SetValue(nCurValue, True)
            m_pSliderBar.SliderMovePaint()
    else:
        rtLayout = m_pSliderBar.GetLayoutPosition()
        rtPosition = m_pSliderBar.GetPosition()
        rtTemp: "CRectangle" = None
        rtTemp.left = nX-(rtLayout.left-rtPosition.left)-m_nCaptureLaseOffset
        rtTemp.top = 0,
        rtTemp.right = rtTemp.left+m_rtRectSlider.GetWidth()
        rtTemp.bottom = rtTemp.top+m_rtRectSlider.GetHeight()

        nCurValue = CalculateSliderPosition(rtTemp)

        if m_nCurValue != nCurValue:
            SetValue(nCurValue, True)
            m_pSliderBar.SliderMovePaint()

def OnTimerScroll(self, arg1) -> "VOID":
    SetValue(m_nCurValue + m_nScrollDelta)

#///////////////////////////////////////////////////////////////////////////
# Implementation:

def CalculateSlider(self, arg1) -> "VOID":
    if m_bInitialized == False:
        return
    if m_pSliderBar == None:
        return

    nLength: "int" = None

    if m_bFixedLength:
        assert(0 and "fixed-length sliders not implemented")
    else:
        rtLayout = m_pSliderBar.GetLayoutPosition()
        if m_bVertical:
            nLength = ((rtLayout.GetHeight()-m_rtRectSlider.GetHeight())*(m_nCurValue/m_nMaxValue))
        else:
            nLength = ((rtLayout.GetWidth()-m_rtRectSlider.GetWidth())*(m_nCurValue/m_nMaxValue))

    rtRectSlider = m_rtRectSlider

    if m_bVertical:
        rtRectSlider.top = nLength
        rtRectSlider.bottom = nLength + m_rtRectSlider.GetHeight()
    else:
        rtRectSlider.left = nLength
        rtRectSlider.right = nLength + m_rtRectSlider.GetWidth()

    m_rtRectSlider = rtRectSlider

def CalculateSliderPosition(self, rect) -> "int":
    if m_bInitialized == False:
        return 0
    if m_pSliderBar == None:
        return 0

    fLength: "float" = None

    if m_bFixedLength:
        assert(0 and "fixed-length sliders not implemented")
    else:
        rtLayout = m_pSliderBar.GetLayoutPosition()

        if m_bVertical:
            fLength = (rtLayout.GetHeight()-m_rtRectSlider.GetHeight())/m_nMaxValue
            fLength = rect.top/fLength
        else:
            fLength = (rtLayout.GetWidth()-m_rtRectSlider.GetWidth())/m_nMaxValue
            fLength = rect.left/fLength

    return fLength

END_GUI
