# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntity.h` (301 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntity.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_H__  (preprocessor? i barely know her)
__C_ENTITY_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RwObject = object  # forward declaration (python: "what is a forward declaration")

CFixedStringList = object  # forward declaration (python: "what is a forward declaration")
CEntityProperty = object  # forward declaration (python: "what is a forward declaration")
CEntityResource = object  # forward declaration (python: "what is a forward declaration")
CEntityContainer = object  # forward declaration (python: "what is a forward declaration")
CCollisionDetectionInfo = object  # forward declaration (python: "what is a forward declaration")
CLogMessageManager = object  # forward declaration (python: "what is a forward declaration")
CRenderManager = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)

from CFixedString import *  # noqa: F403 (it is fine)

from CEntityProperty import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

TEntityUniqueIDList = list<RwUInt32>
TEntityUniqueIDListIterator = TEntityUniqueIDList.iterator


ENTITY_FLAG_NONE = (0x00000000)
ENTITY_FLAG_VISIBLE = (0x10000000)
ENTITY_FLAG_MOVABLE = (0x20000000)
ENTITY_FLAG_GLOBAL = (0x00100000)
ENTITY_FLAG_USE_LIGHT_MAP = (0x01000000)
ENTITY_FLAG_TERRAIN = (0x00001000)
ENTITY_FLAG_SKY = (0x00002000)
ENTITY_FLAG_ALL = (0xFFFFFFFF)


ENTITY_MODIFIED_NONE = (0x00000000)
ENTITY_MODIFIED_POSITION = (0x10000000)
ENTITY_MODIFIED_SCALE = (0x20000000)
ENTITY_MODIFIED_MATRIX = (0xF0000000)
ENTITY_MODIFIED_ANIMATION = (0x02000000)
ENTITY_MODIFIED_FLAG = (0x00100000)
ENTITY_MODIFIED_STATE = (0x00200000)
ENTITY_MODIFIED_SELECT = (0x00400000)
ENTITY_MODIFIED_HIERARCHY = (0x01000000)
ENTITY_MODIFIED_VERTEX_COLOR = (0x00010000)
ENTITY_MODIFIED_ALL = (0xFFFFFFFF)


#=============================================================================
# Name       : CEntity
# Desc       :
# Author     :
#=============================================================================

class CEntity:
    # protected:  (we are all consenting adults here)

    self.m_iUniqueID: "RwUInt32" = None

    self.m_sName: "CFixedString" = None
    self.m_eState: "EEntityState" = None
    self.m_eCategory: "EEntityCategory" = None
    self.m_pProperty: "CEntityProperty" = None
    self.m_pResource: "CEntityResource" = None

    self.m_pParent: "CEntity" = None
    self.m_pLinkedParent: "TEntityUniqueIDList" = None
    self.m_pChildren = [None] * E_ENTITY_CATEGORY_COUNT  # was CEntityContainer[E_ENTITY_CATEGORY_COUNT]

    self.m_iRenderPriority: "RwUInt8" = None

    self.m_sBounding: "RwSphere" = None

    self.m_bSelected: "RwBool" = None
    self.m_iModified: "RwBool" = None

    self.m_iFrameID: "RwUInt32" = None
    self.m_iFlag: "RwUInt32" = None

    self.m_iReferenceCount: "RwInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, iUniqueID):
        pass
    def __init__(self, rEntity): ...

    def __del__(self):
        pass

    self.operator = ( const CEntity & rEntity )

    # public:  (we are all consenting adults here)

    def Create(self, pEntityProperty, pCreateProperty) -> "RwBool": ...
    def PostCreate(self) -> "RwBool": ...

    def Destroy(self) -> None: ...
    def PreDestroy(self) -> None: ...

    def GetProperty(self) -> "CEntityProperty":
        return m_pProperty

    def GetUniqueID(self) -> "RwUInt32":
        return m_iUniqueID
    def GetParentID(self) -> "RwUInt32":
        return ( ( m_pParent == None ) ? 0 : m_pParent.GetUniqueID() )

    def GetType(self) -> "EEntityType":
        return (( m_pProperty != None ) ? m_pProperty.GetType() : E_ENTITY_TYPE_NONE)
    def GetCategory(self) -> "EEntityCategory":
        return m_eCategory

    def GetReferenceCount(self) -> "RwInt32":
        return m_iReferenceCount
    def IncreaseReferenceCount(self) -> None:
        m_iReferenceCount += 1
    def DecreaseReferenceCount(self) -> None:
        m_iReferenceCount -= 1

    def LinkParent(self, iParentID) -> "RwBool": ...
    def RedirectParent(self, bLinkCurrentParent=True) -> "RwBool": ...
    def IsLinkedParent(self, iParentID) -> "RwBool": ...
    def ResetLinkedParent(self) -> None: ...

    def GetName(self) -> "CFixedString":
        return &m_sName
    def GetNameBuffer(self) -> "RwChar":
        return m_sName.GetBuffer()

    def SetName(self, pName) -> None:
        m_sName.Assign( pName )
    def SetName(self, Name) -> None:
        m_sName.Assign( Name )

    def SetModified(self, iModified=ENTITY_MODIFIED_POSITION) -> None:
        m_iModified |= iModified
    def ResetModified(self, iModified=ENTITY_MODIFIED_ALL) -> None:
        m_iModified &= ~iModified
    def IsModified(self, iModified=ENTITY_MODIFIED_POSITION) -> "RwBool":
        return ( ( m_iModified & iModified) ? True : False )
    def GetModified(self) -> "RwUInt32":
        return m_iModified

    def SetState(self, eState, bApplyToChild=False) -> None: ...
    def GetState(self) -> "EEntityState":
        return m_eState

    def SetFlag(self, iFlag, bApplyToChild=False) -> None: ...
    def GetFlag(self) -> "RwUInt32":
        return m_iFlag

    def GetUseLightMap(self) -> "RwBool":
        return ( ( m_iFlag & ENTITY_FLAG_USE_LIGHT_MAP ) ? True : False )
    def SetUseLightMap(self, bHasLightMap) -> None:
        m_iFlag = ( ( bHasLightMap != False ) ? ( m_iFlag | ENTITY_FLAG_USE_LIGHT_MAP ) : ( m_iFlag & ~ENTITY_FLAG_USE_LIGHT_MAP ) )

    def IsMovable(self) -> "RwBool":
        return ( ( m_iFlag & ENTITY_FLAG_MOVABLE ) ? True : False )
    def SetMovable(self, bMovable) -> None:
        m_iFlag = ( ( bMovable != False ) ? ( m_iFlag | ENTITY_FLAG_MOVABLE ) : ( m_iFlag & ~ENTITY_FLAG_MOVABLE ) )

    def IsVisible(self) -> "RwBool":
        return ( ( m_iFlag & ENTITY_FLAG_VISIBLE ) ? True : False )
    def SetVisible(self, bVisible) -> None:
        m_iFlag = ( ( bVisible != False ) ? ( m_iFlag | ENTITY_FLAG_VISIBLE ) : ( m_iFlag & ~ENTITY_FLAG_VISIBLE ) )

    def IsGlobal(self) -> "RwBool":
        return ( ( m_iFlag & ENTITY_FLAG_GLOBAL ) ? True : False )
    def SetGlobal(self, bGlobal) -> None:
        m_iFlag = ( ( bGlobal != False ) ? ( m_iFlag | ENTITY_FLAG_GLOBAL ) : ( m_iFlag & ~ENTITY_FLAG_GLOBAL) )

    def IsTerrain(self) -> "RwBool":
        return ( ( m_iFlag & ENTITY_FLAG_TERRAIN ) ? True : False )
    def SetTerrain(self, bTerrain) -> None:
        m_iFlag = ( ( bTerrain != False ) ? ( m_iFlag | ENTITY_FLAG_TERRAIN ) : ( m_iFlag & ~ENTITY_FLAG_TERRAIN) )

    def IsSky(self) -> "RwBool":
        return ( ( m_iFlag & ENTITY_FLAG_SKY ) ? True : False )
    def SetSky(self, bSky) -> None:
        m_iFlag = ( ( bSky != False ) ? ( m_iFlag | ENTITY_FLAG_SKY ) : ( m_iFlag & ~ENTITY_FLAG_SKY) )

    def SetFrameID(self, iFrameID) -> None:
        m_iFrameID = iFrameID
    def GetFrameID(self) -> "RwUInt32":
        return m_iFrameID

    def HasPosition(self) -> "RwBool":
        return (( m_pProperty != None ) ? m_pProperty.HasPosition() : False)
    def HasLocation(self) -> "RwBool":
        return (( m_pProperty != None ) ? m_pProperty.HasLocation() : False)
    def HasRotation(self) -> "RwBool":
        return (( m_pProperty != None ) ? m_pProperty.HasRotation() : False)
    def HasScale(self) -> "RwBool":
        return (( m_pProperty != None ) ? m_pProperty.HasScale() : False)

    def GetPosition(self) -> "SPosition3D":
        return (( m_pProperty != None ) ? m_pProperty.GetPosition() : &(SPosition3D.POSITION_DEFAULT))
    def SetPosition(self, pPosition, bAdded=False, bChildren=False) -> None: ...

    def GetScale(self) -> "SLocation3D":
        return (( m_pProperty != None ) ? m_pProperty.GetScale() : &(SLocation3D.SCALE_DEFAULT))
    def SetScale(self, pScale, bAdded=False, bChildren=False) -> None: ...

    def SearchByRwInstance(self, pRwInstance) -> "CEntity": ...
    def SearchByLocation(self, pLocation, pResultList, eEntityType) -> "RwUInt32": ...

    def GetRwInstance(self) -> None:
        return void(GetConstRwInstance())
    def GetConstRwInstance(self) -> None: ...

    def SetRwFrame(self, pRwFrame) -> None:
        pass
    def GetRwFrame(self) -> "RwFrame":
        return None

    def UpdateFrame(self) -> "RwBool": ...
    def RenderFrame(self, pRenderer=None) -> "RwBool": ...
    def RenderPrimitive(self) -> "RwBool":
        return True

    def Select(self) -> "RwUInt32": ...
    def Unselect(self) -> "RwUInt32": ...
    def IsSelected(self) -> "RwBool":
        return m_bSelected

    def StartAnimation(self, fTime=0.0) -> "RwUInt32": ...
    def StopAnimation(self, fTime=0.0) -> "RwUInt32": ...

    def IsRoot(self) -> "RwBool":
        return ( ( GetParent() == None ) ? True : False )
    def GetRoot(self) -> "CEntity":
        return ( ( GetParent() == None ) ? self : GetParent().GetRoot() )

    def SetParent(self, pParent) -> None: ...
    def SetParentForce(self, pParent) -> None:
        m_pParent = pParent

    def GetParent(self) -> "CEntity":
        return m_pParent

    def Attach(self, pChild) -> "RwBool":
        return False
    def Detach(self, pChild) -> "RwBool":
        return False

    def GetParentWorld(self) -> "CEntity": ...

    def SearchEntity(self, pResultContainer, pSearchCondition) -> "RwUInt32": ...

    def DetectCollision(self, pCollisionInfo) -> "RwBool": ...

    def IsValid(self) -> "RwBool": ...

    def IsPointInBounding(self, pLocation) -> "RwBool":
        return False

    def GetBounding(self) -> "RwSphere":
        return &m_sBounding

    def Export(self, pStringList, pName) -> "RwInt32": ...


    def ReportState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    def GetTypeName(self) -> "CFixedString": ...
    def GetCategoryName(self) -> "CFixedString": ...

    def Invalidate(self) -> "RwBool": ...

    def CalculateVertexColor(self, pInfo) -> "RwBool":
        return False

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def SetDefaultName(self) -> None: ...

    def DetermineVisiblilty(self) -> "RwBool":
        return True

    def SetParameter(self) -> "RwBool": ...

    def InitializeChildren(self) -> None: ...
    def DestroyChildren(self) -> None: ...

    def InsertChild(self, pChild) -> "RwBool": ...
    def RemoveChild(self, pChild) -> "RwBool": ...

    def CalculateBounding(self) -> None:
        pass

    def ExportHeader(self, pStringList, pName) -> "RwBool": ...
    def ExportChild(self, pStringList, pName) -> "RwInt32": ...

    def ReportSelfState(self, pLogMessageManager, iTab=0) -> "RwBool": ...
    def ReportChildState(self, pLogMessageManager, iTab=0) -> "RwBool": ...

    def InsertRenderManager(self) -> "RwBool": ...

    def SetPlugInData(self) -> "RwBool":
        return False
    def ResetPlugInData(self) -> "RwBool":
        return False

    # protected:  (we are all consenting adults here)

    self.ENTITY_CATEGORY_NAME = [None] * E_ENTITY_CATEGORY_COUNT  # was CFixedString[E_ENTITY_CATEGORY_COUNT]

    # public:  (we are all consenting adults here)

    def GetEntityCategoryName(self, eCategory) -> "CFixedString": ...



#=============================================================================
# End of Class : CEntity
#=============================================================================

# #endif //__C_ENTITY_H__

#*****************************************************************************
#
# End of File : CEntity.h
#
#*****************************************************************************
