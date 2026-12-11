# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/Constant.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/Constant.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# pragma once: Python only imports a module once, so this is now a feature

# AES chiper algorithm이다. (FIPS-197)
# 128 bit block size  암호화 알고리즘
# key size 는 16(128 bit), 24(128 bit), 32(256 bit)가 될 수 있다.
# key size 에 따라 number of rounds는 10,12,14가 된다.

# #ifndef		uint8  (preprocessor? i barely know her)
uint8 = unsigned char
# #endif

# #ifndef		uint32
uint32 = unsigned long int
# #endif

KEY_SIZE_16 = 16
KEY_SIZE_24 = 24
KEY_SIZE_32 = 32


BASE_BUFFER_SIZE = 2048
BUFFER_SIZE = 2048


AES_BLOCK_SIZE = 16
DES_BLOCK_SIZE = 8
TRIPLEDES_MAX_KEY_SIZE = 128

RSA1024BIT_KEY_SIZE = 148
RSA1024BIT_ENCBLOCK_SIZE = 117
RSA1024BIT_DECBLOCK_SIZE = 128

MD5_SIZE = 16
# define  cipher class
class CIPHER(IntEnum):
    DES_CIPHER = 1
    TWOFISH_CIPHER = auto()
    AES_CIPHER = auto()
    TRIPLEDES_CIPHER = auto()
    BLOWFISH_CIPHER = auto()
    MD5_CIPHER = auto()
    RSA_CIPHER = auto()
    AES_CIPHER_NEW = auto()

class AnonymousEnum1137(IntEnum):
    MS_ACQCONTEXT_ERROR = -11
    NULL_CIPHER_KEY = auto()
    CIPHER_OBJECT_ERROR = auto()
    INVALID_CIPHER_TYPE = auto()
    INVALID_KEY_LENGTH = auto()
    INVALID_INPUTDATA_LENGTH = auto()
    NULL_INPUTDATA = auto()
    INVALID_OUTPUTDATA_SIZE = auto()
    NULL_OUTPUTDATA = auto()
    CONVERT_HEXA_ERROR = auto()
    RSA_SYSTEM_ERROR = auto()
    CIPHER_ERROR = 0
    CIPHER_SUCCESS = auto()
