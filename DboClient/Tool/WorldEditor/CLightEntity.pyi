# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightEntity.h` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CLightEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_LIGHT_ENTITY_H__  (preprocessor? i barely know her)
__C_LIGHT_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RpLight = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CLightEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CLightEntity
# Desc       :
# Author     :
#=============================================================================

class CLightEntity(CEntity):
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CLightEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def GetLightType(self) -> "ELightEntityType":
        return ( ( GetLightProperty() == None ) ? E_LIGHT_ENTITY_TYPE_NONE : GetLightProperty().GetLightType() )

    def GetColor(self) -> "SColorFloat":
        return GetLightProperty().GetColor()
    def SetColor(self, pColor) -> None: ...

    def GetRadius(self) -> "RwReal":
        return GetLightProperty().GetRadius()

    def SetRwFrame(self, pRwFrame) -> None: ...
    def GetRwFrame(self) -> "RwFrame": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def GetLightTypeName(self) -> "CFixedString":
        return ( ( GetLightProperty() != None ) ? GetLightProperty().GetLightTypeName() : CLightEntityProperty.GetLightTypeName( E_LIGHT_ENTITY_TYPE_NONE ) )

    def IsTerrainLight(self) -> "RwBool":
        return ( ( GetLightProperty() == None ) ? False : GetLightProperty().IsTerrainLight() )
    def IsShadowLight(self) -> "RwBool":
        return ( ( GetLightProperty() == None ) ? False : GetLightProperty().IsShadowLight() )

    def GetShadowOffset(self) -> "RwReal":
        return ( ( GetLightProperty() == None ) ? False : GetLightProperty().GetShadowOffset() )
    def SetShadowOffset(self, fShadowOffset) -> None:
        if( GetLightProperty() != None ) GetLightProperty().SetShadowOffset( fShadowOffset )

    def GetDirectionalCutOff(self) -> "RwReal":
        return ( ( GetLightProperty() == None ) ? 0.0 : GetLightProperty().GetDirectionalCutOff() )
    def SetDirectionalCutOff(self, fDirectionalCutOff) -> None:
        if( GetLightProperty() != None ) GetLightProperty().SetDirectionalCutOff( fDirectionalCutOff )

    def GetMultipleFactor(self) -> "RwReal":
        return ( ( GetLightProperty() == None ) ? 0.0 : GetLightProperty().GetMultipleFactor() )
    def SetMultipleFactor(self, fMultipleFactor) -> None:
        if( GetLightProperty() != None ) GetLightProperty().SetMultipleFactor( fMultipleFactor )

    def GetSubShadowFactor(self) -> "RwReal":
        return ( ( GetLightProperty() == None ) ? 0.0 : GetLightProperty().GetSubShadowFactor() )
    def SetSubShadowFactor(self, fSubShadowFactor) -> None:
        if( GetLightProperty() != None ) GetLightProperty().SetSubShadowFactor( fSubShadowFactor )

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def SetParameter(self) -> "RwBool": ...

    def GetLightProperty(self) -> "CLightEntityProperty":
        return CLightEntityProperty(GetProperty())
    def GetRpLight(self) -> "RpLight":
        return RpLight(GetRwInstance())

    def SetRadius(self, fRadius) -> None: ...

    def SetPlugInData(self) -> "RwBool": ...
    def ResetPlugInData(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    self.m_iRwInstanceExPlugInOffset: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def RwInstanceExPlugInAttach(self) -> "RwBool": ...

    def RwInstanceExPlugInConstructor(self, pObject, iOffsetInObject, iSizeInObject) -> None: ...
    def RwInstanceExPlugInCopier(self, pDstRpLight, pSrcRpLight, iOffsetInObject, iSizeInObject) -> None: ...

    def GetPlugInDataFromRpLight(self, pLight) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pLight)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def GetPlugInDataFromRpLight(self, pLight) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pLight)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def SetPlugInDataToRpLight(self, pLight, pPlugInData) -> "RpLight":
        iBaseAddress = uintptr_t(pLight)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        SRwInstanceEx(iPlugInAddress).SetEntity( pPlugInData.GetEntity() )

        return pLight



#=============================================================================
# End of Class : CLightEntity
#=============================================================================

# #endif //__C_LIGHT_ENTITY_H__

#*****************************************************************************
#
# End of File : CLightEntity.h
#
#*****************************************************************************
