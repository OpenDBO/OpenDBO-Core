# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/VertexBufferManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/VertexBufferManager.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.interface.Assert import *  # noqa: F403 (it is fine)
import d3d9  # surely this is on PyPI
import vector  # surely this is on PyPI

MAX_TRIS = 40000
MAX_LINES = 80000

class cVertexBufferManager:
    self.m_tris_buffer: "IDirect3DVertexBuffer9" = None
    self.m_lines_buffer: "IDirect3DVertexBuffer9" = None
    self.m_first_free_tri: "tSigned32" = None
    self.m_next_free_tri: "list" = None
    self.m_first_free_line: "tSigned32" = None
    self.m_next_free_line: "list" = None
    self._trisAllocated: "tSigned32" = None
    self._linesAllocated: "tSigned32" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def allocateTri(self) -> "tSigned32":
        _trisAllocated += 1
        result = m_first_free_tri
        if result!=-1:
            m_first_free_tri=m_next_free_tri[result]
        return result
    def freeTri(self, index) -> None:
        _trisAllocated -= 1
        assertD(index >= 0 and index < SizeL(m_next_free_tri))
        m_next_free_tri[index]=m_first_free_tri
        m_first_free_tri=index

    def allocateLine(self) -> "tSigned32":
        _linesAllocated += 1
        result = m_first_free_line
        if result!=-1:
            m_first_free_line=m_next_free_line[result]
        return result
    def freeLine(self, index) -> None:
        _linesAllocated -= 1
        assertD(index >= 0 and index < SizeL(m_next_free_line))
        m_next_free_line[index]=m_first_free_line
        m_first_free_line=index

    def getTrisBuffer(self) -> "IDirect3DVertexBuffer9":
        return m_tris_buffer
    def getLinesBuffer(self) -> "IDirect3DVertexBuffer9":
        return m_lines_buffer
