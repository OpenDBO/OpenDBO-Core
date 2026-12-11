# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/VertexBufferManager.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/VertexBufferManager.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from VertexBufferManager import *  # noqa: F403 (it is fine)
from VertexTypes import *  # noqa: F403 (it is fine)
from D3D import *  # noqa: F403 (it is fine)
from D3DErrors import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI

##include "globals.h"

def __init__(self):
    tris = MAX_TRIS
    lines = MAX_LINES
    result: "HRESULT" = None

    # allocate tri vertex buffer

    result = cD3D.device().CreateVertexBuffer( len(POLYGONVERTEX)*tris*3, D3DUSAGE_WRITEONLY, D3DFVF_POLYGONVERTEX, D3DPOOL_DEFAULT, m_tris_buffer, 0 )

    # in the case of insufficient memory half the number of tris until success
    while result==D3DERR_OUTOFVIDEOMEMORY or result==E_OUTOFMEMORY and tris/2>0:
        tris/=2
        result = cD3D.device().CreateVertexBuffer( len(POLYGONVERTEX)*tris*3, D3DUSAGE_WRITEONLY, D3DFVF_POLYGONVERTEX, D3DPOOL_DEFAULT, m_tris_buffer, 0 )
    if D3D_OK!=result:
        MessageBox (None, "Failed to create vertex buffer for tris", "Warning: render dll.", MB_OK)
        MessageBox (None, d3derrstring(result), "D3D error:", MB_OK)
        m_tris_buffer=0
        tris=0

    # allocate lines vertex buffer

    result = cD3D.device().CreateVertexBuffer( len(LINEVERTEX)*lines*2, D3DUSAGE_WRITEONLY, D3DFVF_LINEVERTEX, D3DPOOL_DEFAULT, m_lines_buffer, 0 )

    # in the case of insufficient memory half the number of lines until success
    while result==D3DERR_OUTOFVIDEOMEMORY or result==E_OUTOFMEMORY and lines/2>0:
        lines/=2
        result = cD3D.device().CreateVertexBuffer( len(LINEVERTEX)*lines*2, D3DUSAGE_WRITEONLY, D3DFVF_LINEVERTEX, D3DPOOL_DEFAULT, m_lines_buffer, 0 )
    if D3D_OK!=result:
        MessageBox (None, "Failed to create vertex buffer for lines", "Warning: render dll.", MB_OK)
        MessageBox (None, d3derrstring(result), "D3D error:", MB_OK)
        m_lines_buffer=0
        lines=0

    # initialise next free tables

    m_next_free_tri.resize(tris)
    m_next_free_line.resize(lines)
        i: "tSigned32" = None
        for i in range(0, tris):
            m_next_free_tri[i]=i+1
        for i in range(0, lines):
            m_next_free_line[i]=i+1
    if tris==0:
        m_first_free_tri=-1
    else:
        m_first_free_tri=0
        m_next_free_tri[tris-1]=-1
    if lines==0:
        m_first_free_line=-1
    else:
        m_first_free_line=0
        m_next_free_line[lines-1]=-1

    _trisAllocated = 0
    _linesAllocated = 0

def __del__(self):
    #..... sort out DX initialisation and deinitialisation so that PathEngine is always shutdown before this stuff is deleted
    #    assertD(_trisAllocated == 0);
    #    assertD(_linesAllocated == 0);
    if m_tris_buffer:
        m_tris_buffer.Release()
    if m_lines_buffer:
        m_lines_buffer.Release()
