# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorldDataLoader.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorldDataLoader.cpp` (360 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from ......NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlNaviWorldDataLoader import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviEntityFactory import *  # noqa: F403 (it is fine)
from NtlNaviWorld_WE import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def Begin(self) -> "CNtlNaviWorld_WE":
    if m_defNaviWorldList.empty():
        return None

    m_itNaviWorldList = m_defNaviWorldList.begin()

    return *m_itNaviWorldList

def Next(self) -> "CNtlNaviWorld_WE":
    m_itNaviWorldList += 1

    if m_itNaviWorldList == m_defNaviWorldList.end():
        return None

    return *m_itNaviWorldList

def Load(self, pRootFolder) -> "bool":
    strRootFolder = pRootFolder
    AttachBackSlash( strRootFolder )

    FindFileData: "WIN32_FIND_DATA" = None
    hFind = INVALID_HANDLE_VALUE

    hFind = FindFirstFile( (strRootFolder + "*.*").c_str(), FindFileData )
    if hFind == INVALID_HANDLE_VALUE:
        Destroy()

        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and (FindFileData.cFileName[0] != '.'):
            strWorldFolder = strRootFolder
            strWorldFolder += FindFileData.cFileName

            #////////////////////////////////////////////////////////////////////////
            # World info
            #////////////////////////////////////////////////////////////////////////

            sWorldInfo: "sWORLD_INFO" = None

            if not LoadWorldInfo( strWorldFolder, sWorldInfo ):
                FindClose( hFind )

                Destroy()

                return False

            #////////////////////////////////////////////////////////////////////////
            # World
            #////////////////////////////////////////////////////////////////////////

            pNaviWorld = LoadWorld( sWorldInfo )

            if None == pNaviWorld:
                FindClose( hFind )

                Destroy()

                return False

            m_defNaviWorldList.push_back( pNaviWorld )
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def Destroy(self) -> None:
    it = m_defNaviWorldList.begin()

    while True:  # was: for(; it != m_defNaviWorldList.end(); ++it)  TODO(snake): figure out what this loop does
        CNtlNaviEntityFactory.DeleteEntity_WE( *it )

    m_defNaviWorldList.clear()

def LoadWorldInfo(self, strWorldFolder, sWorldInfo) -> "bool":
    sWorldInfo.strWorldPath = strWorldFolder

    AttachBackSlash( strWorldFolder )

    strWorldInfoFileName = strWorldFolder
    strWorldInfoFileName += WE_FIELD_WORLD_INFO_FILE

    clXMLDoc: "CNtlXMLDoc" = None
    if not clXMLDoc.Create():
        return False

    if not clXMLDoc.Load( strWorldInfoFileName.c_str() ):
        return False

    szTempBuff = [None] * 1024  # was char[1024]

    pWorldDOM = clXMLDoc.SelectSingleNode( "world" )
    if None == pWorldDOM:
        return False

    # World ID
    if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldDOM, "id", szTempBuff, 1024 ) ):
        pWorldDOM.Release()
        return False

    sWorldInfo.uiWorldID = atoi( szTempBuff )

    # World infos
    pWorldInfoListDOM: "IXMLDOMNodeList" = None
    if FAILED( pWorldDOM.get_childNodes( pWorldInfoListDOM ) ):
        pWorldDOM.Release()
        return False

    lWorldInfoCnt: "long" = None
    if FAILED( pWorldInfoListDOM.get_length( lWorldInfoCnt ) ):
        pWorldDOM.Release()
        pWorldInfoListDOM.Release()
        return False

    for lWorldInfoIdx in range(0, lWorldInfoCnt):
        pWorldInfoDOM: "IXMLDOMNode" = None
        if FAILED( pWorldInfoListDOM.get_item( lWorldInfoIdx, pWorldInfoDOM ) ):
            pWorldDOM.Release()
            pWorldInfoListDOM.Release()
            return False

        strNodeName: "BSTR" = None
        if FAILED( pWorldInfoDOM.get_nodeName( strNodeName ) ):
            pWorldDOM.Release()
            pWorldInfoListDOM.Release()
            pWorldInfoDOM.Release()
            return False

        if _wcsicmp( strNodeName, NTL_W("aabbmin") ) == 0:
            if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldInfoDOM, "x", szTempBuff, 1024 ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            sWorldInfo.clWorldRgn.minPos.x = atof( szTempBuff )

            if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldInfoDOM, "z", szTempBuff, 1024 ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            sWorldInfo.clWorldRgn.minPos.z = atof( szTempBuff )

            sWorldInfo.clWorldRgn.minPos.y = 0.
        elif _wcsicmp( strNodeName, NTL_W("aabbmax") ) == 0:
            if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldInfoDOM, "x", szTempBuff, 1024 ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            sWorldInfo.clWorldRgn.maxPos.x = atof( szTempBuff )

            if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldInfoDOM, "z", szTempBuff, 1024 ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            sWorldInfo.clWorldRgn.maxPos.z = atof( szTempBuff )

            sWorldInfo.clWorldRgn.maxPos.y = 0.
        elif _wcsicmp( strNodeName, NTL_W("tile") ) == 0:
            if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldInfoDOM, "size", szTempBuff, 1024 ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            sWorldInfo.fTileSize = atof( szTempBuff )
        elif _wcsicmp( strNodeName, NTL_W("groupinfo") ) == 0:
            if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldInfoDOM, "size", szTempBuff, 1024 ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            sWorldInfo.nGroupSize = atoi( szTempBuff )

            if FAILED( clXMLDoc.GetTextWithAttributeName( pWorldInfoDOM, "overlap", szTempBuff, 1024 ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            sWorldInfo.fGroupOverlap = atof( szTempBuff )
        elif _wcsicmp( strNodeName, NTL_W("agentinfo") ) == 0:
            pAgentInfoListDOM: "IXMLDOMNodeList" = None
            if FAILED( pWorldInfoDOM.get_childNodes( pAgentInfoListDOM ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                return False

            lAgentCnt: "long" = None
            if FAILED( pAgentInfoListDOM.get_length( lAgentCnt ) ):
                pWorldDOM.Release()
                pWorldInfoListDOM.Release()
                pWorldInfoDOM.Release()
                pAgentInfoListDOM.Release()
                return False

            for lAgentInfoIdx in range(0, lAgentCnt):
                pAgentDOM: "IXMLDOMNode" = None
                if FAILED( pAgentInfoListDOM.get_item( lAgentInfoIdx, pAgentDOM ) ):
                    pWorldDOM.Release()
                    pWorldInfoListDOM.Release()
                    pWorldInfoDOM.Release()
                    pAgentInfoListDOM.Release()
                    return False

                if FAILED( clXMLDoc.GetTextWithAttributeName( pAgentDOM, "radius", szTempBuff, 1024 ) ):
                    pWorldDOM.Release()
                    pWorldInfoListDOM.Release()
                    pWorldInfoDOM.Release()
                    pAgentInfoListDOM.Release()
                    pAgentDOM.Release()
                    return False

                sWorldInfo.vecAgentList.push_back( atof( szTempBuff ) )

                pAgentDOM.Release()

            pAgentInfoListDOM.Release()

        pWorldInfoDOM.Release()

    pWorldInfoListDOM.Release()

    pWorldDOM.Release()

    return True

def LoadWorld(self, sWorldInfo) -> "CNtlNaviWorld_WE":
    pNaviWorld = CNtlNaviEntityFactory.CreateEntity_World_WE()

    if None == pNaviWorld:
        return None

    pNaviWorld.SetWorldID( sWorldInfo.uiWorldID )
    pNaviWorld.SetWorldRgn( sWorldInfo.clWorldRgn.minPos, sWorldInfo.clWorldRgn.maxPos )
    pNaviWorld.SetWorldTileSize( sWorldInfo.fTileSize )

    pNaviWorld.SetGroupSize( sWorldInfo.nGroupSize )
    pNaviWorld.SetGroupOverlap( sWorldInfo.fGroupOverlap )

    it = sWorldInfo.vecAgentList.begin()
    while True:  # was: for(; it != sWorldInfo.vecAgentList.end(); ++it)  TODO(snake): figure out what this loop does
        pNaviWorld.AttachAgent( (long)*it )

    if not pNaviWorld.ImportWorldData( sWorldInfo.strWorldPath.c_str() ):
        CNtlNaviEntityFactory.DeleteEntity_WE( pNaviWorld )

        return None

    return pNaviWorld
