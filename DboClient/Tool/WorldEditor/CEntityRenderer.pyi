# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityRenderer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityRenderer.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityRenderer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_RENDERER_H__  (preprocessor? i barely know her)
__C_ENTITY_RENDERER_H__ = True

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

CEntity = object  # forward declaration (python: "what is a forward declaration")
CEntityContainer = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CEntityRenderer
# Desc       :
# Author     :
#=============================================================================

class CEntityRenderer:
    # protected:  (we are all consenting adults here)

    self.m_pContainer: "CEntityContainer" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Create()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rRenderer): ...

    self.operator = ( const CEntityRenderer & rRenderer )

    # public:  (we are all consenting adults here)

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def GetEntityCount(self) -> "RwUInt32": ...
    def RenderPrimitive(self) -> "RwBool": ...

    def Insert(self, pEntityToInsert) -> "RwBool": ...
    def Remove(self, pEntityToRemove) -> "RwBool": ...
    def RemoveAll(self, bDeleteAll=True) -> None: ...
    def Replace(self, pEntityToRemove, pEntityToInsert) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def BeginRenderState(self) -> "RwBool":
        return False
    def EndRenderState(self) -> "RwBool":
        return False


#=============================================================================
# End of Class : CEntityRenderer
#=============================================================================

# #endif //__C_ENTITY_RENDERER_H__

#*****************************************************************************
#
# End of File : CEntityRenderer.h
#
#*****************************************************************************
