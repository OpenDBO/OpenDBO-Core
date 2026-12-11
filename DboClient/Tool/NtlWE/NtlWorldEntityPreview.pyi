# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldEntityPreview.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldEntityPreview.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CNtlPLCameraRenderTexture = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")


class CNtlWorldEntityPreview:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_pPreviewTexFrame: "RwTexture" = None
    self.m_PreviewTexPanel = [None] * 4  # was RwIm2DVertex[4]
    self.m_pR2T: "CNtlPLCameraRenderTexture" = None

    # public:  (we are all consenting adults here)
    self.m_Rot: "RwV3d" = None
    self.m_Scale: "RwReal" = None

    # public:  (we are all consenting adults here)
    def GetCamera(self) -> "RwCamera": ...
    def SetRotation(self, m_Rot) -> "VOID": ...
    def SetCameraAtObj(self, pNtlPLEntity) -> "VOID": ...

    def Update(self, pNtlPLEntity) -> "VOID": ...
    def Render(self) -> "VOID": ...
