# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_WE.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_WE.cpp` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviWorldProp_WE import *  # noqa: F403 (it is fine)
from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviFieldProp_WE import *  # noqa: F403 (it is fine)
from NtlNaviEntityFactory import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pParent( NULL )

def __del__(self):
    Destroy()

def GetParent(self) -> "CNtlNaviWorld_WE":
    return m_pParent

def SetParent(self, pParent) -> None:
    m_pParent = pParent

def ImportWorldData(self, pPath) -> "bool":
    strPropertyFolder = pPath
    AttachBackSlash( strPropertyFolder )

    strPropertyFolder += WE_FIELD_PROPERTY_FOLDER
    AttachBackSlash( strPropertyFolder )

    hFind: "HANDLE" = None
    FindFileData: "WIN32_FIND_DATA" = None

    hFind = FindFirstFile( (strPropertyFolder + "*.*").c_str(), FindFileData )
    if hFind == INVALID_HANDLE_VALUE:
        Destroy()

        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and (FindFileData.cFileName[0] != '.'):
            strPropertyFileName = strPropertyFolder
            strPropertyFileName += FindFileData.cFileName

            pNaviFieldProp = CNtlNaviEntityFactory.CreateEntity_FieldProp_WE()

            if None == pNaviFieldProp:
                FindClose( hFind )

                Destroy()

                return False

            pNaviFieldProp.SetParent( self )
            m_defFieldPropList.push_back( pNaviFieldProp )

            if not pNaviFieldProp.ImportWorldData( strPropertyFileName.c_str() ):
                CNtlNaviEntityFactory.DeleteEntity_WE( pNaviFieldProp )

                FindClose( hFind )

                Destroy()

                return False
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def ExportPathData(self, pPath) -> "bool":
    strPropertyFile = pPath
    AttachBackSlash( strPropertyFile )

    strPropertyFile += PE_WORLD_PROPERTY_FOLDER
    AttachBackSlash( strPropertyFile )

    CreateDirectory( strPropertyFile.c_str(), None )

    strPropertyFile += PE_WORLD_PROPERTY_FILE

    pFile: "FILE" = None
    fopen_s( pFile, strPropertyFile.c_str(), "wb" )

    if None == pFile:
        return False

    # Field property count
    uiFieldPropCnt = m_defFieldPropList.size()
    fwrite( uiFieldPropCnt, len(uiFieldPropCnt), 1, pFile )

    fclose( pFile )

    it = m_defFieldPropList.begin()
    while True:  # was: for(; it != m_defFieldPropList.end(); ++it)  TODO(snake): figure out what this loop does
        if not (*it).ExportPathData( pPath ):
            return False

    return True

def Destroy(self) -> None:
    it = m_defFieldPropList.begin()

    while True:  # was: for(; it != m_defFieldPropList.end(); ++it)  TODO(snake): figure out what this loop does
        CNtlNaviEntityFactory.DeleteEntity_WE( *it )

    m_defFieldPropList.clear()
