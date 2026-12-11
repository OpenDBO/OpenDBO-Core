# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CHeightMap.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CHeightMap.cpp` (506 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CHeightMap.cpp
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

from CEditorApplication import *  # noqa: F403 (it is fine)
from CHeightMap import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

CFixedString CHeightMap.m_FilePath = CFixedString( _T( "world\\heightmap" ) )
CFixedString CHeightMap.m_FileExt = CFixedString( _T( "whb" ) )


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_fPrecision = 0.0
    m_iNodeCount = 0

    m_pHeightMap = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, pBounding, fPrecision) -> "RwBool":
    m_fPrecision = fPrecision

    m_sBounding.Set( *pBounding )

    m_sNodeCount.SetX( RwUInt32(pBounding.GetSizeX() / fPrecision) + 1 )
    m_sNodeCount.SetY( 1 )
    m_sNodeCount.SetZ( RwUInt32(pBounding.GetSizeZ() / fPrecision) + 1 )

    if RwReal(RwInt32(pBounding.GetSizeX() / fPrecision)) * fPrecision != pBounding.GetSizeX():
        m_sNodeCount.IncreaseX()

    if RwReal(RwInt32(pBounding.GetSizeZ() / fPrecision)) * fPrecision != pBounding.GetSizeZ():
        m_sNodeCount.IncreaseZ()

    m_iNodeCount = m_sNodeCount.GetX() * m_sNodeCount.GetY() * m_sNodeCount.GetZ()

    if m_iNodeCount > 1:
        m_pHeightMap = NTL_NEW RwReal[m_iNodeCount]
    else:
        m_pHeightMap = NTL_NEW RwReal

    ZeroMemory( m_pHeightMap, len( RwReal ) * m_iNodeCount )

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    if m_pHeightMap != None:
        if m_iNodeCount > 1:
            NTL_ARRAY_DELETE( m_pHeightMap )
        else:
            NTL_DELETE( m_pHeightMap )

        m_pHeightMap = None

    Initialize()

    return


#-----------------------------------------------------------------------------
# Name			: GetNode
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetNode(self, pNodeIndex) -> "RwReal":
    Assert( m_pHeightMap != None )
    Assert( pNodeIndex != None )
    Assert( pNodeIndex.GetX() < m_sNodeCount.GetX() )
    Assert( pNodeIndex.GetZ() < m_sNodeCount.GetZ() )

    iNodeOffset = CalculateNodeOffset( pNodeIndex )

    if m_iNodeCount > 1:
        return m_pHeightMap[iNodeOffset]
    else:
        return *m_pHeightMap


#-----------------------------------------------------------------------------
# Name			: SetNode
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetNode(self, pNodeIndex, fHeight) -> None:
    Assert( m_pHeightMap != None )
    Assert( pNodeIndex != None )
    Assert( pNodeIndex.GetX() < m_sNodeCount.GetX() )
    Assert( pNodeIndex.GetZ() < m_sNodeCount.GetZ() )

    iNodeOffset = CalculateNodeOffset( pNodeIndex )

    if m_iNodeCount > 1:
        m_pHeightMap[iNodeOffset] = fHeight
    else:
        *m_pHeightMap = fHeight

    return


#-----------------------------------------------------------------------------
# Name			: CalculateNodeOffset
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateNodeOffset(self, pNodeIndex) -> "RwUInt32":
    Assert( pNodeIndex != None )
    Assert( pNodeIndex.GetX() < m_sNodeCount.GetX() and pNodeIndex.GetZ() < m_sNodeCount.GetZ() )

    return pNodeIndex.GetZ() * m_sNodeCount.GetX() + pNodeIndex.GetX()


#-----------------------------------------------------------------------------
# Name			: GetNodeIndex
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetNodeIndex(self, pPosition, pNodeIndex) -> "RwBool":
    Assert( pPosition != None )
    Assert( pNodeIndex != None )
    Assert( m_fPrecision > 0.0 )
    #	Assert( pPosition->GetX() >= m_sBounding.GetMinX() && pPosition->GetX() <= m_sBounding.GetMaxX() );
    #	Assert( pPosition->GetZ() >= m_sBounding.GetMinZ() && pPosition->GetZ() <= m_sBounding.GetMaxZ() );

    SLocation3D sOffset( pPosition.GetX() - m_sBounding.GetMinX(), 0.0, pPosition.GetZ() - m_sBounding.GetMinZ() )

    pNodeIndex.Set( RwUInt32(sOffset.GetX() / m_fPrecision), 0, RwUInt32(sOffset.GetZ() / m_fPrecision) )

    Assert( pNodeIndex.GetX() >= 0 )
    Assert( pNodeIndex.GetX() < m_sNodeCount.GetX() )
    Assert( pNodeIndex.GetZ() >= 0 )
    Assert( pNodeIndex.GetZ() < m_sNodeCount.GetZ() )

    return True


#-----------------------------------------------------------------------------
# Name			: GetHeight
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetHeight(self, pPosition) -> "RwReal":
    Assert( pPosition != None )
    Assert( pPosition.GetX() >= m_sBounding.GetMinX() and pPosition.GetX() <= m_sBounding.GetMaxX() )
    Assert( pPosition.GetZ() >= m_sBounding.GetMinZ() and pPosition.GetZ() <= m_sBounding.GetMaxZ() )

    LeftTopIndex: "SLocation3DInt" = None
    GetNodeIndex( pPosition, LeftTopIndex )

    LeftTop: "SLocation3D" = None
    LeftTop.Set( m_sBounding.GetMinX() + RwReal(LeftTopIndex.GetX()) * m_fPrecision, GetNode( LeftTopIndex ), m_sBounding.GetMinZ() + RwReal(LeftTopIndex.GetZ()) * m_fPrecision )

    SLocation3DInt RightBottomIndex( LeftTopIndex )
    RightBottomIndex.IncreaseX()
    RightBottomIndex.IncreaseZ()

    RightBottom: "SLocation3D" = None
    RightBottom.Set( LeftTop.GetX() + m_fPrecision, GetNode( RightBottomIndex ), LeftTop.GetZ() + m_fPrecision )

    SLocation3D Offset( pPosition.GetX() - LeftTop.GetX(), 0.0, pPosition.GetZ() - LeftTop.GetZ() )

    if Offset.GetX() == 0.0 and Offset.GetZ() == 0.0:
        return GetNode( LeftTopIndex )
    else:
        SLocation3DInt SideIndex( LeftTopIndex )
        SLocation3D Side( LeftTop )

        if Offset.GetX() >= Offset.GetZ():
            SideIndex.IncreaseX()
            Side.SetX( Side.GetX() + m_fPrecision )
            Side.SetY( GetNode( SideIndex ) )

            return GetInterpolatedHeightRightSide( Offset, LeftTop.GetY(), Side.GetY(), RightBottom.GetY() )
        else:
            SideIndex.IncreaseZ()
            Side.SetZ( Side.GetZ() + m_fPrecision )
            Side.SetY( GetNode( SideIndex ) )

            return GetInterpolatedHeightBottomSide( Offset, LeftTop.GetY(), Side.GetY(), RightBottom.GetY() )


#-----------------------------------------------------------------------------
# Name			: GetInterpolatedHeightRightSide
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetInterpolatedHeightRightSide(self, pOffset, fTop, fLeft, fRight) -> "RwReal":
    fBottomZ = pOffset.GetZ() * m_fPrecision / pOffset.GetX()
    fBottomY = fLeft + ( fRight - fLeft ) * fBottomZ / m_fPrecision

    return fTop + ( fBottomY - fTop ) * pOffset.GetX() / m_fPrecision


#-----------------------------------------------------------------------------
# Name			: GetInterpolatedHeightBottomSide
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetInterpolatedHeightBottomSide(self, pOffset, fTop, fLeft, fRight) -> "RwReal":
    fBottomX = pOffset.GetX() * m_fPrecision / pOffset.GetZ()
    fBottomY = fLeft + ( fRight - fLeft ) * fBottomX / m_fPrecision

    return fTop + ( fBottomY - fTop ) * pOffset.GetZ() / m_fPrecision


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Import(self, pName) -> "RwBool":
    hFile: "HANDLE" = None

    Assert( pName != None )
    Assert( pName.GetBuffer() != None )

    szFullPathName = [None] * 1024  # was RwChar[1024]

    rwsprintf( szFullPathName, RWSTRING( "%s\\%s\\%s.%s" ), g_pEngineApp.GetAppPath().GetBuffer(), GetFilePath().GetBuffer(), pName.GetBuffer(), GetFileExt().GetBuffer() )

    hFile = CreateFileSafe( szFullPathName, True )
    if hFile == INVALID_HANDLE_VALUE:
        Assert( not "CreateFile() Failure" )

        return False

    dwReadSize: "DWORD" = None
    dwResultSize: "DWORD" = None

    # Read Header

    dwReadSize = len( SBoundingBox )

    if ReadFile( hFile, void(m_sBounding), dwReadSize, dwResultSize, None ) == False:
        CloseHandle( hFile )

        return False

    dwReadSize = len( RwReal )

    if ReadFile( hFile, void(m_fPrecision), dwReadSize, dwResultSize, None ) == False:
        CloseHandle( hFile )

        return False

    dwReadSize = len( SLocation3DInt )

    if ReadFile( hFile, void(m_sNodeCount), dwReadSize, dwResultSize, None ) == False:
        CloseHandle( hFile )

        return False

    m_iNodeCount = m_sNodeCount.GetX() * m_sNodeCount.GetY() * m_sNodeCount.GetZ()

    if m_iNodeCount > 1:
        m_pHeightMap = NTL_NEW RwReal[m_iNodeCount]
    else:
        m_pHeightMap = NTL_NEW RwReal

    ZeroMemory( m_pHeightMap, len( RwReal ) * m_iNodeCount )

    # Read Nodes

    if m_iNodeCount > 1:
        dwReadSize = len( RwReal ) * m_iNodeCount
    else:
        dwReadSize = len( RwReal )

    if ReadFile( hFile, void(m_pHeightMap), dwReadSize, dwResultSize, None ) == False:
        CloseHandle( hFile )

        return False

    CloseHandle( hFile )

    return True


#-----------------------------------------------------------------------------
# Name			: Export
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Export(self, pName) -> "RwBool":
    hFile: "HANDLE" = None

    Assert( pName != None )
    Assert( pName.GetBuffer() != None )

    szFullPathName = [None] * 1024  # was RwChar[1024]
    rwsprintf( szFullPathName, RWSTRING( "%s\\%s.%s" ), GetFilePath().GetBuffer(), pName.GetBuffer(), GetFileExt().GetBuffer() )

    hFile = CreateFileSafe( szFullPathName, False )
    if hFile == INVALID_HANDLE_VALUE:
        Assert( not "CreateFile() Failure" )

        return False

    dwWriteSize: "DWORD" = None
    dwWrittenSize: "DWORD" = None

    # Write Header

    dwWriteSize = len( SBoundingBox )

    if WriteFile( hFile, void(m_sBounding), dwWriteSize, dwWrittenSize, None ) == False:
        CloseHandle( hFile )

        return False

    dwWriteSize = len( RwReal )

    if WriteFile( hFile, void(m_fPrecision), dwWriteSize, dwWrittenSize, None ) == False:
        CloseHandle( hFile )

        return False

    dwWriteSize = len( SLocation3DInt )

    if WriteFile( hFile, void(m_sNodeCount), dwWriteSize, dwWrittenSize, None ) == False:
        CloseHandle( hFile )

        return False

    # Write Nodes

    if m_iNodeCount > 1:
        dwWriteSize = len( RwReal ) * m_iNodeCount
    else:
        dwWriteSize = len( RwReal )

    if WriteFile( hFile, m_pHeightMap, dwWriteSize, dwWrittenSize, None ) == False:
        CloseHandle( hFile )

        return False

    CloseHandle( hFile )

    return True


#*****************************************************************************
#
# End of File : CHeightMap.cpp
#
#*****************************************************************************
