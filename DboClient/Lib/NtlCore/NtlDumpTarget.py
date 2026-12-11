# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlDumpTarget.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlDumpTarget.cpp` (337 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

NTL_DUMP_GROW_SIZE = 1024

def __init__(self):
    m_pBuffer = NTL_NEW RwChar [NTL_DUMP_GROW_SIZE]
    memset(m_pBuffer, 0, NTL_DUMP_GROW_SIZE)
    m_iCurrSize = NTL_DUMP_GROW_SIZE
    m_iDataSize = 0
    m_bActive = False

def __del__(self):
    if m_pBuffer:
        NTL_ARRAY_DELETE(m_pBuffer)
        m_pBuffer = None

    m_iCurrSize = 0
    m_iDataSize = 0
    m_bActive = False

def CheckBuffer(self, iLen) -> "RwBool":
    if m_pBuffer == None:
        return False

    if m_iCurrSize <= m_iDataSize + iLen:
        pTempBuffer = NTL_NEW RwChar [m_iCurrSize + NTL_DUMP_GROW_SIZE]
        memset(pTempBuffer, 0, m_iCurrSize + NTL_DUMP_GROW_SIZE)
        memcpy(pTempBuffer, m_pBuffer, m_iCurrSize)

        NTL_ARRAY_DELETE(m_pBuffer)
        m_pBuffer = pTempBuffer
        m_iCurrSize += NTL_DUMP_GROW_SIZE

    return True


CNtlDumpTarget& CNtlDumpTarget.operator<<(char chData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    sprintf_s(chBuffer, 128, "%d", chData)
    # #else
    sprintf(chBuffer, "%d", chData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(unsigned char byData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%d", byData)
    # #else
    sprintf(chBuffer, "%d", byData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(short shData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%d", shData)
    # #else
    sprintf(chBuffer, "%d", shData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(unsigned short wData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%d", wData)
    # #else
    sprintf(chBuffer, "%d", wData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(int iData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%d", iData)
    # #else
    sprintf(chBuffer, "%d", iData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(unsigned int uiData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%d", uiData)
    # #else
    sprintf(chBuffer, "%d", uiData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(long lData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%d", lData)
    # #else
    sprintf(chBuffer, "%d", lData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(__int64 i64Data)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    _i64toa_s(i64Data, chBuffer, 128, 10)
    # #else
    _i64toa(i64Data, chBuffer, 128)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(unsigned __int64 ui64Data)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    _ui64toa_s(ui64Data, chBuffer, 128, 10)
    # #else
    _ui64toa(ui64Data, chBuffer, 128)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(float fData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%f", fData)
    # #else
    sprintf(chBuffer, "%f", fData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(double dData)
    chBuffer = [None] * 128  # was char[128]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuffer, 128, "%f", dData)
    # #else
    sprintf(chBuffer, "%f", dData)
    # #endif
    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(char *pData)
    nLen = strlen(pData)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], pData, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator << (const char *pData)
    nLen = strlen(pData)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], pData, nLen)
    m_iDataSize += nLen

    return *self

CNtlDumpTarget& CNtlDumpTarget.operator<<(str str)
    nLen = str.c_str()

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], str.c_str(), nLen)
    m_iDataSize += nLen

    return *self

def Format(self, pData=None*/, *args) -> "CNtlDumpTarget":
    if pData == None:
        return *self

    chBuffer = [None] * 1024  # was char[1024]

    args: "va_list" = None
    va_start(args, pData)

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    vsprintf_s(chBuffer, 1024, pData, args)
    # #else
    vsprintf(chBuffer, pData, args)
    # #endif
    va_end(args)

    nLen = strlen(chBuffer)

    if not CheckBuffer(nLen):
        return *self

    memcpy(m_pBuffer[m_iDataSize], chBuffer, nLen)
    m_iDataSize += nLen

    return *self

def Dump(self) -> None:
    if m_pBuffer:
        memset(m_pBuffer, 0, m_iCurrSize)

    m_iDataSize = 0

def Active(self, bActive) -> None:
    m_bActive = bActive
