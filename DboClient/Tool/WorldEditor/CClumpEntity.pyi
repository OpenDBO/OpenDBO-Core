# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CClumpEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CClumpEntity.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CClumpEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_CLUMP_ENTITY_H__  (preprocessor? i barely know her)
__C_CLUMP_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RwFrame = object  # forward declaration (python: "what is a forward declaration")
RpClump = object  # forward declaration (python: "what is a forward declaration")
RpHAnimHierarchy = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CClumpEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CClumpEntity
# Desc       :
# Author     :
#=============================================================================

class CClumpEntity(CEntity):
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CClumpEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...
    def PreDestroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def Attach(self, pChild) -> "RwBool": ...
    def Detach(self, pChild) -> "RwBool": ...

    def GetPropertyName(self) -> "CFixedString":
        return ( ( GetClumpProperty() != None ) ? GetClumpProperty().GetName() : None )

    def SetRwFrame(self, pRwFrame) -> None: ...
    def GetRwFrame(self) -> "RwFrame": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def HasAnimation(self) -> "RwBool":
        return ( ( GetClumpProperty() != None ) ? GetClumpProperty().HasAnimation() : False )

    def GetAnimationEntity(self) -> "CEntity": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetClumpProperty(self) -> "CClumpEntityProperty":
        return CClumpEntityProperty(GetProperty())
    def GetRpClump(self) -> "RpClump":
        return RpClump(GetRwInstance())

    def SetDefaultName(self) -> None: ...

    def CreateInternalAtomicEntity(self) -> "RwInt32": ...
    def CreateInternalLightEntity(self) -> "RwInt32": ...
    def CreateAnimationEntity(self) -> "RwBool": ...

    def GetRpLightList(self) -> "RwLinkList":
        return &(GetRpClump().lightList)

    def GetAnimationHierarchy(self) -> "RpHAnimHierarchy": ...

    def SetPlugInData(self) -> "RwBool": ...
    def ResetPlugInData(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    self.m_iRwInstanceExPlugInOffset: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def RwInstanceExPlugInAttach(self) -> "RwBool": ...

    def RwInstanceExPlugInConstructor(self, pObject, iOffsetInObject, iSizeInObject) -> None: ...
    def RwInstanceExPlugInCopier(self, pDstRpClump, pSrcRpClump, iOffsetInObject, iSizeInObject) -> None: ...

    def GetPlugInDataFromRpClump(self, pClump) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pClump)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def GetPlugInDataFromRpClump(self, pClump) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pClump)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def SetPlugInDataToRpClump(self, pClump, pPlugInData) -> "RpClump":
        iBaseAddress = uintptr_t(pClump)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        SRwInstanceEx(iPlugInAddress).SetEntity( pPlugInData.GetEntity() )

        return pClump



#=============================================================================
# End of Class : CClumpEntity
#=============================================================================

# #endif //__C_CLUMP_ENTITY_H__

#*****************************************************************************
#
# End of File : CClumpEntity.h
#
#*****************************************************************************
