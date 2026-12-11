# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_listbox.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_listbox.cpp` (390 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_listbox import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_listbox_generic import *  # noqa: F403 (it is fine)
from gui_component_generic import *  # noqa: F403 (it is fine)
from gui_scrollbar import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#///////////////////////////////////////////////////////////////////////////
# Constructor & Destructor

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent( pParent, pSurfaceManager ), m_pImpl( 0 ), m_pScrollBar( NULL )
    m_pScrollBar = NTL_NEW CScrollBar( CRectangle( 0, 0, 0, 0 ), False, self, pSurfaceManager )
    m_pImpl = NTL_NEW CListBox_Generic( self, True )

    m_SlotSetOptions = SigSetOptions().Connect( self, CListBox.OnSetOptions )


def __init__(self, pos, pParent, pSurfaceManager, nMaxVisibleItems=1 */, nMarginX=0 */, nMarginY=0 */, nScrollBarWidth=DEFAULT_SLIDER_WIDTH */, bDynamicScrollBar=False */):
    super().__init__()  # was a C++ initializer list: CComponent( pos, pParent, pSurfaceManager ), m_pImpl( 0 ), m_pScrollBar( NULL )
    rtScrollBar: "CRectangle" = None
    CalcSubRect( rtScrollBar, nScrollBarWidth, nMarginX, nMarginY )

    m_pScrollBar = NTL_NEW CScrollBar( rtScrollBar, False, self, pSurfaceManager )
    m_pImpl = NTL_NEW CListBox_Generic( self, nMaxVisibleItems, bDynamicScrollBar )

    m_SlotSetOptions = SigSetOptions().Connect( self, CListBox.OnSetOptions )

def __init__(self, pos, pParent, pSurfaceManager, nMaxVisibleItems, nRowHeight, nMarginX, nMarginY, nScrollBarWidth, bDynamicScrollBar=False */):
    super().__init__()  # was a C++ initializer list: CComponent( pos, pParent, pSurfaceManager ), m_pImpl( 0 ), m_pScrollBar( NULL )
    rtListBox = pos
    rtListBox.bottom = pos.top + nMaxVisibleItems * nRowHeight + 2 * nMarginY

    rtScrollBar: "CRectangle" = None
    CalcSubRect( rtScrollBar, nScrollBarWidth, nMarginX, nMarginY )

    m_pScrollBar = NTL_NEW CScrollBar( rtScrollBar, False, self, pSurfaceManager )
    m_pImpl = NTL_NEW CListBox_Generic( self, nMaxVisibleItems, bDynamicScrollBar )

    SetPosition( rtListBox )

    m_SlotSetOptions = SigSetOptions().Connect( self, CListBox.OnSetOptions )

def __del__(self):
    NTL_DELETE( m_pScrollBar )
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def GetItemCount(self, arg1) -> "INT":
    return m_pImpl.GetItemCount()

def GetAllItems(self, arg1) -> "list":
    return m_pImpl.GetAllItems()

def GetSelectedItems(self, arg1) -> "list":
    return m_pImpl.GetSelectedItems()

def GetSelectedItemsText(self, arg1) -> "list":
    return m_pImpl.GetSelectedItemsText()

def GetSelectedItemsIndex(self, arg1) -> "list":
    return m_pImpl.GetSelectedItemsIndex()

def GetSelectedItem(self, arg1) -> "CListBox_Item":
    return m_pImpl.GetSelectedItem()

def GetSelectedItemText(self, arg1) -> "str":
    return m_pImpl.GetSelectedItemText()

def GetSelectedItemIndex(self, arg1) -> "INT":
    return m_pImpl.GetSelectedItemIndex()

def GetItem(self, nIndex) -> "CListBox_Item":
    return m_pImpl.GetItem( nIndex )

def GetItemText(self, nIndex) -> "str":
    return m_pImpl.GetItemText( nIndex )

def IsSelected(self, nIndex) -> "bool":
    return m_pImpl.IsSelected( nIndex )

def IsMultiSelection(self, arg1) -> "bool":
    return m_pImpl.m_bMultiSelection

def GetItemHeight(self, arg1) -> "INT":
    return m_pImpl.m_nRowHeight

def GetTopVisibleItem(self, arg1) -> "INT":
    return m_pImpl.m_nOffsetRow

def GetMaxVisibleItems(self, arg1) -> "INT":
    return m_pImpl.m_nVisibleRowCount

def HasScrollBar(self, arg1) -> "bool":
    return m_pScrollBar.IsVisible()

def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_listSurface

def GetScrollBar(self, arg1) -> "CScrollBar":
    return m_pScrollBar
#///////////////////////////////////////////////////////////////////////////
# Operations:

def AddItem(self, text, dwData=0 */) -> "INT":
    return m_pImpl.AddItem( text, dwData )

def AddItem(self, text, dwData=0 */) -> "INT":
    return m_pImpl.AddItem( text, dwData )

def InsertItem(self, text, nIndex, dwData=0 */) -> "INT":
    return m_pImpl.InsertItem( text, nIndex, dwData )

def InsertItem(self, text, nIndex, dwData=0 */) -> "INT":
    return m_pImpl.InsertItem( text, nIndex, dwData )

def RemoveItem(self, nIndex) -> "VOID":
    m_pImpl.RemoveItem( nIndex )

def RemoveSelectedItems(self, arg1) -> "VOID":
    m_pImpl.RemoveSelectedItems()

def ClearAllItems(self, arg1) -> "VOID":
    m_pImpl.ClearAll()

def ClearSelection(self, arg1) -> "VOID":
    m_pImpl.ClearSelection()

def ChangeItem(self, text, nIndex, dwData=0 */) -> "VOID":
    m_pImpl.ChangeItem( text, nIndex, dwData )

def ChangeItem(self, text, nIndex, dwData=0 */) -> "VOID":
    m_pImpl.ChangeItem( text, nIndex, dwData )

def SelectItem(self, nIndex, bSelect=True */) -> "VOID":
    m_pImpl.SelectAll( False )
    m_pImpl.SelectItem( nIndex, bSelect )

def SelectAll(self, bSelect=True */) -> "VOID":
    m_pImpl.SelectAll( bSelect )

def InvertSelection(self, arg1) -> "VOID":
    m_pImpl.InvertSelection()

def SetMultiSelection(self, bEnable) -> "VOID":
    m_pImpl.SetMultiSelection( bEnable )

def SetItemHeight(self, nHeight) -> "VOID":
    m_pImpl.SetItemHeight( nHeight )

def SetMaxVisibleItems(self, nCount) -> "VOID":
    m_pImpl.SetMaxVisibleItems( nCount )

def SetTopItem(self, nIndex) -> "VOID":
    m_pImpl.SetTopItem( nIndex )

def Sort(self, bAscending) -> "VOID":
    m_pImpl.Sort( bAscending )

def SetTextStyle(self, dwStyle) -> "VOID":
    m_pImpl.m_dwWidthSortStyle = dwStyle
    m_pImpl.DrawItem()

def SetSelectedMaskColor(self, uRed, uGreen, uBlue, uAlpha) -> "VOID":
    m_pImpl.SetSelectedMaskColor( uRed, uGreen, uBlue, uAlpha )

def SetSelectedTextColor(self, color) -> "VOID":
    m_pImpl.SetSelectedTextColor( color )

def SetTextColor(self, color) -> "VOID":
    m_pImpl.SetTextColor( color )

def SetBkColor(self, color) -> "VOID":
    m_pImpl.SetBkColor( color )

def SetBkMode(self, nBkMode) -> "VOID":
    m_pImpl.SetBkMode( nBkMode )

def SetEffectMode(self, nMode) -> "VOID":
    m_pImpl.m_nEffectMode = nMode

def SetEffectColor(self, color) -> "VOID":
    m_pImpl.m_EffectColor = color

def SetEffectValue(self, nValue) -> "VOID":
    m_pImpl.m_nEffectValue = nValue

def AddSurface(self, surface) -> "VOID":
    m_pImpl.AddSurface( surface )

def AddMaskSurface(self, surface) -> "VOID":
    m_pImpl.AddMaskSurface( surface )

def CreateFontStd(self, pFaceName, nHeight, nAttributes) -> "VOID":
    m_pImpl.CreateFont( pFaceName, nHeight, nAttributes )


#///////////////////////////////////////////////////////////////////////////
# Signals:

def SigHighlighted(self, arg1) -> "CSignal_v1<int>":
    return m_pImpl.m_SigHighlighted

def SigSelected(self, arg1) -> "CSignal_v1<int>":
    return m_pImpl.m_SigSelected

def SigSelectionChanged(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigSelectionChanged

#///////////////////////////////////////////////////////////////////////////
# Implementation:
def CalcSubRect(self, pScrollBar, nScrollBarWidth, nMarginX, nMarginY) -> "VOID":
    rtRect = GetClientRect()

    pScrollBar.left = rtRect.right - nScrollBarWidth - nMarginX
    pScrollBar.top = rtRect.top + nMarginY
    pScrollBar.right = rtRect.right - nMarginX
    pScrollBar.bottom = rtRect.bottom - nMarginY

#///////////////////////////////////////////////////////////////////////////
# Callbacks:

def OnSetOptions(self, options) -> "VOID":
    suboptions = options
    suboptions.RemoveOption( "x" )
    suboptions.RemoveOption( "y" )
    suboptions.RemoveOption( "width" )
    suboptions.RemoveOption( "height" )

    rtScrollBar: "CRectangle" = None
    nScrollBarWidth = DEFAULT_SLIDER_WIDTH

    if suboptions.Exists( "slider_width" ):
        nScrollBarWidth = suboptions.GetValueAsInt( "slider_width" )

    CalcSubRect( rtScrollBar, nScrollBarWidth, m_pImpl.m_nMarginX, m_pImpl.m_nMarginY )

    suboptions.AddOption( "x", rtScrollBar.left )
    suboptions.AddOption( "y", rtScrollBar.top )
    suboptions.AddOption( "width", rtScrollBar.GetWidth() )
    suboptions.AddOption( "height", rtScrollBar.GetHeight() )

    if suboptions.Exists( "scroll_button_width" ):
        nButtonWidth = suboptions.GetValueAsInt( "scroll_button_width" )
        suboptions.RemoveOption( "scroll_button_width" )
        suboptions.AddOption( "button_width", nButtonWidth )

    if suboptions.Exists( "scroll_button_height" ):
        nButtonHeight = suboptions.GetValueAsInt( "scroll_button_height" )
        suboptions.RemoveOption( "scroll_button_height" )
        suboptions.AddOption( "button_height", nButtonHeight )

    m_pScrollBar.SigSetOptions()( suboptions )
    m_pScrollBar.SetRange( 0, GetItemCount() - m_pImpl.m_nVisibleRowCount )

    if options.Exists( "item" ):
        nCount = options.Count( "item" )
        for i in range(0, nCount):
            AddItem( options.GetValue( "item", i ).c_str() )

END_GUI
