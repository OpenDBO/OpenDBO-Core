# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlFileSerializer.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/NtlFileSerializer.cpp` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlFileSerializer import *  # noqa: F403 (it is fine)
from NtlStringHandler import *  # noqa: F403 (it is fine)
from NtlCipher import *  # noqa: F403 (it is fine)
import atlbase  # surely this is on PyPI

def __init__(self):
    def CNtlSerializer():
        pass  # TODO(snake): port the rest of this

def __init__(self, iBufferSize, iGlowSize):
    def CNtlSerializer(iBufferSize, iGlowSize):
        pass  # TODO(snake): port the rest of this

def __init__(self, pszFullPath):
    def CNtlSerializer():
        LoadFile(pszFullPath)

def __init__(self, pwszFullPath):
    def CNtlSerializer():
        LoadFile(pwszFullPath)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SaveFile(self, pszFullPathFileName, bCrypt=False */, szCryptPassword=None */) -> "bool":
    if not pszFullPathFileName:
        return False

    dwFileAttribute = .GetFileAttributes(pszFullPathFileName)
    if INVALID_FILE_ATTRIBUTES != dwFileAttribute:
        if dwFileAttribute & FILE_ATTRIBUTE_READONLY:
            dwFileAttribute &= ~FILE_ATTRIBUTE_READONLY

            .SetFileAttributes(pszFullPathFileName, dwFileAttribute)

    pFile = None

    if 0 != fopen_s(pFile, pszFullPathFileName, "wb"):
        return False

    if bCrypt:
        nBufSize = GetDataSize() + 256
        buf = char[nBufSize]
        ZeroMemory(buf, nBufSize)

        cipher: "CNtlCipher" = None
        nSetKey = cipher.SetKey(DES_CIPHER, szCryptPassword, strlen(szCryptPassword))
        nEncSize = cipher.Encrypt(m_pBuffer, GetDataSize(), buf, nBufSize)

        if nEncSize <= 0:
            del buf
            fclose(pFile)
            return False

        fwrite(buf, nEncSize, 1, pFile)
        del buf
    else:
        fwrite(GetData(), GetDataSize(), 1, pFile)

    fclose(pFile)

    return True

def SaveFile(self, pwszFullPathFileName, bCrypt=False */, szCryptPassword=None */) -> "bool":
    USES_CONVERSION

    return SaveFile(W2A(pwszFullPathFileName), bCrypt, W2A(szCryptPassword))

def LoadFile(self, pszFullPathFileName, bCrypt=False */, szCryptPassword=None */) -> "bool":
    if not pszFullPathFileName:
        return False

    pFile = None

    if 0 != fopen_s(pFile, pszFullPathFileName, "rb"):
        return False

    fseek(pFile, 0, SEEK_END)
    lSize = ftell(pFile)
    fseek(pFile, 0, SEEK_SET)

    if 0 == lSize:
        fclose(pFile)
        return False

    Refresh()
    CheckInBuffer(lSize)

    if bCrypt:
        buf = char[lSize]
        ZeroMemory(buf, lSize)

        fread(buf, lSize, 1, pFile)

        cipher: "CNtlCipher" = None
        cipher.SetKey(DES_CIPHER, szCryptPassword, strlen(szCryptPassword))
        nDecSize = cipher.Decrypt(buf, lSize, m_pBuffer, lSize)
        if nDecSize <= 0:
            del buf
            fclose(pFile)
            return False

        IncrementEndPointer(nDecSize)
        del buf
    else:
        fread((GetData()), lSize, 1, pFile)
        IncrementEndPointer(lSize)

    fclose(pFile)

    return True

def LoadFile(self, pszBuffer, nSize, bCrypt=False*/, szCryptPassword=None*/) -> "bool":
    if None == pszBuffer:
        return False

    if nSize == 0:
        return False

    Refresh()
    CheckInBuffer( nSize )

    if bCrypt:
        cipher: "CNtlCipher" = None
        cipher.SetKey(DES_CIPHER, szCryptPassword, strlen(szCryptPassword) )

        nDecSize = cipher.Decrypt( pszBuffer, nSize, m_pBuffer, nSize )

        if nDecSize <= 0:
            return False

        IncrementEndPointer( nDecSize )
    else:
        memcpy( (GetData()), pszBuffer, nSize )

        IncrementEndPointer( nSize )

    return True

def LoadFile(self, pwszFullPathFileName, bCrypt=False */, szCryptPassword=None */) -> "bool":
    USES_CONVERSION

    return LoadFile(W2A(pwszFullPathFileName), bCrypt, W2A(szCryptPassword))
