# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_button.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_button.cpp` (651 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from gui_button import *  # noqa: F403 (it is fine)
from gui_button_generic import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)
from gui_component_generic import *  # noqa: F403 (it is fine)
from gui_surfacemanager import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#//////////////////////////////////////////////////////////////////////////
# Construction:

#: Button Constructor

def __init__(self, pParent, pSurfaceManager, bToggleMode=False */):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager), m_pImpl( NULL ), m_pButtonText( NULL )
    m_pButtonText = NTL_NEW CStaticBox( self, pSurfaceManager, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER )
    m_pButtonText.Enable( False )
    m_pButtonText.Show( False )

    m_pImpl = NTL_NEW CButton_Generic(self, bToggleMode)

    m_SlotSetOption = SigSetOptions().Connect(self, CButton.OnSetOptions)
    m_SlotGetPreferredSize = SigGetPreferredSize().Connect(self, CButton.OnGetPreferredSize)
    m_SlotMove = SigMove().Connect(self, CButton.OnMove)
    m_SlotResize = SigResize().Connect( self, CButton.OnResize )

def __init__(self, rtRect, pParent, pSurfaceManager, bToggleMode=False */):
    super().__init__()  # was a C++ initializer list: CComponent(rtRect,pParent,pSurfaceManager), m_pImpl( NULL ), m_pButtonText( NULL )
    m_pButtonText = NTL_NEW CStaticBox( CRectangle( 0, 0, rtRect.GetWidth(), rtRect.GetHeight() ), self, pSurfaceManager, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER )
    m_pButtonText.Enable( False )
    m_pButtonText.Show( False )

    m_pImpl = NTL_NEW CButton_Generic(self, bToggleMode)

    m_SlotSetOption = SigSetOptions().Connect(self, CButton.OnSetOptions)
    m_SlotGetPreferredSize = SigGetPreferredSize().Connect(self, CButton.OnGetPreferredSize)
    m_SlotMove = SigMove().Connect(self, CButton.OnMove)
    m_SlotResize = SigResize().Connect( self, CButton.OnResize )

def __init__(self, ptRect, text, pParent, pSurfaceManager, bToggleMode=False */):
    super().__init__()  # was a C++ initializer list: CComponent(ptRect, pParent,pSurfaceManager), m_pImpl( NULL ), m_pButtonText( NULL )
    m_pButtonText = NTL_NEW CStaticBox( CRectangle( 0, 0, ptRect.GetWidth(), ptRect.GetHeight() ), self , pSurfaceManager, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER )
    m_pButtonText.Enable( False )

    m_pImpl = NTL_NEW CButton_Generic(self, bToggleMode)
    SetText( text )
    FindPreferredSize()

    m_SlotSetOption = SigSetOptions().Connect(self, CButton.OnSetOptions)
    m_SlotGetPreferredSize = SigGetPreferredSize().Connect(self, CButton.OnGetPreferredSize)
    m_SlotMove = SigMove().Connect(self, CButton.OnMove)
    m_SlotResize = SigResize().Connect( self, CButton.OnResize )

def __init__(self, ptRect, text, pParent, pSurfaceManager, bToggleMode=False */):
    super().__init__()  # was a C++ initializer list: CComponent(ptRect, pParent,pSurfaceManager), m_pImpl( NULL ), m_pButtonText( NULL )
    m_pButtonText = NTL_NEW CStaticBox( CRectangle( 0, 0, ptRect.GetWidth(), ptRect.GetHeight() ), self , pSurfaceManager, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER )
    m_pButtonText.Enable( False )

    m_pImpl = NTL_NEW CButton_Generic(self, bToggleMode)
    SetText( text )
    FindPreferredSize()

    m_SlotSetOption = SigSetOptions().Connect(self, CButton.OnSetOptions)
    m_SlotGetPreferredSize = SigGetPreferredSize().Connect(self, CButton.OnGetPreferredSize)
    m_SlotMove = SigMove().Connect(self, CButton.OnMove)
    m_SlotResize = SigResize().Connect( self, CButton.OnResize )

#: Button Constructor
def __init__(self, ptRect, text, Up, Down, Disable, Focus, colorUpText, colorDownText, colorFocusText, colorDisableText, nCoordTextDownX, nCoordTextDownY, pParent, pSurfaceManager, bToggleMode=False */):
    super().__init__()  # was a C++ initializer list: CComponent(ptRect, pParent,pSurfaceManager), m_pImpl( NULL ), m_pButtonText( NULL )
    m_pButtonText = NTL_NEW CStaticBox( CRectangle( 0, 0, ptRect.GetWidth(), ptRect.GetHeight() ), self, pSurfaceManager, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER )
    m_pButtonText.Enable( False )

    m_pImpl = NTL_NEW CButton_Generic(self, bToggleMode)
    SetText( text )

    SetTextUpColor( colorUpText )
    SetTextDownColor( colorDownText )
    SetTextFocusColor( colorFocusText )
    SetTextDisableColor( colorDisableText )
    SetTextDownCoordDiff( nCoordTextDownX, nCoordTextDownY )

    FindPreferredSize()

    AddSurfaceUp(Up)
    AddSurfaceDown(Down)
    AddSurfaceFocus(Focus)
    AddSurfaceDisabled(Disable)

    m_SlotSetOption = SigSetOptions().Connect(self, CButton.OnSetOptions)
    m_SlotGetPreferredSize = SigGetPreferredSize().Connect(self, CButton.OnGetPreferredSize)
    m_SlotMove = SigMove().Connect(self, CButton.OnMove)
    m_SlotResize = SigResize().Connect( self, CButton.OnResize )

def __init__(self, ptRect, text, Up, Down, Disable, Focus, colorUpText, colorDownText, colorFocusText, colorDisableText, nCoordTextDownX, nCoordTextDownY, pParent, pSurfaceManager, bToggleMode=False */):
    super().__init__()  # was a C++ initializer list: CComponent(ptRect, pParent,pSurfaceManager), m_pImpl( NULL ), m_pButtonText( NULL )
    m_pButtonText = NTL_NEW CStaticBox( CRectangle( 0, 0, ptRect.GetWidth(), ptRect.GetHeight() ), self, pSurfaceManager, COMP_TEXT_CENTER | COMP_TEXT_VERTICAL_CENTER )
    m_pButtonText.Enable( False )

    m_pImpl = NTL_NEW CButton_Generic(self, bToggleMode)
    SetText( text )

    SetTextUpColor( colorUpText )
    SetTextDownColor( colorDownText )
    SetTextFocusColor( colorFocusText )
    SetTextDisableColor( colorDisableText )
    SetTextDownCoordDiff( nCoordTextDownX, nCoordTextDownY )

    FindPreferredSize()

    AddSurfaceUp(Up)
    AddSurfaceDown(Down)
    AddSurfaceFocus(Focus)
    AddSurfaceDisabled(Disable)

    m_SlotSetOption = SigSetOptions().Connect(self, CButton.OnSetOptions)
    m_SlotGetPreferredSize = SigGetPreferredSize().Connect(self, CButton.OnGetPreferredSize)
    m_SlotMove = SigMove().Connect(self, CButton.OnMove)
    m_SlotResize = SigResize().Connect( self, CButton.OnResize )


def __del__(self):
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:
def IsToggleButton(self, arg1) -> "bool":
    return m_pImpl.m_bToggleMode

def IsDown(self, arg1) -> "bool":
    return m_pImpl.m_bToggled

def IsClickEnable(self, arg1) -> "BOOL":
    return m_pImpl.m_bClickEnable

def IsFocused(self, arg1) -> "BOOL":
    return m_pImpl.m_bMouseEnter

def GetSurfaceUp(self) -> "list":
    return &m_pImpl.m_stlSurfaceUp

def GetSurfaceDown(self) -> "list":
    return &m_pImpl.m_stlSurfaceDown

def GetSurfaceFocus(self) -> "list":
    return &m_pImpl.m_stlSurfaceFocus

def GetSurfaceDisable(self, arg1) -> "list":
    return &m_pImpl.m_stlSurfaceDisabled

def GetTextComponent(self, arg1) -> "CStaticBox":
    return m_pButtonText

#///////////////////////////////////////////////////////////////////////////
# Operations:

def SetText(self, text) -> "VOID":
    m_pButtonText.SetText( text.c_str() )
    m_pButtonText.Show( True )

def SetText(self, text) -> "VOID":
    m_pButtonText.SetText( text.c_str() )
    m_pButtonText.Show( True )

def SetText(self, nNumber) -> None:
    m_pButtonText.SetText(nNumber)
    m_pButtonText.Show(True)

def SetTextUpColor(self, Color) -> "VOID":
    m_pImpl.m_colorTextUpColor = Color

def SetTextUpAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucTextUpAlpha = ucAlpha

def SetTextDownColor(self, Color) -> "VOID":
    m_pImpl.m_colorTextDownColor = Color

def SetTextDownAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucTextDownAlpha = ucAlpha

def SetTextFocusColor(self, Color) -> "VOID":
    m_pImpl.m_colorTextFocusColor = Color

def SetTextFocusAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucTextFocusAlpha = ucAlpha

def SetTextDisableColor(self, Color) -> "VOID":
    m_pImpl.m_colorTextDisableColor = Color

def SetTextDisableAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucTextDisableAlpha = ucAlpha

def SetTextEffectColor(self, color) -> "VOID":
    m_pButtonText.SetEffectColor( color )

def SetTextEffectMode(self, nMode) -> "VOID":
    m_pButtonText.SetEffectMode( nMode )

def SetTextEffectValue(self, nValue) -> "VOID":
    m_pButtonText.SetEffectValue( nValue )

def SetTextCoord(self, nX, nY) -> "VOID":
    m_pImpl.m_nTextCoordX = nX
    m_pImpl.m_nTextCoordY = nY

    m_pButtonText.SetSize( GetWidth() - nX, GetHeight() - nY )
    m_pImpl.SetRenderSurface()

def SetTextDownCoordDiff(self, nX, nY) -> "VOID":
    m_pImpl.m_nTextDownCoordDiffX = nX
    m_pImpl.m_nTextDownCoordDiffY = nY

def SetTextFont(self, pFaceName, nHeight, nAttributes) -> "VOID":
    m_pButtonText.CreateFontStd( pFaceName, nHeight, nAttributes )

def SetTextStyle(self, dwStyle) -> "VOID":
    m_pButtonText.SetTextStyle( dwStyle )

def ClearText(self, arg1) -> "VOID":
    m_pButtonText.Clear()
    m_pButtonText.Show( False )

def ApplyText(self, arg1) -> "VOID":
    m_pImpl.SetRenderSurface()
    m_pButtonText.Redraw()

def SetToggleMode(self, toggle) -> "VOID":
    m_pImpl.m_bToggleMode = toggle

def SetDown(self, enable) -> "VOID":
    m_pImpl.m_bToggled = enable
    m_pImpl.SetRenderSurface()

def Toggle(self, arg1) -> "VOID":
    m_pImpl.m_bToggled = not m_pImpl.m_bToggled
    m_pImpl.m_SigToggled( self, m_pImpl.m_bToggled )
    m_pImpl.SetRenderSurface()

def AddSurfaceUp(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurfaceUp.push_back(surface)


def AddSurfaceDown(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect

    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurfaceDown.push_back(surface)



def AddSurfaceFocus(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurfaceFocus.push_back(surface)


def AddSurfaceDisabled(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurfaceDisabled.push_back(surface)

def ResizeSurfaceUp(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurfaceUp()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

def ResizeSurfaceDown(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurfaceDown()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

def ResizeSurfaceFocus(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurfaceFocus()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

def ResizeSurfaceDisable(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurfaceDisable()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

def Enable(self, bEnable=True */) -> "VOID":
    CComponent.Enable( bEnable )
    m_pImpl.SetRenderSurface()

def ClickEnable(self, bEnable=True */) -> "VOID":
    m_pImpl.m_bClickEnable = bEnable
    m_pImpl.SetRenderSurface()

def ClearMouseFocus(self, arg1) -> "VOID":
    m_pImpl.SetMouseEnter( False )
    m_pImpl.SetRenderSurface()

def SetFocusSound(self, szFocusSoundFIlename) -> "VOID":
    if szFocusSoundFIlename:
        m_pImpl.m_strFocusSound = szFocusSoundFIlename
    else:
        m_pImpl.m_strFocusSound.clear()

def SetClickSound(self, szClickSoundFilename) -> "VOID":
    if szClickSoundFilename:
        m_pImpl.m_strClickSound = szClickSoundFilename
    else:
        m_pImpl.m_strClickSound.clear()

def SetDisableSound(self, szDisableSoundFilename) -> "VOID":
    if szDisableSoundFilename:
        m_pImpl.m_strDisableSound = szDisableSoundFilename
    else:
        m_pImpl.m_strDisableSound.clear()

def SetClippingMode(self, bClipping) -> "VOID":
    CComponent.SetClippingMode( bClipping )
    m_pButtonText.SetClippingMode( bClipping )

#///////////////////////////////////////////////////////////////////////////
# Signals:

def SigToggled(self) -> "CSignal_v2<CComponent*,bool>":
    return m_pImpl.m_SigToggled

def SigClicked(self) -> "CSignal_v1<CComponent*>":
    return m_pImpl.m_SigClicked

def SigPressed(self) -> "CSignal_v1<CComponent*>":
    return m_pImpl.m_SigPressed

def SigReleased(self) -> "CSignal_v1<CComponent*>":
    return m_pImpl.m_SigReleased

def SigFocused(self) -> "CSignal_v2<CComponent*,bool>":
    return m_pImpl.m_SigFocused

def OnSetOptions(self, options) -> "VOID":
    if options.Exists("surface_file"):
        file = options.GetValue("surface_file")
        pSurfaceManager = GetSurfaceManager()
        if pSurfaceManager:
            int i,nCount
            if options.Exists("surface_up"):
                nCount = options.Count("surface_up")
                for i in range(0, nCount):
                    AddSurfaceUp(pSurfaceManager.GetSurface(file,options.GetValue("surface_up",i)))
            if options.Exists("surface_down"):
                nCount = options.Count("surface_down")
                for i in range(0, nCount):
                    AddSurfaceDown(pSurfaceManager.GetSurface(file,options.GetValue("surface_down",i)))
            if options.Exists("surface_focus"):
                nCount = options.Count("surface_focus")
                for i in range(0, nCount):
                    AddSurfaceFocus(pSurfaceManager.GetSurface(file,options.GetValue("surface_focus",i)))
            if options.Exists("surface_disable"):
                nCount = options.Count("surface_disable")
                for i in range(0, nCount):
                    AddSurfaceDisabled(pSurfaceManager.GetSurface(file,options.GetValue("surface_disable",i)))

            if options.Exists("surface_mask"):
                m_pImpl.m_surMask = pSurfaceManager.GetSurface(file,options.GetValue("surface_mask",0))
                if m_pImpl.m_surMask.m_pTexture:
                    m_pImpl.CreateMaskImage(m_pImpl.m_surMask.m_pTexture.GetName())

    # Button Text
    suboptions = options
    suboptions.RemoveOption( "x" )
    suboptions.RemoveOption( "y" )
    suboptions.RemoveOption( "width" )
    suboptions.RemoveOption( "height" )
    suboptions.AddOption( "x", m_pImpl.m_nTextCoordX )
    suboptions.AddOption( "y", m_pImpl.m_nTextCoordY )
    suboptions.AddOption( "width", GetWidth() - m_pImpl.m_nTextCoordX )
    suboptions.AddOption( "height", GetHeight() - m_pImpl.m_nTextCoordY )

    # if use button text, show static box
    if suboptions.Exists("text"):
        m_pButtonText.Show( True )

    m_pButtonText.SigSetOptions()( suboptions )
    m_pImpl.SetRenderSurface()

def OnGetPreferredSize(self, size) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #
    # CL_Surface *s = button->get_surface_up();
    # if(s)
    # {
    # size.x = s->get_width();
    # size.y = s->get_height();
    # }
    # else
    # {
    # size.x = font->get_text_width(button->get_text()) + 8;
    # size.y = font->get_height() + 4;
    # }


def OnMove(self, nX, nY) -> "VOID":
    ResizeSurfaceUp()
    ResizeSurfaceDown()
    ResizeSurfaceFocus()
    ResizeSurfaceDisable()

def OnResize(self, nOldWidth, nOldHeight) -> "VOID":
    m_pButtonText.SetSize( GetWidth(), GetHeight() )

END_GUI
