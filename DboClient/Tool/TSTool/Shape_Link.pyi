# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_Link.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Shape_Link.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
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
#	CShape_Link
#
#////////////////////////////////////////////////////////////////////////


class CShape_Link(CShape):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Declarations
        # public:  (we are all consenting adults here)
    class AnonymousEnum2990(IntEnum):
        NEW_NODE = 1024

    class eBRANCH_TYPE(IntEnum):
        eBRANCH_TYPE_DEFAULT = auto()
        eBRANCH_TYPE_YES = auto()
        eBRANCH_TYPE_NO = auto()
        eBRANCH_TYPE_ERROR = auto()
        eBRANCH_TYPE_LOGIN = auto()

    class CAnchor:
        # Member variables
        # protected:  (we are all consenting adults here)
        self.m_point: "CPoint" = None

        # public:  (we are all consenting adults here)
        self.pShape: "CShape" = None
        self.dRx: "double" = None
        self.dRy: "double" = None

        # Methods
        # public:  (we are all consenting adults here)
        def GetPoint(self) -> "CPoint":
            return m_point
        def MovePoint(self, point) -> None: ...
        def UpdatePoint(self) -> None: ...

    # Member variables
    # protected:  (we are all consenting adults here)
    # Temp
    self.m_ptTempEnd: "CPoint" = None

    # 생성 여부
    self.m_bCreated: "bool" = None

    # Anchor
    self.m_SrcAnchor: "CAnchor" = None
    self.m_DestAnchor: "CAnchor" = None
    CArray<CPoint, const CPoint&> m_NodeList
    CArray<int, int> m_SegTypeList

    # Branch type
    self.m_eBranchType: "eBRANCH_TYPE" = None

    # BranchName
    self.m_bShowBranchName: "bool" = None
    self.m_strBranchName: "CString" = None
    self.m_BranchNameOffset: "CSize" = None
    self.m_pBranchNameFont: "CFont" = None

    # Shape
    self.m_nPenStyle: "int" = None
    self.m_LineColor: "COLORREF" = None

    # Constructions and Destructions
    # protected:  (we are all consenting adults here)
    def __init__(self):
        m_eBranchType = eBRANCH_TYPE_DEFAULT
        SetupTheme()

    # public:  (we are all consenting adults here)
    def __init__(self, point, pShape): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def GetSrcAnchor(self) -> "CAnchor":
        return m_SrcAnchor
    def GetDestAnchor(self) -> "CAnchor":
        return m_DestAnchor

    def GetHandlesCount(self) -> "int": ...
    def GetHandlePoint(self, handle) -> "CPoint": ...

    def IsCreated(self) -> "bool":
        return m_bCreated

    def GetHandleAt(self, point) -> "HSHAPE": ...

    def Intersects(self, rect) -> "bool": ...

    def Activate(self, point) -> None: ...
    def Update(self) -> None: ...

    def BeginDrag(self, point, handle=-1) -> None: ...
    def Drag(self, point) -> None: ...
    def EndDrag(self) -> None: ...

    def Render(self, pDC) -> None: ...
    def RenderTracker(self, pDC) -> None: ...

    def Serialize(self, ar) -> None: ...

    def DragTemp(self, point) -> None: ...
    def Finish(self, point, pShape) -> None: ...

    def GetBranchType(self) -> "eBRANCH_TYPE": ...
    def SetBranchType(self, eType) -> None: ...

    def GetBranchName(self) -> "CString": ...
    def EditBranchName(self) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def SetupTheme(self) -> None: ...

    # Segment 조작
    def GetSegLength(self, nIndex) -> "double": ...
    def GetSegAngle(self, nIndex) -> "double": ...
    def IntersectsSeg(self, rect, nIndex) -> "bool": ...
    def BreakSeg(self, nIndex, point) -> "int": ...
    def RemoveSeg(self, nIndex) -> None: ...
    def OptimizeSeg(self) -> "bool": ...

    # 좌표 변환
    def SrcTransform(self, p, nCount) -> None: ...
    def DestTransform(self, p, nCount) -> None: ...

    def GetCenterPoint(self) -> "CPoint": ...

    def GetBranchNameRect(self) -> "CRect": ...


def GetBranchType(self) -> "CShape_Link.eBRANCH_TYPE":
    return m_eBranchType

def SetBranchType(self, eType) -> None:
    m_eBranchType = eType
    SetupTheme()

def GetBranchName(self) -> "CString":
    return m_strBranchName
