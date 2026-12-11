# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlCipher.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/NtlCipher.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CDes import *  # noqa: F403 (it is fine)
from TwofishCipher import *  # noqa: F403 (it is fine)
from AESCipher import *  # noqa: F403 (it is fine)
# #if defined(_WIN32)  (preprocessor? i barely know her)
from CryptRSA import *  # noqa: F403 (it is fine)
# #endif
from Blowfish import *  # noqa: F403 (it is fine)
from md5 import *  # noqa: F403 (it is fine)
from TripleDes import *  # noqa: F403 (it is fine)
from NtlCipher import *  # noqa: F403 (it is fine)

import wchar  # surely this is on PyPI

def __init__(self):
    mCipherPtr = None


def __del__(self):
    if mCipherPtr:
        mCipherPtr.ReleaseCipher()
        del mCipherPtr
        mCipherPtr = None

# choose cipher algorithme , intialize cipher key
# [IN]		cipher			:cipher algorithme
#			cipherKey		:algorithem key
#			cipherKeyLength	: cipherKey length
# [ret]	boolean
def SetKey(self, cipher, cipherKey, cipherKeyLength) -> "int":

    if (cipher < DES_CIPHER ) or (cipher > AES_CIPHER_NEW):
        return INVALID_CIPHER_TYPE

    if mCipherPtr != None:
        return CIPHER_OBJECT_ERROR

    if (cipher != MD5_CIPHER) and (not cipherKey):
        return CIPHER_OBJECT_ERROR

    if cipher == DES_CIPHER:
        if (cipherKeyLength < 0) or (cipherKeyLength > 40):
            return INVALID_KEY_LENGTH
    elif cipher == BLOWFISH_CIPHER:
        if (cipherKeyLength < KEY_SIZE_16) or (cipherKeyLength > 56):
            return INVALID_KEY_LENGTH
        elif (cipherKeyLength % 4 ) != 0:
            return INVALID_KEY_LENGTH
    elif (cipher == TWOFISH_CIPHER) or (cipher == AES_CIPHER):
        if (cipherKeyLength != KEY_SIZE_16) and (cipherKeyLength != KEY_SIZE_24) and (cipherKeyLength !=KEY_SIZE_32):
            return INVALID_KEY_LENGTH
    elif cipher == TRIPLEDES_CIPHER:
        if (cipherKeyLength < KEY_SIZE_16) or (cipherKeyLength > KEY_SIZE_24):
            return INVALID_KEY_LENGTH

    mCipherType = cipher
    match mCipherType:
        case DES_CIPHER:
            mCipherPtr = CDes
        break
        case TWOFISH_CIPHER:
            mCipherPtr = CTwofishCipher
        break
        case AES_CIPHER:
            mCipherPtr = CAESCipher
        break
        case TRIPLEDES_CIPHER:
            #mCipherPtr = new CCryptTripleDes;
            mCipherPtr = CTripleDes
        break
        case BLOWFISH_CIPHER:
            mCipherPtr = CBlowfish
        break
        # #if defined(_WIN32)
        case RSA_CIPHER:
            mCipherPtr = CCryptRSA
        break
        # #endif
        case AES_CIPHER_NEW:
            mCipherPtr = CAESCipher
        break
        case _:
            break

    ret: "int" = None
    if not mCipherPtr:
        return CIPHER_OBJECT_ERROR
    else:
        pass  # TODO(snake): port the rest of this
        #BY WONWOO FOR TEST 2005-07-29
        # FILE *fp = _wfopen(L"c:\\test.txt",L"a+");
        # if (fp) {
        # fwprintf(fp,L"new\r\n");
        # fclose(fp);
        # }
    if cipher == MD5_CIPHER:
        ret = CIPHER_SUCCESS
    else:
        ret = mCipherPtr.SetKey(cipherKey,cipherKeyLength)

    return ret

# encrypt data
# [IN]		originalData			: original data before encrypt.
#			originalDataLength		: originalData length
#			encDataSize				: encData size
# [out]	encData					: encrypt Data
# [ret]	Encrypt Data Length
def Encrypt(self, originalData, originalDataLength, encData, encDataSize) -> "int":
    retLength = 0

    if not mCipherPtr:
        return CIPHER_OBJECT_ERROR

    if not encData:
        return NULL_OUTPUTDATA

    if not originalData:
        return NULL_INPUTDATA


    if originalDataLength < 1:
        return INVALID_INPUTDATA_LENGTH

    if encDataSize < 1:
        return INVALID_OUTPUTDATA_SIZE

    retLength = mCipherPtr.Encrypt(originalData, originalDataLength, encData, encDataSize)

    return retLength

# decrypt data
# [IN]		originalData			: encrypt data
#			originalDataLength		: originalData length
#			decDataSize				: decData size
# [out]	decData					: decrypt Data
# [ret]	Decrypt Data Length
def Decrypt(self, originalData, originalDataLength, decData, decDataSize) -> "int":
    retLength = 0

    if not mCipherPtr:
        return CIPHER_OBJECT_ERROR

    if not decData:
        return NULL_OUTPUTDATA

    if not originalData:
        return NULL_INPUTDATA

    if originalDataLength < 1 or not originalData:
        return INVALID_INPUTDATA_LENGTH

    if (decDataSize < 1) or not decData:
        return INVALID_OUTPUTDATA_SIZE

    if mCipherType != MD5_CIPHER:
        retLength = mCipherPtr.Decrypt(originalData,originalDataLength ,decData, decDataSize)
    return retLength
