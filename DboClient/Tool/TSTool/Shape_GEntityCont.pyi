# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_GEntityCont.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Shape_GEntityCont.h` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Shape import *  # noqa: F403 (it is fine)


CTSDoc = object  # forward declaration (python: "what is a forward declaration")
CTSView = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CShape_GEntityCont
#
#////////////////////////////////////////////////////////////////////////


class CShape_GEntityCont(CShape):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Declarations
        # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sATTR:
        self.strName: "CString" = None
        self.strValue: "CString" = None

    @dataclass  # was a struct
    class sENTITY:
        self.strType: "CString" = None
        self.strData: "CString" = None

    mapdef_EntityList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_nWidth: "int" = None
    self.m_nHeight: "int" = None

    # Container type
    self.m_nContTypeHeight: "int" = None

    self.m_strContType: "CString" = None

    # protected:  (we are all consenting adults here)
    self.m_pContTypeFont: "CFont" = None
    self.m_ContTypeColor: "COLORREF" = None

    # Container id
    self.m_nContIdHeight: "int" = None
    self.m_strContId: "CString" = None
    self.m_pContIdFont: "CFont" = None
    self.m_ContIdColor: "COLORREF" = None

    # Attr
    self.m_bShowAttr: "bool" = None
    self.m_nAttrHeight: "int" = None
    self.m_nNewAttrHeight: "int" = None
    CArray< sATTR, const sATTR& > m_AttrList
    self.m_pAttrFont: "CFont" = None
    self.m_AttrColor: "COLORREF" = None

    # Entity
    self.m_bShowEntity: "bool" = None
    self.m_nEntityHeight: "int" = None
    self.m_nNewEntityHeight: "int" = None
    CArray< sENTITY, const sENTITY& > m_EntityList
    self.m_pEntityFont: "CFont" = None
    self.m_EntityColor: "COLORREF" = None

    # Attr와 Entity의 분류자
    self.m_nSeperatorNameHeight: "int" = None
    self.m_pSeperatorNameFont: "CFont" = None
    self.m_SeperatorNameColor: "COLORREF" = None

    # 윤곽선
    self.m_FillColor: "COLORREF" = None
    self.m_LineColor: "COLORREF" = None

    # 높이값 계산 공간
    self.m_aHeightList = [None] * 128  # was int[128]

    # Constructions and Destructions
    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def __init__(self, point, strType): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    # Shapes
    def GetBoundBox(self) -> "CRect": ...

    def GetHandlesCount(self) -> "int":
        return 4
    def GetHandlePoint(self, handle) -> "CPoint": ...

    def GetContType(self) -> "CString": ...

    def Intersects(self, rect) -> "bool": ...

    def Activate(self, point) -> None: ...

    def Drag(self, point) -> None: ...

    def Render(self, pDC) -> None: ...
    def RenderTracker(self, pDC) -> None: ...

    def Serialize(self, ar) -> None: ...

    # Container id
    def GetContID(self) -> "NTL_TS_TC_ID": ...
    def EditContId(self) -> None: ...

    # Container Attr
    def GetAttrList(self) -> "CArray<sATTR, const sATTR&>":
        return m_AttrList
    def HasAttr(self, strName) -> "bool": ...
    def GetAttr(self, strName) -> "CString": ...
    def GetAttrString(self) -> "CString": ...
    def SetAttr(self, nIndex, sATTR) -> None: ...
    def SetAttr(self, strName, strValue) -> None: ...
    def SetAttrString(self, strString) -> None: ...
    def EditAttr(self, nIndex) -> None: ...
    def AddAttr(self, strName, strValue, bAutoEdit=False, nIndex=-1) -> None: ...
    def RemoveAttr(self, nIndex) -> None: ...
    def RemoveAttr(self, strName) -> None: ...
    def GetProperty(self, clProperty) -> None:
        return

    # Container entity
    def GetEntityListPtr(self) -> "CArray<sENTITY, const sENTITY&>":
        return &m_EntityList
    def GetEntityList(self) -> "CArray<sENTITY, const sENTITY&>":
        return m_EntityList
    def SetEntity(self, nIndex, sEntity) -> None: ...
    def EditEntity(self, nIndex) -> None: ...
    def AddEntity(self, strType, strData, bAutoEdit=False, nIndex=-1) -> None: ...
    def RemoveEntity(self, nIndex) -> None: ...
    def GetEntityProperty(self, nIndex, clProperty) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # Shapes
    def SetupTheme(self) -> None: ...

    def GetMinSize(self) -> "CSize": ...
    def GetMaxSize(self) -> "CSize": ...
    def GetIdealSize(self) -> "CSize": ...
    def AdjustSize(self) -> None: ...

    def UpdateHeightInfo(self) -> None: ...

    # Container type
    def GetContTypeRect(self) -> "CRect": ...

    # Container id
    def GetContIdFont(self) -> "CFont": ...
    def GetContIdRect(self) -> "CRect": ...

    # Container Attr
    def GetAttrFont(self, nIndex) -> "CFont": ...
    def GetAttrCount(self) -> "int":
        return m_AttrList.GetSize()
    def GetAttrAt(self, point) -> "int": ...
    def GetAttrSeperatorNameRect(self) -> "CRect": ...
    def GetAttrRect(self, nIndex) -> "CRect": ...
    def GetNewAttrRect(self) -> "CRect": ...

    # Container entity
    def GetEntityFont(self, nIndex) -> "CFont": ...
    def GetEntityCount(self) -> "int":
        return m_EntityList.GetSize()
    def GetEntityAt(self, point) -> "int": ...
    def GetEntitySeperatorNameRect(self) -> "CRect": ...
    def GetEntityRect(self, nIndex) -> "CRect": ...
    def GetNewEntityRect(self) -> "CRect": ...

    # Edit
    def ShowContAttrEditBox(self) -> None:
        return
    def ShowEntityAttrEditBox(self, nIdx) -> None: ...
    def ShowEntityAttrAddBox(self) -> None:
        return


def GetContType(self) -> "CString":
    return m_strContType

def GetContID(self) -> "NTL_TS_TC_ID":
    return m_strContId.IsEmpty() ? NTL_TS_T_ID_INVALID : atoi( m_strContId.GetString() )


# template<> void AFXAPI SerializeElements<CShape_GEntityCont::sATTR>( CArchive &ar, CShape_GEntityCont::sATTR* pData, INT_PTR nCount )  (duck typing has entered the chat)
# template<> void AFXAPI SerializeElements<CShape_GEntityCont::sENTITY>( CArchive &ar, CShape_GEntityCont::sENTITY* pData, INT_PTR nCount )  (duck typing has entered the chat)
