# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityResource_RwInstance.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityResource_RwInstance.cpp` (1068 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityResource_RpInstance.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CEntityProperty import *  # noqa: F403 (it is fine)
from CAtomicEntityProperty import *  # noqa: F403 (it is fine)
from CClumpEntityProperty import *  # noqa: F403 (it is fine)
from CLightEntityProperty import *  # noqa: F403 (it is fine)
from CCameraEntityProperty import *  # noqa: F403 (it is fine)
from CWorldEntityProperty import *  # noqa: F403 (it is fine)
from CAnimationEntityProperty import *  # noqa: F403 (it is fine)
from CWorldSectorEntity import *  # noqa: F403 (it is fine)

from CEditorApplication import *  # noqa: F403 (it is fine)
from CEntityResourceManager import *  # noqa: F403 (it is fine)

from CEntityResource import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: CreateRpLight
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpLight(self, pProperty) -> "RpLight":
    match pProperty.GetLightType():
        case E_LIGHT_ENTITY_TYPE_AMBIENT:
            return CreateRpLightOfAmbient( pProperty )

        case E_LIGHT_ENTITY_TYPE_DIRECTIONAL:
            return CreateRpLightOfDirectional( pProperty )

        case E_LIGHT_ENTITY_TYPE_POINT:
            return CreateRpLightOfPoint( pProperty )

        case E_LIGHT_ENTITY_TYPE_SPOT:
            return CreateRpLightOfSpot( pProperty )

        case E_LIGHT_ENTITY_TYPE_SOFTSPOT:
            return CreateRpLightOfSoftSpot( pProperty )

        case _:
            return None


#-----------------------------------------------------------------------------
# Name			: CreateRpLightOfAmbient
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpLightOfAmbient(self, pProperty) -> "RpLight":
    pLight = RpLightCreate( rpLIGHTAMBIENT )
    if pLight == None:
        return None

    RpLightSetColor( pLight, pProperty.GetColor() )

    #	RpLightSetFrame( pLight, RwFrameCreate() );

    return pLight


#-----------------------------------------------------------------------------
# Name			: CreateRpLightOfDirectional
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpLightOfDirectional(self, pProperty) -> "RpLight":
    pLight = RpLightCreate( rpLIGHTDIRECTIONAL )
    if pLight == None:
        return None

    RpLightSetColor( pLight, pProperty.GetColor() )

    pFrame = RwFrameCreate()

    SetFrame( pFrame, (pProperty.GetPosition()) )

    RpLightSetFrame( pLight, pFrame )

    return pLight


#-----------------------------------------------------------------------------
# Name			: CreateRpLightOfPoint
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpLightOfPoint(self, pProperty) -> "RpLight":
    pLight = RpLightCreate( rpLIGHTPOINT )
    if pLight == None:
        return None

    RpLightSetColor( pLight, pProperty.GetColor() )
    RpLightSetRadius( pLight, pProperty.GetRadius() )

    pFrame = RwFrameCreate()

    RwFrameTranslate( pFrame, pProperty.GetPosition().GetLocation().GetRwV3d(), rwCOMBINEREPLACE )

    RpLightSetFrame( pLight, pFrame )

    return pLight


#-----------------------------------------------------------------------------
# Name			: CreateRpLightOfSpot
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpLightOfSpot(self, pProperty) -> "RpLight":
    pLight = RpLightCreate( rpLIGHTSPOT )
    if pLight == None:
        return None

    RpLightSetColor( pLight, pProperty.GetColor() )
    RpLightSetRadius( pLight, pProperty.GetRadius() )
    RpLightSetConeAngle( pLight, pProperty.GetConeAngle() )

    pFrame = RwFrameCreate()
    SetFrame( pFrame, (pProperty.GetPosition()) )
    RpLightSetFrame( pLight, pFrame )

    return pLight


#-----------------------------------------------------------------------------
# Name			: CreateRpLightOfSoftSpot
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpLightOfSoftSpot(self, pProperty) -> "RpLight":
    pLight = RpLightCreate( rpLIGHTSPOTSOFT )
    if pLight == None:
        return None

    RpLightSetColor( pLight, pProperty.GetColor() )
    RpLightSetRadius( pLight, pProperty.GetRadius() )
    RpLightSetConeAngle( pLight, pProperty.GetConeAngle() )

    pFrame = RwFrameCreate()
    SetFrame( pFrame, (pProperty.GetPosition()) )
    RpLightSetFrame( pLight, pFrame )

    return pLight


#-----------------------------------------------------------------------------
# Name			: CreateRwCamera
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRwCamera(self, pProperty) -> "RwCamera":
    pCamera = RwCameraCreate()
    if pCamera == None:
        return None

    RwCameraSetRaster( pCamera, RwRasterCreate( pProperty.GetRasterInfo().GetWidth(), pProperty.GetRasterInfo().GetHeight(), 0, rwRASTERTYPECAMERA ) )

    if pProperty.GetRasterInfo().HasZBuffer() != False:
        RwCameraSetZRaster( pCamera, RwRasterCreate( pProperty.GetRasterInfo().GetWidth(), pProperty.GetRasterInfo().GetHeight(), 0, rwRASTERTYPEZBUFFER ) )

    RwCameraSetNearClipPlane( pCamera, pProperty.GetClipPlane().GetNear() )
    RwCameraSetFarClipPlane( pCamera, pProperty.GetClipPlane().GetFar() )
    RwCameraSetFrame( pCamera, RwFrameCreate() )

    return pCamera


def DestroyRpLight(self, pRpLight, bDestroyFrame) -> None:
    pFrame = RpLightGetFrame( pRpLight )

    RpLightDestroy( pRpLight )

    if bDestroyFrame != False:
        if pFrame != None:
            RwFrameDestroy( pFrame )

#-----------------------------------------------------------------------------
# Name			: CreateRpWorld
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpWorld(self, pProperty) -> "RpWorld":
    # Create RtWorldImport

    if pProperty.IsEmpty() != False:
        return RpWorldCreate( pProperty.GetBounding().GetRwBBox() )

    pWorldImport: "RtWorldImport" = None

    pWorldImport = RtWorldImportCreate()
    if pWorldImport == None:
        return None

    # Setup RtWorldImport

    pWorldBBox = pProperty.GetBounding()

    WorldImportParameters: "RtWorldImportParameters" = None
    RtWorldImportParametersInit( WorldImportParameters )

    WorldImportParameters.flags = 0
    WorldImportParameters.conditionGeometry = False
    WorldImportParameters.calcNormals = False
    WorldImportParameters.userSpecifiedBBox = True
    WorldImportParameters.userBBox = *(pWorldBBox.GetRwBBox())

    SectorSize: "RwV3d" = None

    pWorldBBox.GetSize( SectorSize )

    SectorCreateInfo: "SSectorCreateInfo" = None
    SectorCreateInfo.SectorSize.x = pProperty.GetBounding().GetSizeX() / RwReal(pProperty.GetSectorMax().GetX() - pProperty.GetSectorMin().GetX() + 1)
    SectorCreateInfo.SectorSize.y = pProperty.GetBounding().GetSizeY() / RwReal(pProperty.GetSectorMax().GetY() - pProperty.GetSectorMin().GetY() + 1)
    SectorCreateInfo.SectorSize.z = pProperty.GetBounding().GetSizeZ() / RwReal(pProperty.GetSectorMax().GetZ() - pProperty.GetSectorMin().GetZ() + 1)

    # Set Create RpWorldSector Callback

    RtWorldImportSetBuildCallBacks( WorldImportPartitionBuildCB, WorldImportPartitionTerminateCB )
    RtWorldImportSetBuildCallBacksUserData( SectorCreateInfo, SectorCreateInfo )

    # Create RpWorld By RtWorldImport

    pWorld = RtWorldImportCreateWorld( pWorldImport, WorldImportParameters )

    SectorCreateInfo.pWorld = pWorld
    SectorCreateInfo.pParentFrame = RwFrameCreate()

    # Create Terrain Atomic For All World Sector

    RtWorldImportDestroy( pWorldImport )

    return pWorld


#-----------------------------------------------------------------------------
# Name			: CreateRpClump
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpClump(self, pClumpProperty) -> "RpClump":
    pPlObjectProperty = CNtlPLObjectProperty(CNtlPLPropertyContainer.GetInstance().GetProperty( PLENTITY_OBJECT, pClumpProperty.GetName().GetBuffer() ))

    MeshPath = [None] * 256  # was RwChar[256]
    rwsprintf( MeshPath, RWSTRING( "%s\\%s\\%s.%s" ), RWSTRING( "." ), GetClumpMeshPath(), pPlObjectProperty.GetDffName(), GetClumpMeshExt() )

    TexturePath = [None] * 256  # was RwChar[256]
    rwsprintf( TexturePath, RWSTRING( "%s\\%s\\" ), RWSTRING( "." ), GetClumpTexturePath() )

    RwImageSetPath( TexturePath )

    pClump = LoadClump( MeshPath )
    Assert( pClump != None )

    return pClump


#-----------------------------------------------------------------------------
# Name			: CreateRpAtomic
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateRpAtomic(self, pProperty) -> "RpAtomic":
    szFileName = [None] * 256  # was RwChar[256]
    rwsprintf( szFileName, RWSTRING( "%s\\%s\\%s.%s" ), g_pEngineApp.GetAppPath().GetBuffer(), GetWorldMeshPath(), (CAtomicEntityProperty(pProperty)).GetName().GetBuffer(), GetWorldMeshExt() )

    TexturePath = [None] * 256  # was RwChar[256]
    rwsprintf( TexturePath, RWSTRING( "%s\\%s\\" ), g_pEngineApp.GetAppPath().GetBuffer(), GetWorldTexturePath() )

    RwImageSetPath( TexturePath )

    pRpAtomic = LoadAtomic( szFileName )
    Assert( pRpAtomic != None )

    rwsprintf( szFileName, RWSTRING( "%s\\%s\\%s.txt" ), g_pEngineApp.GetAppPath().GetBuffer(), GetWorldMeshPath(), (CAtomicEntityProperty(pProperty)).GetName().GetBuffer(), GetWorldMeshExt() )

    CWorldMonitor.CreateInstance( szFileName )
    CWorldMonitor.GetInstance().AnalysisObject( pRpAtomic )
    CWorldMonitor.DestroyInstance()

    return pRpAtomic


#-----------------------------------------------------------------------------
# Name			: DestroyRpAtomic
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyRpAtomic(self, pRpAtomic, bDestroyFrame) -> None:
    Assert( pRpAtomic != None )

    pFrame = RpAtomicGetFrame( pRpAtomic )

    RpAtomicDestroy( pRpAtomic )

    if bDestroyFrame != False:
        if pFrame != None:
            RwFrameDestroy( pFrame )

    return


#-----------------------------------------------------------------------------
# Name			: CreatePlObject
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreatePlObject(self, pProperty) -> "CNtlPLResource":
    # the object list of the game names the mesh with its extension ("name.dff")
    pMeshName = pProperty.GetName().GetBuffer()
    pMeshNameExt = strrchr( pMeshName, '.' )
    bHasExt = ( pMeshNameExt != None and _stricmp( pMeshNameExt + 1, GetClumpMeshExt() ) == 0 )

    # relative to the data folder, as the client loads them: the RenderWare file system fails on a drive letter
    MeshPath = [None] * 256  # was RwChar[256]
    if bHasExt != False:
        rwsprintf( MeshPath, RWSTRING( ".\\%s\\%s" ), GetClumpMeshPath(), pMeshName )
    else:
        rwsprintf( MeshPath, RWSTRING( ".\\%s\\%s.%s" ), GetClumpMeshPath(), pMeshName, GetClumpMeshExt() )

    TexturePath = [None] * 256  # was RwChar[256]
    rwsprintf( TexturePath, RWSTRING( ".\\%s\\" ), GetClumpTexturePath() )

    RwImageSetPath( TexturePath )

    pPlResource = CNtlPLResourceManager.GetInstance().LoadClump( MeshPath, TexturePath )

    #	SaveClump( pFileName, pClump );

    return pPlResource



#-----------------------------------------------------------------------------
# Name			: CreatePlAnimation
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreatePlAnimation(self, pProperty) -> "CNtlPLResource":
    AnimationHierarchyFullPath = [None] * 256  # was RwChar[256]
    rwsprintf( AnimationHierarchyFullPath, RWSTRING( "%s\\%s\\%s.%s" ), g_pEngineApp.GetAppPath().GetBuffer(), GetAnimationHierarchyPath(), pProperty.GetName().GetBuffer(), GetAnimationHierarchyExt() )

    return CNtlPLResourceManager.GetInstance().LoadAnimation( AnimationHierarchyFullPath )


#-----------------------------------------------------------------------------
# Name			: FindCharacterLastPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def FindCharacterLastPosition(self, pFileName, chCharacterToFind) -> "RwInt32":
    iIndex = rwstrlen( pFileName )

    while iIndex -= 1 >= 0:
        if pFileName[iIndex] == chCharacterToFind:
            return iIndex

    return -1


#-----------------------------------------------------------------------------
# Name			: GetFileExtPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetFileExtPosition(self, pFileName) -> "RwInt32":
    return FindCharacterLastPosition( pFileName, RWCHAR_DOT )


#-----------------------------------------------------------------------------
# Name			: GetFilePathPosition
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetFilePathPosition(self, pFileName) -> "RwInt32":
    return FindCharacterLastPosition( pFileName, RWCHAR_SEPARATOR )


#-----------------------------------------------------------------------------
# Name			: GetTextureDictionaryName
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetTextureDictionaryName(self, pTextureDictionaryName, pBspName) -> None:
    # #if (defined(D3D8_DRVMODEL_H))  (preprocessor? i barely know her)
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( "_d3d8.txd" )
    # #elif (defined(D3D9_DRVMODEL_H))
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( "_d3d9.txd" )
    # #elif (defined(OPENGL_DRVMODEL_H))
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( "_ogl.txd" )
    # #elif (defined(SKY))
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( "_ps2.txd" )
    # #elif (defined(_XBOX))
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( "_xbox.txd" )
    # #elif (defined(DOLPHIN))
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( "_gcn.txd" )
    # #elif (defined(SOFTRAS_DRVMODEL_H))
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( "_sras.txd" )
    # #else
    TEXTURE_DICTIONARY_NAME_EXT = RWSTRING( ".txd" )
    # #endif

    rwstrcpy( pTextureDictionaryName, pBspName )

    pTextureDictionaryName[GetFileExtPosition( pTextureDictionaryName )] = RWCHAR_NULL

    rwstrcat( pTextureDictionaryName, TEXTURE_DICTIONARY_NAME_EXT )

    return


#-----------------------------------------------------------------------------
# Name			: LoadTextureDictionary
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def LoadTextureDictionary(self, pTextureDictionaryName) -> "RwTexDictionary":
    pTextureDictionaryPathName = RsPathnameCreate( pTextureDictionaryName )
    pTextureDictionary = None

    if RwFexist( pTextureDictionaryPathName ):
        pStream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, pTextureDictionaryPathName )

        if pStream != None:
            if RwStreamFindChunk( pStream, rwID_TEXDICTIONARY, None, None ):
                pTextureDictionary = RwTexDictionaryStreamRead( pStream )

            RwStreamClose( pStream, None )

    RsPathnameDestroy( pTextureDictionaryPathName )

    return pTextureDictionary


#-----------------------------------------------------------------------------
# Name			: SetModelTexturePath
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetModelTexturePath(self, pModelPathName) -> "RwBool":
    SourcePath = [None] * 1024  # was RwChar[1024]
    ModelTexturePath = [ RWCHAR_NULL, ]
    GlobalTexturePath = [ RWCHAR_NULL, ]

    iIndex: "RwInt32" = None
    chTemp = RWCHAR_NULL

    rwstrcpy( SourcePath, pModelPathName )

    iIndex = GetFileExtPosition( SourcePath )

    if iIndex >= 0:
        Swap( SourcePath[iIndex], chTemp )
        rwstrcpy( ModelTexturePath, SourcePath )
        Swap( SourcePath[iIndex], chTemp )

        ModelTexturePath[iIndex] = RWCHAR_SEPARATOR
        ModelTexturePath[iIndex += 1] = RWCHAR_NULL

    iIndex = GetFilePathPosition( pModelPathName )

    if iIndex >= 0:
        Swap( SourcePath[iIndex], chTemp )
        rwstrcpy( GlobalTexturePath, SourcePath )
        Swap( SourcePath[iIndex], chTemp )

        rwstrcat( GlobalTexturePath, RWSTRING( "\\" ) )
        rwstrcat( GlobalTexturePath, RWSTRING( GLOBAL_TEXTURE_PATH ) )
        rwstrcat( GlobalTexturePath, RWSTRING( "\\;" ) )

    rwstrcat( GlobalTexturePath, ModelTexturePath )

    RwImageSetPath( GlobalTexturePath )

    return True


#-----------------------------------------------------------------------------
# Name			: LoadClump
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def LoadClump(self, pFileName) -> "RpClump":
    pStream = None
    pClump = None
    pPathName = None
    pFile = None
    Mem: "RwMemory" = None
    iSize: "RwUInt32" = None

    pPathName = RsPathnameCreate( pFileName )

    pFile = RwFopen( pPathName, RWSTRING( "rb" ) )
    if pFile != None:
        RwFseek( pFile, 0, SEEK_END )
        iSize = RwFtell( pFile )
        RwFseek( pFile, 0, SEEK_SET )

        Mem.start = RwMalloc( iSize, rwID_NAOBJECT )
        Mem.length = iSize

        if RwFread( Mem.start, iSize, 1, pFile ):
            pStream = RwStreamOpen( rwSTREAMMEMORY, rwSTREAMREAD, Mem )
            if pStream != None:
                if RwStreamFindChunk( pStream, rwID_CLUMP, None, None ):
                    pClump = RpClumpStreamRead( pStream )

                RwStreamClose( pStream, None )

        RwFree( Mem.start )
        RwFclose( pFile )

    RsPathnameDestroy( pPathName )

    #	SaveClump( pFileName, pClump );

    return pClump


#-----------------------------------------------------------------------------
# Name			: SaveClump
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SaveClump(self, pFilename, pClump) -> "RwBool":
    pPathName = RsPathnameCreate( pFilename )

    pStream = RwStreamOpen( rwSTREAMFILENAME, rwSTREAMWRITE, pPathName )
    if pStream == None:
        RsPathnameDestroy( pPathName )

        return False

    RpClumpForAllAtomics( RpClump(pClump), BuildAtomicCollisionDataCB, None )

    RpClumpStreamWrite( RpClump(pClump), pStream )
    RwStreamClose( pStream, None )
    RsPathnameDestroy( pPathName )

    return True


def BuildAtomicCollisionDataCB(atomic, data) -> "RpAtomic":
    if atomic.geometry != None:
        RpCollisionGeometryBuildData( atomic.geometry, None )

    return atomic

#-----------------------------------------------------------------------------
# Name			: SaveClump
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------
#
# RwBool CEntityResource::SaveClump( const RwChar * pFilename, const RpClump * pClump )
# {
# RwMemory	sMemory;
# sMemory.start	= NULL;
# sMemory.length	= 0;
#
# RwStream *	pStream;
# pStream = RwStreamOpen( rwSTREAMMEMORY, rwSTREAMWRITE, &sMemory );
# if( pStream == NULL )
# {
# return FALSE;
# }
#
# if( RpClumpStreamWrite( const_cast<RpClump *>(pClump), pStream ) == NULL )
# {
# RwStreamClose( pStream, &sMemory );
#
# return FALSE;
# }
#
# RwStreamClose( pStream, &sMemory );
#
# //
#
# RwChar *	pPathName = RsPathnameCreate( pFileName );
# void *		pFile = RwFopen( pPathName, RWSTRING( "wb" ) );
# if( pFile == NULL )
# {
# RsPathnameDestroy( pPathName );
#
# return FALSE;
# }
#
#
# RwStream *	pStream = NULL;
# RpClump *	pClump = NULL;
# RwChar *	pPathName = NULL;
# void *		pFile = NULL;
# RwMemory	Mem;
# RwUInt32	iSize;
#
#
#
# RwFseek( pFile, 0L, SEEK_END );
# iSize = RwFtell( pFile );
# RwFseek( pFile, 0L, SEEK_SET );
#
# Mem.start	= (RwUInt8 *)RwMalloc( iSize, rwID_NAOBJECT );
# Mem.length	= iSize;
#
# if( RwFread( Mem.start, iSize, 1, pFile ) )
# {
# pStream = RwStreamOpen( rwSTREAMMEMORY, rwSTREAMWRITE, &Mem );
# if( pStream != NULL )
# {
# if( RwStreamFindChunk( pStream, rwID_CLUMP, NULL, NULL ))
# {
# pClump = RpClumpStreamRead( pStream );
# }
#
# RwStreamClose( pStream, NULL );
# }
# }
#
# RwFree( Mem.start );
# RwFclose( pFile );
# }
#
# RsPathnameDestroy( pPathName );
#
# return TRUE;
# }



#-----------------------------------------------------------------------------
# Name			: LoadAtomic
# Desc			:
# Privilege	: proetected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def LoadAtomic(self, pFileName) -> "RpAtomic":
    pAtomic = None
    pPathname = RsPathnameCreate( pFileName )

    if pAtomic == None:
        pClump = LoadClump( pPathname )

        if pClump == None:
            Assert( not "pClump != NULL" )

            return None

        if RpClumpGetNumAtomics( pClump ) == 0:
            Assert( not "RpClumpGetNumAtomics( pClump ) > 0" )

            return None

        # atomicList is now a direct RpAtomic* pointer after the x64 struct refactor
        pAtomic = RpAtomicClone( pClump.atomicList )

        RpAtomicSetFrame( pAtomic, RwFrameCreate() )

        #	RpGeometry * pGeometry = RpAtomicGetGeometry( pAtomic );
        #	RpCollisionGeometryBuildData( pGeometry, NULL );

        RpClumpDestroy( pClump )

    RsPathnameDestroy( pPathname )

    return pAtomic


#-----------------------------------------------------------------------------
# Name			: LoadWorld
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def LoadWorld(self, filename) -> "RpWorld":
    pPath: "RwChar" = None
    pStream: "RwStream" = None
    pWorld = None

    SetModelTexturePath( filename )

    pPath = RsPathnameCreate( filename )

    if pPath == None:
        return None

    pStream = RwStreamOpen( rwSTREAMFILENAME, rwSTREAMREAD, pPath )
    if pStream == None:
        return None

    if RwStreamFindChunk( pStream, rwID_WORLD, None, None ) != None:
        pWorld = RpWorldStreamRead( pStream )

        RwStreamClose( pStream, None )

    RsPathnameDestroy( pPath )

    return pWorld


#-----------------------------------------------------------------------------
# Name			: ExportRpAtomic
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExportRpAtomic(self, pString) -> "RwBool":
    pStream = RwStreamOpen( rwSTREAMFILENAME, rwSTREAMREAD, pString )
    if pStream == None:
        return False

    if RwStreamFindChunk( pStream, rwID_CLUMP, None, None ) == False:
        RwStreamClose( pStream, None )

        return False

    pClump = RpClumpStreamRead( pStream )
    if pClump == None:
        RwStreamClose( pStream, None )

        return False

    RwStreamClose( pStream, None )

    pAtomicSrc = RpAtomic(m_pInstance)
    # atomicList is now a direct RpAtomic* pointer after the x64 struct refactor
    pAtomicDst = pClump.atomicList

    pGeometrySrc = RpAtomicGetGeometry( pAtomicSrc )
    pGeometryDst = RpAtomicGetGeometry( pAtomicDst )

    if pGeometrySrc != None and pGeometryDst != None:
        pColorsSrc = RpGeometryGetPreLightColors( pGeometrySrc )
        pColorsDst = RpGeometryGetPreLightColors( pGeometryDst )

        if pColorsSrc != None and pColorsDst != None:
            memcpy( pColorsDst, pColorsSrc, len( RwRGBA ) * RpGeometryGetNumVertices( pGeometrySrc ) )

    pStream = RwStreamOpen( rwSTREAMFILENAME, rwSTREAMWRITE, pString )
    if pStream == None:
        RpClumpDestroy( pClump )

        return False

    RpClumpStreamWrite( pClump, pStream )

    RwStreamClose( pStream, None )

    RpClumpDestroy( pClump )

    return True

#
# RwBool CEntityResource::ExportRpAtomic( const RwChar * pString ) const
# {
# RwStream *		pStream = RwStreamOpen( rwSTREAMFILENAME, rwSTREAMREAD, pString );
# if( pStream == NULL)
# {
# return FALSE;
# }
#
# if( RwStreamFindChunk( pStream, rwID_CLUMP, NULL, NULL ) == FALSE )
# {
# RwStreamClose( pStream, NULL );
#
# return FALSE;
# }
#
# RpClump *		pClump = RpClumpStreamRead( pStream );
# if( pClump == NULL )
# {
# RwStreamClose( pStream, NULL );
#
# return FALSE;
# }
#
# RwStreamClose( pStream, NULL );
#
# RpAtomic *		pAtomicSrc = reinterpret_cast<RpAtomic *>(m_pInstance);
# // atomicList is now a direct RpAtomic* pointer after the x64 struct refactor
# RpAtomic *		pAtomicDst = pClump->atomicList;
#
# RpGeometry *	pGeometrySrc = RpAtomicGetGeometry( pAtomicSrc );
# RpGeometry *	pGeometryDst = RpAtomicGetGeometry( pAtomicDst );
#
# if( pGeometrySrc != NULL && pGeometryDst != NULL )
# {
# RwRGBA *	pColorsSrc = RpGeometryGetPreLightColors( pGeometrySrc );
# RwRGBA *	pColorsDst = RpGeometryGetPreLightColors( pGeometryDst );
#
# if( pColorsSrc != NULL && pColorsDst != NULL )
# {
# memcpy( pColorsDst, pColorsSrc, sizeof( RwRGBA ) * RpGeometryGetNumVertices( pGeometrySrc ) );
# }
# }
#
# pStream = RwStreamOpen( rwSTREAMFILENAME, rwSTREAMWRITE, pString );
# if( pStream == NULL)
# {
# RpClumpDestroy( pClump );
#
# return FALSE;
# }
#
# RpClumpStreamWrite( pClump, pStream );
#
# RwStreamClose( pStream, NULL );
#
# RpClumpDestroy( pClump );
#
# return TRUE;
# }

#*****************************************************************************
#
# End of File : CEntityResource_RpInstance.cpp
#
#*****************************************************************************
