# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/PropertyListCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/PropertyListCtrl.h` (259 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_PROPERTYLISTCTRL1_H__466FB4EF_6072_11D3_A7E3_006008C8B630__INCLUDED_)  (preprocessor? i barely know her)
AFX_PROPERTYLISTCTRL1_H__466FB4EF_6072_11D3_A7E3_006008C8B630__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# PropertyListCtrl.h : header file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright ?1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from PropertyItem import *  # noqa: F403 (it is fine)

CPropertyItemManager = object  # forward declaration (python: "what is a forward declaration")

#///////////////////////////////////////////////////////////////////////////
# CPropertyListCtrl

class CPropertyListCtrl(CListBox):
    def __init__(self, d): ...
    self.operator = (const CPropertyListCtrl& d)

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    def SetPropertyItemManager(self, pPropertyItemManager) -> None: ...
    def GetPropertyItem(self, nIndex) -> "CPropertyItem": ...

    # Operations
    def InsertPropertyItem(self, pPropertyItem, nIndex=0) -> None: ...
    def ResetContent(self) -> None: ...
    def ShowInPlaceControl(self, bShow=True) -> None: ...
    def Refresh(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoCollapse(self, pPropertyItemTab, nItem) -> None: ...
    def DoExpand(self, pPropertyItemTab, nItem) -> None: ...

    def DoCollapseExpand(self, nItem, pPropertyItem=None) -> None: ...

    def GetItemValueRect(self, rect) -> None: ...
    def SetCurrentData(self) -> "bool": ...

    def NoInPlaceControl(self) -> None: ...

    def LookupPropertyItem(self, nStartChar) -> "bool": ...
    def FindPropertyItem(self, nStartChar, nFromIndex, nCount) -> "int": ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CPropertyListCtrl)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def MeasureItem(self, lpMeasureItemStruct) -> None: ...
    def CompareItem(self, lpCompareItemStruct) -> "int": ...
    # protected:  (we are all consenting adults here)
    def PreSubclassWindow(self) -> None: ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CPropertyListCtrl)
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnSelChange(self) -> "afx_msg void": ...
    def OnSetData(self, wParam, lParam) -> "afx_msg LRESULT": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # Data
        # private:  (we are all consenting adults here)
    self.m_nSelectedItem: "int" = None
    self.m_pWndInPlaceControl: "CWnd" = None

    self.m_pPropertyItemManager: "CPropertyItemManager" = None

    # friend class CPropertyItemManager  (python has no friends)

def __del__(self):
    del m_pWndInPlaceControl

def InsertPropertyItem(self, pPropertyItem, nIndex) -> None:
    ASSERT(pPropertyItem != None)
    InsertString(nIndex, pPropertyItem)

def MeasureItem(self, lpMeasureItemStruct) -> None:
    pass  # TODO(snake): port the rest of this

def CompareItem(self, lpCompareItemStruct) -> "int":
    return 0

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemManager

class CPropertyItemManager:
    def __init__(self, d): ...
    self.operator = (const CPropertyItemManager& d)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Attributes
    def GetCategoryTab(self, nIndex) -> "CPropertyItemCategory": ...

    # Operations
    def AddNewTab(self, pStrTabName) -> "CPropertyItemCategory": ...
    def InitControl(self, pWndPropertyListCtrl) -> None: ...

    def OnDataChanged(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None: ...
    def OnLButtonDblClick(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None: ...
    def OnLButtonDown(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None: ...

    @abstractmethod
    def SetData(self, pData) -> "bool": ...
    @abstractmethod
    def GetData(self, pData) -> "bool": ...

    # Data
    # protected:  (we are all consenting adults here)
    CPropertyTypedPtrList<CObList, CPropertyItemCategory*> m_listPropertyItemTabs

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnDataChanged(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None:
    pass  # TODO(snake): port the rest of this
def OnLButtonDblClick(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None:
    pass  # TODO(snake): port the rest of this
def OnLButtonDown(self, pPropertyItem, pWndPropertyListCtrl, nIndex) -> None:
    pass  # TODO(snake): port the rest of this

#///////////////////////////////////////////////////////////////////////////
BEGIN_PROPERTY_TAB_IDNAME = lambda idTabName, enabled: None
{ \
pNewTab = AddNewTab(LoadString(idTabName)); \
pNewTab.SetEnabled(enabled); \
pPropertyItem: "CPropertyItem" = None
PROPERTY_ITEM_IDNAME = lambda id, class_name, idItemName, enabled: None
pPropertyItem = class_name(LoadString(idItemName)); \
pPropertyItem.SetEnabled(enabled); \
pPropertyItem.SetPropertyID(id);\
pNewTab.AddPropertyItem(pPropertyItem)

BEGIN_PROPERTY_TAB = lambda tabName, enabled: None
{ \
pNewTab = AddNewTab(tabName); \
pNewTab.SetEnabled(enabled); \
pPropertyItem: "CPropertyItem" = None
PROPERTY_ITEM = lambda id, class_name, itemName, enabled: None
pPropertyItem = class_name(itemName); \
pPropertyItem.SetEnabled(enabled); \
pPropertyItem.SetPropertyID(id);\
pNewTab.AddPropertyItem(pPropertyItem)
END_PROPERTY_TAB = lambda : None

BEGIN_ITERATE_PROPERTY_ITEMS = lambda : None
pos = m_listPropertyItemTabs.GetHeadPosition(); \
while pos != None:
    \
{ \
pPropertyItemTab = m_listPropertyItemTabs.GetNext(pos); \
posItem = pPropertyItemTab.GetHeadPosition(); \
while posItem != None:
    \
{ \
pPropertyItem = pPropertyItemTab.GetNext(posItem); \
match pPropertyItem.GetPropertyID():
    \
    SET_ITEM_STRING = lambda id, string: None
    case id:
        \
    CPropertyItemString(pPropertyItem).SetData(string); \
    break
    GET_ITEM_STRING = lambda id, string: None
    case id:
        \
    string = CPropertyItemString(pPropertyItem).GetData(); \
    break
    SET_ITEM_LIST = lambda id, item: None
    case id:
        \
    CPropertyItemList(pPropertyItem).SetData(item); \
    break
    GET_ITEM_LIST = lambda id, item: None
    case id:
        \
    CPropertyItemList(pPropertyItem).GetData(item); \
    break
    END_ITERATE_PROPERTY_ITEMS = lambda : None
    case _:
        \
\
\

#///////////////////////////////////////////////////////////////////////////

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemManagerAdaptable

class CPropertyItemManagerAdaptable(CPropertyItemManager):
    def __init__(self, d): ...
    self.operator = (const CPropertyItemManagerAdaptable& d)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    def AttachCallBack(self, pCallback) -> None: ...
    def CheckState(self, pWndPropertyListCtrl, nFromControlIndex, nFromPropertyItemID) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_pCallback: "CWnd" = None

def __init__(self):
    m_pCallback = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachCallBack(self, pCallback) -> None:
    m_pCallback = pCallback

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_PROPERTYLISTCTRL1_H__466FB4EF_6072_11D3_A7E3_006008C8B630__INCLUDED_)
