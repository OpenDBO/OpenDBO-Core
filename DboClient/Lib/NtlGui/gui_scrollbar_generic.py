# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_scrollbar_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_scrollbar_generic.cpp` (541 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_scrollbar_generic import *  # noqa: F403 (it is fine)
from gui_scrollbar import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_button import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# Construction:

START_GUI

def __init__(self, pSelf, nMin, nMax, nValue, bOrientation, bTracking):
    super().__init__()  # was a C++ initializer list: m_bTracking(bTracking),m_bFixedLength(true),m_bDragging(false),m_pScrollbar(pSelf),m_nCaptureLaseOffset(0),m_bInitialized(false),
    m_nButtonWidth( 0 ), m_nButtonHeight( 0 )
#	m_TimerScroll(250),
if True:  # scoped block (python does not have those, so here is an if)
    m_bVertical = not bOrientation
    SetMinValue(nMin)
    SetMaxValue(nMax)
    SetValue(nValue)

    #----------------------------------------------------------------------
    # signal callback function

    m_SlotSetOptions = m_pScrollbar.SigSetOptions().Connect(self, CScrollBar_Generic.OnSetOptions)
    m_SlotMouseMove = m_pScrollbar.SigMouseMove().Connect(self, CScrollBar_Generic.OnMouseMove)
    m_SlotMouseDown = m_pScrollbar.SigMouseDown().Connect(self, CScrollBar_Generic.OnMouseDown)
    m_SlotMouseUp = m_pScrollbar.SigMouseUp().Connect(self, CScrollBar_Generic.OnMouseUp)
    m_SlotChildAdd = m_pScrollbar.SigChildAdd().Connect(self, CScrollBar_Generic.OnChildAdd)
    m_SlotChildRemove = m_pScrollbar.SigChildRemove().Connect(self, CScrollBar_Generic.OnChildRemove)
    m_SlotResize = m_pScrollbar.SigResize().Connect(self, CScrollBar_Generic.OnResize)
    #m_SlotTimer = m_TimerScroll.SigTimer().Connect(this, &CScrollBar_Generic::OnTimerScroll);
    m_SlotAlpha = m_pScrollbar.SigSetAlpha().Connect(self, CScrollBar_Generic.OnSetAlpha)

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
    rect = m_pScrollbar.GetPosition()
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

def SetValue(self, nValue, bUsingSlider=False */, bDoCallBack=True */) -> "VOID":
    if nValue < m_nMinValue:
        nValue = m_nMinValue
    if nValue >= m_nMaxValue:
        nValue = m_nMaxValue

    if m_nCurValue != nValue:
        m_nCurValue = nValue

        if bDoCallBack:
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

    #-------------------------------------------------------------------

    if options.Exists("min"):
        SetMinValue(options.GetValueAsInt("min"))
    else:
        SetMinValue(0)

    if options.Exists("max"):
        SetMaxValue(options.GetValueAsInt("max"))
    else:
        SetMaxValue(100)

    if options.Exists("value"):
        SetValue(options.GetValueAsInt("value"))
    else:
        SetValue(m_nMinValue)

    #-------------------------------------------------------------------

    rect = m_pScrollbar.GetPosition()
    nWidth: "int" = None
    nHeight: "int" = None

    if options.Exists("slider_width"):
        nWidth = options.GetValueAsInt("slider_width")
    elif m_bVertical:
        nWidth = rect.GetWidth()
    else:
        nWidth = rect.GetHeight()

    if options.Exists("slider_height"):
        nHeight = options.GetValueAsInt("slider_height")
    elif not m_bVertical:
        nHeight = rect.GetHeight()
    else:
        nHeight = rect.GetWidth()

    SetSliderSize(nWidth,nHeight)

    if options.Exists("button_width"):
        m_nButtonWidth = options.GetValueAsInt("button_width")
    elif m_bVertical:
        m_nButtonWidth = rect.GetWidth()
    else:
        m_nButtonWidth = rect.GetHeight()

    if options.Exists("button_height"):
        m_nButtonHeight = options.GetValueAsInt("button_height")
    elif not m_bVertical:
        m_nButtonHeight = rect.GetHeight()
    else:
        m_nButtonHeight = rect.GetWidth()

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
        rtPosition = m_pScrollbar.GetPosition()
        rtLayout = m_pScrollbar.GetLayoutPosition()
        rect: "CRectangle" = None
        rect.left = rtLayout.left-rtPosition.left+m_rtRectSlider.left
        rect.top = rtLayout.top-rtPosition.top+m_rtRectSlider.top,
        rect.right = rect.left+m_rtRectSlider.GetWidth()
        rect.bottom = rect.top+m_rtRectSlider.GetHeight()

        if rect.PtInRect(key.m_fX,key.m_fY):
            m_bDragging = True
            m_pScrollbar.CaptureMouse()
            if m_bVertical:
                m_nCaptureLaseOffset = key.m_fY - (m_rtRectSlider.top+rtPosition.GetWidth())
            else:
                m_nCaptureLaseOffset = key.m_fX - (m_rtRectSlider.left+rtPosition.GetHeight())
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
                    # MAX 값이 3 이하일 경우 슬라이더 값을 1 씩 움직여준다.
                    # by Kell
                    # nThumb = m_nMaxValue;
                    nThumb = 1

                rtTemp: "CRectangle" = None
                if m_bVertical:
                    rtTemp = rect
                    rtTemp.bottom = m_rtRectSlider.top+rtPosition.GetWidth()
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue -= nThumb
                        SetValue(nValue, False)
                        m_pScrollbar.SliderMovePaint()
                        return

                    rtTemp = rect
                    rtTemp.top = m_rtRectSlider.bottom+rtPosition.GetWidth()
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue += nThumb
                        SetValue(nValue, False)
                        m_pScrollbar.SliderMovePaint()
                else:
                    rtTemp = rect
                    rtTemp.right = m_rtRectSlider.left+rtPosition.GetHeight()
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue -= nThumb
                        SetValue(nValue, False)
                        m_pScrollbar.SliderMovePaint()
                        return

                    rtTemp = rect
                    rtTemp.left = m_rtRectSlider.right+rtPosition.GetHeight()
                    if rtTemp.PtInRect(key.m_fX,key.m_fY):
                        nValue += nThumb
                        SetValue(nValue, False)
                        m_pScrollbar.SliderMovePaint()


def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    if m_bDragging:
        m_pScrollbar.ReleaseMouse()
        m_bDragging = False

        SetValue(m_nCurValue)

        if m_bTracking == False:
            m_SigValueChanged(m_nCurValue)

        m_SigSliderReleased()

def OnMouseMove(self, nKey, nX, nY) -> "VOID":
    if m_bDragging == False:
        return

    if m_bVertical:
        rtLayout = m_pScrollbar.GetLayoutPosition()
        rtPosition = m_pScrollbar.GetPosition()
        rtTemp: "CRectangle" = None
        rtTemp.left = 0
        rtTemp.top = nY-(rtLayout.top-rtPosition.top)-m_nCaptureLaseOffset
        rtTemp.right = rtTemp.left+m_rtRectSlider.GetWidth()
        rtTemp.bottom = rtTemp.top+m_rtRectSlider.GetHeight()

        nCurValue = CalculateSliderPosition(rtTemp)

        if m_nCurValue != nCurValue:
            SetValue(nCurValue, True)
            m_pScrollbar.SliderMovePaint()
    else:
        rtLayout = m_pScrollbar.GetLayoutPosition()
        rtPosition = m_pScrollbar.GetPosition()
        rtTemp: "CRectangle" = None
        rtTemp.left = nX-(rtLayout.left-rtPosition.left)-m_nCaptureLaseOffset
        rtTemp.top = 0
        rtTemp.right = rtTemp.left+m_rtRectSlider.GetWidth()
        rtTemp.bottom = rtTemp.top+m_rtRectSlider.GetHeight()

        nCurValue = CalculateSliderPosition(rtTemp)

        if m_nCurValue != nCurValue:
            SetValue(nCurValue, True)
            m_pScrollbar.SliderMovePaint()

def OnTimerScroll(self, arg1) -> "VOID":
    SetValue(m_nCurValue + m_nScrollDelta)

#///////////////////////////////////////////////////////////////////////////
# Implementation:

def CalculateSlider(self, arg1) -> "VOID":
    if m_bInitialized == False:
        return
    if m_pScrollbar == None:
        return

    # peessitemp : 현재 스크롤 할 것이 없을때의 처리. 임시
    if m_nMaxValue <= 0:
        ucAlpha = m_pScrollbar.GetAlpha()
        if ucAlpha > 50:
            m_pScrollbar.SetAlpha( 50, False )

        m_pScrollbar.GetIncreaseButton().Enable( False )
        m_pScrollbar.GetDecreaseButton().Enable( False )
    else:
        m_pScrollbar.SetAlpha( m_pScrollbar.GetAlpha(), False )
        m_pScrollbar.GetIncreaseButton().Enable( True )
        m_pScrollbar.GetDecreaseButton().Enable( True )
    #

    nLength: "int" = None

    if not m_bFixedLength:
        assert(0 and "fixed-length sliders not implemented")
    else:
        rtLayout = m_pScrollbar.GetLayoutPosition()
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
    if m_pScrollbar == None:
        return 0

    fLength: "float" = None

    if not m_bFixedLength:
        assert(0 and "fixed-length sliders not implemented")
    else:
        rtLayout = m_pScrollbar.GetLayoutPosition()

        if m_bVertical:
            fLength = (rtLayout.GetHeight()-m_rtRectSlider.GetHeight())/m_nMaxValue
            fLength = rect.top/fLength
        else:
            fLength = (rtLayout.GetWidth()-m_rtRectSlider.GetWidth())/m_nMaxValue
            fLength = rect.left/fLength

    return fLength

def OnSetAlpha(self, ucAlpha) -> "VOID":
    pSurface = None

    it: "list.iterator" = None

    for it in range(m_stlLayoutSurface.begin(), m_stlLayoutSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

    for it in range(m_stlSliderSurface.begin(), m_stlSliderSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

END_GUI
