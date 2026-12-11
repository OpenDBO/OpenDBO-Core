# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventCompass.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventCompass.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CUpdateEventCompass:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def CreateCompass(self) -> None: ...
    def UpdateCompass(self) -> None: ...
    def RenderCompass(self) -> None: ...
    def RestoreCompass(self) -> None: ...

    # private:  (we are all consenting adults here)
    def CreateTextureCamera(self, world) -> "RwCamera": ...


    # private:  (we are all consenting adults here)
    self.m_pCompassCam: "RwCamera" = None
    self.m_pCompassTex: "RwTexture" = None
    self.m_pCompassTexR2S: "RwTexture" = None
    self.m_CompassVert = [None] * 4  # was RwIm2DVertex[4]
    self.m_CompassGeom = [None] * 4  # was RwIm3DVertex[4]
