# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CMeshEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CMeshEntity.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CMeshEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_MESH_ENTITY_H__  (preprocessor? i barely know her)
__C_MESH_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RpMesh = object  # forward declaration (python: "what is a forward declaration")

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CMeshEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CMeshEntity
# Desc       :
# Author     :
#=============================================================================

class CMeshEntity(CEntity):
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CMeshEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...
    def PreDestroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def GetPropertyName(self) -> "CFixedString":
        return GetMeshProperty().GetName()

    def Export(self, pStringList, pName) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetMeshProperty(self) -> "CMeshEntityProperty":
        return CMeshEntityProperty(GetProperty())
    def GetRpMesh(self) -> "RpMesh":
        return RpMesh(GetRwInstance())

    def SetParameter(self) -> "RwBool": ...

    def SetPlugInData(self) -> "RwBool": ...
    def ResetPlugInData(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    self.m_iRwInstanceExPlugInOffset: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def RwInstanceExPlugInAttach(self) -> "RwBool": ...

    def RwInstanceExPlugInConstructor(self, pObject, iOffsetInObject, iSizeInObject) -> None: ...
    def RwInstanceExPlugInCopier(self, pDstRpMesh, pSrcRpMesh, iOffsetInObject, iSizeInObject) -> None: ...

    def GetPlugInDataFromRpMesh(self, pMesh) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pMesh)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def GetPlugInDataFromRpMesh(self, pMesh) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pMesh)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def SetPlugInDataToRpMesh(self, pMesh, pPlugInData) -> "RpMesh":
        iBaseAddress = uintptr_t(pMesh)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        SRwInstanceEx(iPlugInAddress).SetEntity( pPlugInData.GetEntity() )

        return pMesh

    # public:  (we are all consenting adults here)

    def CreateInternalMeshFromMeshHeader(self, pParent, pRpMeshHeader) -> "RwInt32": ...



#=============================================================================
# End of Class : CMeshEntity
#=============================================================================

# #endif //__C_MESH_ENTITY_H__

#*****************************************************************************
#
# End of File : CMeshEntity.h
#
#*****************************************************************************
