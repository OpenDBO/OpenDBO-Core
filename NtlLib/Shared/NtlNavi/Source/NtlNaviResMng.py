# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviResMng.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviResMng.cpp` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviResMng import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Load(self, pPath) -> "bool":
    str strFileName, strModelName

    strFolderName = pPath
    AttachBackSlash( strFolderName )

    hFind: "HANDLE" = None
    FindFileData: "WIN32_FIND_DATA" = None

    hFind = FindFirstFile( (strFolderName + "*.*").c_str(), FindFileData )
    if hFind == INVALID_HANDLE_VALUE:
        CNtlNaviLog.GetInstance().Log( "Can not load navigation resource manager. [%s]", pPath )

        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and (FindFileData.cFileName[0] != '.'):
            strFileName = MakeUpperCase( FindFileData.cFileName )

            strFullPath = strFolderName + strFileName
            strFullPath = MakeUpperCase( strFullPath )

            match SplitResName( strFileName, strModelName ):
                case eNAVI_MESH_TYPE_NAVI_MESH:
                    m_defNaviResList.insert( mmapdef_RES_NAME_LIST.value_type( strModelName, strFullPath ) )
                break

                case eNAVI_MESH_TYPE_OBS_MESH:
                    m_defObsResList.insert( mmapdef_RES_NAME_LIST.value_type( strModelName, strFullPath ) )
                break
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def BeginNaviRes(self, pModelName) -> "char":
    strModelName = MakeUpperCase( pModelName )
    m_pairResNameList = m_defNaviResList.equal_range( strModelName )
    m_defResNameListIT = m_pairResNameList.first
    if m_defResNameListIT == m_pairResNameList.second:
        return None
    return m_defResNameListIT.second.c_str()

def NextNaviRes(self) -> "char":
    m_defResNameListIT += 1
    if m_defResNameListIT == m_pairResNameList.second:
        return None
    return m_defResNameListIT.second.c_str()

def BeginObsRes(self, pModelName) -> "char":
    strModelName = MakeUpperCase( pModelName )
    m_pairResNameList = m_defObsResList.equal_range( strModelName )
    m_defResNameListIT = m_pairResNameList.first
    if m_defResNameListIT == m_pairResNameList.second:
        return None
    return m_defResNameListIT.second.c_str()

def NextObsRes(self) -> "char":
    m_defResNameListIT += 1
    if m_defResNameListIT == m_pairResNameList.second:
        return None
    return m_defResNameListIT.second.c_str()

def SplitResName(self, strFileName, strModelName) -> "CNtlNaviResMng.eNAVI_MESH_TYPE":
    if str.npos == strFileName.find( MakeUpperCase( PE_DATA_MESH_EXT ) ):
        return eNAVI_MESH_TYPE_INVALID

    pos: "str.size_type" = None

    pos = strFileName.find( MakeUpperCase( PE_DATA_NAVI_MESH_KEY ) )

    if str.npos != pos:
        strModelName = strFileName.substr( 0, pos )
        return eNAVI_MESH_TYPE_NAVI_MESH

    pos = strFileName.find( MakeUpperCase( PE_DATA_OBS_MESH_KEY ) )

    if str.npos != pos:
        strModelName = strFileName.substr( 0, pos )
        return eNAVI_MESH_TYPE_OBS_MESH

    return eNAVI_MESH_TYPE_INVALID
