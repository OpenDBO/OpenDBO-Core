# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLResourceManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLResourceManager.cpp` (1558 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
import crtdbg  # surely this is on PyPI
HEAP_CHECK = lambda : do { if (not _CrtCheckMemory()) { OutputDebugStringA("HEAP CORRUPTION DETECTED in NtlPLResourceManager.cpp\n"); __debugbreak(); } } while(0)
# #else
HEAP_CHECK = lambda : ((void)0)
# #endif
from rtanim import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLResourceScheduling import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)

from NtlStringUtil import *  # noqa: F403 (it is fine)

# _rwImageSwapPath(&m_pcPathTemp, &m_iPathSizeTemp);
# RwImageSetPath(strImagePath.c_str());

# RwBool TextureLoadLevelPath(const RwChar* pInPath, RwChar** ppOutPath, RwInt32* pOutPathSize)
# {
# 	return GetNtlResourceManager()->TextureLoadLevelPath(pInPath, ppOutPath, pOutPathSize);
# }
#
# RwBool CNtlPLResourceManager::TextureLoadLevelPath(const RwChar* pInPath, RwChar** ppOutPath, RwInt32* pOutPathSize)
# {
# 	RwBool bResult	= FALSE;
# 	m_strImagePath	= pInPath;
# 	m_strImagePath	= StringReplace(m_strImagePath, "\\", "/");
#
# 	std::transform(m_strImagePath.begin(), m_strImagePath.end(), m_strImagePath.begin(), tolower);
# 	for (TextureLoadDirectoryMap::iterator it = m_mapTextureLoadDirectroy.begin(); it != m_mapTextureLoadDirectroy.end(); ++it)
# 	{
# 		std::string strLevel	= it->second.strDirectory;
# 		switch (it->second.uiLevelCur)
# 		{
# 		case 1:
# 			strLevel += "_lv1/";
# 			break;
# 		case 2:
# 			strLevel += "_lv2/";
# 			break;
# 		case 3:
# 			strLevel += "_lv3/";
# 			break;
# 		default:
# 			continue;
# 		}
#
# 		m_strImagePath	= StringReplace(m_strImagePath, it->second.strDirectory + "/", strLevel);
# 		bResult			= TRUE;
# 	}
#
# 	if (bResult)
# 	{
# 		if (m_strImagePath.substr(m_strImagePath.size()) != ";")
# 		{
# 			m_strImagePath += ";";
# 		}
# 		m_strImagePath += pInPath;
#
# 		*ppOutPath		= const_cast<RwChar*>(m_strImagePath.c_str()); // 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占싱뤄옙占쏙옙 占쏙옙占쏙옙...
# 		*pOutPathSize	= m_strImagePath.size();
# 	}
# 	return bResult;
# }
#
# void CNtlPLResourceManager::SetTextureLoadLevel(RwUInt32 eResDictType, RwUInt32 uiLevel)
# {
#
# 	TextureLoadDirectoryMap::iterator	it		= m_mapTextureLoadDirectroy.find(eResDictType);
# 	RwUInt32							uiMax	= 0;
#
# 	if (it == m_mapTextureLoadDirectroy.end())
# 	{
# 		TextureLoadDirectoryMap::_Pairib	pairib;
# 		STextureLoadLevelDirectory			sTextureLoadLevelDirectory;
#
# 		switch (eResDictType)
# 		{
# 		case RES_TEX_TERRAIN_DICT:
# 			sTextureLoadLevelDirectory.strDirectory = "ntlwe";
# 			sTextureLoadLevelDirectory.uiLevelCur	= 0;
# 			sTextureLoadLevelDirectory.uiLevelMax	= 3;
#
# 			pairib = m_mapTextureLoadDirectroy.insert(TextureLoadDirectoryMap::value_type(RES_TEX_TERRAIN_DICT, sTextureLoadLevelDirectory));
# 			break;
# 		case RES_TEX_OBJECT_DICT:
# 			sTextureLoadLevelDirectory.strDirectory = "object";
# 			sTextureLoadLevelDirectory.uiLevelCur	= 0;
# 			sTextureLoadLevelDirectory.uiLevelMax	= 3;
#
# 			pairib = m_mapTextureLoadDirectroy.insert(TextureLoadDirectoryMap::value_type(RES_TEX_OBJECT_DICT, sTextureLoadLevelDirectory));
# 			break;
# 		case RES_TEX_CHARACTER_DICT:
# 			sTextureLoadLevelDirectory.strDirectory = "character";
# 			sTextureLoadLevelDirectory.uiLevelCur	= 0;
# 			sTextureLoadLevelDirectory.uiLevelMax	= 3;
#
# 			pairib = m_mapTextureLoadDirectroy.insert(TextureLoadDirectoryMap::value_type(RES_TEX_CHARACTER_DICT, sTextureLoadLevelDirectory));
# 			break;
# 		default:
# 			return;
# 		}
#
# 		if (!pairib.second)
# 		{
# 			return;
# 		}
#
# 		it = pairib.first;
# 	}
#
# 	it->second.uiLevelCur = uiLevel;
#
# 	CLAMP(it->second.uiLevelCur, 0, it->second.uiLevelMax);
# }

def __init__(self):
    # 	SetTextureLoadLevel(RES_TEX_TERRAIN_DICT, 0);
    # 	SetTextureLoadLevel(RES_TEX_OBJECT_DICT, 0);
    # 	SetTextureLoadLevel(RES_TEX_CHARACTER_DICT, 0);

    m_bLoadScheduling = False
    m_bDeleteScheduling = False

    m_pScheduleManager = NTL_NEW CNtlResourceScheduleManager

#
# singleton CNtlPLResourceManager interface 占쌉쇽옙.
#
def GetInstance(self) -> "CNtlPLResourceManager":
    ResMgr: "CNtlPLResourceManager" = None
    return &ResMgr

#
# Initial 占쌉쇽옙.
#
def Crate(self) -> "bool":
    return True


#
# Terminate 占쌉쇽옙.
#
def Destroy(self) -> None:
    if m_pScheduleManager:
        NTL_DELETE(m_pScheduleManager)

    # #ifdef _DEBUG

    DebugResource()

    # #endif


#
# Update 占쌉쇽옙.
#

def Update(self, fElapsed) -> None:
    def NTL_SPROFILE(Update):

        if m_pScheduleManager:
            m_pScheduleManager.Update(fElapsed)

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    #
    # application占쏙옙 占쏙옙占쏙옙 占실억옙占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 resource占쏙옙 debugging占쏙옙 占쏙옙占쏙옙 占쌉쇽옙.
    # debugging 占쏙옙占쏙옙占쏙옙 file or output window占쏙옙 display 占쏙옙 占쏙옙 占쌍듸옙占쏙옙 占싼댐옙.
    #
    def DebugResource(self) -> None:
        NTL_ASSERT(m_mapWorld.size() == 0, "CNtlPLResourceManager::DebugResource => world is not empty")
        NTL_ASSERT(m_mapClump.size() == 0, "CNtlPLResourceManager::DebugResource => clump is not empty")
        NTL_ASSERT(m_mapAtomic.size() == 0, "CNtlPLResourceManager::DebugResource => atomic is not empty")
        NTL_ASSERT(m_mmapCloneClump.size() == 0, "CNtlPLResourceManager::DebugResource => clone clump is not empty")
        NTL_ASSERT(m_mmapCloneAtomic.size() == 0, "CNtlPLResourceManager::DebugResource => clone atomic is not empty")
        NTL_ASSERT(m_mapAnim.size() == 0, "CNtlPLResourceManager::DebugResource => animation is not empty")


#
# CNtlPLResource 占쏙옙체占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙.
#
# \param pName resource name을 CNtlPLResource에 담는다.
# \param iType renderware data占쏙옙 type.
# \param iType renderware data占쏙옙 pointer.
def CreateResource(self, pName, uiType, bClone, pData) -> "CNtlPLResource":
    NTL_FUNCTION("CNtlPLResourceManager::CreateResource")

    pNewResource = NTL_NEW CNtlPLResource
    pNewResource.SetName(pName)
    pNewResource.SetType(uiType)
    pNewResource.SetClone(bClone)
    pNewResource.SetData(pData)
    pNewResource.AddRef()

    NTL_RETURN(pNewResource)

#
# CNtlPLResource ��ü�� container�� ����ϴ� �Լ�.
#
# \param pResource container ����� resource pointer
def RegisterResource(self, pResource) -> None:
    NTL_FUNCTION("CNtlPLResourceManager::RegisterResource")

    strName = pResource.GetName()

    match pResource.GetType():
        case rwID_WORLD:
            m_mapWorld[strName] = CNtlPLResource(pResource)
        break
        case rwID_CLUMP:
            if pResource.GetClone():
                m_mmapCloneClump.insert(ResourceMultiMap.value_type(strName, CNtlPLResource(pResource)))
        else:
            m_mapClump.insert(ResourceMultiMap.value_type(strName, CNtlPLResource(pResource)))
        break
        case rwID_ATOMIC:
            if pResource.GetClone():
                m_mmapCloneAtomic.insert(ResourceMultiMap.value_type(strName, CNtlPLResource(pResource)))
        else:
            m_mapAtomic.insert(ResourceMultiMap.value_type(strName, CNtlPLResource(pResource)))
        break
        case rwID_ANIMANIMATION:
            m_mapAnim[strName] = CNtlPLResource(pResource)
        break
        case _:
            NTL_ASSERTFAIL("CNtlPLResourceManager::RegisterResource doesn't support this RenderWare type ( " << pResource.GetType() << " )")
        break


    NTL_RETURNVOID()


#
# CNtlPLResource 占쏙옙체占쏙옙 container占쏙옙占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙.
#
# \param pResource container 占쏙옙占쏙옙占쏙옙 resource pointer
def UnRegisterResource(self, pResource) -> None:
    NTL_FUNCTION("CNtlPLResourceManager::UnRegisterResource")

    strName = pResource.GetName()

    match pResource.GetType():
        case rwID_WORLD:
            it: "ResourceMap.iterator" = None
            it = m_mapWorld.find(strName)
            if it != m_mapWorld.end():
                m_mapWorld.erase(it)
        break
        case rwID_CLUMP:
            if pResource.GetClone():
                it: "ResourceMultiMap.iterator" = None
                it = m_mmapCloneClump.find(strName)
                if it != m_mmapCloneClump.end():
                    iCount = m_mmapCloneClump.count(strName)
                    for i in range(0, iCount):
                        if (*it).second == pResource:
                            it = m_mmapCloneClump.erase(it)
                        else:
                            it += 1
            else:
                it: "ResourceMap.iterator" = None
                it = m_mapClump.find(strName)
                if it != m_mapClump.end():
                    m_mapClump.erase(it)

            iCount = m_mmapCloneClump.count(strName)
            if iCount <= 0:
                it = m_mapClump.find(strName)
                if it != m_mapClump.end():
                    pResourceData = (*it).second
                    UnLoad(pResourceData)
        break
        case rwID_ATOMIC:
            if pResource.GetClone():
                it: "ResourceMultiMap.iterator" = None
                it = m_mmapCloneAtomic.find(strName)
                if it != m_mmapCloneAtomic.end():
                    iCount = m_mmapCloneAtomic.count(strName)
                    for i in range(0, iCount):
                        if (*it).second == pResource:
                            it = m_mmapCloneAtomic.erase(it)
                        else:
                            it += 1
            else:
                it: "ResourceMap.iterator" = None
                it = m_mapAtomic.find(strName)
                if it != m_mapAtomic.end():
                    m_mapAtomic.erase(it)

            iCount = m_mmapCloneAtomic.count(strName)
            if iCount <= 0:
                it = m_mapAtomic.find(strName)
                if it != m_mapAtomic.end():
                    pResourceData = (*it).second
                    UnLoad(pResourceData)
        break
        case rwID_ANIMANIMATION:
            it: "ResourceMap.iterator" = None
            it = m_mapAnim.find(strName)
            if it != m_mapAnim.end():
                m_mapAnim.erase(it)
        break
        case _:
            NTL_ASSERTFAIL("CNtlPLResourceManager::UnLoad doesn't support this RenderWare type ( " << pResource.GetType() << " )")
        break


    NTL_RETURNVOID()

#
# RenderWare data占쏙옙 占싻댐옙 占쌉쇽옙.
# clump占쏙옙 atomic占쏙옙 처占쏙옙 占쏙옙占쏙옙占싹댐옙占쏙옙 clone clump 占쏙옙 atomic占쏙옙占쏙옙 占쌕쏙옙 占쏙옙占쏙옙占싹울옙 占쏙옙占쏙옙占싼댐옙.
#
# \param pStrName file name
# \param pResourcePath resource path
# \param uiType RednerWare resource type


#
# bool g_ResFlag = false;
# RwMemory Mem;
#
# void Doremi(void *file, RwUInt32 size, RwUInt32 status, RtFSFileOperation fileOp, void *data)
# {
# g_ResFlag = true;
# Mem.
# }

def LoadDefault(self, pStrName, pResourcePath, uiType) -> "CNtlPLResource":
    NTL_FUNCTION("CNtlPLResourceManager::Load")

    NTL_PRE(pStrName)

    #
    # g_ResFlag = false;
    # RtFileSystem *pDFS = NULL;
    # RtFileSystemFileFunctionTable defaultFFT;
    # pDFS = RtFSManagerGetDefaultFileSystem();
    # defaultFFT = pDFS->fsFileFunc;
    #
    # FileAccessFlag |= RTFILE_ACCESS_OPEN_READ;
    # FileAccessFlag |= RTFILE_ACCESS_OPEN_ASYNC;
    #
    # Mem.start = (unsigned char *)RwMalloc(512 * 131000 + 1, rwMEMHINTDUR_GLOBAL);
    # ReturnFile = RtFSManagerFOpen(pStrName, FileAccessFlag, Doremi, Mem.start);
    #
    # ReturnFile->status = RTFILE_STATUS_READY;
    # pDFS->fsFileFunc.read(ReturnFile, pBuffer, 512 * 131000);//33554432);
    #

    pFileName = Helper_AbstractFileName(RwChar(pStrName))

    pData = None
    pNewResource = None
    pResource = Find(pFileName, uiType)

    # What if a resource of the same name does not exist?
    if pResource == None:
        pStream = None
        buf = None

        sPackFileData: "SPackResFileData" = None
        bPack = GetNtlResourcePackManager().LoadObject(pStrName, sPackFileData)

        if bPack:
            buf = RwUInt8(RwMalloc(sPackFileData.uiSize, rwMEMHINTDUR_GLOBAL))
            if buf and GetNtlResourcePackManager().ReadEntry(sPackFileData, buf):
                mem: "RwMemory" = None
                mem.start = buf
                mem.length = sPackFileData.uiSize
                pStream = RwStreamOpen(rwSTREAMMEMORY, rwSTREAMREAD, mem)
            elif buf:
                RwFree(buf)
                buf = None
        else:
            pStream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, pStrName)

        if pStream:
            if pResourcePath:
                RwImageSetPath(pResourcePath)

            HeaderInfo: "RwChunkHeaderInfo" = None
            RwStreamReadChunkHeaderInfo(pStream, HeaderInfo)

            pData = CreateRwData(pStream, HeaderInfo.type)

            RwStreamClose( pStream, None )

            if buf:
                RwFree(buf)

            # a stream RenderWare cannot read registers nothing: a resource without data crashes its clone below
            if pData == None:
                NTL_RETURN(None)

            pNewResource = CreateResource(pFileName, uiType, False, pData)
            RegisterResource(pNewResource)
        else:  # If the corresponding clump is not loaded, NULL is returned. (by agebreak 2006-11-29)
            if buf:
                RwFree(buf)

            return None
    else:
        # When a resource of the same name exists.
        # clone data, not animation, world.
        if uiType != rwID_CLUMP and uiType != rwID_ATOMIC:
            pNewResource = pResource
            pNewResource.AddRef()

    # clone 占쏙옙占쏙옙占쏙옙 占쏙옙占쌔쇽옙..
    pResource = Find(pFileName, uiType)

    # clone 占쏙옙占쏙옙.
    if uiType == rwID_CLUMP or uiType == rwID_ATOMIC:
        pData = CreateCloneRwData( pResource.GetType(), pResource.GetData() )
        NTL_ASSERT(pData, "resource clone fail !!!" << NTL_VALIDSTRING(pResource.GetName()))

        if pData:
            pNewResource = CreateResource(pFileName, pResource.GetType(), True, pData)

        RegisterResource(pNewResource)

    NTL_RETURN(pNewResource)

#
# RenderWare world data占쏙옙 占싻댐옙 占쌉쇽옙.
#
# \param pStrName file name
# \param pResourcePath resource path

def LoadWorld(self, pStrName, pResourcePath) -> "CNtlPLResource":
    NTL_FUNCTION("CNtlPLResourceManager::LoadWorld")

    pResource = LoadDefault(pStrName, pResourcePath, rwID_WORLD)

    NTL_RETURN(pResource)

#
# RenderWare data占쏙옙 占싻댐옙 占쌉쇽옙.
#
# \param pStrName file name
# \param pResourcePath resource path
# \param bClone clump占쏙옙 clone占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싹댐옙 占쏙옙占쏙옙.

def LoadClump(self, pStrName, pResourcePath) -> "CNtlPLResource":
    NTL_FUNCTION("CNtlPLResourceManager::LoadClump")

    HEAP_CHECK()
    pResource = LoadDefault(pStrName, pResourcePath, rwID_CLUMP)
    HEAP_CHECK()
    if pResource == None:
        DBO_TRACE(False, "CNtlPLResourceManager::LoadClump the clump find not(" << pStrName << ")")
        NTL_RETURN(None)

    NTL_RETURN(pResource)

def LoadSchedulingClump(self, pStrName, pResourcePath, pEntity) -> None:
    if not m_bLoadScheduling:
        if pEntity:
            pEntity.CallPreSchedulingResource()

        pResource = LoadClump(pStrName, pResourcePath)

        if pEntity:
            pEntity.CallSchedulingResource(pResource)

        return

    m_pScheduleManager.AddSchedulingClump(pStrName, pResourcePath, pEntity)

#
# RenderWare data占쏙옙 占싻댐옙 占쌉쇽옙.
#
# \param pStrName file name
# \param pResourcePath resource path
# \param bClone atomic占쏙옙 clone占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싹댐옙 占쏙옙占쏙옙.

def LoadAtomic(self, pStrName, pResourcePath) -> "CNtlPLResource":
    NTL_FUNCTION("CNtlPLResourceManager::LoadAtomic")

    pResource = LoadDefault(pStrName, pResourcePath, rwID_ATOMIC)

    NTL_RETURN(pResource)

def LoadAnimation(self, pStrName) -> "CNtlPLResource":
    NTL_FUNCTION("CNtlPLResourceManager::LoadAnim")

    pResource = LoadDefault(pStrName, None, rwID_ANIMANIMATION)
    if pResource == None:
        DBO_ASSERT(False, "CNtlPLResourceManager::LoadAnimation the animation find not(" << pStrName << ")")
        NTL_RETURN(None)

    NTL_RETURN(pResource)

#
# RenderWare data占쏙옙 占싻댐옙 占쌉쇽옙.
#
# \param pStrName file name
# \param pResourcePath resource path
# \param eFilterMode texture占쏙옙 filtering mode. renderware RwTextureFilterMode占쏙옙 占쏙옙占쏙옙.
# \param EResDictType texture�� group���� ������ ������ ��쿡 group�� id�� �ȴ�.
# group占쏙옙占쏙옙 占쏙옙占쏙옙占싹댐옙 占쏙옙占쏙옙占쏙옙 占싯삼옙 占쌈듸옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쏙옙 占쌍댐옙.
# 占싹뱄옙占쏙옙占쏙옙占쏙옙 object, character, terrain, texture, ui占쏙옙占쏙옙 group占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쏙옙 占쌍댐옙.

def LoadTexture(self, pStrName, pResourcePath, eType=RES_TEX_DEFAULT_DICT*/, pStrMaskName=None*/) -> "RwTexture":
    NTL_FUNCTION("CNtlPLResourceManager::LoadTexture")

    NTL_PRE(pStrName)
    NTL_PRE(pResourcePath)

    HEAP_CHECK()
    RwImageSetPath(pResourcePath)


    pTexture = RwTextureRead(pStrName, pStrMaskName)
    HEAP_CHECK()
    if pTexture == None:
        acCurrentDirectory = [None] * 1024  # was RwChar[1024]
        GetCurrentDirectory(1024, acCurrentDirectory)
        DBO_WARNING_MESSAGE("the texture find not(" << pStrName << ") " << " - " << acCurrentDirectory << " - " << pResourcePath)

    # RwTextureSetFilterMode (pTexture, eFilterMode);
    # by HongHoDong (June 15, 2006) If you have the MIP option
    # Save and read If Mip is checked, it searches for Mipmap.
    # There is no problem for dds, but for png file there is a problem.
    #	DBO_WARNING_MESSAGE("Load Texture: " << pStrName);
    #	RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR); // enabled by daneos

    NTL_RETURN(pTexture)

def CreateTexture(self, pStrName, iWidth, iHeight, iDepth, eFormat, eType=RES_TEX_DEFAULT_DICT*/) -> "RwTexture":
    #	nWidth = GetSortSize(nWidth);
    #	nHeight = GetSortSize(nHeight);

    pRaster = RwRasterCreate(iWidth, iHeight, iDepth, rwRASTERTYPETEXTURE | eFormat)
    if pRaster == None:
        return None

    pRwTexture = RwTextureCreate(pRaster)
    if pRwTexture == None:
        RwRasterDestroy(pRaster)
        return None

    RwTextureSetName(pRwTexture, pStrName)

    RwTextureSetFilterMode(pRwTexture, rwFILTERLINEARMIPLINEAR)

    return pRwTexture


#
# resource占쏙옙 unload 占싼댐옙.
#
# \param pResource unload占쏙옙 resource pointer
def UnLoad(self, pResource) -> None:
    NTL_FUNCTION("CNtlPLResourceManager::UnLoad")

    pResource.ReleaseRef()
    if pResource.GetRefCount() == 0:
        UnRegisterResource(pResource)

        DBO_ASSERT(pResource.GetData(), "Resource Data is Null(" << pResource.GetName() << ")")

        if pResource.GetData():
            DestroyRwData(pResource.GetType(), pResource.GetData())

        NTL_DELETE(pResource)

    NTL_RETURNVOID()

#
# scheduling상에 등록되어 있는 entity에 해당하는 scheduling node를 삭제한다.
#
def UnLoadScheduling(self, pPLEntity, pResource) -> None:
    if pResource:
        if not m_bDeleteScheduling:
            UnLoad(pResource)
            return

    m_pScheduleManager.UnLoadScheduling(pPLEntity, pResource)

#
# container占쏙옙占쏙옙 name占쏙옙占쏙옙 CNtlPLResource占쏙옙 찾占승댐옙.
#
# \param pTexture texture pointer
def UnLoadTexture(self, pTexture) -> None:
    RwTextureDestroy(pTexture)

#
# container占쏙옙占쏙옙 name占쏙옙占쏙옙 CNtlPLResource占쏙옙 찾占승댐옙.
#
# \param pName name string
# \param uiType the resource type
# \param uiType the resource dictory type

def Find(self, pName, uiType, eDictType=RES_TEX_DEFAULT_DICT*/) -> "CNtlPLResource":
    NTL_FUNCTION("CNtlPLResourceManager::Find")

    strName = pName

    match uiType:
        case rwID_WORLD:
            it: "ResourceMap.iterator" = None
            it = m_mapWorld.find(strName)
            if it != m_mapWorld.end():
                NTL_RETURN( (*it).second )
            else:
                NTL_RETURN(None)
        break
        case rwID_CLUMP:
            it: "ResourceMap.iterator" = None
            it = m_mapClump.find(strName)
            if it != m_mapClump.end():
                NTL_RETURN( (*it).second )
            else:
                NTL_RETURN(None)
        break
        case rwID_ATOMIC:
            it: "ResourceMap.iterator" = None
            it = m_mapAtomic.find(strName)
            if it != m_mapAtomic.end():
                NTL_RETURN( (*it).second )
            else:
                NTL_RETURN(None)
        break
        case rwID_ANIMANIMATION:
            it: "ResourceMap.iterator" = None
            it = m_mapAnim.find(strName)
            if it != m_mapAnim.end():
                NTL_RETURN( (*it).second )
            else:
                NTL_RETURN(None)
        break
        case _:
            NTL_ASSERTFAIL("CNtlPLResourceManager::DestroyRwData doesn't support this RenderWare type ( " << uiType << " )")
        break


    NTL_RETURN(None)

#
# renderware world占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙.
#
# \param pStream world stream data
def WorldStreamRead(self, pStream) -> "RpWorld":
    NTL_FUNCTION("CNtlPLResourceManager::WorldStreamRead")
    NTL_PRE(pStream)

    pWorld: "RpWorld" = None

    pWorld = RpWorldStreamRead(pStream)

    NTL_POST(pWorld)

    NTL_RETURN( pWorld )


#
# renderware atomic占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙.
#
# \param pStream atomic stream data
def AtomicStreamRead(self, pStream) -> "RpAtomic":
    NTL_FUNCTION("RWS::CRenderwareResource::AtomicStreamRead")
    NTL_PRE(pStream)

    pAtomic: "RpAtomic" = None

    pAtomic = RpAtomicStreamRead(pStream)

    NTL_POST(pAtomic)

    NTL_RETURN ( pAtomic )



#
# renderware clump占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙.
#
# \param pStream clump stream data

def ClumpStreamRead(self, pStream) -> "RpClump":
    NTL_FUNCTION("CNtlPLResourceManager::ClumpStreamRead")
    NTL_PRE(pStream)

    pClump: "RpClump" = None

    #RwStreamFindChunk(pStream, rwID_CLUMP, NULL, NULL);

    pClump = RpClumpStreamRead(pStream)

    NTL_POST(pClump)

    NTL_RETURN(pClump)



#
# renderware data type占쏙옙 占쌔댐옙占싹댐옙 data占쏙옙 占쏙옙占쏙옙占싹댐옙 占쌉쇽옙.
#
# \param pSteam stream 占쏙옙체 pointer.
# \param iType renderware data type.

def CreateRwData(self, pStream, iType) -> None:
    NTL_FUNCTION("CNtlPLResourceManager::CreateRwData")

    pData = None

    match iType:
        case _:
            case rwID_NAOBJECT:
                RWS_ASSERTFAIL("CNtlPLResourceManager::Load doesn't support this RenderWare type ( " << iType << " )")
        break

        case rwID_WORLD:
            pData = WorldStreamRead(pStream)
        break
        case rwID_CLUMP:
            pData = ClumpStreamRead(pStream)
        break
        case rwID_ATOMIC:
            pData = AtomicStreamRead(pStream)
        break
        case rwID_ANIMANIMATION:
            pData = RtAnimAnimationStreamRead (pStream)
        break
        #		case rwID_HANIMANIMATION:
        #			RtHAnimAnimationStreamRead (pStream);
        #			break;
        #				case rwID_TEXDICTIONARY:   pData = TexDictionaryStreamRead(pStream);    break;
        #				case rwID_PITEXDICTIONARY: pData = PiTexDictionaryStreamRead(pStream);  break;
        #				case rwID_HANIMANIMATION:  pData = RpHAnimAnimationStreamRead(pStream); break;
        #				case rwID_2DMAESTRO:       pData = MaestroStreamRead(pStream);          break;
        #				case rwID_2DFONT:          pData = FontStreamRead(pStream);             break;

    NTL_RETURN(pData)

#
# renderware data占쏙옙 占쌔댐옙占싹댐옙 clone data占쏙옙 占쏙옙占쏙옙占싼댐옙.
# type占쏙옙 占쏙옙占싹울옙 占쏙옙占쏙옙占쏙옙 renderware clone 占쌉쇽옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
#
# \param iType renderware data type.
# \param pData clone占쏙옙 renderware data.
def CreateCloneRwData(self, iType, pData) -> None:
    NTL_FUNCTION("CNtlPLResourceManager::GetCloneData")

    pNewData = None

    match iType:
        case rwID_WORLD:
            break
        case rwID_CLUMP:
            pNewData = RpClumpClone(RpClump(pData))
        break
        case rwID_ATOMIC:
            pNewData = RpAtomicClone(RpAtomic(pData))
        break

    NTL_RETURN(pNewData)

#
# renderware data占쏙옙 占쌔댐옙占싹댐옙 type占쏙옙 占쏙옙占쏙옙占싹곤옙 占쏙옙占쏙옙占싼댐옙.
#
# \param iType renderware data type.
# \param pData 占쏙옙占쏙옙占쏙옙 renderware data.
def DestroyRwData(self, iType, pData) -> None:
    NTL_FUNCTION("CNtlPLResourceManager::DestroyRwData")

    match iType:
        case rwID_WORLD:
            RpWorldDestroy(RpWorld(pData))
        break
        case rwID_CLUMP:
            RpClumpDestroy(RpClump(pData))
        break
        case rwID_ATOMIC:
            RpAtomicDestroy(RpAtomic(pData))
        break
        case rwID_TEXTURE:
            RwTextureDestroy(RwTexture(pData))
        break
        case rwID_ANIMANIMATION:
            RtAnimAnimationDestroy(RtAnimAnimation(pData))
        break
        case _:
            NTL_ASSERTFAIL("CNtlPLResourceManager::DestroyRwData doesn't support this RenderWare type ( " << iType << " )")
        break


    NTL_RETURNVOID()

def LoadAlphaBits(self, pTexture, pPreparedBits) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::LoadAlphaBits")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)
    CurIdx: "RwInt32" = None
    pDest: "DWORD" = None

    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        for PosY in range(0, RwTexH):
            for PosX in range(0, RwTexW):
                CurIdx = RwTexW * PosY + PosX
                pDest = pBits + CurIdx
                (*pDest) = ((pPreparedBits[CurIdx]) << 24)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def LoadAlphaBitsShadowMap(self, pTexture, pFile, pShdowClr) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::LoadAlphaBits")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)
    CurIdx: "RwInt32" = None
    pDest: "DWORD" = None

    uiShadowGray = Helper_RGB2Gray(pShdowClr.red, pShdowClr.green, pShdowClr.blue)
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        for PosY in range(0, RwTexH):
            for PosX in range(0, RwTexW):
                CurIdx = RwTexW * PosY + PosX
                pDest = pBits + CurIdx

                uiGray = 255
                .fread(uiGray, len(RwUInt8), 1, pFile)

                if uiGray == 255:
                    (*pDest) = 0xffffffff
                else:
                    iAdd = uiGray - uiShadowGray

                    R = (pShdowClr.red + iAdd)
                    G = (pShdowClr.green + iAdd)
                    B = (pShdowClr.blue + iAdd)

                    CLAMP(R, 0, 255)
                    CLAMP(G, 0, 255)
                    CLAMP(B, 0, 255)

                    (*pDest) = (0xff000000 | (R) << 16 | (G) << 8 | (B) << 0)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def SaveAlphaBitsShadowMap(self, pTexture, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::LoadAlphaBits")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)
    CurIdx: "RwInt32" = None
    pDest: "DWORD" = None

    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKREAD)
        for PosY in range(0, RwTexH):
            for PosX in range(0, RwTexW):
                CurIdx = RwTexW * PosY + PosX
                pDest = pBits + CurIdx

                A = (((*pDest) & 0xff000000) >> 24)
                R = (((*pDest) & 0x00ff0000) >> 16)
                G = (((*pDest) & 0x0000ff00) >> 8)
                B = (((*pDest) & 0x000000ff) >> 0)

                uiGray = Helper_RGB2Gray(R, G, B)
                fwrite(uiGray, len(RwUInt8), 1, pFile)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def SetAlphaBits(self, pTexture, Value, Pos) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::SetAlphaBits")
    NTL_PRE(pTexture)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    PosX = RwInt32(Pos.x)
    PosY = RwInt32(Pos.y)
    if PosX < 0 or PosX >= RwTexW or PosY < 0 or PosY >= RwTexH:
        NTL_RETURN(False)

    pDest: "DWORD" = None
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        pDest = pBits + RwTexW * PosY + PosX
        (*pDest) = (Value) << 24
    RwRasterUnlock(pTexture.raster)
    NTL_RETURN(True)

def LoadTexture(self, pTexture, pBuff) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::LoadTexture")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    pBitsSrc = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        CopyMemory(pBitsSrc, pBuff, len(DWORD) * RwTexW * RwTexH)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def LoadTexture(self, pTexture, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::LoadTexture")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    pBitsSrc = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        .fread(pBitsSrc, len(DWORD) * RwTexW * RwTexH, 1, pFile)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def SaveTextureShadowMap(self, pTexture, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::SaveTextureShadowMap")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKREAD)
        for i in range(0, RwTexW * RwTexH):
            clr = (*(pBits + i))

            A = ((clr & 0xff000000) >> 24)
            R = ((clr & 0x00ff0000) >> 16)
            G = ((clr & 0x0000ff00) >> 8)
            B = ((clr & 0x000000ff) >> 0)

            .fwrite(R, len(RwUInt8), 1, pFile)
            .fwrite(G, len(RwUInt8), 1, pFile)
            .fwrite(B, len(RwUInt8), 1, pFile)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def LoadTextureShadowMap(self, pTexture, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::LoadTextureShadowMap")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        for i in range(0, RwTexW * RwTexH):
            R = 255
            G = 255
            B = 255

            .fread(R, len(RwUInt8), 1, pFile)
            .fread(G, len(RwUInt8), 1, pFile)
            .fread(B, len(RwUInt8), 1, pFile)

            clr = (0xff000000 | (R) << 16 | (G) << 8 | (B) << 0)
            (*(pBits + i)) = clr
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def SaveTexture(self, pTexture, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::SaveTexture")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    pBitsSrc = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKREAD)
        .fwrite(pBitsSrc, len(DWORD) * RwTexW * RwTexH, 1, pFile)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def CopyRaster(self, pSrcTex, pDstTex) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::CopyRaster")

    if not pSrcTex or not pDstTex:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pSrcTex.raster)
    RwTexH = RwRasterGetHeight(pSrcTex.raster)

    pBitsSrc = RwRasterLock(pSrcTex.raster, 0, rwRASTERLOCKREAD)
    pBitsDst = RwRasterLock(pDstTex.raster, 0, rwRASTERLOCKWRITE)
        # RW uses vertex alpha & texture alpha at the same time.
        # alpha bit should be considered when using vertex alpha.
        for i in range(0, RwTexW * RwTexH):
            *(pBitsDst + i) = 0xff000000 | *(pBitsSrc + i)

        # this's wrong.
        #::CopyMemory(pBitsDst, pBitsSrc, sizeof(DWORD) * RwTexW * RwTexH);
    RwRasterUnlock(pSrcTex.raster)
    RwRasterUnlock(pDstTex.raster)

    NTL_RETURN(True)

def SetColor(self, _pTexture, _FillColor) -> "RwBool":
    if not _pTexture:
        return False

    RwTexW = RwRasterGetWidth(_pTexture.raster)
    RwTexH = RwRasterGetHeight(_pTexture.raster)
    pDest: "DWORD" = None
    pBits: "DWORD" = None

    for i in range(0, RwTexW * RwTexH):
        pBits = RwRasterLock(_pTexture.raster, 0, rwRASTERLOCKWRITE)
            pDest = pBits + i
            (*pDest) = _FillColor

        RwRasterUnlock(_pTexture.raster)

    return True

def SetColor(self, pTexture, OpaLvl, TexelPos) -> "RwBool":
    if not pTexture:
        return False

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    PosX = RwInt32(TexelPos.x)
    PosY = RwInt32(TexelPos.y)

    if PosX < 0 or PosX >= RwTexW or PosY < 0 or PosY >= RwTexH:
        return False

    # 	if(PosX < 0 || PosY >= RwTexW * RwTexH)
    # 		return FALSE;

    pDest: "DWORD" = None
    CurTexel: "DWORD" = None
    OpaVal = (OpaLvl * 255.0)
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE | rwRASTERLOCKREAD)
        pDest = pBits + RwTexW * PosY + PosX
        CurTexel = (*pDest)

        A = ((CurTexel & 0xff000000) >> 24)
        R = ((CurTexel & 0x00ff0000) >> 16)
        G = ((CurTexel & 0x0000ff00) >> 8)
        B = ((CurTexel & 0x000000ff) >> 0)

        A += OpaVal
        R += OpaVal
        G += OpaVal
        B += OpaVal
        CLAMP(A, 0, 255)
        CLAMP(R, 0, 255)
        CLAMP(G, 0, 255)
        CLAMP(B, 0, 255)

        CurTexel = (0xff000000 | (R) << 16 | (G) << 8 | (B) << 0)
        (*pDest) = CurTexel
    RwRasterUnlock(pTexture.raster)

    return True

def SaveAlphaBits(self, pTexture, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::SaveAlphaBits")

    if not pTexture or not pFile:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    pDest: "DWORD" = None
    Temp: "DWORD" = None
    CurAlphaValue: "RwUInt8" = None
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKREAD)
        for PosY in range(0, RwTexH):
            for PosX in range(0, RwTexW):
                pDest = pBits + RwTexW * PosY + PosX
                Temp = (*pDest)
                CurAlphaValue = BYTE(Temp >> 24)
                fwrite(CurAlphaValue, len(BYTE), 1, pFile)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def SetColor(self, pTexture, Value, Pos) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::SetColor")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    PosX = RwInt32(Pos.x)
    PosY = RwInt32(Pos.y)

    if PosX < 0 or PosX >= RwTexW or PosY < 0 or PosY >= RwTexH:
        return False

    # 	if(PosX < 0 || PosY >= RwTexW * RwTexH)
    # 		NTL_RETURN(FALSE);

    pDest: "DWORD" = None
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        pDest = pBits + RwTexW * PosY + PosX
        (*pDest) = Value
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def SetAlphaValueDec(self, pTexture, Value, Pos) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::SetAlphaValue")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    PosX = RwInt32(Pos.x)
    PosY = RwInt32(Pos.y)

    if PosX < 0 or PosX >= RwTexW or PosY < 0 or PosY >= RwTexH:
        return False

    # 	if(PosX < 0 || PosY >= RwTexW * RwTexH)
    # 		NTL_RETURN(FALSE);

    pDest: "DWORD" = None
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        pDest = pBits + RwTexW * PosY + PosX
        (*pDest) &= 0xff000000

        Temp = (*pDest)
        Old = (Temp >> 24)
        New = Value
        Res = Old - New
        if Res < 0:
            (*pDest) = 0x00000000
        else:
            (*pDest) -= (Value << 24)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)

def SetAlphaValueInc(self, pTexture, Value, Pos) -> "RwBool":
    NTL_FUNCTION("CNtlPLResourceManager::SetAlphaValue")

    if not pTexture:
        NTL_RETURN(False)

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetHeight(pTexture.raster)

    PosX = RwInt32(Pos.x)
    PosY = RwInt32(Pos.y)

    if PosX < 0 or PosX >= RwTexW or PosY < 0 or PosY >= RwTexH:
        return False

    # 	if(PosX < 0 || PosY >= RwTexW * RwTexH)
    # 		NTL_RETURN(FALSE);

    pDest: "DWORD" = None
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKWRITE)
        pDest = pBits + RwTexW * PosY + PosX
        (*pDest) &= 0xff000000

        Temp = (*pDest)
        if RwInt32(Temp >> 24) + Value > 255 or RwInt32(Temp >> 24) + Value < 0:
            (*pDest) = 0xff000000
        else:
            (*pDest) += (Value << 24)
    RwRasterUnlock(pTexture.raster)

    NTL_RETURN(True)


def IsEmptyLoadScheduling(self) -> "RwBool":
    return m_pScheduleManager.IsEmptyLoadScheduling(PLENTITY_OBJECT)

def GetAlphaAverageDensity(self, _pAlphaBits, _Cnt) -> "RwReal":
    Cnt = _Cnt
    AverageDensity = 0.0
    Ret: "RwReal" = None

    while Cnt -= 1:
        AverageDensity += _pAlphaBits[Cnt]

    Ret = AverageDensity / (RwReal(_Cnt) * 255.0) * 100.0

    return Ret

def GetAlphaAverageDensity(self, _pTex) -> "RwReal":
    RwTexW = RwRasterGetWidth(_pTex.raster)
    RwTexH = RwRasterGetHeight(_pTex.raster)
    Average = 0
    pDest: "DWORD" = None
    Temp: "DWORD" = None
    pBits: "DWORD" = None
    Ret: "RwReal" = None

    pBits = RwRasterLock(_pTex.raster, 0, rwRASTERLOCKREAD)
        for PosY in range(0, RwTexH):
            for PosX in range(0, RwTexW):
                pDest = pBits + RwTexW * PosY + PosX
                Temp = (*pDest)
                Average += RwReal(Temp >> 24)
    RwRasterUnlock(_pTex.raster)

    Ret = Average / RwReal(RwTexH * RwTexW)

    return Ret
