# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLAutoIntegrity.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLAutoIntegrity.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLAutoIntegrity.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주)NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/


from StdAfx import *  # noqa: F403 (it is fine)
from DLAutoIntegrity import *  # noqa: F403 (it is fine)
from DBOLauncherDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLAutoIntegrity
#
#////////////////////////////////////////////////////////////////////////


g_clDLAutoIntegrity: "CDLAutoIntegrity" = None


def __init__(self):
    wcscpy( m_szHeader, _T("@@AUTO@INTEGRITY") )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def IsAutoIntegrity(self) -> "bool":
    pFile = None
    _wfopen_s( pFile, DL_AUTO_INTEGRITY_FILE_NAME, _T("r") )

    if pFile:
        nStrLen: "int" = None
        fread( nStrLen, len(int), 1, pFile )

        if nStrLen != wcslen( m_szHeader ):
            fclose( pFile )
            return False

        pszBuff = TCHAR[nStrLen + 1]
        fread( pszBuff, len(TCHAR) * nStrLen, 1, pFile )
        pszBuff[nStrLen] = _T('\0')

        if wcscmp( pszBuff, m_szHeader ) == 0:
            del pszBuff

            fclose( pFile )
            return True

        del pszBuff

        fclose( pFile )
        return False

    return False

def MakeAutoIntegrity(self, bMake) -> None:
    if bMake:
        pFile = None
        _wfopen_s( pFile, DL_AUTO_INTEGRITY_FILE_NAME, _T("w") )

        if pFile:
            nStrLen = wcslen( m_szHeader )
            fwrite( nStrLen, len(int), 1, pFile )

            fwrite( m_szHeader, len(TCHAR) * nStrLen, 1, pFile )

            fclose( pFile )
    else:
        .DeleteFile( DL_AUTO_INTEGRITY_FILE_NAME )
