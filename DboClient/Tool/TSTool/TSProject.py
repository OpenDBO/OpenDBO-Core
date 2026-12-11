# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSProject.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSProject.cpp` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSProject import *  # noqa: F403 (it is fine)
from TSToolDefine import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bCreated = False

    m_strHeader = _T("NTL_TRIGGER_SYSTEM_HEADER")
    m_dwVersion = eTS_VERSION
    m_dwTSType = TS_TYPE_INVALID

def __del__(self):
    Delete()

def CreateOnInit(self, strProjPath, strProjName, dwMode) -> None:
    m_dwVersion = eTS_VERSION
    m_strProjName = strProjName
    m_dwTSType = dwMode
    m_strPath = strProjPath

    strFullName = strProjPath
    strFullName += _T('\\') != strFullName[strFullName.GetLength() - 1] ? _T("\\") : _T("")
    strFullName += strProjName
    strFullName += _T(".")
    strFullName += PROJECT_FILE_EXTENTION

    Save( strFullName )

    Create( strProjPath )

def Delete(self) -> None:
    m_bCreated = False

    m_dwVersion = eTS_VERSION
    m_dwTSType = TS_TYPE_INVALID

    m_strProjName.Empty()

    m_aTriggerList.RemoveAll()

    m_TSTrigger.ClearAll()

def Load(self, strFullName) -> None:
    clWaitCursor: "CWaitCursor" = None

    CFile clFile( strFullName.GetString(), CFile.modeRead|CFile.shareDenyWrite )
    CArchive ar( clFile, CArchive.load|CArchive.bNoFlushOnDelete )

    strHeader: "CString" = None

    ar >> m_dwVersion
    ar >> strHeader
    if strHeader != m_strHeader:
        AfxMessageBox( _T("This is not a TS project file") )
        return
    ar >> m_strProjName
    ar >> m_dwTSType

    strPath = ar.GetFile().GetFilePath()
    nFind = strPath.ReverseFind( _T('\\') )
    if -1 == nFind:
        return
    strPath = strPath.Left( nFind )

    m_strPath = strPath

    Create( strPath )

def Save(self, strFullName) -> None:
    clWaitCursor: "CWaitCursor" = None

    CFile clFile( strFullName.GetString(), CFile.modeCreate|CFile.modeReadWrite|CFile.shareExclusive )
    CArchive ar( clFile, CArchive.store|CArchive.bNoFlushOnDelete )

    ar << eTS_VERSION
    ar << m_strHeader
    ar << m_strProjName
    ar << m_dwTSType

    ar.Flush()

def Reload(self) -> None:
    m_aTriggerList.RemoveAll()
    if not LoadTS( m_strPath ):
        strMessage: "CString" = None
        strMessage.Format( _T("Failed to read the trigger files from %s"), m_strPath.GetString() )
        AfxMessageBox( strMessage )

        Delete()

def Create(self, strProjPath) -> None:
    ASSERT( not m_bCreated )

    m_bCreated = True

    if not LoadTS( strProjPath ):
        strMessage: "CString" = None
        strMessage.Format( _T("Failed to read the trigger files from %s"), strProjPath.GetString() )
        AfxMessageBox( strMessage )

        Delete()

def LoadTS(self, strPath) -> "bool":
    FindFileData: "WIN32_FIND_DATA" = None
    hFind = INVALID_HANDLE_VALUE
    str strSearchSpec( strPath + "\\*.*" )

    hFind = FindFirstFile( strSearchSpec.c_str(), FindFileData )
    if INVALID_HANDLE_VALUE == hFind:
        AfxMessageBox( _T("Can not find the scripts to load.") )
        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FILE_ATTRIBUTE_DIRECTORY != (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and '.' != FindFileData.cFileName[0]:
            if not AddTriggerList( CString( FindFileData.cFileName ) ):
                FindClose( hFind )
                return False
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def AddTriggerList(self, strName) -> "bool":
    nFind = strName.ReverseFind( _T('.') )
    if -1 == nFind:
        return True
    strExtention = strName.Right( strName.GetLength() - nFind - 1 )

    if TS_FILE_EXTENTION == strExtention:
        m_aTriggerList.Add( strName )

    return True
