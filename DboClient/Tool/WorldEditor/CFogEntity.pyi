# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CFogEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CFogEntity.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFogEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_FOG_ENTITY_H__  (preprocessor? i barely know her)
__C_FOG_ENTITY_H__ = True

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

from CEntity import *  # noqa: F403 (it is fine)

from CFogEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CFogEntity
# Desc       :
# Author     :
#=============================================================================

class CFogEntity(CEntity):
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CFogEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def GetFogType(self) -> "EFogEntityType":
        return ( ( GetFogProperty() != None ) ? GetFogProperty().GetFogType() : E_FOG_ENTITY_TYPE_NONE )

    def GetColor(self) -> "SColorFloat":
        return ( ( GetFogProperty() != None ) ? GetFogProperty().GetColor() : &(SColorFloat.COLOR_BLANK ) )

    def GetRadius(self) -> "RwReal":
        return ( ( GetFogProperty() != None ) ? GetFogProperty().GetRadius() : 0.0 )
    def GetDensity(self) -> "RwReal":
        return ( ( GetFogProperty() != None ) ? GetFogProperty().GetDensity() : 0.0 )

    def Export(self, pStringList, pName) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetFogProperty(self) -> "CFogEntityProperty":
        return CFogEntityProperty(GetProperty())

    def SetParameter(self) -> "RwBool": ...

    def SetColor(self, pColor) -> None: ...
    def SetRadius(self, fRadius) -> None: ...
    def SetDensity(self, fDensity) -> None: ...



#=============================================================================
# End of Class : CFogEntity
#=============================================================================

# #endif //__C_FOG_ENTITY_H__

#*****************************************************************************
#
# End of File : CFogEntity.h
#
#*****************************************************************************
