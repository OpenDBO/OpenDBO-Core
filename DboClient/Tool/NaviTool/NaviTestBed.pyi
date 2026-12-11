# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/NaviTestBed.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/NaviTestBed.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CNaviTestBed:
    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def GetInstance(self) -> "CNaviTestBed":
        instance: "CNaviTestBed" = None
        return &instance

    def Create(self, hWnd, nWidth, nHeight) -> "BOOL": ...
    def Destroy(self) -> None: ...

    def Update(self) -> None: ...
    def Update(self, fTime, fElapsedTime) -> None: ...

    def Render(self) -> None: ...

    def TestBedMsgProc(self, hWnd, message, wParam, lParam) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_fTime: "float" = None
    self.m_fElapsedTime: "float" = None

def GetNaviTestBed() -> "CNaviTestBed":
    return CNaviTestBed.GetInstance()
