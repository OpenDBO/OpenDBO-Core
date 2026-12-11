# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/LocalConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/SimplePatcher/LocalConfig.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: LocalConfig.cpp
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


from StdAfx import *  # noqa: F403 (it is fine)
from LocalConfig import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CLocalConfig
#
#////////////////////////////////////////////////////////////////////////


LAUNCHER_PATCH_FILE_NAME = _T( "CONFIG/PATCH_FILE_NAME" )
LAUNCHER_PATCH_FILE_VER = _T( "CONFIG/PATCH_FILE_VER" )
LAUNCHER_PATCH_FILE_DATE = _T( "CONFIG/PATCH_FILE_DATE" )


def Load(self, strPath) -> "bool":
    doc: "CNtlXMLDoc" = None
    if not doc.Create():
        return False

    pPath = strPath

    if not doc.Load( pPath ):
        return False

    szBuffer = [ 0, ]

    #////////////////////////////////////////////////////////////////////////
    #
    #	Patch file name
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( LAUNCHER_PATCH_FILE_NAME, szBuffer, 4096 ):
        return False

    m_strPatchFileName = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	Patch file version
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( LAUNCHER_PATCH_FILE_VER, szBuffer, 4096 ):
        return False

    m_strPatchFileVer = szBuffer

    #////////////////////////////////////////////////////////////////////////
    #
    #	Patch file date
    #
    #////////////////////////////////////////////////////////////////////////

    if not doc.GetDataWithXPath( LAUNCHER_PATCH_FILE_DATE, szBuffer, 4096 ):
        return False

    m_strPatchFileDate = szBuffer

    return True

def GetPatchFileName(self) -> "CString":
    return m_strPatchFileName

def GetPatchFileVer(self) -> "CString":
    return m_strPatchFileVer

def GetPatchFileDate(self) -> "CString":
    return m_strPatchFileDate
