# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldinterlockingtile.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldinterlockingtile.c` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldinterlockingtile.h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : implement interlocking tile geometry
#


#
# headers
from ntlworldinterlockingtile import *  # noqa: F403 (it is fine)


pNtlWorldSectorIB = None


#
# 2 access unified index buff
def GetBody(MyLvl, T, L, R, B) -> "LPDIRECT3DINDEXBUFFER9":
    pass  # TODO(snake): port the rest of this

def GetLink(MyLvl, NeiborLvl, Dir) -> "LPDIRECT3DINDEXBUFFER9":
    pass  # TODO(snake): port the rest of this

def GetSystemBody(MyLvl, T, L, R, B) -> "RwUInt16":
    pass  # TODO(snake): port the rest of this

def GetSystemLink(MyLvl, NeiborLvl, Dir) -> "RwUInt16":
    pass  # TODO(snake): port the rest of this

def GetBodyPrimitiveNum(MyLvl, T, L, R, B) -> "RwUInt32":
    pass  # TODO(snake): port the rest of this

def GetLinkPrimitiveNum(MyLvl, NeiborLvl, Dir) -> "RwUInt32":
    pass  # TODO(snake): port the rest of this

#
# internal
def _RpNtlWorldSectorGeometryCreate(pWorldSector) -> "sNtlWorldLocals":
    pNtlWorldSector = RwFreeListAlloc(dNTL_WORLD_GLOBAL(pSectorFreelist), rwMEMHINTDUR_EVENT)

    pAtomic: "RpAtomic" = None
    pGeometry: "RpGeometry" = None

    #pGeometry = RpGeometryCreate(dWORLD_SECTOR_VERT_NUM * dWORLD_SECTOR_VERT_NUM, numTris, rpGEOMETRYLIGHT | rpGEOMETRYNORMALS | rpGEOMETRYTEXTURED);

    #pNtlWorldSector->pNtlWorldSector->pAtomic;

#
# RenderSector
def RenderNtlWorldSector() -> "int":
    return True
