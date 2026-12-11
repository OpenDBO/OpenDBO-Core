# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Shape.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSToolDefine import *  # noqa: F403 (it is fine)


CTSDoc = object  # forward declaration (python: "what is a forward declaration")
CTSView = object  # forward declaration (python: "what is a forward declaration")


HANDLE_DRAG_TEXT = -2


#////////////////////////////////////////////////////////////////////////
#
#	CShape
#
#////////////////////////////////////////////////////////////////////////


class CShape(CObject):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Member variables
        # protected:  (we are all consenting adults here)
    # 자신의 영역
    self.m_ptOrigin: "CPoint" = None

    # Dragging 관련 멤버 변수들
    self.m_bDragging: "bool" = None
    self.m_ptDragPoint: "CPoint" = None
    self.m_hDragHandle: "HSHAPE" = None
    self.m_ptLastPoint: "CPoint" = None

    # Zombie
    self.m_bZombie: "bool" = None

    # Constructions and Destructions
    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def GetCurPosition(self) -> "CPoint":
        return m_ptOrigin
    def GetBoundBox(self) -> "CRect":
        return CRect()
    def GetMinSize(self) -> "CSize":
        return CSize()
    def GetMaxSize(self) -> "CSize":
        return CSize(5000, 5000)
    def GetIdealSize(self) -> "CSize":
        return CSize(100, 100)

    def GetHandleAt(self, point) -> "HSHAPE": ...
    def GetHandleCursor(self, handle) -> "HCURSOR": ...
    def GetHandlesCount(self) -> "int":
        return 0
    def GetHandlePoint(self, handle) -> "CPoint": ...

    def Intersects(self, point) -> "bool": ...
    def Intersects(self, rect) -> "bool":
        return False

    def Activate(self, point) -> None:
        return
    def Update(self) -> None:
        return

    def BeginDrag(self, point, handle=-1) -> None: ...
    def Drag(self, point) -> None: ...
    def EndDrag(self) -> None: ...

    def Render(self, pDC) -> None:
        return
    def RenderTracker(self, pDC) -> None: ...

    def MakeZombie(self, bTrue=True) -> None:
        m_bZombie = bTrue
    def IsZombie(self) -> "bool":
        return m_bZombie

    def OnMouseEnter(self, point, nFlags) -> None:
        return
    def OnMouseLeave(self, point, nFlags) -> None:
        return
    def OnMouseMove(self, point, nFlags) -> "HCURSOR": ...

    def Serialize(self, ar) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def GetDoc(self) -> "CTSDoc": ...
    def GetActiveView(self) -> "CTSView": ...

    def SetupTheme(self) -> None:
        return


#////////////////////////////////////////////////////////////////////////
#
#	CTypedPtrList
#
#////////////////////////////////////////////////////////////////////////


ShapeList = CTypedPtrList<CObList, CShape>
