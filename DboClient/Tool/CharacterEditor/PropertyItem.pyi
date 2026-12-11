# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/PropertyItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/PropertyItem.h` (342 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(_PROPERTYITEM_H)  (preprocessor? i barely know her)
_PROPERTYITEM_H = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# PropertyItem.h : header file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright ?1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from PropertyList import *  # noqa: F403 (it is fine)
from SmartString import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# CPropertyItem

class CPropertyItem(CObject):
    def __init__(self, d): ...
    self.operator = (const CPropertyItem& d)

    # protected:  (we are all consenting adults here)
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pStrName=None): ...
    def __del__(self): ...

    # Attributes
    def GetName(self) -> "CString": ...
    def SetName(self, pStrName) -> None: ...

    def GetEnabled(self) -> "bool": ...
    def SetEnabled(self, bEnable=True) -> "bool": ...

    def GetPropertyID(self) -> "BYTE": ...
    def SetPropertyID(self, nPropertyID) -> None: ...

    # Operations
    def DrawValue(self, pDC, rect) -> None: ...
    def CreateInPlaceControl(self, pWndParent, rect, pWndInPlaceControl) -> None: ...
    def SetData(self, pWndInPlaceControl) -> None: ...

    # protected:  (we are all consenting adults here)
    def DestroyInPlaceControl(self, pWndInPlaceControl) -> None: ...

    # Data
    # private:  (we are all consenting adults here)
    self.m_strName: "CString" = None
    self.m_bEnabled: "bool" = None
    self.m_nPropertyID: "BYTE" = None

def __init__(self, pStrName):
    m_strName = pStrName
    m_bEnabled = True
    m_nPropertyID = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetName(self) -> "CString":
    return m_strName

def SetName(self, pStrName) -> None:
    m_strName = pStrName

def GetEnabled(self) -> "bool":
    return m_bEnabled

def GetPropertyID(self) -> "BYTE":
    return m_nPropertyID

def SetPropertyID(self, nPropertyID) -> None:
    m_nPropertyID = nPropertyID

def DrawValue(self, pDC, rect) -> None:
    pass  # TODO(snake): port the rest of this

def SetData(self, pWndInPlaceControl) -> None:
    pass  # TODO(snake): port the rest of this

#///////////////////////////////////////////////////////////////////////////
# CListPropertyItems

CListPropertyItems = CPropertyTypedPtrList<CObList, CPropertyItem>

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemCategory

class CPropertyItemCategory(CPropertyItem):
    def __init__(self, d): ...
    self.operator = (const CPropertyItemCategory& d)

    # protected:  (we are all consenting adults here)
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pStrName=None): ...
    def __del__(self): ...

    # Attributes
    def AddPropertyItem(self, pPropertyItem) -> None: ...

    def GetChildrenVisible(self) -> "bool": ...
    def SetChildrenVisible(self, bVisible=True) -> None: ...

    def GetListPropertyItems(self) -> "CListPropertyItems": ...

    def GetNumberItems(self) -> "int": ...
    def GetNumberEnabledItems(self) -> "int": ...

    def GetHeadPosition(self) -> "POSITION": ...

    # Operations
    def GetNext(self, rPosition) -> "CPropertyItem": ...
    def GetPropertyItem(self, nPropertyID) -> "CPropertyItem": ...

    # Data
    # private:  (we are all consenting adults here)
    self.m_listPropertyItems: "CListPropertyItems" = None
    self.m_bChildrenVisible: "bool" = None

def __init__(self, pStrName):
    super().__init__()  # was a C++ initializer list: CPropertyItem(pStrName)
    m_bChildrenVisible = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetListPropertyItems(self) -> "CListPropertyItems":
    return &m_listPropertyItems

def AddPropertyItem(self, pPropertyItem) -> None:
    m_listPropertyItems.AddTail(pPropertyItem)

def GetChildrenVisible(self) -> "bool":
    return m_bChildrenVisible

def SetChildrenVisible(self, bVisible) -> None:
    m_bChildrenVisible = bVisible

def GetNumberItems(self) -> "int":
    return m_listPropertyItems.GetCount()

def GetHeadPosition(self) -> "POSITION":
    return m_listPropertyItems.GetHeadPosition()

def GetNext(self, rPosition) -> "CPropertyItem":
    return m_listPropertyItems.GetNext(rPosition)

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemString

class CPropertyItemString(CPropertyItem):
    def __init__(self, d): ...
    self.operator = (const CPropertyItemString& d)

    # protected:  (we are all consenting adults here)
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pStrName=None): ...
    def __del__(self): ...

    # Attributes
    def GetData(self) -> "CString": ...
    def SetData(self, strText) -> None: ...

    # Operations
    def DrawValue(self, pDC, rect) -> None: ...
    def CreateInPlaceControl(self, pWndParent, rect, pWndInPlaceControl) -> None: ...
    def SetData(self, pWndInPlaceControl) -> None: ...

    # Data
    # private:  (we are all consenting adults here)
    self.m_strText: "CString" = None

def __init__(self, pStrName):
    super().__init__()  # was a C++ initializer list: CPropertyItem(pStrName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetData(self) -> "CString":
    return m_strText

def SetData(self, strText) -> None:
    m_strText = strText

def DrawValue(self, pDC, rect) -> None:
    pDC.DrawText(m_strText, rect, DT_SINGLELINE|DT_VCENTER)

CInPlaceComboBoxImp = object  # forward declaration (python: "what is a forward declaration")

#///////////////////////////////////////////////////////////////////////////
# CPropertyItemList

class CPropertyItemList(CPropertyItem):
    def __init__(self, d): ...
    self.operator = (const CPropertyItemList& d)

    # protected:  (we are all consenting adults here)
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pStrName=None): ...
    def __del__(self): ...

    # Attributes
    # template <class ctype>  (duck typing has entered the chat)
    def GetData(self, nItem) -> None:
        nItem = ctype(m_nItem)

    def GetData(self, nItem) -> None: ...

    # template <class ctype>  (duck typing has entered the chat)
    def SetData(self, nItem) -> None:
        m_nItem = int(nItem)

    def GetItemData(self, nItem) -> "LPCTSTR": ...

    # Operations
    def DrawValue(self, pDC, rect) -> None: ...
    def CreateInPlaceControl(self, pWndParent, rect, pWndInPlaceControl) -> None: ...
    def SetData(self, pWndInPlaceControl) -> None: ...

    def SetItemListData(self, pWndInPlaceControl) -> None: ...

    # Data
    # private:  (we are all consenting adults here)
    self.m_nItem: "int" = None

def __init__(self, pStrName):
    super().__init__()  # was a C++ initializer list: CPropertyItem(pStrName)
    m_nItem = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetData(self, nItem) -> None:
    nItem = ToBool(m_nItem)

def GetItemData(self, nItem) -> "LPCTSTR":
    return None

def DrawValue(self, pDC, rect) -> None:
    pDC.DrawText(GetItemData(m_nItem), -1, rect, DT_SINGLELINE|DT_VCENTER)

#///////////////////////////////////////////////////////////////////////////

BEGIN_LIST_ITEM_DATA_TYPE = lambda new_class: None
class new_class(CPropertyItemList \):
    { \
new_class(const new_class& d); \
operator = (const new_class& d); \
\
new_class(LPCTSTR pStrName = None) : CPropertyItemList(pStrName)
virtual ~new_class()
virtual LPCTSTR GetItemData(int nItem) const; \
\
m_data = [None] * 0  # was CSmartString[]
\
\
CSmartString new_class.m_data[] = [  # initializer list, now a list
    ID_STRING_ITEM_DATA = lambda idString: None
    def CSmartString(idString):
        LPCTSTR_STRING_ITEM_DATA = lambda string: None
        def CSmartString(string):
            END_LIST_ITEM_DATA_TYPE = lambda new_class: None
            ]
        \
LPCTSTR new_class.GetItemData(int nItem) const \
{ \
return nItem < len(new_class.m_data)/len(CSmartString) ? LPCTSTR(m_data[nItem]) : None; \

#///////////////////////////////////////////////////////////////////////////

# #endif // !defined(_PROPERTYITEM_H)
