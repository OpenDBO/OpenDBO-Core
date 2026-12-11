# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CHeightMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CHeightMap.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CHeightMap.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_HEIGHT_MAP_H__  (preprocessor? i barely know her)
__C_HEIGHT_MAP_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

CREATE_HEIGHT_SEARCH_OFFSET_MAX = (16.0)

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CHeightMap
# Desc       :
# Author     :
#=============================================================================

class CHeightMap:
    # protected:  (we are all consenting adults here)

    self.m_sBounding: "SBoundingBox" = None
    self.m_fPrecision: "RwReal" = None
    self.m_sNodeCount: "SLocation3DInt" = None
    self.m_iNodeCount: "RwUInt32" = None

    self.m_pHeightMap: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rcHeightMap): ...

    def __del__(self):
        Destroy()

    # public:  (we are all consenting adults here)

    self.operator = ( const CHeightMap & rcHeightMap )

    # public:  (we are all consenting adults here)

    def Create(self, pBounding, fPrecision) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def GetNode(self, pNodeIndex) -> "RwReal": ...
    def SetNode(self, pNodeIndex, fHeight) -> None: ...

    def GetNodeCount(self) -> "SLocation3DInt":
        return &m_sNodeCount

    def GetNodeIndex(self, pPosition, pNodeIndex) -> "RwBool": ...
    def GetHeight(self, pPosition) -> "RwReal": ...

    def Import(self, pName) -> "RwBool": ...
    def Export(self, pName) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def CalculateNodeOffset(self, pNodeIndex) -> "RwUInt32": ...

    def GetInterpolatedHeightRightSide(self, pOffset, fTop, fLeft, fRight) -> "RwReal": ...
    def GetInterpolatedHeightBottomSide(self, pOffset, fTop, fLeft, fRight) -> "RwReal": ...

    # protected:  (we are all consenting adults here)

    self.m_FilePath: "CFixedString" = None
    self.m_FileExt: "CFixedString" = None

    # public:  (we are all consenting adults here)

    def SetFilePath(self, rFilePath) -> None:
        m_FilePath.Assign( rFilePath )
    def GetFilePath(self) -> "CFixedString":
        return &m_FilePath

    def SetFileExt(self, rFileExt) -> None:
        m_FileExt.Assign( rFileExt )
    def GetFileExt(self) -> "CFixedString":
        return &m_FileExt


#=============================================================================
# End of Class : CHeightMap
#=============================================================================

# #endif //__C_HEIGHT_MAP_H__

#*****************************************************************************
#
# End of File : CHeightMap.h
#
#*****************************************************************************
