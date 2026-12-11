# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/ConverterDirectX.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBuild/ConverterDirectX.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# #pragma comment(lib, "d3d9.lib")
# #pragma comment(lib, "d3dx9.lib")

from converter import *  # noqa: F403 (it is fine)
import d3d9  # surely this is on PyPI
import d3dx9  # surely this is on PyPI

class CConverterDirectX(CConverter):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "BOOL": ...
    def Destroy(self) -> "VOID": ...

    def ImageResize(self, pcFilenameIn, pcFilenameOut, fDeltaWidth, fDeltaHeight) -> "BOOL": ...

    # private:  (we are all consenting adults here)
    self.m_pD3D: "LPDIRECT3D9" = None
    self.m_pD3DDevice: "LPDIRECT3DDEVICE9" = None
    self.m_D3dDisplayMode: "D3DDISPLAYMODE" = None
