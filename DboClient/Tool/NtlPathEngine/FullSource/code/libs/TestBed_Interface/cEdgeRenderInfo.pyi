# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/cEdgeRenderInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/cEdgeRenderInfo.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# NTL TestBed
# Haesung, Cho
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef EDGE_RENDER_INFO_INCLUDED  (preprocessor? i barely know her)
EDGE_RENDER_INFO_INCLUDED = True

from libs.Geometry.interface.Vector3F import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.VertexTypes import *  # noqa: F403 (it is fine)

iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")

class cEdgeRenderInfo:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def PushVector3F(self, vector) -> None: ...

    def BuildVertexBuffer(self) -> None: ...

    def Render(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self._edgeElements: "list" = None
    self._vertexBuffer: "IDirect3DVertexBuffer9" = None
    self._vertexCount: "int" = None

# #endif
