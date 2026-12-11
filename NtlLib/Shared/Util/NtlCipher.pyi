# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlCipher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlCipher.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NCCOIN_CIPHER_LIB_H  (preprocessor? i barely know her)
_NCCOIN_CIPHER_LIB_H = True

from Cipher import *  # noqa: F403 (it is fine)

class CNtlCipher:

    def __init__(self): ...
    def __del__(self): ...

    def SetKey(self, cipher, cipherKey, cipherKeyLength) -> "int": ...
    def GetCipherType(self) -> "char":
        return mCipherType

    def Encrypt(self, originalData, originalDataLength, encData, encDataSize) -> "int": ...
    def Decrypt(self, originalData, originalDataLength, decData, decDataSize) -> "int": ...

    def GetCipher(self) -> "CCipher":
        return mCipherPtr
    # private:  (we are all consenting adults here)
    self.mCipherType: "char" = None
    self.mCipherPtr: "CCipher" = None


# #endif /*_NCCOIN_CIPHER_LIB_H*/
