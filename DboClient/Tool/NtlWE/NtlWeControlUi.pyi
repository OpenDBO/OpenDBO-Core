# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWeControlUi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWeControlUi.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from NtlWeController import *  # noqa: F403 (it is fine)

class CNtlWeControlUi:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_pActiveController: "CNtlWeController" = None

    self.m_fFov: "float" = None
    self.m_fSpeed: "float" = None
    self.m_fZoom: "float" = None

    # public:  (we are all consenting adults here)
    def Create(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Update(self) -> None:
        m_pActiveController.Update()
    def Destroy(self) -> None: ...

    def SetActiveWeController(self, pController) -> None: ...

    def SetSpeed(self, fSpeed) -> None: ...
    def GetSpeed(self) -> "float":
        return m_fSpeed
    def GetZoomDist(self) -> "float":
        return m_fZoom

    def SetFov(self, fFov) -> None: ...
    def GetFov(self) -> "float":
        return m_fFov
    def SetZoomDist(self, fZoom) -> None: ...
    def SetPosition(self, pPos) -> None: ...

    def GetInstance(self) -> "CNtlWeControlUi": ...

WE_CHARACTER_VIEW = True
