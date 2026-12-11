# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/PathManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/PathManager.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PATHMANAGER_H_  (preprocessor? i barely know her)
_PATHMANAGER_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

#class CPathPoint;
from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)

from gui_particlepath import *  # noqa: F403 (it is fine)
from gui_particle_doc import *  # noqa: F403 (it is fine)

from gui_line_renderer import *  # noqa: F403 (it is fine)

CPathPoint = object  # forward declaration (python: "what is a forward declaration")

class CPathManager:
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def SetControlPoint(self, pCtrlPoint, nCount) -> None: ...

    # SetActive/DeActive
    def SetActivePathItem(self, pValueItem) -> None: ...
    def DeActivePathItem(self) -> None: ...

    # Build Active
    def BuildActivePathItem(self) -> None: ...

    # Update/Save
    def UpdateCurrentPathData(self) -> None: ...
    def SaveCurrentPathData(self) -> None: ...

    # Tooltip
    def ShowToolTip(self, nPosX, nPosY, tcToolTip, bShow=True) -> None: ...

    # Offset이 변경되었을 때 호출
    def RefreshOffsetData(self) -> None: ...

    # Render
    def Render(self) -> None: ...

    # Getter/Setter
    # public:  (we are all consenting adults here)
    def GetCount(self) -> "int": ...
    # Path의 총 시간을 세팅
    def SetTotalTime(self, fTime) -> None: ...

    def GetInstance(self) -> "CPathManager":
        instance: "CPathManager" = None
        return &instance

    #/< Line
    def CreateActivePathLine(self) -> None: ...
    def DestroyActivePathLine(self) -> None: ...

    # protected:  (we are all consenting adults here)
    # Create
    def __init__(self): ...

    def Create(self, nCount) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pPath: "CPathPoint" = None  #/< 점의 렌더 아이템

    self.m_pCtrlPoint: "gui.SCtrlPoint" = None  #/< 현재 Ctrl Point의 Data
    self.m_sPathInfo: "gui.SPathInfo" = None  #/< 패스의 정보
    self.m_GuiPath: "gui.CParticlePath" = None  #/< 라이브러리 패스

    self.m_pActiveValueItem: "gui.CValueItem" = None  #/< 현재 적용중인 Path

    self.m_pStbToolTip: "gui.CStaticBox" = None  #/< ToolTip의 박스

    self.m_pLinePath: "gui.CGuiLine" = None  #/< 패스의 라인

    self.m_nCount: "int" = None  #/< 패스 갯수

def GetPathManager() -> "CPathManager":
    return CPathManager.GetInstance()

# #endif//_PATHMANAGER_H_
