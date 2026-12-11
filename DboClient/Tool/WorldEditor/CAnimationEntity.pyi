# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAnimationEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CAnimationEntity.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAnimationEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ANIMATION_ENTITY_H__  (preprocessor? i barely know her)
__C_ANIMATION_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RpHAnimHierarchy = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CEntity import *  # noqa: F403 (it is fine)

from CAnimationEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CAnimationEntity
# Desc       :
# Author     :
#=============================================================================

class CAnimationEntity(CEntity):
    # protected:  (we are all consenting adults here)

    self.m_pAnimationHierarchy: "RpHAnimHierarchy" = None

    self.m_bAnimate: "RwBool" = None
    self.m_fAnimationTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        Initialize()
    def __init__(self, rEntity): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CAnimationEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...
    def PreDestroy(self) -> None: ...

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...

    def Attach(self, pChild) -> "RwBool": ...
    def Detach(self, pChild) -> "RwBool": ...

    def GetAnimationSpeed(self) -> "RwReal":
        return ( (GetAnimationProperty() == None ) ? 0.0 : GetAnimationProperty().GetAnimationSpeed() )
    def SetAnimationSpeed(self, fAnimationSpeed) -> None:
        return ( (GetAnimationProperty() == None ) ? 0.0 : GetAnimationProperty().SetAnimationSpeed( fAnimationSpeed ) )

    def GetAnimationOffset(self) -> "RwReal":
        return ( (GetAnimationProperty() == None ) ? 0.0 : GetAnimationProperty().GetAnimationOffset() )
    def SetAnimationOffset(self, fAnimationOffset) -> None:
        return ( (GetAnimationProperty() == None ) ? 0.0 : GetAnimationProperty().SetAnimationOffset( fAnimationOffset ) )

    def Export(self, pStringList, pName) -> "RwInt32": ...

    def GetAnimationHierarchy(self) -> "RpHAnimHierarchy":
        return m_pAnimationHierarchy
    def SetAnimationHierarchy(self, pAnimationHierarchy) -> None: ...

    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def SetAnimationTime(self, fTime) -> None:
        m_fAnimationTime = fTime

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetAnimationProperty(self) -> "CAnimationEntityProperty":
        return CAnimationEntityProperty(GetProperty())

    def GetRtAnimAnimation(self) -> "RtAnimAnimation":
        return RtAnimAnimation(GetRwInstance())

    def SetParameter(self) -> "RwBool": ...

    def UpdateUVAnimation(self) -> "RwBool": ...



#=============================================================================
# End of Class : CAnimationEntity
#=============================================================================

def GetAnimationHierarchyFromClump(clump) -> "RpHAnimHierarchy": ...
def GetChildFrameFromAnimationHierarchy(frame, data) -> "RwFrame": ...
def SetAnimationHierarchyForSkinAtomic(atomic, data) -> "RpAtomic": ...


# #endif //__C_ANIMATION_ENTITY_H__

#*****************************************************************************
#
# End of File : CAnimationEntity.h
#
#*****************************************************************************
