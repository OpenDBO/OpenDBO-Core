# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CMeshEntityProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CMeshEntityProperty.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CMeshEntityProperty.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_MESH_ENTITY_PROPERTY_H__  (preprocessor? i barely know her)
__C_MESH_ENTITY_PROPERTY_H__ = True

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

from CEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CMeshEntityProperty
# Desc       :
# Author     :
#=============================================================================

class CMeshEntityProperty(CEntityProperty):
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rProperty): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CMeshEntityProperty & rProperty )

    # public:  (we are all consenting adults here)

    def Clone(self) -> "CEntityProperty": ...

    def GetType(self) -> "EEntityType":
        return E_ENTITY_TYPE_MESH

    def IsValid(self) -> "RwBool": ...

    def HasPosition(self) -> "RwBool":
        return False
    def HasLocation(self) -> "RwBool":
        return False
    def HasRotation(self) -> "RwBool":
        return False

    def GetProperty(self, pPropertyToGet) -> None: ...
    def SetProperty(self, pPropertyToSet) -> None: ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)


    # protected:  (we are all consenting adults here)


#=============================================================================
# End of Class : CMeshEntityProperty
#=============================================================================

# #endif //__C_MESH_ENTITY_PROPERTY_H__

#*****************************************************************************
#
# End of File : CMeshEntityProperty.h
#
#*****************************************************************************
