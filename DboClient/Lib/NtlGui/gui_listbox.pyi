# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_listbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_listbox.h` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CListBox
# Desc: 리스트 박스, 스크롤 기능을 포함.
#
# 2006.02.27 Peessi@hitel.net
#
# To Be Desired:
#	1. Sort 기능 지원.
#	2. Scroll이 라인단위가 아닌 픽셀단위로 되도록.
#	3. 영역 초과부분을 자르고 찍도록.
#//////////////////////////////////////////////////////////////////////////////
# #ifndef __GUI_LISTBOX_H__  (preprocessor? i barely know her)
__GUI_LISTBOX_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)
from gui_listbox_item import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CListBox_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Listbox component
class CListBox(CComponent):
    # public:  (we are all consenting adults here)
    #! Listbox constructor
    def __init__(self, pParent, pSurfaceManager): ...

    def __init__(self, pos, pParent, pSurfaceManager, nMaxVisibleItems=1, nMarginX=0, nMarginY=0, nScrollBarWidth=DEFAULT_SLIDER_WIDTH, bDynamicScrollBar=True): ...

    #: Creates a listbox with max_visible_items visible.
    #: It auto-calculates the height of the listbox.
    def __init__(self, pos, pParent, pSurfaceManager, nMaxVisibleItems, nRowHeight, nMarginX, nMarginY, nScrollBarWidth, bDynamicScrollBar=True): ...

    #! Listbox destructor
    def __del__(self): ...

    #! Attributes:
    #: Returns the number of items in the list box.
    def GetItemCount(self, arg1) -> "INT": ...

    #: Returns all items in the list.
    def GetAllItems(self, arg1) -> "list": ...

    #: Returns all selected items.
    def GetSelectedItems(self, arg1) -> "list": ...
    def GetSelectedItemsText(self, arg1) -> "list": ...
    def GetSelectedItemsIndex(self, arg1) -> "list": ...

    #: Returns selected item. return first selection if MultiSelection is enable;
    def GetSelectedItem(self, arg1) -> "CListBox_Item": ...
    def GetSelectedItemText(self, arg1) -> "str": ...
    def GetSelectedItemIndex(self, arg1) -> "INT": ...

    #: Returns Item at position index.
    def GetItem(self, nIndex) -> "CListBox_Item": ...
    def GetItemText(self, nIndex) -> "str": ...

    #: Returns true if item index is selected. Returns false if it is not selected or if there is an error.
    def IsSelected(self, nIndex) -> "bool": ...

    #: Returns true if the listbox is in multiselection mode.
    def IsMultiSelection(self, arg1) -> "bool": ...

    #: Returns the height of one item.
    def GetItemHeight(self, arg1) -> "INT": ...

    #: Returns the index of the item at the top of the screen.
    def GetTopVisibleItem(self, arg1) -> "INT": ...

    #: Returns number of items maximum visible in listbox (without scrolling)
    def GetMaxVisibleItems(self, arg1) -> "INT": ...

    #: Returns true if a scrollbar is visible in the listbox.
    def HasScrollBar(self, arg1) -> "bool": ...

    #: Returns surface pointer
    def GetSurface(self, arg1) -> "list": ...

    #: Returns ScrollBt
    def GetScrollBar(self, arg1) -> "CScrollBar": ...

    #! Operations:

    def AddItem(self, text, dwData=0) -> "INT": ...
    def AddItem(self, text, dwData=0) -> "INT": ...
    #: Inserts text into the list at index.
    #- If index is negative, text is inserted at the end of the list.
    #- Returns the index of the text
    def InsertItem(self, text, nIndex, dwData=0) -> "int": ...
    def InsertItem(self, text, nIndex, dwData=0) -> "int": ...

    #: Removes and deletes the item at position index.
    #: If index is equal to get_current_item(), a new item gets highlighted and the sig_highlighted() signal is emitted.
    def RemoveItem(self, nIndex) -> "VOID": ...

    #: Remove Seleted Item
    def RemoveSelectedItems(self, arg1) -> "VOID": ...

    #: Remove All Items
    def ClearAllItems(self, arg1) -> "VOID": ...

    #:
    def ClearSelection(self, arg1) -> "VOID": ...

    #: Replaces the item at position index with text.
    def ChangeItem(self, text, nIndex, dwData=0) -> "VOID": ...
    def ChangeItem(self, text, nIndex, dwData=0) -> "VOID": ...

    #: Sets the highlighted item to the item index.
    #: The highlighting is moved and the listbox scrolled as necessary.
    def SelectItem(self, nIndex, bSelect=True) -> "VOID": ...

    #: If select is true, all items get selected, else all get unselected.
    #: This works only in Multi selection mode.
    def SelectAll(self, bSelect=True) -> "VOID": ...

    #: Inverts the selection.
    #: Works only in Multi selection mode.
    def InvertSelection(self, arg1) -> "VOID": ...

    #: Sets the listbox to multiselection if enable is true,
    #: single selection otherwise.
    def SetMultiSelection(self, bEnable=True) -> "VOID": ...

    #: Sets the height of each item.
    def SetItemHeight(self, nHeight) -> "VOID": ...

    #: Sets the number of items maximum visible in listbox (without scrolling)
    def SetMaxVisibleItems(self, nCount) -> "VOID": ...

    #: Scrolls the list box so the item at position index in the list is displayed in the top row of the listbox.
    def SetTopItem(self, nIndex) -> "VOID": ...

    #: Sorts the items in ascending order, if ascending is true, or descending otherwise.
    def Sort(self, bAscending=True) -> "VOID": ...

    #: Sets Text Align
    def SetTextStyle(self, dwStyle) -> "VOID": ...

    #: selection backgroud mask color
    def SetSelectedMaskColor(self, uRed, uGreen, uBlue, uAlpha) -> "VOID": ...

    #: selection text color
    def SetSelectedTextColor(self, color) -> "VOID": ...

    #: text color
    def SetTextColor(self, color) -> "VOID": ...

    #: BackGround Color
    def SetBkColor(self, color) -> "VOID": ...

    #: BackGround Mode
    def SetBkMode(self, nBkMode) -> "VOID": ...

    #: Sets Effect mode
    def SetEffectMode(self, nMode) -> "VOID": ...

    #: Sets Effect color
    def SetEffectColor(self, color) -> "VOID": ...

    #: Sets Effect value
    def SetEffectValue(self, nValue) -> "VOID": ...

    #: listbox layout add surface
    def AddSurface(self, surface) -> "VOID": ...

    def AddMaskSurface(self, surface) -> "VOID": ...

    #: Font Setting
    def CreateFontStd(self, pFaceName, nHeight, nAttributes) -> "VOID": ...

    #! Signals:
    # public:  (we are all consenting adults here)
    #: This signal is emitted when the user highlights a new current item.
    #: The argument is the index of the new item, which is already current.
    def SigHighlighted(self, arg1) -> "CSignal_v1<int>": ...

    #: This signal is emitted when the user clicks on an item or presses return when an item is highlighted.
    #: The argument is the index of the selected item.
    def SigSelected(self, arg1) -> "CSignal_v1<int>": ...

    #: This signal is emitted when the selection set of a listbox changes.
    def SigSelectionChanged(self, arg1) -> "CSignal_v0": ...

    # private:  (we are all consenting adults here)
    #! Implementation:
    def CalcSubRect(self, pScrollBar, nScrollBarWidth, nMarginX, nMarginY) -> "VOID": ...

    #! Callback Function
    def OnSetOptions(self, options) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None

    # protected:  (we are all consenting adults here)
    #! Variables:
    self.m_pScrollBar: "CScrollBar" = None
    self.m_pImpl: "CListBox_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc:
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return

    # friend class CListBox_Generic  (python has no friends)

END_GUI

# #endif
