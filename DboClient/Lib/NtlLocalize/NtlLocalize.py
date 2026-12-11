# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlLocalize/NtlLocalize.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlLocalize/NtlLocalize.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlLocalize import *  # noqa: F403 (it is fine)


g_byLocalType = NTL_LOCALIZE_DEV  # NTL_LOCALIZE_DEV, NTL_LOCALIZE_GLOBAL
g_pLocalConfig = None
g_pDBOEncryptConfig = None

MAX_DBO_ENCRYPT_CONFIG = 4096

def Local_Init() -> None:
    if g_pLocalConfig == None:
        g_pLocalConfig = SLocalConfig
        g_pLocalConfig.byLocalType = NTL_LOCALIZE_DEV
        memset(g_pLocalConfig.chAddr, 0, MAX_LOCAL_ADDR)
        g_pLocalConfig.uiPort = 0
        memset(g_pLocalConfig.uCP, 0, len(UCPData))

        g_pDBOEncryptConfig = char [MAX_DBO_ENCRYPT_CONFIG]
        memset(g_pDBOEncryptConfig, 0, MAX_DBO_ENCRYPT_CONFIG)

def Local_Terminate() -> None:
    if g_pLocalConfig:
        del g_pLocalConfig
        g_pLocalConfig = None

    if g_pDBOEncryptConfig:
        del g_pDBOEncryptConfig
        g_pDBOEncryptConfig = None


def Local_GetType() -> "char":
    return g_byLocalType


def Local_GetConfig() -> "SLocalConfig":
    return g_pLocalConfig

def Local_DetectData(pKey) -> "bool":
    bSuccess = True  # DetectLocalConfigCJ(g_pLocalConfig, pKey);
    if bSuccess:
        g_byLocalType = NTL_LOCALIZE_GLOBAL

    return bSuccess

def Local_DBOEncryptConfig() -> "char":
    if g_pLocalConfig == None:
        return None

    if g_pLocalConfig.byLocalType == NTL_LOCALIZE_DEV:
        return None

    memset(g_pDBOEncryptConfig, 0, MAX_DBO_ENCRYPT_CONFIG)

    iLen: "int" = None
    iCurrSize = 0
    chBuffer = [None] * 1024  # was char[1024]

    # local type
    _itoa_s(g_pLocalConfig.byLocalType, chBuffer, 1024, 10)
    iLen = len(chBuffer)
    memcpy(g_pDBOEncryptConfig[iCurrSize], chBuffer, iLen)
    iCurrSize += iLen
    g_pDBOEncryptConfig[iCurrSize] = ','
    iCurrSize += len(char)

    # server address
    memcpy(g_pDBOEncryptConfig[iCurrSize], g_pLocalConfig.chAddr, MAX_LOCAL_ADDR)
    iCurrSize += MAX_LOCAL_ADDR
    g_pDBOEncryptConfig[iCurrSize] = ','
    iCurrSize += len(char)

    # server port
    _itoa_s(g_pLocalConfig.uiPort, chBuffer, 1024, 10)
    memcpy(g_pDBOEncryptConfig[iCurrSize], chBuffer, iLen)
    iCurrSize += iLen
    g_pDBOEncryptConfig[iCurrSize] = ','
    iCurrSize += len(char)

    # local user data
    nCPDataSize = strlen(g_pLocalConfig.uCP.chData)
    memcpy(g_pDBOEncryptConfig[iCurrSize], nCPDataSize, len(int))
    iCurrSize += len(int)

    g_pDBOEncryptConfig[iCurrSize] = ','
    iCurrSize += len(char)

    memcpy(g_pDBOEncryptConfig[iCurrSize], g_pLocalConfig.uCP.chData, MAX_CP_DATA)
    iCurrSize += MAX_CP_DATA

    return g_pDBOEncryptConfig

def Local_DBODecryptConfig(pConfig) -> "bool":
    return True
