# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/Collision.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/Collision.h` (204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : Collision.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __COLLISION_H__  (preprocessor? i barely know her)
__COLLISION_H__ = True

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

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

class ECollisionDetectionLevel(IntEnum):
    E_COLLISION_DETECTION_LEVEL_NONE = auto()
    E_COLLISION_DETECTION_LEVEL_BOUNDING = auto()
    E_COLLISION_DETECTION_LEVEL_MESH = auto()
    E_COLLISION_DETECTION_LEVEL_COUNT = auto()


#=============================================================================
# Name       : CCollisionDetectionConditon
# Desc       :
# Author     :
#=============================================================================

class CCollisionDetectionConditon:
    # protected:  (we are all consenting adults here)

    self.m_bUseScreenPos: "RwBool" = None

    self.m_sScreenPos: "RwV2d" = None
    self.m_sIntersection: "RpIntersection" = None

    self.m_eTerrainDetectionLevel: "ECollisionDetectionLevel" = None
    self.m_eObjectDetectionLevel: "ECollisionDetectionLevel" = None
    self.m_eHelperDetectionLevel: "ECollisionDetectionLevel" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        ZeroMemory( self, len( CCollisionDetectionConditon ) )
    def __init__(self, rCollisionDetectionConditon): ...

    def __del__(self):
        pass

    self.operator = ( const CCollisionDetectionConditon & rCollisionDetectionConditon )

    # public:  (we are all consenting adults here)

    def GetUseScreenPos(self) -> "RwBool":
        return m_bUseScreenPos

    def GetTerrainDetectionLevel(self) -> "ECollisionDetectionLevel":
        return m_eTerrainDetectionLevel
    def GetObjectDetectionLevel(self) -> "ECollisionDetectionLevel":
        return m_eObjectDetectionLevel
    def GetHelperDetectionLevel(self) -> "ECollisionDetectionLevel":
        return m_eHelperDetectionLevel

    def GetIntersection(self) -> "RpIntersection":
        return &m_sIntersection
    def GetScreenPos(self) -> "RwV2d":
        return RwV2d(m_sScreenPos)

    def SetTerrainDetectionLevel(self, eNewDetectionLevel) -> None:
        m_eTerrainDetectionLevel = eNewDetectionLevel
    def SetObjectDetectionLevel(self, eNewDetectionLevel) -> None:
        m_eObjectDetectionLevel = eNewDetectionLevel
    def SetHelperDetectionLevel(self, eNewDetectionLevel) -> None:
        m_eHelperDetectionLevel = eNewDetectionLevel

    def SetUseScreenPos(self, bNewUseScreenPos) -> None:
        m_bUseScreenPos = bNewUseScreenPos
    def SetScreenPos(self, pNewScreenPos) -> None:
        memcpy( m_sScreenPos, pNewScreenPos, len( RwV2d ) )
    def SetIntersection(self, pNewIntersection) -> None:
        memcpy( m_sIntersection, pNewIntersection, len( RpIntersection ) )
    def SetIntersection(self, eIntersectionType, pNewIntersectionData) -> None:
        m_sIntersection.type = eIntersectionType

        match eIntersectionType:
            case rpINTERSECTLINE:
                memcpy( m_sIntersection.t.line, pNewIntersectionData, len( RwLine ) )

                break

            case rpINTERSECTPOINT:
                memcpy( m_sIntersection.t.point, pNewIntersectionData, len( RwV3d ) )

                break

            case rpINTERSECTSPHERE:
                memcpy( m_sIntersection.t.sphere, pNewIntersectionData, len( RwSphere ) )

                break

            case rpINTERSECTBOX:
                memcpy( m_sIntersection.t.box, pNewIntersectionData, len( RwBBox ) )

                break

            case rpINTERSECTATOMIC:
                m_sIntersection.t.object = pNewIntersectionData

                break

            case _:
                memcpy( m_sIntersection.t, pNewIntersectionData, len( RpIntersectData ) )


#=============================================================================
# End of Class : CCollisionDetectionConditon
#=============================================================================


#=============================================================================
# Name       : CCollisionDetectionInfo
# Desc       :
# Author     :
#=============================================================================

class CCollisionDetectionInfo:
    # protected:  (we are all consenting adults here)

    self.m_pCondition: "CCollisionDetectionConditon" = None
    self.m_pResultList: "CEntityCollisionList" = None
    self.m_pRpAtomic: "RpAtomic" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __del__(self):
        Destroy()

    # public:  (we are all consenting adults here)

    def CreateByPickTerrain(self, pScreenPos) -> "RwBool": ...
    def CreateByPickObject(self, pScreenPos) -> "RwBool": ...
    def CreateByDirectionalLight(self, pLightLine, bForward) -> "RwBool": ...
    def CreateByGetHeight(self, pPosition) -> "RwBool": ...

    def GetCondition(self) -> "CCollisionDetectionConditon":
        return m_pCondition
    def GetResultList(self) -> "CEntityCollisionList":
        return m_pResultList

    def SetCondition(self, pNewCondition) -> None:
        m_pCondition = pNewCondition
    def SetResultList(self, pNewResultList) -> None:
        m_pResultList = pNewResultList

    def GetRpAtomic(self) -> "RpAtomic":
        return m_pRpAtomic
    def SetRpAtomic(self, pAtomic) -> None:
        m_pRpAtomic = pAtomic

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...



#=============================================================================
# End of Class : CCollisionDetectionInfo
#=============================================================================

def DetectAtomicInWorldCB(pRpIntersection, pRpSector, pRpAtomic, fDistance, pData) -> "RpAtomic": ...
def DetectPositionInAtomicCB(pIntersection, pCollisionTriangle, fDistance, pData) -> "RpCollisionTriangle": ...
def GetLocationFromIntersection(pLocation, pIntersection) -> None: ...


# #endif //__COLLISION_H__

#*****************************************************************************
#
# End of File : Collision.h
#
#*****************************************************************************
