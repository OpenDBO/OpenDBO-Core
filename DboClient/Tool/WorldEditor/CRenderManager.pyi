# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CRenderManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CRenderManager.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CRenderManager.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_RENDER_MANAGER_H__  (preprocessor? i barely know her)
__C_RENDER_MANAGER_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CEntityRenderer = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CRenderManager
# Desc       :
# Author     :
#=============================================================================

class CRenderManager:
    # protected:  (we are all consenting adults here)

    self.m_pRenderer: "CEntityRenderer" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rManager): ...
    self.operator = ( const CRenderManager & rManager )

    # public:  (we are all consenting adults here)

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def RenderPrimitive(self) -> "RwBool": ...

    def GetEntityCount(self) -> "RwUInt32": ...

    def InsertEntity(self, pEntityToInsert) -> "RwBool": ...
    def RemoveEntity(self, pEntityToRemove) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...



#=============================================================================
# End of Class : CRenderManager
#=============================================================================

# #endif //__C_RENDER_MANAGER_H__

#*****************************************************************************
#
# End of File : CRenderManager.h
#
#*****************************************************************************
