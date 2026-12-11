# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/Utility.py

Python module, lovingly hand-ported from `DboClient/Tool/PatchServerManager/Utility.cpp` (278 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: Utility.cpp
# Author		:
# Copyright		: (주)NTL
# Date			:
# Abstract		:
#
# Desc          :
#


from StdAfx import *  # noqa: F403 (it is fine)
from Utility import *  # noqa: F403 (it is fine)
from Log import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# Attach back-slash
#
#////////////////////////////////////////////////////////////////////////


def AttachBackSlash(strString) -> None:
    strString.Replace( _T( "\\" ), _T( "/" ) )
    strString.Replace( _T( "//" ), _T( "\\\\" ) )

    if strString.IsEmpty():
        strString += _T( "/" )
    else:
        if strString[strString.GetLength() - 1] != _T( '/' ):
            strString += _T( "/" )


def GetSplitPath(strFullPath) -> "CString":
    strFullPath.Replace( _T( "\\" ), _T( "/" ) )
    strFullPath.Replace( _T( "//" ), _T( "\\\\" ) )

    szDrive = [None] * 128  # was TCHAR[128]
    szDir = [None] * 4096  # was TCHAR[4096]
    szFileName = [None] * 1024  # was TCHAR[1024]
    szExt = [None] * 128  # was TCHAR[128]

    if EINVAL == _wsplitpath_s( strFullPath, szDrive, 128, szDir, 4096, szFileName, 1024, szExt, 128 ):
        LOG_ERROR( _T("_wsplitpath_s is failed. the full path is ") << strFullPath.GetBuffer() )

        return _T("")

    return szDir


def GetSplitFileName(strFullPath) -> "CString":
    strFullPath.Replace( _T( "\\" ), _T( "/" ) )
    strFullPath.Replace( _T( "//" ), _T( "\\\\" ) )

    szDrive = [None] * 128  # was TCHAR[128]
    szDir = [None] * 4096  # was TCHAR[4096]
    szFileName = [None] * 1024  # was TCHAR[1024]
    szExt = [None] * 128  # was TCHAR[128]

    if EINVAL == _wsplitpath_s( strFullPath, szDrive, 128, szDir, 4096, szFileName, 1024, szExt, 128 ):
        LOG_ERROR( _T("_wsplitpath_s is failed. the full path is ") << strFullPath.GetBuffer() )

        return _T("")

    strFileName = szFileName
    strFileName += szExt

    return strFileName


#////////////////////////////////////////////////////////////////////////
#
# Directory
#
#////////////////////////////////////////////////////////////////////////


def MakeDirectory(strPath) -> "bool":
    strFullPath = strPath
    strFullPath.Replace( _T( "\\" ), _T( "/" ) )
    strFullPath.Replace( _T( "//" ), _T( "\\\\" ) )

    szDrive = [None] * 128  # was TCHAR[128]
    szDir = [None] * 4096  # was TCHAR[4096]
    szFileName = [None] * 1024  # was TCHAR[1024]
    szExt = [None] * 128  # was TCHAR[128]

    if EINVAL == _wsplitpath_s( strFullPath, szDrive, 128, szDir, 4096, szFileName, 1024, szExt, 128 ):
        LOG_ERROR( _T("_wsplitpath_s is failed. the full path is ") << strFullPath.GetBuffer() )

        return False

    szOldPath = [None] * 4096  # was TCHAR[4096]
    if 0 == GetCurrentDirectory( 4096, szOldPath ):
        LOG_ERROR( _T("GetCurrentDirectory is failed.") )

        return False

    if wcslen( szDrive ) > 0:
        if 0 == SetCurrentDirectory( szDrive ):
            SetCurrentDirectory( szOldPath )

            LOG_ERROR( _T("SetCurrentDirectory is failed. the path is ") << szDrive )

            return False

    pTok = wcstok( szDir, _T("/") )

    while pTok:
        if pTok[0] == _T('.'):
            if 0 == SetCurrentDirectory( pTok ):
                SetCurrentDirectory( szOldPath )

                LOG_ERROR( _T("SetCurrentDirectory is failed. the path is ") << pTok )

                return False
        else:
            CreateDirectory( pTok, None )

            if 0 == SetCurrentDirectory( pTok ):
                SetCurrentDirectory( szOldPath )

                LOG_ERROR( _T("SetCurrentDirectory is failed. the path is ") << pTok )

                return False

        pTok = wcstok( None, _T("/") )

    if 0 == SetCurrentDirectory( szOldPath ):
        LOG_ERROR( _T("SetCurrentDirectory is failed. the path is ") << szOldPath )

        return False

    return True


def DeleteDirectory(strDir) -> "bool":
    szCurDir = [None] * 4096  # was TCHAR[4096]
    GetCurrentDirectory( 4096, szCurDir )

    szFullPath = [None] * 4096  # was TCHAR[4096]
    GetFullPathName( strDir, 4096, szFullPath, 0 )
    nLen = wcslen( szFullPath ); if ( szFullPath[nLen-1] == _T('\\') ) szFullPath[nLen-1] = _T('\0')

    shFileOP: "SHFILEOPSTRUCT" = None
    ZeroMemory( shFileOP, len( SHFILEOPSTRUCT ) )
    shFileOP.hwnd = None
    shFileOP.wFunc = FO_DELETE
    shFileOP.pFrom = szFullPath
    shFileOP.pTo = None
    shFileOP.fFlags = FOF_NOCONFIRMATION|FOF_NOERRORUI|FOF_ALLOWUNDO
    shFileOP.fAnyOperationsAborted = False
    shFileOP.hNameMappings = None
    shFileOP.lpszProgressTitle = None

    nRet = SHFileOperation( shFileOP )

    SetCurrentDirectory( szCurDir )

    return ( 0 == nRet ? True : False )


def CopyDirectory(strSrc, strDest) -> "bool":
    if not MakeDirectory( strDest ):
        return False

    szCurDir = [None] * 4096  # was TCHAR[4096]
    GetCurrentDirectory( 4096, szCurDir )

    szSrcFullPath = [None] * 4096  # was TCHAR[4096]
    GetFullPathName( strSrc, 4096, szSrcFullPath, 0 )
    nLen = wcslen( szSrcFullPath ); if ( szSrcFullPath[nLen-1] == _T('\\') ) szSrcFullPath[nLen-1] = _T('\0')

    szDestFullPath = [None] * 4096  # was TCHAR[4096]
    GetFullPathName( strDest, 4096, szDestFullPath, 0 )
    nLen = wcslen( szDestFullPath ); if ( szDestFullPath[nLen-1] == _T('\\') ) szDestFullPath[nLen-1] = _T('\0')

    shFileOP: "SHFILEOPSTRUCT" = None
    ZeroMemory( shFileOP, len( SHFILEOPSTRUCT ) )
    shFileOP.hwnd = None
    shFileOP.wFunc = FO_COPY
    shFileOP.pFrom = szSrcFullPath
    shFileOP.pTo = szDestFullPath
    shFileOP.fFlags = FOF_NOCONFIRMATION|FOF_NOERRORUI
    shFileOP.fAnyOperationsAborted = False
    shFileOP.hNameMappings = None
    shFileOP.lpszProgressTitle = None

    nRet = SHFileOperation( shFileOP )

    SetCurrentDirectory( szCurDir )

    return ( 0 == nRet ? True : False )


def MoveDirectory(strSrc, strDest) -> "bool":
    if not MakeDirectory( strDest ):
        return False

    szCurDir = [None] * 4096  # was TCHAR[4096]
    GetCurrentDirectory( 4096, szCurDir )

    szSrcFullPath = [None] * 4096  # was TCHAR[4096]
    GetFullPathName( strSrc, 4096, szSrcFullPath, 0 )
    nLen = wcslen( szSrcFullPath ); if ( szSrcFullPath[nLen-1] == _T('\\') ) szSrcFullPath[nLen-1] = _T('\0')

    szDestFullPath = [None] * 4096  # was TCHAR[4096]
    GetFullPathName( strDest, 4096, szDestFullPath, 0 )
    nLen = wcslen( szDestFullPath ); if ( szDestFullPath[nLen-1] == _T('\\') ) szDestFullPath[nLen-1] = _T('\0')

    shFileOP: "SHFILEOPSTRUCT" = None
    ZeroMemory( shFileOP, len( SHFILEOPSTRUCT ) )
    shFileOP.hwnd = None
    shFileOP.wFunc = FO_MOVE
    shFileOP.pFrom = szSrcFullPath
    shFileOP.pTo = szDestFullPath
    shFileOP.fFlags = FOF_NOCONFIRMATION | FOF_NOERRORUI
    shFileOP.fAnyOperationsAborted = False
    shFileOP.hNameMappings = None
    shFileOP.lpszProgressTitle = None

    nRet = SHFileOperation( shFileOP )

    SetCurrentDirectory( szCurDir )

    return ( 0 == nRet ? True : False )
