# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/Converter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBuild/Converter.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#
# D3DXIFF_BMP = 0,
# D3DXIFF_JPG = 1,
# D3DXIFF_TGA = 2,
# D3DXIFF_PNG = 3,
# D3DXIFF_DDS = 4,
# D3DXIFF_PPM = 5,
# D3DXIFF_DIB = 6,
# D3DXIFF_HDR = 7,
# D3DXIFF_PFM = 8,

from ConverterDef import *  # noqa: F403 (it is fine)

class CConverter:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "BOOL": ...
    def Destroy(self) -> "VOID": ...

    def ImageResize(self, pcFilenameIn, pcFilenameOut, fDeltaWidth, fDeltaHeight) -> "BOOL": ...
