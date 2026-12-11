# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntity.h` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ATOMIC_ENTITY_H__  (preprocessor? i barely know her)
__C_ATOMIC_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RpAtomic = object  # forward declaration (python: "what is a forward declaration")
SRwInstanceEx = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CAtomicEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CAtomicEntity
# Desc       :
# Author     :
#=============================================================================

class CAtomicEntity(CEntity):
    # protected:  (we are all consenting adults here)

    self.m_WireFrameRenderInfo: "SImediateRenderInfo" = None
    self.m_BoundingRenderInfo: "SImediateRenderInfo" = None

    self.m_Direction: "SLocation3D" = None

    self.m_Front: "SLocation3D" = None
    self.m_Up: "SLocation3D" = None
    self.m_Left: "SLocation3D" = None

    self.m_BBox: "RwBBox" = None
    self.m_pTie: "RpTie" = None

    self.m_pUVAnimationMatrix = [None] * E_UV_ANIMATION_LAYER_COUNT  # was RwMatrix[E_UV_ANIMATION_LAYER_COUNT]

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CAtomicEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...
    def PreDestroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...
    def RenderPrimitive(self) -> "RwBool": ...

    def Select(self) -> "RwUInt32": ...
    def Unselect(self) -> "RwUInt32": ...

    def Attach(self, pChild) -> "RwBool": ...
    def Detach(self, pChild) -> "RwBool": ...

    def SetRwFrame(self, pRwFrame) -> None: ...
    def GetRwFrame(self) -> "RwFrame": ...

    def IsPointInBounding(self, pLocation) -> "RwBool": ...

    def CalculateBounding(self) -> None: ...
    def GetBoundingBox(self) -> "RwBBox":
        return &m_BBox

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def ApplyColorToWireFrame(self, pColor) -> "RwBool": ...
    def ApplyColorToBounding(self, pColor) -> "RwBool": ...

    def GetUVAnimationLayer(self) -> "RwUInt32":
        return (( GetAtomicProperty() == None ) ? 0 : (GetAtomicProperty().GetUVAnimationLayer()))
    def HasUVAnimation(self) -> "RwBool":
        return (( GetUVAnimationLayer() == 0 ) ? False : True )

    def SetUVAnimationMatrix(self, eLayer, pPosition, pScale=None) -> "RwBool": ...

    def GetShadowProjectOption(self) -> "EShadowOption":
        return (( GetAtomicProperty() == None ) ? E_SHADOW_OPTION_NONE : (GetAtomicProperty().GetShadowProjectOption()))
    def GetShadowSubjectOption(self) -> "EShadowOption":
        return (( GetAtomicProperty() == None ) ? E_SHADOW_OPTION_NONE : (GetAtomicProperty().GetShadowSubjectOption()))

    def Initialize(self) -> None: ...

    def CreateWireFrame(self) -> "RwBool": ...
    def DestroyWireFrame(self) -> None: ...

    def RenderSolid(self) -> "RwBool": ...
    def RenderWireFrame(self) -> "RwBool": ...
    def RenderBounding(self) -> "RwBool": ...
    def RenderIndicator(self) -> "RwBool": ...

    def GetAtomicProperty(self) -> "CAtomicEntityProperty":
        return CAtomicEntityProperty(GetProperty())
    def GetRpAtomic(self) -> "RpAtomic":
        return RpAtomic(GetRwInstance())
    def GetRpGeometry(self) -> "RpGeometry": ...

    def CreateUVAnimation(self) -> "RwBool": ...
    def DestroyUVAnimation(self) -> None: ...

    def SetPlugInData(self) -> "RwBool": ...
    def ResetPlugInData(self) -> "RwBool": ...

    def CreateInternalMeshEntity(self) -> "RwInt32": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool": ...

    def CalculateVertexShadowFactor(self, pVertex, pLight, fMulitpleFactor, fOffset, fSubShadowFactor) -> "RwReal": ...
    def CalculateVertexShadowPartialFactor(self, pLine, fEffectiveFactor, fSubeffectiveFactor, fOffset) -> "RwReal": ...
    def CalculateVertexNormalFactor(self, pNormal, pLight, fCutOff) -> "RwReal": ...

    # protected:  (we are all consenting adults here)

    self.m_bRenderSolid: "RwBool" = None

    self.m_bRenderSolidForTerrain: "RwBool" = None
    self.m_bRenderWireFrameForTerrain: "RwBool" = None
    self.m_bRenderBoundingForTerrain: "RwBool" = None

    self.m_bRenderSolidForSelectedTerrain: "RwBool" = None
    self.m_bRenderWireFrameForSelectedTerrain: "RwBool" = None
    self.m_bRenderBoundingForSelectedTerrain: "RwBool" = None

    self.m_bRenderSolidForObject: "RwBool" = None
    self.m_bRenderWireFrameForObject: "RwBool" = None
    self.m_bRenderBoundingForObject: "RwBool" = None

    self.m_bRenderSolidForSelectedObject: "RwBool" = None
    self.m_bRenderWireFrameForSelectedObject: "RwBool" = None
    self.m_bRenderBoundingForSelectedObject: "RwBool" = None

    self.m_WireFrameColorForTerrain: "RwRGBA" = None
    self.m_WireFrameColorForSelectedTerrain: "RwRGBA" = None
    self.m_BoundingColorForTerrain: "RwRGBA" = None
    self.m_BoundingColorForSelectedTerrain: "RwRGBA" = None

    self.m_WireFrameColorForObject: "RwRGBA" = None
    self.m_WireFrameColorForSelectedObject: "RwRGBA" = None
    self.m_BoundingColorForObject: "RwRGBA" = None
    self.m_BoundingColorForSelectedObject: "RwRGBA" = None

    self.m_iRwInstanceExPlugInOffset: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def SetRenderSolid(self, bRender) -> None:
        m_bRenderSolid = bRender

    def SetRenderSolidForTerrain(self, bRender) -> None:
        m_bRenderSolidForTerrain = bRender
    def SetRenderWireFrameForTerrain(self, bRender) -> None:
        m_bRenderWireFrameForTerrain = bRender
    def SetRenderBoundingForTerrain(self, bRender) -> None:
        m_bRenderBoundingForTerrain = bRender

    def SetRenderSolidForSelectedTerrain(self, bRender) -> None:
        m_bRenderSolidForSelectedTerrain = bRender
    def SetRenderWireFrameForSelectedTerrain(self, bRender) -> None:
        m_bRenderWireFrameForSelectedTerrain = bRender
    def SetRenderBoundingForSelectedTerrain(self, bRender) -> None:
        m_bRenderBoundingForSelectedTerrain = bRender

    def SetRenderSolidForObject(self, bRender) -> None:
        m_bRenderSolidForObject = bRender
    def SetRenderWireFrameForObject(self, bRender) -> None:
        m_bRenderWireFrameForObject = bRender
    def SetRenderBoundingForObject(self, bRender) -> None:
        m_bRenderBoundingForObject = bRender

    def SetRenderSolidForSelectedObject(self, bRender) -> None:
        m_bRenderSolidForSelectedObject = bRender
    def SetRenderWireFrameForSelectedObject(self, bRender) -> None:
        m_bRenderWireFrameForSelectedObject = bRender
    def SetRenderBoundingForSelectedObject(self, bRender) -> None:
        m_bRenderBoundingForSelectedObject = bRender

    def IsRenderSolidForTerrain(self) -> "RwBool":
        return m_bRenderSolidForTerrain
    def IsRenderWireFrameForTerrain(self) -> "RwBool":
        return m_bRenderWireFrameForTerrain
    def IsRenderBoundingForTerrain(self) -> "RwBool":
        return m_bRenderBoundingForTerrain

    def IsRenderSolidForObject(self) -> "RwBool":
        return m_bRenderSolidForObject
    def IsRenderWireFrameForObject(self) -> "RwBool":
        return m_bRenderWireFrameForObject
    def IsRenderBoundingForObject(self) -> "RwBool":
        return m_bRenderBoundingForObject

    def IsRenderSolidForSelectedTerrain(self) -> "RwBool":
        return m_bRenderSolidForSelectedTerrain
    def IsRenderWireFrameForSelectedTerrain(self) -> "RwBool":
        return m_bRenderWireFrameForSelectedTerrain
    def IsRenderBoundingForSelectedTerrain(self) -> "RwBool":
        return m_bRenderBoundingForSelectedTerrain

    def IsRenderSolidForSelectedObject(self) -> "RwBool":
        return m_bRenderSolidForSelectedObject
    def IsRenderWireFrameForSelectedObject(self) -> "RwBool":
        return m_bRenderWireFrameForSelectedObject
    def IsRenderBoundingForSelectedObject(self) -> "RwBool":
        return m_bRenderBoundingForSelectedObject

    def SetWireFrameColorForTerrain(self, pColor) -> None:
        memcpy( m_WireFrameColorForTerrain, pColor, len( RwRGBA ) )
    def SetWireFrameColorForSelectedTerrain(self, pColor) -> None:
        memcpy( m_WireFrameColorForSelectedTerrain, pColor, len( RwRGBA ) )
    def SetBoundingColorForTerrain(self, pColor) -> None:
        memcpy( m_BoundingColorForTerrain, pColor, len( RwRGBA ) )
    def SetBoundingColorForSelectedTerrain(self, pColor) -> None:
        memcpy( m_BoundingColorForSelectedTerrain, pColor, len( RwRGBA ) )

    def SetColorWireFrameColorForObject(self, pColor) -> None:
        memcpy( m_WireFrameColorForObject, pColor, len( RwRGBA ) )
    def SetColorWireFrameColorForSelectedObject(self, pColor) -> None:
        memcpy( m_WireFrameColorForSelectedObject, pColor, len( RwRGBA ) )
    def SetColorBoundingColorForObject(self, pColor) -> None:
        memcpy( m_BoundingColorForObject, pColor, len( RwRGBA ) )
    def SetColorBoundingColorForSelectedObject(self, pColor) -> None:
        memcpy( m_BoundingColorForSelectedObject, pColor, len( RwRGBA ) )

    def RwInstanceExPlugInAttach(self) -> "RwBool": ...

    def RwInstanceExPlugInConstructor(self, pObject, iOffsetInObject, iSizeInObject) -> None: ...
    def RwInstanceExPlugInCopier(self, pDstRpAtomic, pSrcRpAtomic, iOffsetInObject, iSizeInObject) -> None: ...

    def GetPlugInDataFromRpAtomic(self, pAtomic) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pAtomic)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def GetPlugInDataFromRpAtomic(self, pAtomic) -> "SRwInstanceEx":
        iBaseAddress = uintptr_t(pAtomic)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        return SRwInstanceEx(iPlugInAddress)

    def SetPlugInDataToRpAtomic(self, pAtomic, pPlugInData) -> "RpAtomic":
        iBaseAddress = uintptr_t(pAtomic)
        iPlugInAddress = iBaseAddress + m_iRwInstanceExPlugInOffset

        SRwInstanceEx(iPlugInAddress).SetEntity( pPlugInData.GetEntity() )

        return pAtomic



#=============================================================================
# End of Class : CAtomicEntity
#=============================================================================

# #endif //__C_ATOMIC_ENTITY_H__

#*****************************************************************************
#
# End of File : CAtomicEntity.h
#
#*****************************************************************************
