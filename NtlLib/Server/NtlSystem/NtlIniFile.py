# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlIniFile.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlIniFile.cpp` (382 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlIniFile.cpp
#
#	Begin		:	2006-01-05
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Myoung Jin, Choi		( yoshiki@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlIniFile import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

MAX_BUFFER = 256
MAX_VALUE_BUFFER = 64 * 1024  # upper bound when a value does not fit in MAX_BUFFER

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    pass  # TODO(snake): port the rest of this



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, lpszFullName) -> "int":
    FindFileData: "WIN32_FIND_DATA" = None

    hFind = FindFirstFile( lpszFullName, FindFileData )
    if INVALID_HANDLE_VALUE == hFind:
        return GetLastError()


    FindClose( hFind )

    m_strConfigFileName = lpszFullName
    m_strLastReadGroup.GetString().clear()
    m_strLastReadKey.GetString().clear()


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, lpszPathName, lpszFileName) -> "int":
    m_strConfigFileName.Format("%s/%s", lpszPathName, lpszFileName)

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, val) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    # INI-LONG-VALUE: a value longer than 255 chars (e.g. [Navigator] AllowWorldsWithoutNavigation with 30+
    # world ids) was cut at MAX_BUFFER. Same first call as before; only when the result filled the buffer (truncated:
    # GetPrivateProfileString returns size - 1, Win32 and the Linux shim alike) read again with a bigger buffer.
    list buffer(MAX_BUFFER + 1, 0x00)
    dwSize = MAX_BUFFER
    dwRead = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        dwRead = GetPrivateProfileString(group, key, None, buffer[0], dwSize, m_strConfigFileName.c_str() )
        if dwRead + 1 < dwSize or dwSize >= MAX_VALUE_BUFFER:
            break
        dwSize *= 2
        buffer.assign(dwSize + 1, 0x00)
    if 0 == dwRead:
        return False

    val = buffer[0]

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key) -> "CNtlString":
    strTemp: "CNtlString" = None

    if None == group or None == key:
        return strTemp

    m_strLastReadGroup = group
    m_strLastReadKey = key

    if not Read(group, key, strTemp):
        strTemp = ""

    return strTemp


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, bFlag) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    if 0 == strTemp.GetString().compare("true") or 0 == strTemp.GetString().compare("TRUE"):
        bFlag = True
    else:
        bFlag = False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, num) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    num = atoi( strTemp.c_str() )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, num) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    num = atoi( strTemp.c_str() )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, num) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    num = atoi( strTemp.c_str() )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, num) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    num = atof( strTemp.c_str() )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, num) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    num = atoi( strTemp.c_str() )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, num) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    num = atoi( strTemp.c_str() )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Read(self, group, key, num) -> "bool":
    if None == group or None == key:
        return False

    m_strLastReadGroup = group
    m_strLastReadKey = key

    strTemp: "CNtlString" = None
    if not Read(group, key, strTemp):
        return False

    num = atoi( strTemp.c_str() )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# #if defined(_WIN32)	// on Linux DWORD is unsigned int: same overload as unsigned int&  (preprocessor? i barely know her)
def Read(self, pszGroup, pszKey, dwNumber) -> "bool":
    if None == pszGroup or None == pszKey:
        return False

    m_strLastReadGroup = pszGroup
    m_strLastReadKey = pszKey

    strTemp: "CNtlString" = None
    if False == Read(pszGroup, pszKey, strTemp):
        return False

    dwNumber = (atoi(strTemp.c_str()))

    return True
# #endif // _WIN32
