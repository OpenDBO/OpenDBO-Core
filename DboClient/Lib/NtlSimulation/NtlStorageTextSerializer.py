# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageTextSerializer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageTextSerializer.cpp` (391 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageTextSerializer import *  # noqa: F403 (it is fine)

def __init__(self):
    SetStorageSerializerType( eNTL_STORAGE_SERIALIZER_TEXT )

def __init__(self, nBufferSize, nGlowSize):
    super().__init__()  # was a C++ initializer list: CNtlStorageSerializer( nBufferSize, nGlowSize )
    SetStorageSerializerType( eNTL_STORAGE_SERIALIZER_TEXT )

def __del__(self):
    pass  # TODO(snake): port the rest of this


CNtlSerializer& CNtlStorageTextSerializer.operator<<(char chData)
    iTypeSize = len(char)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((char*)&m_pBuffer[m_iEndPointer]) = chData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(unsigned char byData)
    iTypeSize = len(unsigned char)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned char*)&m_pBuffer[m_iEndPointer]) = byData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(short shData)
    iTypeSize = len(short)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((short*)&m_pBuffer[m_iEndPointer]) = shData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(unsigned short wData)
    iTypeSize = len(unsigned short)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned short*)&m_pBuffer[m_iEndPointer]) = wData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(int iData)
    iTypeSize = len(int)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((int*)&m_pBuffer[m_iEndPointer]) = iData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(unsigned int uiData)
    iTypeSize = len(unsigned int)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned int*)&m_pBuffer[m_iEndPointer]) = uiData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(long lData)
    iTypeSize = len(long)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((long*)&m_pBuffer[m_iEndPointer]) = lData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<( unsigned long ulData )
    iTypeSize = len(unsigned long)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned long*)&m_pBuffer[m_iEndPointer]) = ulData
    m_iEndPointer += iTypeSize

    return *self


CNtlSerializer& CNtlStorageTextSerializer.operator<<(__int64 i64Data)
    iTypeSize = len(__int64)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((__int64*)&m_pBuffer[m_iEndPointer]) = i64Data
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(unsigned __int64 ui64Data)
    iTypeSize = len(unsigned __int64)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((unsigned __int64*)&m_pBuffer[m_iEndPointer]) = ui64Data
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(float fData)
    iTypeSize = len(float)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((float*)&m_pBuffer[m_iEndPointer]) = fData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(double dData)
    iTypeSize = len(double)

    if not CheckInBuffer(iTypeSize):
        return *self

    *((double*)&m_pBuffer[m_iEndPointer]) = dData
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator<<(char *pData)
    iTypeSize = strlen(pData)
    if iTypeSize == 0:
        return *self

    if not CheckInBuffer(iTypeSize):
        return *self

    memcpy(m_pBuffer[m_iEndPointer], pData, iTypeSize)
    m_iEndPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator << (const char *pData)
    iTypeSize = strlen(pData)
    if iTypeSize == 0:
        return *self

    if not CheckInBuffer(iTypeSize):
        return *self

    memcpy(m_pBuffer[m_iEndPointer], pData, iTypeSize)
    m_iEndPointer += iTypeSize

    return *self


CNtlSerializer& CNtlStorageTextSerializer.operator<<(str str)
    iTypeSize = str.size()
    if iTypeSize != 0:
        if not CheckInBuffer(iTypeSize):
            return *self

        memcpy(m_pBuffer[m_iEndPointer], str.c_str(), iTypeSize)
        m_iEndPointer += iTypeSize

    # 끝에 널문자를 넣어준다.
    # operator<<('\0');

    return *self


CNtlSerializer& CNtlStorageTextSerializer.operator >> (char& chData)
    iTypeSize = len(char)

    if not CheckOutBuffer(iTypeSize):
        return *self

    chData = *((char*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (unsigned char& byData)
    iTypeSize = len(unsigned char)

    if not CheckOutBuffer(iTypeSize):
        return *self

    byData = *((unsigned char*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self


CNtlSerializer& CNtlStorageTextSerializer.operator >> (short& shData)
    iTypeSize = len(short)

    if not CheckOutBuffer(iTypeSize):
        return *self

    shData = *((short*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (unsigned short& wData)
    iTypeSize = len(unsigned short)

    if not CheckOutBuffer(iTypeSize):
        return *self

    wData = *((unsigned short*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (int& iData)
    iTypeSize = len(int)

    if not CheckOutBuffer(iTypeSize):
        return *self

    iData = *((int*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (unsigned int& uiData)
    iTypeSize = len(unsigned int)

    if not CheckOutBuffer(iTypeSize):
        return *self

    uiData = *((unsigned int*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (long& lData)
    iTypeSize = len(long)

    if not CheckOutBuffer(iTypeSize):
        return *self

    lData = *((long*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator>>( unsigned long& ulData )
    iTypeSize = len(unsigned long)

    if not CheckOutBuffer(iTypeSize):
        return *self

    ulData = *((unsigned long*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (__int64& i64Data)
    iTypeSize = len(__int64)

    if not CheckOutBuffer(iTypeSize):
        return *self

    i64Data = *((__int64*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (unsigned __int64& ui64Data)
    iTypeSize = len(unsigned __int64)

    if not CheckOutBuffer(iTypeSize):
        return *self

    ui64Data = *((unsigned __int64*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (float& fData)
    iTypeSize = len(float)

    if not CheckOutBuffer(iTypeSize):
        return *self

    fData = *((float*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator >> (double& dData)
    iTypeSize = len(double)

    if not CheckOutBuffer(iTypeSize):
        return *self

    dData = *((double*)&m_pBuffer[m_iStartPointer])
    m_iStartPointer += iTypeSize

    return *self

CNtlSerializer& CNtlStorageTextSerializer.operator>>( str& str )
    str = (char*)&m_pBuffer[m_iStartPointer]
    m_iStartPointer += (str.size())

    return *self
