# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tabbutton_item.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tabbutton_item.cpp` (340 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_tabbutton_item import *  # noqa: F403 (it is fine)
from gui_tabbutton_generic import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

# #ifdef FMOD_SOUND_ATTACHED_TO_GUI  (preprocessor? i barely know her)
from GUISoundDefine import *  # noqa: F403 (it is fine)
# #endif

START_GUI

#//////////////////////////////////////////////////////////////////////////////
# Constructors & Destructors

def __init__(self, pGeneric, nIndex, strTab):
    super().__init__()  # was a C++ initializer list: m_nIndex( nIndex ), m_pGeneric( pGeneric ), m_bFocus( FALSE )
    m_pText = NTL_NEW CStaticBox( CRectangle( 0, 0, pGeneric.m_nUnselWidth, pGeneric.m_pTabButton.GetHeight() ), pGeneric.m_pTabButton, pGeneric.m_pTabButton.GetSurfaceManager() )

    m_slotMouseEnter = m_pText.SigMouseEnter().Connect( self, CTabButton_Item.OnMouseEnter )
    m_slotMouseLeave = m_pText.SigMouseLeave().Connect( self, CTabButton_Item.OnMouseLeave )
    m_slotMouseDown = m_pText.SigMouseDown().Connect( self, CTabButton_Item.OnMouseDown )
    m_slotMouseUp = m_pText.SigMouseUp().Connect( self, CTabButton_Item.OnMouseUp )
    m_slotMove = m_pText.SigMove().Connect( self, CTabButton_Item.OnMove )

    ApplyAttribute( False )
    SetText( strTab.c_str() )

def __init__(self, pGeneric, nIndex, wstrTab):
    super().__init__()  # was a C++ initializer list: m_nIndex( nIndex ), m_pGeneric( pGeneric ), m_bFocus( FALSE )
    m_pText = NTL_NEW CStaticBox( CRectangle( 0, 0, pGeneric.m_nUnselWidth, pGeneric.m_pTabButton.GetHeight() ), pGeneric.m_pTabButton, pGeneric.m_pTabButton.GetSurfaceManager() )

    m_slotMouseEnter = m_pText.SigMouseEnter().Connect( self, CTabButton_Item.OnMouseEnter )
    m_slotMouseLeave = m_pText.SigMouseLeave().Connect( self, CTabButton_Item.OnMouseLeave )
    m_slotMouseDown = m_pText.SigMouseDown().Connect( self, CTabButton_Item.OnMouseDown )
    m_slotMouseUp = m_pText.SigMouseUp().Connect( self, CTabButton_Item.OnMouseUp )
    m_slotMove = m_pText.SigMove().Connect( self, CTabButton_Item.OnMove )

    ApplyAttribute( False )
    SetText( wstrTab.c_str() )

def __del__(self, arg1):
    NTL_DELETE( m_pText )

#//////////////////////////////////////////////////////////////////////////////
# Attributes

def GetItemWidth(self, arg1) -> "INT":
    return m_pText.GetWidth()

#//////////////////////////////////////////////////////////////////////////////
# Opration

def SetText(self, pText) -> "VOID":
    m_pText.SetText( pText )

    nWidth = m_pText.GetFitWidthToString()

    if nWidth > m_pGeneric.m_nUnselWidth:
        m_pText.SetToolTip( m_pText.GetText() )

    if m_nIndex == m_pGeneric.GetSelectedTabIndex():
        m_pGeneric.CalcTabRect()

def SetText(self, pText) -> "VOID":
    m_pText.SetText( pText )

    nWidth = m_pText.GetFitWidthToString()

    if nWidth > m_pGeneric.m_nUnselWidth:
        m_pText.SetToolTip( m_pText.GetText() )

    if m_nIndex == m_pGeneric.GetSelectedTabIndex():
        m_pGeneric.CalcTabRect()

def SetTextMargin(self, nX, nY) -> "VOID":
    m_pText.SetMargin( nX, nY )

def SetTextColor(self, color) -> "VOID":
    m_pText.SetTextColor( color )

def SetPosition(self, nX) -> "VOID":
    m_pText.SetPosition( nX, 0 )

def Enable(self, bEnable) -> "VOID":
    if bEnable:
        m_pText.Enable( True )

        if m_pGeneric.GetSelectedTabIndex() == m_nIndex:
            m_pText.SetTextColor( m_pGeneric.m_SelTextColor, True )
        elif m_bFocus:
            m_pText.SetTextColor( m_pGeneric.m_FocTextColor, True )
        else:
            m_pText.SetTextColor( m_pGeneric.m_TextColor, True )
    else:
        m_pText.Enable( False )
        m_pText.SetTextColor( m_pGeneric.m_DisableTextColor, True )

def Focus(self, bFocus) -> "VOID":
    m_bFocus = bFocus

    if m_nIndex == m_pGeneric.GetSelectedTabIndex():
        return

    if bFocus:
        m_pText.SetTextColor( m_pGeneric.m_FocTextColor, True )

        SetSurface( m_pGeneric.m_Surface[CTabButton_Generic.FOC_LEFT], m_pGeneric.m_Surface[CTabButton_Generic.FOC_CENTER], m_pGeneric.m_Surface[CTabButton_Generic.FOC_RIGHT] )
    else:
        m_pText.SetTextColor( m_pGeneric.m_TextColor, True )

        SetSurface( m_pGeneric.m_Surface[CTabButton_Generic.LEFT], m_pGeneric.m_Surface[CTabButton_Generic.CENTER], m_pGeneric.m_Surface[CTabButton_Generic.RIGHT] )

def Select(self, arg1) -> "VOID":
    m_pText.SetTextColor( m_pGeneric.m_SelTextColor, True )

    nWidth = m_pText.GetFitWidthToString()

    if nWidth > m_pGeneric.m_nMarginWidth:
        nWidth = m_pGeneric.m_nMarginWidth
        m_pText.SetToolTip( m_pText.GetText() )
    else:
        m_pText.DeleteToolTip()

    if nWidth > m_pGeneric.m_nUnselWidth:
        m_pText.SetSize( nWidth, m_pText.GetHeight() )

    SetSurface( m_pGeneric.m_Surface[CTabButton_Generic.SEL_LEFT], m_pGeneric.m_Surface[CTabButton_Generic.SEL_CENTER], m_pGeneric.m_Surface[CTabButton_Generic.SEL_RIGHT] )

def Release(self, arg1) -> "VOID":
    nWidth = m_pText.GetFitWidthToString()

    if nWidth > m_pGeneric.m_nUnselWidth:
        m_pText.SetToolTip( m_pText.GetText() )

    if m_pText.GetWidth() != m_pGeneric.m_nUnselWidth:
        m_pText.SetSize( m_pGeneric.m_nUnselWidth, m_pText.GetHeight() )

    if m_bFocus:
        m_pText.SetTextColor( m_pGeneric.m_FocTextColor, True )

        SetSurface( m_pGeneric.m_Surface[CTabButton_Generic.FOC_LEFT], m_pGeneric.m_Surface[CTabButton_Generic.FOC_CENTER], m_pGeneric.m_Surface[CTabButton_Generic.FOC_RIGHT] )
    else:
        m_pText.SetTextColor( m_pGeneric.m_TextColor, True )

        SetSurface( m_pGeneric.m_Surface[CTabButton_Generic.LEFT], m_pGeneric.m_Surface[CTabButton_Generic.CENTER], m_pGeneric.m_Surface[CTabButton_Generic.RIGHT] )

#//////////////////////////////////////////////////////////////////////////////
# Implements

def SetSurface(self, leftSurface, centerSurface, rightSurface) -> "VOID":
    pScreenRect = &m_pText.GetScreenRect()

    m_Surfaces[LEFT] = leftSurface

    m_Surfaces[LEFT].m_SnapShot.rtRect.left = pScreenRect.left
    m_Surfaces[LEFT].m_SnapShot.rtRect.top = pScreenRect.top
    m_Surfaces[LEFT].m_SnapShot.rtRect.right = pScreenRect.left + m_Surfaces[LEFT].m_Original.rtRect.GetWidth()
    m_Surfaces[LEFT].m_SnapShot.rtRect.bottom = pScreenRect.bottom

    m_Surfaces[RIGHT] = rightSurface

    m_Surfaces[RIGHT].m_SnapShot.rtRect.left = pScreenRect.right - m_Surfaces[RIGHT].m_Original.rtRect.GetWidth()
    m_Surfaces[RIGHT].m_SnapShot.rtRect.top = pScreenRect.top
    m_Surfaces[RIGHT].m_SnapShot.rtRect.right = pScreenRect.right
    m_Surfaces[RIGHT].m_SnapShot.rtRect.bottom = pScreenRect.bottom

    m_Surfaces[CENTER] = centerSurface

    m_Surfaces[CENTER].m_SnapShot.rtRect.left = m_Surfaces[LEFT].m_SnapShot.rtRect.right
    m_Surfaces[CENTER].m_SnapShot.rtRect.top = pScreenRect.top
    m_Surfaces[CENTER].m_SnapShot.rtRect.right = m_Surfaces[RIGHT].m_SnapShot.rtRect.left
    m_Surfaces[CENTER].m_SnapShot.rtRect.bottom = pScreenRect.bottom

def ApplyAttribute(self, bTextRedraw=True */) -> "VOID":
    m_pText.CreateFontStd( m_pGeneric.m_strFontname.c_str(), m_pGeneric.m_dwFontHeight, m_pGeneric.m_dwFontAttr )
    m_pText.SetTextColor( m_pGeneric.m_TextColor )
    m_pText.SetTextStyle( m_pGeneric.m_dwTextStyle )
    m_pText.SetMargin( m_pGeneric.m_nTextMarginX, m_pGeneric.m_nTextMarginY )

    if bTextRedraw:
        m_pText.Redraw()

    SetSurface( m_pGeneric.m_Surface[CTabButton_Generic.LEFT], m_pGeneric.m_Surface[CTabButton_Generic.CENTER], m_pGeneric.m_Surface[CTabButton_Generic.RIGHT] )

def Paint(self, arg1) -> "VOID":
    g_GuiRenderer.RenderQueue( m_Surfaces[LEFT].m_SnapShot, m_Surfaces[LEFT].m_pTexture )
    g_GuiRenderer.RenderQueue( m_Surfaces[CENTER].m_SnapShot, m_Surfaces[CENTER].m_pTexture )
    g_GuiRenderer.RenderQueue( m_Surfaces[RIGHT].m_SnapShot, m_Surfaces[RIGHT].m_pTexture )

#//////////////////////////////////////////////////////////////////////////////
# Callback

def OnMouseEnter(self, pComponent) -> "VOID":
    Focus( True )

    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    # mouse focus sound
    if not m_pGeneric.m_strFocusSound.empty():
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
        tSoundParam.pcFileName = m_pGeneric.m_strFocusSound.c_str()

        GetSoundManager().Play( tSoundParam )
    # #endif

def OnMouseLeave(self, pComponent) -> "VOID":
    Focus( False )

def OnMouseDown(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    if m_pText.IsMouseCaptured():
        return

    m_pText.CaptureMouse()

    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    # mouse down sound
    if not m_pGeneric.m_strClickSound.empty():
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
        tSoundParam.pcFileName = m_pGeneric.m_strClickSound.c_str()

        GetSoundManager().Play( tSoundParam )
    # #endif

def OnMouseUp(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    if m_pText.IsMouseCaptured() == False:
        return

    if m_pText.GetClientRect().PtInRect( key.m_fX, key.m_fY ):
        m_pGeneric.SelectTab( m_nIndex, True )

    m_pText.ReleaseMouse()

def OnMove(self, nX, nY) -> "VOID":
    pScreenRect = &m_pText.GetScreenRect()

    rtSnapShot: "CRectangle" = None

    m_Surfaces[LEFT].m_SnapShot.rtRect.left = pScreenRect.left
    m_Surfaces[LEFT].m_SnapShot.rtRect.top = pScreenRect.top
    m_Surfaces[LEFT].m_SnapShot.rtRect.right = pScreenRect.left + m_Surfaces[LEFT].m_Original.rtRect.GetWidth()
    m_Surfaces[LEFT].m_SnapShot.rtRect.bottom = pScreenRect.bottom

    m_Surfaces[RIGHT].m_SnapShot.rtRect.left = pScreenRect.right - m_Surfaces[LEFT].m_Original.rtRect.GetWidth()
    m_Surfaces[RIGHT].m_SnapShot.rtRect.top = pScreenRect.top
    m_Surfaces[RIGHT].m_SnapShot.rtRect.right = pScreenRect.right
    m_Surfaces[RIGHT].m_SnapShot.rtRect.bottom = pScreenRect.bottom

    m_Surfaces[CENTER].m_SnapShot.rtRect.left = m_Surfaces[LEFT].m_SnapShot.rtRect.right
    m_Surfaces[CENTER].m_SnapShot.rtRect.top = pScreenRect.top
    m_Surfaces[CENTER].m_SnapShot.rtRect.right = m_Surfaces[RIGHT].m_SnapShot.rtRect.left
    m_Surfaces[CENTER].m_SnapShot.rtRect.bottom = pScreenRect.bottom

END_GUI
