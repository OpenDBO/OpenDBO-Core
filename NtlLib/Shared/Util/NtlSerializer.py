# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlSerializer.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/NtlSerializer.cpp` (603 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

NTL_SERIALIZER_GROW_SIZE = 1024

def __init__(self):
    m_iCurrSize = NTL_SERIALIZER_GROW_SIZE
    m_iStartPointer = 0
    m_iEndPointer = 0
    m_iGlowSize = NTL_SERIALIZER_GROW_SIZE
    m_pBuffer = None

    Allocate()

def __init__(self, iBufferSize, iGlowSize):
    m_iCurrSize = iBufferSize
    m_iStartPointer = 0
    m_iEndPointer = 0
    m_iGlowSize = iGlowSize
    if m_iGlowSize <= 0:
        m_iGlowSize = iBufferSize

    Allocate()

def __del__(self):
    Dellocate()

CNtlSerializer& CNtlSerializer.operator = (const CNtlSerializer& s)
    iBufferSize = s.GetBufferSize()
    iGlowSize = s.GetGlowSize()
    iStartPointer = s.GetStartPointer()
    iEndPointer = s.GetEndPointer()
    pData = s.GetData()

    Dellocate()

    m_iCurrSize = iBufferSize
    m_iGlowSize = iGlowSize
    m_iStartPointer = iStartPointer
    m_iEndPointer = iEndPointer

    Allocate()

    memcpy(m_pBuffer, pData, m_iEndPointer)

    return *self

def Allocate(self) -> None:
    m_pBuffer = char [m_iCurrSize]
    memset(m_pBuffer, 0, m_iCurrSize)

def Dellocate(self) -> None:
    if m_pBuffer:
        del m_pBuffer
        m_pBuffer = None

def CheckInBuffer(self, iSize) -> "bool":
    if m_pBuffer == None:
        return False

    if 0 == iSize:
        return True

    if m_iCurrSize <= m_iEndPointer + iSize:
        m_iCurrSize = ((m_iEndPointer + iSize - 1) / m_iGlowSize + 1) * m_iGlowSize
        pTemp = char [m_iCurrSize]
        memset(pTemp, 0, m_iCurrSize)
        memcpy(pTemp, m_pBuffer, m_iEndPointer)

        if m_pBuffer:
            del m_pBuffer
            m_pBuffer = None

        m_pBuffer = pTemp

    return True

def CheckOutBuffer(self, iSize) -> "bool":
    if m_pBuffer == None:
        return False

    iPointer = m_iEndPointer - (m_iStartPointer + iSize)
    if iPointer < 0:
        m_iStartPointer = m_iEndPointer
        return False

    return True


def Refresh(self) -> None:
    m_iStartPointer = 0
    m_iEndPointer = 0

CNtlSerializer& CNtlSerializer.operator<<(char chData)
    iTypeSize = len(char)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((char*)&m_pBuffer[m_iEndPointer]) = chData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(unsigned char byData)
    iTypeSize = len(unsigned char)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned char*)&m_pBuffer[m_iEndPointer]) = byData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(short shData)
    iTypeSize = len(short)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((short*)&m_pBuffer[m_iEndPointer]) = shData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(unsigned short wData)
    iTypeSize = len(unsigned short)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned short*)&m_pBuffer[m_iEndPointer]) = wData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(int iData)
    iTypeSize = len(int)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((int*)&m_pBuffer[m_iEndPointer]) = iData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(unsigned int uiData)
    iTypeSize = len(unsigned int)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned int*)&m_pBuffer[m_iEndPointer]) = uiData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(long lData)
    iTypeSize = len(long)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((long*)&m_pBuffer[m_iEndPointer]) = lData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<( unsigned long ulData )
    iTypeSize = len(unsigned long)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned long*)&m_pBuffer[m_iEndPointer]) = ulData
    m_iEndPointer += iTypeSize

    return *self


CNtlSerializer& CNtlSerializer.operator<<(__int64 i64Data)
    iTypeSize = len(__int64)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((__int64*)&m_pBuffer[m_iEndPointer]) = i64Data
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(unsigned __int64 ui64Data)
    iTypeSize = len(unsigned __int64)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned __int64*)&m_pBuffer[m_iEndPointer]) = ui64Data
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(float fData)
    iTypeSize = len(float)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((float*)&m_pBuffer[m_iEndPointer]) = fData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(double dData)
    iTypeSize = len(double)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((double*)&m_pBuffer[m_iEndPointer]) = dData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator<<(char *pData)
    iTypeSize = strlen(pData)
    if iTypeSize == 0:
        return *self

    if not CheckInBuffer(iTypeSize):
        return *self

    memcpy(m_pBuffer[m_iEndPointer], pData, iTypeSize)
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator << (const char *pData)
    iTypeSize = strlen(pData)
    if iTypeSize == 0:
        return *self

    if not CheckInBuffer(iTypeSize):
        return *self

    memcpy(m_pBuffer[m_iEndPointer], pData, iTypeSize)
    m_iEndPointer += iTypeSize

    return *self


CNtlSerializer& CNtlSerializer.operator<<(str str)
    iTypeSize = str.size()
    if iTypeSize != 0:
        if not CheckInBuffer(iTypeSize):
            return *self

        memcpy(m_pBuffer[m_iEndPointer], str.c_str(), iTypeSize)
        m_iEndPointer += iTypeSize

    # 끝에 널문자를 넣어준다.
    operator<<('\0')

    return *self


CNtlSerializer& CNtlSerializer.operator >> (char& chData)
    iTypeSize = len(char)

    if not CheckOutBuffer(iTypeSize):
        return *self

    chData = *((char*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (unsigned char& byData)
    iTypeSize = len(unsigned char)

    if not CheckOutBuffer(iTypeSize):
        return *self

    byData = *((unsigned char*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self


CNtlSerializer& CNtlSerializer.operator >> (short& shData)
    iTypeSize = len(short)

    if not CheckOutBuffer(iTypeSize):
        return *self

    shData = *((short*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (unsigned short& wData)
    iTypeSize = len(unsigned short)

    if not CheckOutBuffer(iTypeSize):
        return *self

    wData = *((unsigned short*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (int& iData)
    iTypeSize = len(int)

    if not CheckOutBuffer(iTypeSize):
        return *self

    iData = *((int*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (unsigned int& uiData)
    iTypeSize = len(unsigned int)

    if not CheckOutBuffer(iTypeSize):
        return *self

    uiData = *((unsigned int*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (long& lData)
    iTypeSize = len(long)

    if not CheckOutBuffer(iTypeSize):
        return *self

    lData = *((long*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator>>( unsigned long& ulData )
    iTypeSize = len(unsigned long)

    if not CheckOutBuffer(iTypeSize):
        return *self

    ulData = *((unsigned long*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (__int64& i64Data)
    iTypeSize = len(__int64)

    if not CheckOutBuffer(iTypeSize):
        return *self

    i64Data = *((__int64*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (unsigned __int64& ui64Data)
    iTypeSize = len(unsigned __int64)

    if not CheckOutBuffer(iTypeSize):
        return *self

    ui64Data = *((unsigned __int64*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (float& fData)
    iTypeSize = len(float)

    if not CheckOutBuffer(iTypeSize):
        return *self

    fData = *((float*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator >> (double& dData)
    iTypeSize = len(double)

    if not CheckOutBuffer(iTypeSize):
        return *self

    dData = *((double*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlSerializer.operator>>( str& str )
    str = (char*)&m_pBuffer[m_iStartPointer]
    m_iStartPointer += (str.size() + 1)

    return *self

CNtlSerializer& CNtlSerializer.operator >> (bool& bData)
    iTypeSize = len(bool)

    if not CheckOutBuffer(iTypeSize):
        return *self

    bData = *((bool*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

def In(self, pData, iSize) -> "CNtlSerializer":
    iTypeSize = iSize
    if iTypeSize == 0:
        return *self

    if not CheckInBuffer(iTypeSize):
        return *self

    memcpy(m_pBuffer[m_iEndPointer], pData, iTypeSize)
    m_iEndPointer += iTypeSize

    return *self

def Format(self, pData=None*/, *args) -> "CNtlSerializer":
    chBuffer = [None] * 1024  # was char[1024]

    args: "va_list" = None
    va_start(args, pData)

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    vsprintf_s(chBuffer, 1024, pData, args)
    # #else
    vsprintf(chBuffer, pData, args)
    # #endif
    va_end(args)

    iTypeSize = strlen(chBuffer)

    if not CheckInBuffer(iTypeSize):
        return *self

    memcpy(m_pBuffer[m_iEndPointer], chBuffer, iTypeSize)
    m_iEndPointer += iTypeSize

    return *self

def Out(self, pData, iSize) -> "CNtlSerializer":
    iTypeSize = iSize
    if iTypeSize == 0:
        return *self

    if not CheckOutBuffer(iTypeSize):
        return *self

    memcpy(pData, m_pBuffer[m_iStartPointer], iTypeSize)
    m_iStartPointer += iTypeSize

    return *self

def Out(self, s, iSize) -> "CNtlSerializer":
    iTypeSize = iSize
    if iTypeSize == 0:
        return *self

    if not CheckOutBuffer(iTypeSize):
        return *self

    s.In(m_pBuffer[m_iStartPointer], iTypeSize)
    m_iStartPointer += iTypeSize

    return *self

def IncrementEndPointer(self, nSize) -> None:
    if nSize <= 0:
        return

    if m_iEndPointer + nSize > m_iCurrSize:
        #NTL_ASSERTFAIL("CNtlSerializer::IncrementEndPointer => overflow");
        return

    m_iEndPointer += nSize

def IsEmpty(self) -> "bool":
    if m_iEndPointer - m_iStartPointer == 0:
        return True

    return False

def GetDataSize(self) -> "int":
    return m_iEndPointer - m_iStartPointer
