# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPicking.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPicking.h` (233 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_PICKING_H_  (preprocessor? i barely know her)
_NTL_PICKING_H_ = True


from NtlPLPicking import *  # noqa: F403 (it is fine)


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")


# template<class _Ty>  (duck typing has entered the chat)
class CCompare:
    # public:  (we are all consenting adults here)
    def __operator___(self, _Left, _Right) -> "bool":
        if _Left.pPLEntity and _Right.pPLEntity:
            if _Left.pPLEntity.GetPickingOrder() == _Right.pPLEntity.GetPickingOrder():
                return (_Left.fDist < _Right.fDist)
            else:
                return (_Left.pPLEntity.GetPickingOrder() > _Right.pPLEntity.GetPickingOrder())

        return (_Left.fDist < _Right.fDist)


class CNtlPicking:
    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum6335(IntEnum):
        RASTER_WIDTH = 4
        RASTER_HEIGHT = 4

    class AnonymousEnum5324(IntEnum):
        MAX_NUM_OF_MAX_ATOMIC = 5

    @dataclass  # was a struct
    class SPICK_INFO:
        def Init(self) -> None:
            uiID = 0xffff
            bRenderPolygonCheck = False
            pPLEntity = 0
            fDist = 0
            fRadius = 0.
            fResizedRadius = 0.
            pAtomic = 0

        self.uiID: "RwUInt16" = None
        self.bRenderPolygonCheck: "bool" = None
        self.pPLEntity: "CNtlPLEntity" = None
        self.fDist: "RwReal" = None
        self.fRadius: "RwReal" = None
        self.fResizedRadius: "RwReal" = None
        self.pAtomic: "RpAtomic" = None
        self.v3PickPos: "RwV3d" = None
    listdef_PICK_INFO_LIST = list
    vecdef_PICK_INFO_LIST = list
    hashdef_PICK_INFO_LIST = dict

    class CPickEntityPool:
        # public:  (we are all consenting adults here)
        class AnonymousEnum3896(IntEnum):
            eRESIZING_UNIT = 50

        # protected:  (we are all consenting adults here)
        self.m_FreeList: "listdef_PICK_INFO_LIST" = None

        # public:  (we are all consenting adults here)
        def __init__(self): ...
        def __del__(self): ...

        # public:  (we are all consenting adults here)
        def New(self) -> "SPICK_INFO": ...
        def Delete(self, pEntity) -> None: ...
        def Delete(self, pEntityList) -> None: ...

    class CPickEntityList:
        # public:  (we are all consenting adults here)
        self.m_defPickInfoList: "hashdef_PICK_INFO_LIST" = None
        self.m_defSortedInfoList: "vecdef_PICK_INFO_LIST" = None

        # public:  (we are all consenting adults here)
        def __init__(self):
            m_defSortedInfoList.reserve( 255 )

        # public:  (we are all consenting adults here)
        def IsEmpty(self) -> "bool":
            return m_defSortedInfoList.empty()

        def GetFirstSortedPickInfo(self) -> "SPICK_INFO":
            return IsEmpty() ? None : m_defSortedInfoList[0]

        def Push(self, iID, pPickInfo) -> None:
            m_defPickInfoList[iID] = pPickInfo
            m_defSortedInfoList.push_back( pPickInfo )

        def DepthSort(self) -> None:
            std.sort( m_defSortedInfoList.begin(), m_defSortedInfoList.end(), CCompare<SPICK_INFO*>() )

        def ClippingRenderingEntity(self, iNum) -> None:
            iCnt = 0
            itMask = m_defSortedInfoList.end()
            it = m_defSortedInfoList.begin()

            while True:  # was: for(; it != m_defSortedInfoList.end(); ++it)  TODO(snake): figure out what this loop does
                if not (*it).bRenderPolygonCheck:
                    continue

                if iCnt += 1 > iNum:
                    itMask = it
                    break

            if itMask != m_defSortedInfoList.end():
                m_defSortedInfoList.erase( itMask, m_defSortedInfoList.end() )

        def Clear(self, pEntityPool) -> None:
            pEntityPool.Delete( m_defPickInfoList )
            m_defSortedInfoList.clear()

    # Member variables
    # protected:  (we are all consenting adults here)
    self.s_ID: "RwUInt16" = None
    self.s_RenderID: "RwUInt16" = None
    self.s_fMinDist: "RwReal" = None

    self.m_pPickRaster: "RwRaster" = None
    self.m_pPickZRaster: "RwRaster" = None
    self.m_pPickTexture: "RwTexture" = None
    self.m_pPickPipeline: "RxPipeline" = None

    self.m_pPickEntityPool: "CPickEntityPool" = None
    self.m_pPickEntityList: "CPickEntityList" = None

    self.m_pTempRaster: "RwRaster" = None
    self.m_pTempZRaster: "RwRaster" = None

    self.m_v3CamPos: "RwV3d" = None
    self.m_fResizedRadius: "RwReal" = None

    self.m_bPickCharacter: "bool" = None
    self.m_bCharacterExclusion: "bool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetPickingCamera(self) -> "RwCamera": ...

    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def Pick(self, pCamera, pWorld, v2ScrPos, fPickDist, sPickInfo) -> "bool": ...

    def Render_PickCamera(self) -> None: ...

    def SaveAsFile(self, pFileName) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # Bounding check占쏙옙 占쏙옙占쏙옙 占쌉쇽옙占쏙옙
    def ResizeBoundingSphereCB(self, pAtomic, pData) -> "RwSphere": ...
    def PickAtomicBoundBoxCB(self, pInters, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic": ...
    def PickAtomicPolygonCB(self, pInters, pRpColTri, fRatio, pData) -> "RpCollisionTriangle": ...

    # Polygon check占쏙옙 占쏙옙占쏙옙 占쌉쇽옙占쏙옙
    def CreateRaster(self, pRaster, pZRaster, pTexture) -> "bool": ...
    def DeleteRaster(self, pRaster, pZRaster, pTexture) -> None: ...
    def UpdateCamera_Begin(self, pCamera) -> None: ...
    def UpdateCamera_End(self, pCamera) -> None: ...

    def CreatePipeLine(self) -> "RxPipeline": ...
    def DeletePipeLine(self, pPipeLine) -> None: ...
    def PickingPipeLineCB(self, pRepEntry, pObject, byType, uiFlags) -> None: ...

    def RenderPickedAtoms(self, pPipeLine) -> None: ...



#////////////////////////////////////////////////////////////////////////
#
#	Bounding box resizing 占쏙옙占쏙옙占쏙옙 크占썩를 占쏙옙占싹깍옙 占쏙옙占쏙옙 占쌓쏙옙트占쏙옙 클占쏙옙占쏙옙
#
#////////////////////////////////////////////////////////////////////////


class COptimizeBBox:
    # public:  (we are all consenting adults here)
    def Render(self) -> None: ...



# #endif
