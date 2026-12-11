# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_button_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_button_generic.cpp` (515 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_button_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

# #ifdef FMOD_SOUND_ATTACHED_TO_GUI  (preprocessor? i barely know her)
from GUISoundDefine import *  # noqa: F403 (it is fine)
# #endif

START_GUI

def __init__(self, pSelf, bToggleMode):
    super().__init__()  # was a C++ initializer list: m_pButton(pSelf), m_bToggled(false),	m_bToggleMode(bToggleMode),	m_bMouseEnter( FALSE ), m_bClickEnable( TRUE ), m_bEnableMouseCapture( TRUE ),
    m_colorTextUpColor( DEFAULT_TEXTCOLOR ), m_colorTextDownColor( DEFAULT_TEXTCOLOR ),
m_colorTextFocusColor( DEFAULT_TEXTCOLOR ), m_colorTextDisableColor( DEFAULT_TEXTCOLOR ),
m_nTextDownCoordDiffX( GUI_BUTTON_DOWN_COORD_X ), m_nTextDownCoordDiffY( GUI_BUTTON_DOWN_COORD_Y ),
m_nTextCoordX( 0 ), m_nTextCoordY( 0 ), m_ucTextUpAlpha( DEFAULT_ALPHA ), m_ucTextDownAlpha( DEFAULT_ALPHA ),
m_ucTextFocusAlpha( DEFAULT_ALPHA ), m_ucTextDisableAlpha( DEFAULT_ALPHA )
    m_SlotSetOptions = m_pButton.SigSetOptions().Connect(self, CButton_Generic.OnSetOptions)
    m_SlotKeyDown = m_pButton.SigKeyDown().Connect(self, CButton_Generic.OnKeyDown)
    m_SlotKeyUp = m_pButton.SigKeyUp().Connect(self, CButton_Generic.OnKeyUp)
    m_SlotMouseLeave = m_pButton.SigMouseLeave().Connect( self, CButton_Generic.OnMouseLeave )
    m_SlotMouseDown = m_pButton.SigMouseDown().Connect(self,CButton_Generic.OnMouseDown)
    m_SlotMouseUp = m_pButton.SigMouseUp().Connect(self,CButton_Generic.OnMouseUp)
    m_SlotMouseMove = m_pButton.SigMouseMove().Connect( self, CButton_Generic.OnMouseMove )
    m_SlotPaint = m_pButton.SigPaint().Connect(self,CButton_Generic.OnPaint)
    m_slotSetAlpha = m_pButton.SigSetAlpha().Connect( self, CButton_Generic.OnSetAlpha )
    m_slotSetColor = m_pButton.SigSetColor().Connect( self, CButton_Generic.OnSetColor )

    m_surMask.m_pTexture = None
    m_pMaskImage = None
    m_pRenderSurface = m_stlSurfaceUp

    # sound
    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    m_strFocusSound = GSD_SYSTEM_BUTTON_FOCUS
    m_strClickSound = GSD_SYSTEM_BUTTON_CLICK
    m_strDisableSound = GSD_SYSTEM_BUTTON_DISABLE
    # #endif


def __del__(self):
    if m_pMaskImage:
        RwImageDestroy(m_pMaskImage)
        m_pMaskImage = None

#///////////////////////////////////////////////////////////////////////////
# Callbacks:

def OnSetOptions(self, options) -> "VOID":
    if options.Exists("toggled"):
        m_bToggled = options.GetValueAsBool("toggled")

    if options.Exists("togglemode"):
        m_bToggleMode = options.GetValueAsBool("togglemode")

    BYTE r, g, b, a
    r = DEFAULT_BUTTON_UP_COLOR_RED
    g = DEFAULT_BUTTON_UP_COLOR_GREEN
    b = DEFAULT_BUTTON_UP_COLOR_BLUE
    a = DEFAULT_ALPHA
    if options.Exists( "textcolor_up_red" ):
        r = options.GetValueAsInt( "textcolor_up_red" )
    if options.Exists( "textcolor_up_green" ):
        g = options.GetValueAsInt( "textcolor_up_green" )
    if options.Exists( "textcolor_up_blue" ):
        b = options.GetValueAsInt( "textcolor_up_blue" )
    if options.Exists( "textalpha_up" ):
        a = options.GetValueAsInt( "textalpha_up" )
    m_colorTextUpColor = RGB( r, g, b )
    m_ucTextUpAlpha = a

    r = DEFAULT_BUTTON_DOWN_COLOR_RED
    g = DEFAULT_BUTTON_DOWN_COLOR_GREEN
    b = DEFAULT_BUTTON_DOWN_COLOR_BLUE
    a = DEFAULT_ALPHA
    if options.Exists( "textcolor_down_red" ):
        r = m_ucTextDownAlpha = options.GetValueAsInt( "textcolor_down_red" )
    if options.Exists( "textcolor_down_green" ):
        g = m_ucTextDownAlpha = options.GetValueAsInt( "textcolor_down_green" )
    if options.Exists( "textcolor_down_blue" ):
        b = m_ucTextDownAlpha = options.GetValueAsInt( "textcolor_down_blue" )
    if options.Exists( "textalpha_down" ):
        a = options.GetValueAsInt( "textalpha_down" )
    m_colorTextDownColor = RGB( r, g, b )
    m_ucTextDownAlpha = a

    r = DEFAULT_BUTTON_FOCUS_COLOR_RED
    g = DEFAULT_BUTTON_FOCUS_COLOR_GREEN
    b = DEFAULT_BUTTON_FOCUS_COLOR_BLUE
    a = DEFAULT_ALPHA
    if options.Exists( "textcolor_focus_red" ):
        r = m_ucTextFocusAlpha = options.GetValueAsInt( "textcolor_focus_red" )
    if options.Exists( "textcolor_focus_green" ):
        g = m_ucTextFocusAlpha = options.GetValueAsInt( "textcolor_focus_green" )
    if options.Exists( "textcolor_focus_blue" ):
        b = m_ucTextFocusAlpha = options.GetValueAsInt( "textcolor_focus_blue" )
    if options.Exists( "textalpha_focus" ):
        a = options.GetValueAsInt( "textalpha_focus" )
    m_colorTextFocusColor = RGB( r, g, b )
    m_ucTextFocusAlpha = a

    r = DEFAULT_BUTTON_DISABLED_COLOR_RED
    g = DEFAULT_BUTTON_DISABLED_COLOR_GREEN
    b = DEFAULT_BUTTON_DISABLED_COLOR_BLUE
    a = DEFAULT_ALPHA
    if options.Exists( "textcolor_disable_red" ):
        r = m_ucTextDisableAlpha = options.GetValueAsInt( "textcolor_disable_red" )
    if options.Exists( "textcolor_disable_green" ):
        g = m_ucTextDisableAlpha = options.GetValueAsInt( "textcolor_disable_green" )
    if options.Exists( "textcolor_disable_blue" ):
        b = m_ucTextDisableAlpha = options.GetValueAsInt( "textcolor_disable_blue" )
    if options.Exists( "textalpha_disable" ):
        a = options.GetValueAsInt( "textalpha_disable" )
    m_colorTextDisableColor = RGB( r, g, b )
    m_ucTextDisableAlpha = a

    if options.Exists( "text_x" ):
        m_nTextCoordX = options.GetValueAsInt( "text_x" )
    if options.Exists( "text_y" ):
        m_nTextCoordY = options.GetValueAsInt( "text_y" )

    if options.Exists( "text_downcoord_x" ):
        m_nTextDownCoordDiffX = options.GetValueAsInt( "text_downcoord_x" )
    if options.Exists( "text_downcoord_y" ):
        m_nTextDownCoordDiffY = options.GetValueAsInt( "text_downcoord_y" )

    if options.Exists( "enablemousecapture" ):
        m_bEnableMouseCapture = options.GetValueAsBool( "enablemousecapture" )

def OnKeyDown(self, pComponent, pDevice, key) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #
    # if(m_pButton->IsMouseCaptured())
    # return;
    #
    # //	if(key.id != CL_KEY_SPACE)
    # //		return;
    #
    # m_bToggled = !m_bToggled;
    #
    # m_SigPressed();
    # m_SigToggled(m_bToggled);
    #
    # m_pButton->CaptureMouse();

def OnKeyUp(self, comp, device, key) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #
    # if(m_pButton->IsMouseCaptured() == false)
    # return;
    #
    # //	if(key.id != CL_KEY_SPACE)
    # //		return;
    #
    # m_SigReleased();
    #
    # if (m_pButton->HasMouseOver())
    # {
    # if(m_bToggleMode == false)
    # {
    # m_bToggled = !m_bToggled;
    # m_SigToggled(m_bToggled);
    # }
    #
    # m_SigClicked();
    # }
    #
    # m_pButton->ReleaseMouse();

def OnMouseLeave(self, pComponent) -> "VOID":
    if m_bMouseEnter:
        SetMouseEnter( False )
        SetRenderSurface()

def OnMouseMove(self, nKey, nX, nY) -> "VOID":
    if m_bEnableMouseCapture and m_pButton.IsMouseCaptured():
        return

    if PtInValidRegion( nX, nY ):
        if not m_bMouseEnter:
            SetMouseEnter( True )  # RenderSerface 보다 MouseEnter가 먼저 와야 한다.

            if not ( m_bToggleMode and m_bToggled ):
                SetRenderSurface()

            m_SigFocused( m_pButton, True )
            # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
            # mouse focus sound
            if not m_strFocusSound.empty():
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
                tSoundParam.pcFileName = m_strFocusSound.c_str()

                GetSoundManager().Play( tSoundParam )
            # #endif
    else:
        if m_bMouseEnter:
            SetMouseEnter( False )
            SetRenderSurface()

def OnMouseDown(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    if not m_bClickEnable:
        # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
        # mouse disable sound
        if not m_strDisableSound.empty():
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
            tSoundParam.pcFileName = m_strDisableSound.c_str()

            GetSoundManager().Play( tSoundParam )
        # #endif
        return

    if m_bEnableMouseCapture and m_pButton.IsMouseCaptured():
        return

    if m_surMask.m_pTexture:
        if not PtInMask(key.m_fX, key.m_fY):
            return

    m_bToggled = not m_bToggled

    m_SigPressed( m_pButton )

    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    # mouse down sound
    if not m_strClickSound.empty():
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
        tSoundParam.pcFileName = m_strClickSound.c_str()

        GetSoundManager().Play( tSoundParam )
    # #endif

    SetRenderSurface()

    if m_bEnableMouseCapture:
        m_pButton.CaptureMouse()


def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    if m_bEnableMouseCapture and not m_pButton.IsMouseCaptured():
        return

    m_pButton.ReleaseMouse()

    if not m_bClickEnable:
        return

    #	if(device->get_type() != CL_InputDevice::type_mouse && key.id != CL_KEY_SPACE)
    #		return;

    if PtInValidRegion( key.m_fX, key.m_fY ) and m_pButton.IsVisibleTruly():
        SetMouseEnter( True )

        if m_bToggleMode:
            m_SigToggled( m_pButton, m_bToggled )
        else:
            m_bToggled = False
            m_SigClicked( m_pButton )

        SetRenderSurface()
    else:
        m_bToggled = not m_bToggled
        SetMouseEnter( False )
        SetRenderSurface()

    m_SigReleased( m_pButton )

def OnPaint(self, arg1) -> "VOID":
    pClippingRect = None
    if m_pButton.IsClipped():
        pClippingRect = m_pButton.GetClippingRect()

    it: "list.iterator" = None

    for it in range(m_pRenderSurface.begin(), m_pRenderSurface.end()):
        g_GuiRenderer.RenderQueue( &(*it).m_SnapShot, (*it).m_pTexture, m_pButton.GetRenderTop(), (*it).m_fAngle, pClippingRect )

def OnSetColor(self, byRed, byGreen, byBlue) -> "VOID":
    pSurface = None

    it: "list.iterator" = None

    for it in range(m_stlSurfaceUp.begin(), m_stlSurfaceUp.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uRed = byRed
        pSurface.m_SnapShot.uGreen = byGreen
        pSurface.m_SnapShot.uBlue = byBlue

    for it in range(m_stlSurfaceDown.begin(), m_stlSurfaceDown.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uRed = byRed
        pSurface.m_SnapShot.uGreen = byGreen
        pSurface.m_SnapShot.uBlue = byBlue

    for it in range(m_stlSurfaceFocus.begin(), m_stlSurfaceFocus.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uRed = byRed
        pSurface.m_SnapShot.uGreen = byGreen
        pSurface.m_SnapShot.uBlue = byBlue

    for it in range(m_stlSurfaceDisabled.begin(), m_stlSurfaceDisabled.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uRed = byRed
        pSurface.m_SnapShot.uGreen = byGreen
        pSurface.m_SnapShot.uBlue = byBlue

def OnSetAlpha(self, ucAlpha) -> "VOID":
    pSurface = None

    it: "list.iterator" = None

    for it in range(m_stlSurfaceUp.begin(), m_stlSurfaceUp.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

    for it in range(m_stlSurfaceDown.begin(), m_stlSurfaceDown.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

    for it in range(m_stlSurfaceFocus.begin(), m_stlSurfaceFocus.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

    for it in range(m_stlSurfaceDisabled.begin(), m_stlSurfaceDisabled.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

def PtInMask(self, nX, nY) -> "bool":
    if nX < 0 or nY < 0:
        return False

    if m_pMaskImage == None:
        return True

    nWidth = RwImageGetWidth(m_pMaskImage)
    nHeight = RwImageGetHeight(m_pMaskImage)
    nStride = RwImageGetStride(m_pMaskImage)
    pPixel = RwImageGetPixels(m_pMaskImage)

    nPosX = (m_surMask.m_SnapShot.UVs[0]*nWidth) + nX
    nPosY = (m_surMask.m_SnapShot.UVs[1]*nHeight) + nY

    if nPosX < 0 or nPosX >= nWidth or nPosY < 0 or nPosY >= nHeight:
        return False

    dwColor = *((pPixel + nStride * nPosY + nPosX*4))
    if dwColor == 0xff0000ff:
        return True

    return False

def CreateMaskImage(self, pFileName) -> "VOID":
    m_pMaskImage = RwImageRead(pFileName)

def PtInValidRegion(self, nX, nY) -> "BOOL":
    if m_surMask.m_pTexture:
        if PtInMask( nX, nY ):
            return True

        return False

    if m_pButton.GetClientRect().PtInRect( nX, nY ):
        return True


    return False

def SetRenderSurface(self, arg1) -> "VOID":
    if m_pButton.IsEnabled() and m_bClickEnable:
        if m_bToggled:
            m_pRenderSurface = m_stlSurfaceDown
            m_pButton.m_pButtonText.SetTextColor( m_colorTextDownColor )
            m_pButton.m_pButtonText.SetTextAlphaByRatio( m_ucTextDownAlpha, True )
            m_pButton.m_pButtonText.SetPosition( m_nTextCoordX + m_nTextDownCoordDiffX, m_nTextCoordY + m_nTextDownCoordDiffY )
        else:
            if m_bMouseEnter and not m_bToggled:
                m_pRenderSurface = m_stlSurfaceFocus
                m_pButton.m_pButtonText.SetTextColor( m_colorTextFocusColor )
                m_pButton.m_pButtonText.SetTextAlphaByRatio( m_ucTextFocusAlpha, True )
            else:
                m_pRenderSurface = m_stlSurfaceUp
                m_pButton.m_pButtonText.SetTextColor( m_colorTextUpColor )
                m_pButton.m_pButtonText.SetTextAlphaByRatio( m_ucTextUpAlpha, True )

            m_pButton.m_pButtonText.SetPosition( m_nTextCoordX, m_nTextCoordY )
    else:
        m_pRenderSurface = m_stlSurfaceDisabled
        m_pButton.m_pButtonText.SetTextColor( m_colorTextDisableColor )
        m_pButton.m_pButtonText.SetTextAlphaByRatio( m_ucTextDisableAlpha, True )

        m_pButton.m_pButtonText.SetPosition( m_nTextCoordX, m_nTextCoordY )

def SetMouseEnter(self, bMouseEnter) -> "VOID":
    if bMouseEnter:
        if not m_bMouseEnter:
            m_SigFocused( m_pButton, True )
    else:
        if m_bMouseEnter:
            m_SigFocused( m_pButton, False )

    m_bMouseEnter = bMouseEnter

END_GUI
