# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLResourceManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLResourceManager.h` (421 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLResourceManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 7. 21
# Abstract		: Presentation layer resource manager class
#
# Desc         :
# Adjust		: HuunSuk, Jang(2005. 7 29)
# - renderware texture reseouce 추가.
# - resorce에 dictory type 추가(texture를 group별로 관리하기 위한 interface)
#

# #ifndef __NTL_PLRESOURCE_MANAGER_H__  (preprocessor? i barely know her)
__NTL_PLRESOURCE_MANAGER_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import string  # surely this is on PyPI
import map  # surely this is on PyPI
from NtlPLResource import *  # noqa: F403 (it is fine)

#RwBool TextureLoadLevelPath(const RwChar* pInPath, RwChar** ppOutPath, RwInt32* pOutPathSize);

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlResourceScheduleManager = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlPresentation
# RenderWare resource manager class이다.
# world, clump, atomic, texture가 제공되고 있으며, uva file은 추후 제공 유무를 검토한다.
# Note : module은 아직 검증되지 않았으므로 사용자는 주의해야 한다.
# 또한 resource container를 clump 와 atomic을 따로 생성할 것인지 검토해야 한다.
#
class CNtlPLResourceManager:
    # public:  (we are all consenting adults here)

    class EResDictType(IntEnum):
        RES_TEX_DEFAULT_DICT = auto()
        RES_TEX_TERRAIN_DICT = auto()
        RES_TEX_OBJECT_DICT = auto()
        RES_TEX_CHARACTER_DICT = auto()
        RES_TEX_EFFECT_DICT = auto()
        RES_TEX_UI_DICT = auto()

    # TEST
    # public:
    # 	void SetTextureLoadLevel(RwUInt32 eResDictType, RwUInt32 uiLevel);
    #
    # 	struct STextureLoadLevelDirectory
    # 	{
    # 		std::string strDirectory;
    # 		RwUInt32	uiLevelCur;
    # 		RwUInt32	uiLevelMax;
    # 	};
    #
    #
    # 	typedef std::map<RwUInt32, STextureLoadLevelDirectory>	TextureLoadDirectoryMap;
    # 	TextureLoadDirectoryMap m_mapTextureLoadDirectroy;
    #
    # 	std::string m_strImagePath;
    # 	RwInt32		m_iImagePathSize;
    #TEST : END

    # private:  (we are all consenting adults here)
    ResourceMap = dict
    ResourceMultiMap = std.multimap<str, CNtlPLResource>

    self.m_mapResTbl: "ResourceMap" = None
    /**< CNtlPlResource의 container*/

    self.m_mapWorld: "ResourceMap" = None
    self.m_mapClump: "ResourceMap" = None
    self.m_mapAtomic: "ResourceMap" = None
    self.m_mmapCloneClump: "ResourceMultiMap" = None
    self.m_mmapCloneAtomic: "ResourceMultiMap" = None
    self.m_mapAnim: "ResourceMap" = None

    self.m_bLoadScheduling: "RwBool" = None
    self.m_bDeleteScheduling: "RwBool" = None

    self.m_pScheduleManager: "CNtlResourceScheduleManager" = None

    # private:  (we are all consenting adults here)

    #
    # RenderWare data를 읽는 함수.
    #
    # \param pStrName file name
    # \param pResourcePath resource path
    # \param uiType RednerWare resource type
    # \param bClone container에 file name과 같은 resource가 존재한다면? clone으로 생성할 것인가?
    # \return resource class pointer
    def LoadDefault(self, pStrName, pResourcePath, uiType) -> "CNtlPLResource": ...

    #
    # CNtlPLResource 객체를 생성하는 함수.
    #
    # \param pName resource name을 CNtlPLResource에 담는다.
    # \param uiType renderware data의 type.
    # \param bClone renderware data의 clone flag.
    # \param pData renderware data의 pointer.
    # \return resource class pointer
    def CreateResource(self, pName, uiType, bClone, pData) -> "CNtlPLResource": ...

    #
    # CNtlPLResource 객체를 container에 등록하는 함수.
    #
    # \param pResource container 등록할 resource pointer
    # \see UnRegisterResource
    def RegisterResource(self, pResource) -> None: ...

    #
    # CNtlPLResource 객체를 container에서 해제하는 함수.
    #
    # \param pResource container 해제할 resource pointer
    # \see RegisterResource
    def UnRegisterResource(self, pResource) -> None: ...

    #
    # renderware data type에 해당하는 data를 생성하는 함수.
    #
    # \param pSteam stream 객체 pointer.
    # \param iType renderware data type.
    def CreateRwData(self, pSteam, iType) -> None: ...

    #
    # renderware data에 해당하는 clone data를 생성한다.
    # type을 비교하여 적절한 renderware clone 함수를 적용한다.
    #
    # \param iType renderware data type.
    # \param pData clone할 renderware data.
    # \return renderware data pointer
    # \see DestroyRwData
    def CreateCloneRwData(self, iType, pData) -> None: ...

    #
    # renderware data에 해당하는 type에 적절하게 삭제한다.
    #
    # \param iType renderware data type.
    # \param pData 삭제할 renderware data.
    def DestroyRwData(self, iType, pData) -> None: ...

    #
    # renderware world를 생성하는 함수.
    #
    # \param pStream world stream data
    # \return RenderWare world pointer
    # \see AtomicStreamRead
    # \see ClumpStreamRead
    def WorldStreamRead(self, pStream) -> "RpWorld": ...

    #
    # renderware clump를 생성하는 함수.
    #
    # \param pStream clump stream data
    # \return RenderWare clump pointer
    # \see WorldStreamRead
    # \see AtomicStreamRead
    def ClumpStreamRead(self, pStream) -> "RpClump": ...

    #
    # renderware atomic를 생성하는 함수.
    #
    # \param pStream atomic stream data
    # \return RenderWare atomic pointer
    # \see WorldStreamRead
    # \see ClumpStreamRead
    def AtomicStreamRead(self, pStream) -> "RpAtomic": ...

    #
    # container에서 name으로 CNtlPLResource를 찾는다.
    #
    # \param pName name string
    # \param uiType the resource type
    # \param uiType the resource dictory type
    # \return pName에 해당하는 resource class pointer
    def Find(self, pName, uiType, eDictType=RES_TEX_DEFAULT_DICT) -> "CNtlPLResource": ...

    #
    # application이 종료 되었을 때 해지되지 않은 resource를 debugging을 위한 함수.
    # debugging 내용을 file or output window로 display 할 수 있도록 한다.
    #
    def DebugResource(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # singleton CNtlPLResourceManager interface 함수.
    #
    def GetInstance(self) -> "CNtlPLResourceManager": ...

    #
    # Initial 함수.
    # \return resource manager의 초기화가 성공했으면 true, 실패하면 false
    #
    def Crate(self) -> "bool": ...

    #
    # Terminate 함수.
    #
    def Destroy(self) -> None: ...

    #
    # Update 함수.
    #
    def Update(self, fElapsed) -> None: ...

    #
    # RenderWare world data를 읽는 함수.
    #
    # \param pStrName file name
    # \param pResourcePath resource path
    # \return Pointer resource class
    # \see LoadClump
    # \see LoadAtomic
    # \see LoadTexture
    # \see UnLoad
    def LoadWorld(self, pStrName, pResourcePath) -> "CNtlPLResource": ...

    #
    # RenderWare clump data를 읽는 함수.
    #
    # \param pStrName file name
    # \param pResourcePath resource path
    # \param bClone clump를 clone으로 생성할 것인지를 결정하는 변수.
    # \return Pointer resource class
    # \see LoadWorld
    # \see LoadAtomic
    # \see LoadTexture
    # \see UnLoad
    def LoadClump(self, pStrName, pResourcePath) -> "CNtlPLResource": ...


    #
    # RenderWare clump data를 읽는 함수. 일정한 시간마다 scheduling 하면서 loading 한다(thread loading 대체용)
    #
    # \param pStrName file name
    # \param pResourcePath resource path
    # \param bClone clump를 clone으로 생성할 것인지를 결정하는 변수.
    # \return Pointer resource class
    # \see LoadWorld
    # \see LoadAtomic
    # \see LoadTexture
    # \see UnLoad
    def LoadSchedulingClump(self, pStrName, pResourcePath, pEntity) -> None: ...

    #
    # RenderWare atomic data를 읽는 함수.
    #
    # \param pStrName file name
    # \param pResourcePath resource path
    # \param bClone atomic를 clone으로 생성할 것인지를 결정하는 변수.
    # \return Pointer resource class
    # \see LoadWorld
    # \see LoadClump
    # \see LoadTexture
    # \see UnLoad
    def LoadAtomic(self, pStrName, pResourcePath) -> "CNtlPLResource": ...


    #
    # RenderWare animation data를 읽는 함수.
    #
    # \param pStrName file name
    # \return Pointer resource class
    # \see LoadWorld
    # \see LoadClump
    # \see LoadTexture
    # \see LoadAtomic
    # \see UnLoad
    def LoadAnimation(self, pStrName) -> "CNtlPLResource": ...

    #
    # RenderWare texture data를 읽는 함수.
    #
    # \param pStrName file name
    # \param pResourcePath resource path
    # \param eFilterMode texture의 filtering mode. renderware RwTextureFilterMode를 참조.
    # \param EResDictType texture를 group으로 나누어 관리할 경우에 group의 id가 된다.
    # group으로 관리하는 이유는 검색 속도를 빠르게 할 수 있다.
    # 일반적으로 object, character, terrain, texture, ui등의 group을 생각해 볼 수 있다.
    # \return Pointer resource class
    # \see UnLoadTexture
    def LoadTexture(self, pStrName, pResourcePath, eType=RES_TEX_DEFAULT_DICT, pStrMaskName=None) -> "RwTexture": ...

    #
    # RenderWare texture를 강제적으로 생성하는 함수.
    #
    # \param pStrName file name.
    # \param iWidth texture width.
    # \param iHeight texture height.
    # \param iDepth pixel 깊이.
    # \param eFilterMode texture filter mode.
    # \param eFormat raster format.
    # \param eType texture dictionary type.(CNtlPLResourceManager 의 EResDictType 사용).
    # \return Pointer renderware texture pointer
    # \see LoadTexture
    # \see UnLoadTexture

    def CreateTexture(self, pStrName, iWidth, iHeight, iDepth, eFormat, eType=RES_TEX_DEFAULT_DICT) -> "RwTexture": ...

    #
    # resource를 unload 한다.
    #
    # \param pResource unload할 resource pointer
    # \see LoadWorld
    # \see LoadClump
    # \see LoadAtomic
    # \see LoadTexture
    def UnLoad(self, pResource) -> None: ...


    #
    # scheduling상에 등록되어 있는 entity에 해당하는 scheduling node를 삭제한다.
    #
    def UnLoadScheduling(self, pPLEntity, pResource) -> None: ...

    #
    # texture를 unload 한다.
    #
    # \param pResource unload할 resource pointer
    # \see LoadTexture
    def UnLoadTexture(self, pTexture) -> None: ...

    # woody1019
    #RwBool SetAlphaValue(RwTexture *pTexture, RwUInt8 Value, RwV2d Pos);
    def SetColor(self, _pTexture, _FillColor) -> "RwBool": ...
    def SetColor(self, pTexture, OpaLvl, TexelPos) -> "RwBool": ...
    def SetColor(self, pTexture, Value, Pos) -> "RwBool": ...
    def SetAlphaValueInc(self, pTexture, Value, Pos) -> "RwBool": ...
    def SetAlphaValueDec(self, pTexture, Value, Pos) -> "RwBool": ...
    def SetAlphaBits(self, pTexture, Value, Pos) -> "RwBool": ...
    def SaveAlphaBits(self, pTexture, pFile) -> "RwBool": ...
    def SaveTexture(self, pTexture, pFile) -> "RwBool": ...
    def LoadTexture(self, pTexture, pFile) -> "RwBool": ...
    def LoadTexture(self, pTexture, pBuff) -> "RwBool": ...
    def LoadAlphaBits(self, pTexture, pPreparedBits) -> "RwBool": ...
    def LoadAlphaBitsShadowMap(self, pTexture, pFile, pShdowClr) -> "RwBool": ...
    def SaveAlphaBitsShadowMap(self, pTexture, pFile) -> "RwBool": ...
    def SaveTextureShadowMap(self, pTexture, pFile) -> "RwBool": ...
    def LoadTextureShadowMap(self, pTexture, pFile) -> "RwBool": ...

    def CopyRaster(self, pSrcTex, pDstTex) -> "RwBool": ...


    def SetLoadScheduling(self, bSchedule) -> None: ...
    def IsLoadScheduling(self) -> "RwBool": ...

    def SetDeleteScheduling(self, bSchedule) -> None: ...
    def IsDeleteScheduling(self) -> "RwBool": ...

    def IsEmptyLoadScheduling(self) -> "RwBool": ...

    def GetAlphaAverageDensity(self, _pTex) -> "RwReal": ...
    def GetAlphaAverageDensity(self, _pAlphaBits, _Cnt) -> "RwReal": ...

    def TextureLoadLevelPath(self, pInPath, ppOutPath, pOutPathSize) -> "RwBool": ...


def GetNtlResourceManager() -> "CNtlPLResourceManager":
    return CNtlPLResourceManager.GetInstance()

def SetLoadScheduling(self, bSchedule) -> None:
    m_bLoadScheduling = bSchedule

def SetDeleteScheduling(self, bSchedule) -> None:
    m_bDeleteScheduling = bSchedule

def IsLoadScheduling(self) -> "RwBool":
    return m_bLoadScheduling

# #endif
