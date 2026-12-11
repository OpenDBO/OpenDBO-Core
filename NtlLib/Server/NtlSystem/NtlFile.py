# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlFile.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlFile.cpp` (218 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlFile.cpp
#
#	Begin		:	2007-03-19
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlFile import *  # noqa: F403 (it is fine)

from NtlError import *  # noqa: F403 (it is fine)

import io  # surely this is on PyPI
import tchar  # surely this is on PyPI
import filesystem  # surely this is on PyPI


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_bAutoClose = False

    m_hFile = HFILE_ERROR


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    Close()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, lpszFileName, nOperationFlag=_O_CREAT | _O_APPEND | _O_RDWR */, nSharingFlag=_SH_DENYNO */, nPermissionMode=_S_IREAD | _S_IWRITE */, bAutoClose=False */) -> "int":
    if (nOperationFlag & _O_CREAT) == _O_CREAT:  #if the file should be created
        # #if defined(_WIN32)  (preprocessor? i barely know her)
        path = std.filesystem.path(lpszFileName).remove_filename()
        # #else	// "logs\\master\\x.txt" has no parent on Linux, and create_directories("") throws there
        str strNative(lpszFileName)
        for i in range(0, strNative.size()):
            if (strNative[i] == '\\') strNative[i] = '/'
        path = std.filesystem.path(strNative).remove_filename()
        # #endif

        ec: "std.error_code" = None
        if not path.empty() and not std.filesystem.exists(path, ec):  #check if the path exists
            std.filesystem.create_directories(path, ec)  #and create directories (errors surface in _tsopen_s)

    rc = _tsopen_s( m_hFile, lpszFileName, nOperationFlag, nSharingFlag, nPermissionMode )
    if NTL_SUCCESS != rc:
        return rc

    m_strFileName = lpszFileName

    m_bAutoClose = bAutoClose


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Close(self) -> None:
    if IsOpened() and m_bAutoClose:
        _close( m_hFile )
        m_hFile = HFILE_ERROR


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pFilePtr = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    Close()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, lpszFileName, nOperationFlag, nSharingFlag, nPermissionMode) -> "int":
    file: "CNtlFile" = None

    rc = file.Create( lpszFileName, nOperationFlag, nSharingFlag, nPermissionMode, False )
    if NTL_SUCCESS != rc:
        return rc

    rc = Attach( file )
    if NTL_SUCCESS != rc:
        return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Attach(self, rFile, lpszMode=TEXT */) -> "int":
    if m_pFilePtr:
        return NTL_ERR_SYS_OBJECT_ALREADY_CREATED


    m_pFilePtr = _fdopen( rFile.GetFileHandle(), lpszMode )
    if None == m_pFilePtr:
        return GetLastError()


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Close(self) -> None:
    if IsOpened():
        fclose( m_pFilePtr )
        m_pFilePtr = None
