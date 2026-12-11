# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_combobox.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_combobox.cpp` (525 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_combobox import *  # noqa: F403 (it is fine)
from gui_combobox_generic import *  # noqa: F403 (it is fine)

START_GUI

#//////////////////////////////////////////////////////////////////////////////
# Constructor & Destructor

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent( pParent, pSurfaceManager ), m_pImpl( NULL ), m_pListBox( NULL ), m_pStaticBox( NULL ), m_pButton( NULL )
    m_bStaticBoxDisabled = False

    m_pStaticBox = NTL_NEW CStaticBox( self, pSurfaceManager )
    m_pButton = NTL_NEW CButton( self, pSurfaceManager )
    m_pListBox = NTL_NEW CListBox( self, pSurfaceManager )

    m_pImpl = NTL_NEW CComboBox_Generic( self )

    m_slotSetOption = SigSetOptions().Connect( self, CComboBox.OnSetOptions )

def __init__(self, rtRect, pParent, pSurfaceManager, nMarginX=0 */, nMarginY=0 */, nButtonWidth=COMBOBOX_DEFAULT_BUTTON_WSIZE */, nButtonHeight=COMBOBOX_DEFAULT_BUTTON_WSIZE */, nListHeight=COMBOBOX_DEFAULT_LIST_HSIZE */, nMaxVisibleItems=COMBOBOX_DEFAULT_VISIBLEITEM */):
    super().__init__()  # was a C++ initializer list: CComponent( rtRect, pParent, pSurfaceManager ), m_pImpl( NULL ), m_pListBox( NULL ), m_pStaticBox( NULL ), m_pButton( NULL )
    m_bStaticBoxDisabled = False

    CRectangle rtStatic, rtButton, rtList

    CalcSubRect( rtStatic, rtButton, rtList, rtRect, nMarginX, nMarginY, nButtonWidth, nButtonHeight, nListHeight )

    m_pStaticBox = NTL_NEW CStaticBox( rtStatic, self, pSurfaceManager )
    m_pButton = NTL_NEW CButton( rtButton, "", self, pSurfaceManager )
    m_pListBox = NTL_NEW CListBox( rtList, self, pSurfaceManager, nMaxVisibleItems, nMarginX, nMarginY )

    m_pImpl = NTL_NEW CComboBox_Generic( self )

    m_slotSetOption = SigSetOptions().Connect( self, CComboBox.OnSetOptions )

def __del__(self, arg1):
    NTL_DELETE( m_pStaticBox )
    NTL_DELETE( m_pListBox )
    NTL_DELETE( m_pButton )
    NTL_DELETE( m_pImpl )

#//////////////////////////////////////////////////////////////////////////////
# Attributes

def GetSelectedItemText(self, arg1) -> "str":
    return m_pListBox.GetSelectedItemText()

def GetSelectedItemData(self, arg1) -> "DWORD":
    return m_pListBox.GetSelectedItem().m_dwData

def GetSelectedItemIndex(self, arg1) -> "INT":
    return m_pListBox.GetSelectedItemIndex()

def GetItemData(self, nIndex) -> "DWORD":
    return m_pListBox.GetItem(nIndex).m_dwData

def GetItemText(self, nIndex) -> "str":
    return m_pListBox.GetItemText( nIndex )

def IsSelected(self, nIndex) -> "bool":
    return m_pListBox.IsSelected( nIndex )

def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_listSurface

def GetStaticBoxSurface(self, arg1) -> "list":
    if m_bStaticBoxDisabled:
        return None

    return m_pStaticBox.GetSurface()

def GetListBoxSurface(self, arg1) -> "list":
    return m_pListBox.GetSurface()

def GetSurfaceUp(self, arg1) -> "list":
    return m_pButton.GetSurfaceUp()
def GetSurfaceDown(self, arg1) -> "list":
    return m_pButton.GetSurfaceDown()

def GetSurfaceFocus(self, arg1) -> "list":
    return m_pButton.GetSurfaceFocus()

def GetSurfaceDisable(self, arg1) -> "list":
    return m_pButton.GetSurfaceDisable()

def GetButton(self, arg1) -> "CButton":
    return m_pButton

def GetListBox(self, arg1) -> "CListBox":
    return m_pListBox

def GetStaticBox(self, arg1) -> "CStaticBox":
    if m_bStaticBoxDisabled:
        return None

    return m_pStaticBox

def ToggleList(self, arg1) -> "VOID":
    m_pImpl.ToggleList()

#//////////////////////////////////////////////////////////////////////////////
# Operations

def SetTextFont(self, pFaceName=DEFAULT_FONT */, nHeight=DEFAULT_FONT_HEIGHT */, nAttributes=0 */) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.CreateFontStd( pFaceName, nHeight, nAttributes )

def SetListFont(self, pFaceName=DEFAULT_FONT */, nHeight=DEFAULT_FONT_HEIGHT */, nAttributes=0 */) -> "VOID":
    m_pListBox.CreateFontStd( pFaceName, nHeight, nAttributes )

def SetText(self, text) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.SetText( text )

def SetText(self, text) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.SetText( text )

def ClearText(self, arg1) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.Clear()

def SetTextColor(self, color) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.SetTextColor( color )

def SetEffectColor(self, color) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.SetEffectColor( color )

def SetEffectMode(self, nMode) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.SetEffectMode( nMode )

def SetEffectValue(self, nValue) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.SetEffectValue( nValue )

def SetTextStyle(self, dwStyle) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.SetTextStyle( dwStyle )

def AddItem(self, text, dwData=0 */) -> "INT":
    return m_pListBox.AddItem( text, dwData )

def AddItem(self, text, dwData=0 */) -> "INT":
    return m_pListBox.AddItem( text, dwData )

def InsertItem(self, text, nIndex=-1 */, dwData=0 */) -> "INT":
    return m_pListBox.InsertItem( text, nIndex, dwData )

def InsertItem(self, text, nIndex=-1 */, dwData=0 */) -> "INT":
    return m_pListBox.InsertItem( text, nIndex, dwData )

def RemoveItem(self, nIndex) -> "VOID":
    m_pListBox.RemoveItem( nIndex )

def ChangeItem(self, text, nIndex, dwData) -> "VOID":
    m_pListBox.ChangeItem( text, nIndex, dwData )

def ChangeItem(self, text, nIndex, dwData) -> "VOID":
    m_pListBox.ChangeItem( text, nIndex, dwData )

def ClearAllItems(self, arg1) -> "VOID":
    m_pListBox.ClearAllItems()
    ClearText()

def SelectItem(self, nIndex, bSelect=True */) -> "VOID":
    m_pListBox.SelectItem( nIndex, bSelect )

    if bSelect:
        SetText( GetItemText( nIndex ).c_str() )
    else:
        ClearText()

def SetItemHeight(self, nHeight) -> "VOID":
    m_pListBox.SetItemHeight( nHeight )

def SetMaxVisibleItems(self, nCount) -> "VOID":
    m_pListBox.SetMaxVisibleItems( nCount )

def SetTopItem(self, nIndex) -> "VOID":
    m_pListBox.SetTopItem( nIndex )

def SetSelectedMaskColor(self, uRed, uGreen, uBlue, uAlpha) -> "VOID":
    m_pListBox.SetSelectedMaskColor( uRed, uGreen, uBlue, uAlpha )

def SetSelectedTextColor(self, color) -> "VOID":
    m_pListBox.SetSelectedTextColor( color )

def SetListTextColor(self, color) -> "VOID":
    m_pListBox.SetTextColor( color )

def SetListEffectColor(self, color) -> "VOID":
    m_pListBox.SetEffectColor( color )

def SetListTextStyle(self, dwStyle) -> "VOID":
    m_pListBox.SetTextStyle( dwStyle )

def SetListEffectMode(self, nMode) -> "VOID":
    m_pListBox.SetEffectMode( nMode )

def SetListEffectValue(self, nValue) -> "VOID":
    m_pListBox.SetEffectValue( nValue )

def AddSurface(self, surface) -> "VOID":
    m_pImpl.AddSurface( surface )

def AddStaticBoxSurface(self, surface) -> "VOID":
    if m_bStaticBoxDisabled:
        return

    m_pStaticBox.AddSurface( surface )

def AddLIstBoxSurface(self, surface) -> "VOID":
    m_pListBox.AddSurface( surface )

def AddListBoxMaskSurface(self, surface) -> "VOID":
    m_pListBox.AddMaskSurface( surface )

def AddSurfaceButtonUp(self, Surface) -> "VOID":
    m_pButton.AddSurfaceUp( Surface )

def AddSurfaceButtonDown(self, Surface) -> "VOID":
    m_pButton.AddSurfaceDown( Surface )

def AddSurfaceButtonFocus(self, Surface) -> "VOID":
    m_pButton.AddSurfaceFocus( Surface )

def AddSurfaceButtonDisabled(self, Surface) -> "VOID":
    m_pButton.AddSurfaceDisabled( Surface )

#//////////////////////////////////////////////////////////////////////////////
# Signals

def SigSelected(self, arg1) -> "CSignal_v1<INT>":
    return m_pImpl.m_SigSelected

def SigListToggled(self, arg1) -> "CSignal_v2<BOOL,CComponent*>":
    return m_pImpl.m_SigListToggled

#//////////////////////////////////////////////////////////////////////////////
# Implementation

def CalcSubRect(self, pStaticRect, pButtonRect, pListRect, rtCombo, nMarginX, nMarginY, nButtonWidth, nButtonHeight, nListHeight) -> "VOID":
    pStaticRect.left = nMarginX
    pStaticRect.top = nMarginY
    pStaticRect.right = rtCombo.GetWidth() - nButtonWidth - 2 * nMarginX
    pStaticRect.bottom = rtCombo.GetHeight() - nMarginY

    pButtonRect.left = pStaticRect.right + nMarginX
    pButtonRect.top = ( ( rtCombo.GetHeight() - nButtonHeight ) / 2 )
    pButtonRect.right = pButtonRect.left + nButtonWidth
    pButtonRect.bottom = pButtonRect.top + nButtonHeight

    pListRect.left = 0
    pListRect.top = rtCombo.GetHeight()
    pListRect.right = rtCombo.GetWidth()
    pListRect.bottom = pListRect.top + nListHeight

#//////////////////////////////////////////////////////////////////////////////
# Callbacks

def OnSetOptions(self, options) -> "VOID":
    suboptions = options
    CRectangle rtStatic, rtButton, rtList

    nMarginX = 0, nMarginY = 0, nTextMarginX = 0, nVisibleCount = 1
    nButtonWidth = COMBOBOX_DEFAULT_BUTTON_WSIZE, nButtonHeight = COMBOBOX_DEFAULT_BUTTON_WSIZE, nListHeight = COMBOBOX_DEFAULT_LIST_HSIZE
    bDisableStaticBox = False

    if suboptions.Exists( "margin_x" ):
        nMarginX = suboptions.GetValueAsInt( "margin_x" )
    if suboptions.Exists( "margin_y" ):
        nMarginY = suboptions.GetValueAsInt( "margin_y" )
    if suboptions.Exists( "list_height" ):
        nListHeight = suboptions.GetValueAsInt( "list_height" )
    if suboptions.Exists( "combo_button_width" ):
        nButtonWidth = suboptions.GetValueAsInt( "combo_button_width" )
    if suboptions.Exists( "combo_button_height" ):
        nButtonHeight = suboptions.GetValueAsInt( "combo_button_height" )
    if suboptions.Exists("text_margin_x"):
        nTextMarginX = suboptions.GetValueAsInt("text_margin_x")
    if suboptions.Exists("disable_staticbox"):  # does not work yet
        bDisableStaticBox = suboptions.GetValueAsBool("disable_staticbox")

    CalcSubRect( rtStatic, rtButton, rtList, GetClientRect(), nMarginX, nMarginY, nButtonWidth, nButtonHeight, nListHeight )

    # StaticBox
    suboptions.RemoveOption( "x" )
    suboptions.RemoveOption( "y" )
    suboptions.RemoveOption( "width" )
    suboptions.RemoveOption( "height" )
    suboptions.RemoveOption( "surface" )
    suboptions.RemoveOption( "margin_x" )
    suboptions.RemoveOption( "margin_y" )

    suboptions.AddOption( "x", rtStatic.left )
    suboptions.AddOption( "y", rtStatic.top )
    suboptions.AddOption( "width", rtStatic.GetWidth() )
    suboptions.AddOption( "height", rtStatic.GetHeight() )

    if suboptions.Exists( "static_surface" ):
        suboptions.AddOption( "surface", suboptions.GetValue( "static_surface" ) )

    if bDisableStaticBox:
        m_bStaticBoxDisabled = True

        m_pStaticBox.Show(False)
        m_pStaticBox.Enable(False)

        NTL_DELETE(m_pStaticBox)
    else:
        m_pStaticBox.SigSetOptions()(suboptions)

    # ListBox
    suboptions.RemoveOption( "x" )
    suboptions.RemoveOption( "y" )
    suboptions.RemoveOption( "width" )
    suboptions.RemoveOption( "height" )
    suboptions.RemoveOption( "surface" )
    suboptions.RemoveOption( "text_style" )

    suboptions.AddOption( "x", rtList.left )
    suboptions.AddOption( "y", rtList.top )
    suboptions.AddOption( "width", rtList.GetWidth() )
    suboptions.AddOption( "height", rtList.GetHeight() )
    suboptions.AddOption( "margin_x", nMarginX )
    suboptions.AddOption( "margin_y", nMarginY )
    suboptions.AddOption( "text_margin_x", nTextMarginX)

    if suboptions.Exists("scrollbar_margin_x"):
        suboptions.AddOption("scrollbar_margin_x", suboptions.GetValue("scrollbar_margin_x"))

    if suboptions.Exists( "list_text_style" ):
        suboptions.AddOption( "text_style", suboptions.GetValue( "list_text_style" ) )

    if suboptions.Exists( "list_surface" ):
        suboptions.AddOption( "surface", suboptions.GetValue( "list_surface" ) )

    if suboptions.Exists( "scroll_button_width" ):
        suboptions.AddOption( "button_width", suboptions.GetValue( "scroll_button_width" ) )
    if suboptions.Exists( "scroll_button_height" ):
        suboptions.AddOption( "button_height", suboptions.GetValue( "scroll_button_height" ) )

    m_pListBox.SigSetOptions()( suboptions )

    # Button
    suboptions.RemoveOption( "x" )
    suboptions.RemoveOption( "y" )
    suboptions.RemoveOption( "width" )
    suboptions.RemoveOption( "height" )
    suboptions.RemoveOption( "surface" )
    suboptions.RemoveOption( "text" )

    suboptions.AddOption( "x", rtButton.left )
    suboptions.AddOption( "y", rtButton.top )
    suboptions.AddOption( "width", rtButton.GetWidth() )
    suboptions.AddOption( "height", rtButton.GetHeight() )

    if suboptions.Exists( "button_text" ):
        suboptions.AddOption( "text", suboptions.GetValue( "button_text" ) )

    m_pButton.SigSetOptions()( suboptions )

END_GUI
