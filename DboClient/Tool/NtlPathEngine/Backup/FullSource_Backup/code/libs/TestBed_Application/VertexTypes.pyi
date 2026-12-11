# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/VertexTypes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/VertexTypes.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef VERTEX_TYPES_INCLUDED  (preprocessor? i barely know her)
VERTEX_TYPES_INCLUDED = True
import d3d9  # surely this is on PyPI

@dataclass  # was a struct
class LINEVERTEX:
    self.position: "D3DVECTOR" = None  # The position
D3DFVF_LINEVERTEX = (D3DFVF_XYZ)

@dataclass  # was a struct
class TEXTVERTEX:
    self.position: "D3DVECTOR" = None  # The position
    FLOAT tu, tv  # The texture coordinates
D3DFVF_TEXTVERTEX = (D3DFVF_XYZ|D3DFVF_TEX1)

@dataclass  # was a struct
class POLYGONVERTEX:
    self.position: "D3DVECTOR" = None  # The position
    self.normal: "D3DVECTOR" = None
    FLOAT tu, tv  # The texture coordinates
    FLOAT tu2, tv2  # The texture coordinates
D3DFVF_POLYGONVERTEX = (D3DFVF_XYZ|D3DFVF_NORMAL|D3DFVF_TEX2)

# #endif
