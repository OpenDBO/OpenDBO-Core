# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/BaseType.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/BaseType.cpp` (328 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType.cpp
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

from CEntity import *  # noqa: F403 (it is fine)

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: CreateFileSafe
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFileSafe(lptFileName, bForRead) -> "HANDLE":
    hFile: "HANDLE" = None
    dwAccessMode = ( bForRead == True ) ? GENERIC_READ : GENERIC_WRITE
    dwShareMode = ( bForRead == True ) ? FILE_SHARE_READ : ( FILE_SHARE_READ | FILE_SHARE_WRITE )
    dwCreateMode = ( bForRead == True ) ? OPEN_EXISTING : CREATE_ALWAYS
    bConvertUnicodeToAnsi: "bool" = None
    bUseUnicodeAPI: "bool" = None

    # #ifdef _UNICODE  (preprocessor? i barely know her)
    sOSVersionInfo: "OSVERSIONINFO" = None

    sOSVersionInfo.dwOSVersionInfoSize = len( OSVERSIONINFO )

    GetVersionEx( sOSVersionInfo )

    match sOSVersionInfo.dwPlatformId:
        case VER_PLATFORM_WIN32s:
            case VER_PLATFORM_WIN32_WINDOWS:
                bConvertUnicodeToAnsi = True
                bUseUnicodeAPI = False

                break

        case VER_PLATFORM_WIN32_NT:
            bConvertUnicodeToAnsi = False
            bUseUnicodeAPI = True

            break

        case _:
            return False
    # #else //_UNICODE
    bConvertUnicodeToAnsi = False
    bUseUnicodeAPI = False
    # #endif //_UNICODE


    if bConvertUnicodeToAnsi == True:
        # #ifdef _UNICODE
        szFileNameAnsi = [None] * 512  # was char[512]

        WideCharToMultiByte( CP_ACP, WC_NO_BEST_FIT_CHARS, lptFileName, -1, szFileNameAnsi, 512, None, None )

        hFile = CreateFileA( szFileNameAnsi, dwAccessMode, dwShareMode, None, dwCreateMode, FILE_ATTRIBUTE_NORMAL, None )
        # #else //_UNICODE
        hFile = INVALID_HANDLE_VALUE
        # #endif //_UNICODE
    else:
        hFile = CreateFile( lptFileName, dwAccessMode, dwShareMode, None, dwCreateMode, FILE_ATTRIBUTE_NORMAL, None )

    return hFile


#-----------------------------------------------------------------------------
# Name			: GetRpWorldSectorIndexByPositionFB
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRpWorldSectorIndexByPositionFB(pRpSector, pOffset, pSize) -> "RpWorldSector":
    match pRpSector.type:
        case RP_SECTOR_TYPE_PLANE_X:
            pSize.SetX( (pSize.GetX() + 1) >> 1 )

            if pOffset.GetX() < pSize.GetX():
                return GetRpWorldSectorIndexByPositionFB( RpPlaneSector(pRpSector).leftSubTree, pOffset, pSize )
            else:
                pOffset.SetX( pOffset.GetX() - pSize.GetX() )

                return GetRpWorldSectorIndexByPositionFB( RpPlaneSector(pRpSector).rightSubTree, pOffset, pSize )

        case RP_SECTOR_TYPE_PLANE_Y:
            pSize.SetY( (pSize.GetY() + 1) >> 1 )

            if pOffset.GetY() < pSize.GetY():
                return GetRpWorldSectorIndexByPositionFB( RpPlaneSector(pRpSector).leftSubTree, pOffset, pSize )
            else:
                pOffset.SetY( pOffset.GetY() - pSize.GetY() )

                return GetRpWorldSectorIndexByPositionFB( RpPlaneSector(pRpSector).rightSubTree, pOffset, pSize )

        case RP_SECTOR_TYPE_PLANE_Z:
            pSize.SetZ( (pSize.GetZ() + 1) >> 1 )

            if pOffset.GetZ() < pSize.GetZ():
                return GetRpWorldSectorIndexByPositionFB( RpPlaneSector(pRpSector).leftSubTree, pOffset, pSize )
            else:
                pOffset.SetZ( pOffset.GetZ() - pSize.GetZ() )

                return GetRpWorldSectorIndexByPositionFB( RpPlaneSector(pRpSector).rightSubTree, pOffset, pSize )

        case _:
            return RpWorldSector(pRpSector)


#-----------------------------------------------------------------------------
# Name			: GetRpWorldSectorByIndexFB
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRpWorldSectorByIndexFB(pRpSector, pOffset, pSize) -> "RpWorldSector":
    match pRpSector.type:
        case RP_SECTOR_TYPE_PLANE_X:
            pSize.SetX( (pSize.GetX() + 1) >> 1 )

            if pOffset.GetX() < pSize.GetX():
                return GetRpWorldSectorByIndexFB( RpPlaneSector(pRpSector).leftSubTree, pOffset, pSize )
            else:
                pOffset.SetX( pOffset.GetX() - pSize.GetX() )

                return GetRpWorldSectorByIndexFB( RpPlaneSector(pRpSector).rightSubTree, pOffset, pSize )

        case RP_SECTOR_TYPE_PLANE_Y:
            pSize.SetY( (pSize.GetY() + 1) >> 1 )

            if pOffset.GetY() < pSize.GetY():
                return GetRpWorldSectorByIndexFB( RpPlaneSector(pRpSector).leftSubTree, pOffset, pSize )
            else:
                pOffset.SetY( pOffset.GetY() - pSize.GetY() )

                return GetRpWorldSectorByIndexFB( RpPlaneSector(pRpSector).rightSubTree, pOffset, pSize )

        case RP_SECTOR_TYPE_PLANE_Z:
            pSize.SetZ( (pSize.GetZ() + 1) >> 1 )

            if pOffset.GetZ() < pSize.GetZ():
                return GetRpWorldSectorByIndexFB( RpPlaneSector(pRpSector).leftSubTree, pOffset, pSize )
            else:
                pOffset.SetZ( pOffset.GetZ() - pSize.GetZ() )

                return GetRpWorldSectorByIndexFB( RpPlaneSector(pRpSector).rightSubTree, pOffset, pSize )

        case _:
            return RpWorldSector(pRpSector)


#-----------------------------------------------------------------------------
# Name			: GetRpWorldSectorIndexByPositionFB
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRpWorldSectorIndexByPositionFB(pRpSector, pPosition, pOffset, pSize) -> "RpWorldSector":
    match pRpSector.type:
        case RP_SECTOR_TYPE_PLANE_X:
            pPlaneSector = RpPlaneSector(pRpSector)

            pSize.SetX( pSize.GetX() >> 1 )

            if pPosition.x < pPlaneSector.value:
                return GetRpWorldSectorIndexByPositionFB( pPlaneSector.leftSubTree, pPosition, pOffset, pSize )
            else:
                pOffset.SetX( pOffset.GetX() + pSize.GetX() )

                return GetRpWorldSectorIndexByPositionFB( pPlaneSector.rightSubTree, pPosition, pOffset, pSize )

        case RP_SECTOR_TYPE_PLANE_Y:
            pPlaneSector = RpPlaneSector(pRpSector)

            pSize.SetY( pSize.GetY() >> 1)

            if pPosition.y < pPlaneSector.value:
                return GetRpWorldSectorIndexByPositionFB( pPlaneSector.leftSubTree, pPosition, pOffset, pSize )
            else:
                pOffset.SetY( pOffset.GetY() + pSize.GetY() )

                return GetRpWorldSectorIndexByPositionFB( pPlaneSector.rightSubTree, pPosition, pOffset, pSize )

        case RP_SECTOR_TYPE_PLANE_Z:
            pPlaneSector = RpPlaneSector(pRpSector)

            pSize.SetZ( pSize.GetZ() >> 1 )

            if pPosition.z < pPlaneSector.value:
                return GetRpWorldSectorIndexByPositionFB( pPlaneSector.leftSubTree, pPosition, pOffset, pSize )
            else:
                pOffset.SetZ( pOffset.GetZ() + pSize.GetZ() )

                return GetRpWorldSectorIndexByPositionFB( pPlaneSector.rightSubTree, pPosition, pOffset, pSize )

        case _:
            pWorldSector = RpWorldSector(pRpSector)

            if IsPointInBBox( pPosition, &(pWorldSector.boundingBox) ) != False:
                return pWorldSector
            else:
                return None


#*****************************************************************************
#
# End of File : BaseType.cpp
#
#*****************************************************************************
