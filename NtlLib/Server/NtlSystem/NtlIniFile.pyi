# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlIniFile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlIniFile.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlIniFile.h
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

# #ifndef __NTLINIFILE_H__  (preprocessor? i barely know her)
__NTLINIFILE_H__ = True

from NtlString import *  # noqa: F403 (it is fine)

class CNtlIniFile:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    def Create(self, lpszFullName) -> "int": ...

    def Create(self, lpszPathName, lpszFileName) -> "int": ...


    # public:  (we are all consenting adults here)


    def Read(self, group, key) -> "CNtlString": ...

    def Read(self, group, key, val) -> "bool": ...


    def Read(self, group, key, flag) -> "bool": ...

    def Read(self, group, key, num) -> "bool": ...

    def Read(self, group, key, num) -> "bool": ...

    def Read(self, group, key, num) -> "bool": ...

    def Read(self, group, key, num) -> "bool": ...

    def Read(self, group, key, num) -> "bool": ...

    def Read(self, group, key, num) -> "bool": ...

    def Read(self, group, key, num) -> "bool": ...

    # #if defined(_WIN32)	// on Linux DWORD is unsigned int: same overload as unsigned int&
    def Read(self, pszGroup, pszKey, dwNumber) -> "bool": ...
    # #endif


    # public:  (we are all consenting adults here)

    def GetConfigFileName(self) -> "char":
        return m_strConfigFileName.c_str()

    def GetLastReadGroup(self) -> "char":
        return m_strLastReadGroup.c_str()

    def GetLastReadKey(self) -> "char":
        return m_strLastReadKey.c_str()

    # private:  (we are all consenting adults here)

    self.m_strConfigFileName: "CNtlString" = None

    self.m_strLastReadGroup: "CNtlString" = None

    self.m_strLastReadKey: "CNtlString" = None


# #endif // __NTLINIFILE_H__
