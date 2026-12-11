# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSDoc.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSMng import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)
from TSProject import *  # noqa: F403 (it is fine)
from TSTrigger import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CTSDoc
#
#////////////////////////////////////////////////////////////////////////


class CTSDoc(CDocument):
    # protected:  (we are all consenting adults here)
    def DECLARE_DYNCREATE(self, arg1):
        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this

            # Member variables
            # protected:  (we are all consenting adults here)
    self.s_pInstance: "CTSDoc" = None

    self.m_clTSMng: "CTSMng" = None

    self.m_clTheme: "CTheme" = None

    self.c_nExtentX: "int" = None
    self.c_nExtentY: "int" = None

    self.m_TSProject: "CTSProject" = None
    self.m_eSelGroupType: "eSEL_GROUP_TYPE" = None
    self.m_pTSSelGroup: "CTSGroup" = None

    # Constructions and Destructions
    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def OnNewDocument(self) -> "BOOL": ...
    def OnOpenDocument(self, lpszPathName) -> "BOOL": ...

    def Serialize(self, ar) -> None: ...

    def DeleteContents(self) -> None: ...

    def GetInstance(self) -> "CTSDoc":
        return s_pInstance

    def GetTheme(self) -> "CTheme":
        return m_clTheme

    def GetExtentX(self) -> "int":
        return c_nExtentX
    def GetExtentY(self) -> "int":
        return c_nExtentY

    def GetProjectObject(self) -> "CTSProject": ...

    def IsProjectLoaded(self) -> "bool": ...

    def GetProjectMode(self) -> "DWORD": ...

    def GetSelGroupType(self) -> "eSEL_GROUP_TYPE": ...
    def GetSelGroup(self) -> "CTSGroup":
        return m_pTSSelGroup

    def SelMainGroup(self) -> None: ...
    def SelExceptGroup(self, tgID) -> None: ...
    def UnSelGroup(self) -> None: ...

    def GetShapeAt(self, point) -> "CShape": ...
    def GetShapesInRect(self, rect, ShapeList) -> None: ...

    def MakeShapesBounds(self, rect) -> None: ...

    def AddShape(self, pShape) -> None: ...
    def AddLinkShape(self, pShape) -> None: ...
    def AddContainerShape(self, pShape) -> None: ...
    def AddNoteShape(self, pShape) -> None: ...
    def RemoveShape(self, pShape) -> None: ...

    def Render(self, pDC) -> None: ...

    def OnShapeChange(self, pShape=None) -> None: ...

    def OnCreateProject(self) -> None: ...
    def OnOpenProject(self) -> None: ...
    def OnSaveProject(self) -> None: ...
    def OnCloseProject(self) -> None: ...
    def OnExportTrigger(self) -> None: ...
    def OnExportTriggerAll(self) -> None: ...

    def OnEncryptionTrigger(self) -> None: ...

    def OnExportEventor(self) -> None: ...

    def OnListReload(self) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def UpdateConstraints(self, pShape) -> None: ...
    def Unselect(self, pShape=None) -> None: ...

    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif


def GetProjectObject(self) -> "CTSProject":
    return &m_TSProject
