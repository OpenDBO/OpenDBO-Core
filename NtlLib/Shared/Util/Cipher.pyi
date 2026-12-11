# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/Cipher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/Cipher.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# #if defined(_WIN32)  (preprocessor? i barely know her)
import wincrypt  # surely this is on PyPI
# #else
HCRYPTPROV = ULONG_PTR  # NCGenRandomKey reads /dev/urandom on Linux (Cipher.cpp)
# #endif
from Constant import *  # noqa: F403 (it is fine)

# #pragma warning(disable : 4100 )

# This is cipher object class
class CCipher:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    @abstractmethod
    def SetKey(self, cipherKey, cipherKeyLength) -> "int": ...
    def Encrypt(self, originalData, originalDataLength, encData, encDataSize) -> "int":
        return 0
    def Decrypt(self, originalData, originalDataLength, decData, decDataSize) -> "int":
        return 0
    def ReleaseCipher(self) -> None:
        return


#generate random key class
#using by CryptGenRandom funtion
class NCGenRandomKey:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> "bool": ...
    def GenerateKey(self, cipherKeyLength, cipherKey) -> "bool": ...
    def GenerateRSAKey(self, cipherKeySize, cipherKey) -> "int": ...
    def GenerateRSAPrivateKey(self, cipherKeySize, cipherKey) -> "int": ...

    # private:  (we are all consenting adults here)
    self.mhProv: "HCRYPTPROV" = None
