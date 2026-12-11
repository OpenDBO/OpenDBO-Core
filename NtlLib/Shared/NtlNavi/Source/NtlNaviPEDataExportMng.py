# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataExportMng.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEDataExportMng.cpp` (223 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviPEDataExportMng import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviResMng import *  # noqa: F403 (it is fine)
from NtlNaviWEWorld import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pNaviResMng = None

def __del__(self):
    Delete()

def Create(self) -> "bool":
    m_pNaviResMng = CNtlNaviResMng

    # Export Manager에서
    if not m_pNaviResMng.Load( PE_MODEL_DATA_FOLDER ):
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Creating path engine export manager failed." )

        return False

    return True

def Delete(self) -> None:
    it = m_defWEWorldList.begin()
    while True:  # was: for(; it != m_defWEWorldList.end(); ++it)  TODO(snake): figure out what this loop does
        del it.second
    m_defWEWorldList.clear()

    if m_pNaviResMng:
        del m_pNaviResMng
        m_pNaviResMng = None

def UpdateToolData(self) -> "bool":
    it = m_defWEWorldList.begin()

    while True:  # was: for(; it != m_defWEWorldList.end();)  TODO(snake): figure out what this loop does
        pWEWorld = it.second

        if not pWEWorld.UpdateToolData():
            CNtlNaviLog.GetInstance().Log( "[EXPORT] Updating tool data failed. [%d]", pWEWorld.GetWorldID() )

            del pWEWorld

            it = m_defWEWorldList.erase( it )

            return False

        it += 1

    return True

#
# \brief 현재 PEDataExport Manager에 로딩되어 있는 월드의 Resource ID 를 std::list에 출력한다.
# \remark Resource ID가 하나도 담겨 있지 않다면 로딩되어 있는 월드가 없다는 것이다.
# \param listOut World의 Resource ID가 출력될 std::list container
def GetListImportedWorldIDList(self, vecOut) -> None:
    # 월드가 담겨 있는 자료구조를 순회하면서 list에 출력해준다.
    it = m_defWEWorldList.begin()
    while True:  # was: for(; it != m_defWEWorldList.end();)  TODO(snake): figure out what this loop does
        vecOut.push_back( it.first )

        it += 1

    return

def ImportWorld(self, pWorldPath) -> "bool":
    pWEWorld = CNtlNaviWEWorld( m_pNaviResMng )

    if not pWEWorld.ImportWEData( pWorldPath ):
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not import the world. [%s]", pWorldPath )

        del pWEWorld

        return False

    uiWorldID = pWEWorld.GetWorldID()
    CNtlNaviLog.GetInstance().Log("[IMPORT] world id. [%u]", uiWorldID)
    if 0xffffffff == uiWorldID:
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Invalid world id. [%s]", pWorldPath )

        del pWEWorld

        return False

    m_defWEWorldList[uiWorldID] = pWEWorld

    return True

def ImportWorldAll(self, pRootPath) -> "bool":
    strRootPath = pRootPath
    AttachBackSlash( strRootPath )

    FindFileData: "WIN32_FIND_DATA" = None
    hFind = INVALID_HANDLE_VALUE

    hFind = FindFirstFile( (strRootPath + "*.*").c_str(), FindFileData )
    if hFind == INVALID_HANDLE_VALUE:
        CNtlNaviLog.GetInstance().Log( "[IMPORT] Can not import world all. [%s]", pRootPath )

        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and (FindFileData.cFileName[0] != '.'):
            strWorldPath = strRootPath
            strWorldPath += FindFileData.cFileName

            if not ImportWorld( strWorldPath.c_str() ):
                FindClose( hFind )

                return False
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def ExportWorldList(self, pRootPath, list) -> "bool":

    strRootPath = pRootPath
    AttachBackSlash( strRootPath )

    # 익스포트할 리스트가 없다.
    if list.empty():
        CNtlNaviLog.GetInstance().Log( "[EXPORT] Export list is empty." )

        return False

    szBuffer = [None] * 1024  # was char[1024]
    strWorldPath: "str" = None

    for each( std.pair< unsigned int, vecdef_GroupIDList > pair in list )
        it = m_defWEWorldList.find( pair.first )
        if it != m_defWEWorldList.end():
            sprintf_s( szBuffer, 1024, "%d", it.first )
            strWorldPath = strRootPath + szBuffer

            if not it.second.ExportPEData( strWorldPath.c_str(), pair.second ):
                CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not export the world. [%s]", strWorldPath.c_str() )

                return False

    return True

def ExportWorldAll(self, pRootPath) -> "bool":
    strRootPath = pRootPath
    AttachBackSlash( strRootPath )

    szBuffer = [None] * 1024  # was char[1024]
    strWorldPath: "str" = None

    it = m_defWEWorldList.begin()
    while True:  # was: for(; it != m_defWEWorldList.end(); ++it)  TODO(snake): figure out what this loop does
        sprintf_s( szBuffer, 1024, "%d", it.first )

        strWorldPath = strRootPath + szBuffer

        if not it.second.ExportPEData( strWorldPath.c_str() ):
            CNtlNaviLog.GetInstance().Log( "[EXPORT] Can not export the world. [%s]", strWorldPath.c_str() )

            return False

    return True
