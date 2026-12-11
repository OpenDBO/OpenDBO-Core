# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPathDataLoader.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPathDataLoader.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviPathDataLoader import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviWorld_PE import *  # noqa: F403 (it is fine)
from NtlNaviEntityFactory import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def Load(self, pRootFolder, defWorldIDList, byLoadFlags) -> "bool":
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
            #////////////////////////////////////////////////////////////////////////
            # World
            #////////////////////////////////////////////////////////////////////////

            strWorldFolder = strRootFolder
            strWorldFolder += FindFileData.cFileName

            pNaviWorld = CNtlNaviEntityFactory.CreateEntity_World_PE()

            if not pNaviWorld.PreLoad( strWorldFolder.c_str() ):
                CNtlNaviEntityFactory.DeleteEntity_PE( pNaviWorld )

                FindClose( hFind )

                Destroy()

                return False

            if not defWorldIDList.empty() and defWorldIDList.end() == std.find( defWorldIDList.begin(), defWorldIDList.end(), pNaviWorld.GetWorldID() ):
                CNtlNaviEntityFactory.DeleteEntity_PE( pNaviWorld )
            else:
                if not pNaviWorld.ImportPathData( strWorldFolder.c_str(), byLoadFlags ):
                    CNtlNaviEntityFactory.DeleteEntity_PE( pNaviWorld )

                    FindClose( hFind )

                    Destroy()

                    return False

                m_defNaviWorldList[ pNaviWorld.GetWorldID() ] = pNaviWorld
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def FindNaviWorld(self, uiWorldID) -> "CNtlNaviWorld_PE":
    it = m_defNaviWorldList.find( uiWorldID )

    if it == m_defNaviWorldList.end():
        return None

    return it.second

def Destroy(self) -> None:
    it = m_defNaviWorldList.begin()

    while True:  # was: for(; it != m_defNaviWorldList.end(); ++it)  TODO(snake): figure out what this loop does
        CNtlNaviEntityFactory.DeleteEntity_PE( it.second )

    m_defNaviWorldList.clear()
