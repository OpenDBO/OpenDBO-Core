# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWeController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWeController.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class CNtlWeController:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_bActive: "bool" = None

    # public:  (we are all consenting adults here)
    @abstractmethod
    def Init(self) -> "VOID": ...

    def Update(self) -> None:
        return
    @abstractmethod
    def UpdateControl(self, fElapsed) -> None: ...
    @abstractmethod
    def DestroyControl(self) -> None: ...

    def SetActive(self, bFlag) -> None:
        m_bActive = bFlag
    @abstractmethod
    def SetFov(self, fFov) -> None: ...
    @abstractmethod
    def SetSpeed(self, fSpeed) -> None: ...
    @abstractmethod
    def SetZoomDist(self, fZoom) -> None: ...
    def SetPosition(self, pPos) -> None:
        return
