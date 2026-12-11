# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CryptRSA.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CryptRSA.cpp` (556 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from CryptRSA import *  # noqa: F403 (it is fine)


#/////////////////////////// by using crypt Platform SDK: Security
def __init__(self):
    mhProv = 0
    mhRSAKey = 0

def __del__(self):
    FreeHandle()

# Acquire a cryptographic provider context handle.
def SetCryptAPIHandle(self) -> "bool":
    errNum = 0
    if not CryptAcquireContext(mhProv,None,MS_ENHANCED_PROV,PROV_RSA_FULL,0):
        errNum = GetLastError()
        if errNum == NTE_BAD_KEYSET:
            if not CryptAcquireContext(mhProv,None,MS_ENHANCED_PROV,PROV_RSA_FULL,CRYPT_NEWKEYSET):
                errNum = GetLastError()
            else:
                errNum = 0

    if errNum:
        errMessage = [None] * 1024  # was WCHAR[1024]
        PrintError(errNum,1024,errMessage)
        return False
    return True

# display formats a message string
def PrintError(self, errNum, errMessageSize, errMessage) -> None:
    if (errNum > 0) and (errMessage):
        len = 0

        len = FormatMessageW(FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS , None, errNum, MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),errMessage,errMessageSize,0)
        errMessage[len] = '\0'

# Generate a session key.
def GetPublicKey(self, publicKeySize, publicKeys) -> "int":
    keyLen = 0
    errNum = 0

    if not mhProv:
        return 0

    if not mhRSAKey:
        if not CryptGenKey(mhProv,CALG_RSA_KEYX,RSA1024BIT_KEY|AT_KEYEXCHANGE,mhRSAKey):
            errNum =GetLastError()

    if mhRSAKey:
        keyLen = publicKeySize
        if not CryptExportKey(mhRSAKey,0,PUBLICKEYBLOB,0,publicKeys,keyLen):
            errNum = GetLastError()
            keyLen = 0
        else:
            publicKeys[keyLen] ='\0'

    if errNum > 0:
        errMessage = [None] * 1024  # was WCHAR[1024]
        PrintError(errNum,1024,errMessage)

    return keyLen

def FreeHandle(self) -> None:
    #destroy session key
    if mhRSAKey:
        CryptDestroyKey(mhRSAKey)
    # Release the provider handle.
    if mhProv:
        CryptReleaseContext(mhProv,0)

def GetPrivateKey(self, privateKeySize, privateKeys) -> "int":
    keyLen = 0
    errNum = 0

    if not mhProv:
        return keyLen

    if not mhRSAKey:
        if not CryptGenKey(mhProv,CALG_RSA_KEYX,RSA1024BIT_KEY|AT_KEYEXCHANGE,mhRSAKey):
            errNum =GetLastError()

    if mhRSAKey:
        keyLen = privateKeySize
        if not CryptExportKey(mhRSAKey,0,PRIVATEKEYBLOB,0,privateKeys,keyLen):
            errNum = GetLastError()
            keyLen = 0
        else:
            privateKeys[keyLen] ='\0'

    if errNum > 0:
        errMessage = [None] * 1024  # was WCHAR[1024]
        PrintError(errNum,1024,errMessage)

    return keyLen


# importing a key from a key BLOB
def SetPublicKey(self, keyLength, publicKeys) -> "bool":
    if not mhProv:
        return False

    if not CryptImportKey(mhProv,publicKeys,keyLength,0,0,mhRSAKey):
        errMessage = [None] * 1024  # was WCHAR[1024]
        PrintError(GetLastError(),1024,errMessage)
        return False

    return True

def Encrypt(self, originalData, dataLength, outputData) -> "int":
    resultLen = 0

    if (not mhProv) or (not mhRSAKey):
        return resultLen

    encBuf = [None] * 1024  # was char[1024]
    resultLen = dataLength
    memset(encBuf,0,len(encBuf))
    memcpy(encBuf,originalData,resultLen)

    if not CryptEncrypt(mhRSAKey,0,True,0,encBuf,resultLen,1024):
        resultLen = 0
        errMessage = [None] * 1024  # was WCHAR[1024]
        PrintError(GetLastError(),1024,errMessage)
    else:
        memcpy(outputData,encBuf,resultLen)

    return resultLen


def Decrypt(self, originalData, dataLength, outputData) -> "int":
    resultLen = 0

    if (not mhProv) or (not mhRSAKey):
        return resultLen

    decBuf = [None] * 1024  # was char[1024]
    resultLen = dataLength

    memset(decBuf,0,len(decBuf))
    memcpy(decBuf,originalData,resultLen)

    if not CryptDecrypt(mhRSAKey,0,True,0,decBuf,resultLen):
        resultLen = 0
        errMessage = [None] * 1024  # was WCHAR[1024]
        PrintError(GetLastError(),1024,errMessage)
    else:
        memcpy(outputData,decBuf,resultLen)

    return resultLen

#///////////////////////////////////////////////////////////////////////////////////////////////////////
# RSA algorithm (with windows cryptographic)
def __init__(self):
    mhProv = 0
    mhRSAKey = 0

def __del__(self):
    ReleaseCipher()

def ReleaseCipher(self) -> None:
    if mhRSAKey:
        CryptDestroyKey(mhRSAKey)
        mhRSAKey = 0
    if mhProv:
        CryptReleaseContext(mhProv,0)
        mhProv = 0

# display formats a message string
def PrintError(self, errNum, errMessageSize, errMessage) -> None:
    if (errNum > 0) and (errMessage):
        len = 0
        len = FormatMessageW(FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS , None, errNum, MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),errMessage,errMessageSize,0)
        errMessage[len] = '\0'

def SetKey(self, cipherKey, cipherKeyLength) -> "int":
    ret = MS_ACQCONTEXT_ERROR

    if not cipherKey:
        return NULL_CIPHER_KEY

    if cipherKeyLength > RSA1024BIT_KEY_SIZE +1:
        return INVALID_KEY_LENGTH

    errNum = 0

    if not CryptAcquireContext(mhProv,None,MS_ENHANCED_PROV,PROV_RSA_FULL,0 ):
        errNum = GetLastError()
        if errNum == NTE_BAD_KEYSET:
            if not CryptAcquireContext(mhProv,None,MS_ENHANCED_PROV,PROV_RSA_FULL,CRYPT_NEWKEYSET ):
                errNum = GetLastError()
            else:
                errNum = 0


    if not errNum:
        if not CryptImportKey(mhProv,cipherKey,cipherKeyLength,0,0,mhRSAKey):
            errNum =GetLastError()
        else:
            ret = CIPHER_SUCCESS

    if errNum:
        errMsg = [None] * BASE_BUFFER_SIZE  # was WCHAR[BASE_BUFFER_SIZE]
        PrintError(errNum,BASE_BUFFER_SIZE,errMsg)

    return ret

# this cipher algorithm  is 128 byte block cipher
# CryptEncrypt with an RSA key is the length of the key modulus minus eleven bytes.
#The eleven bytes is the chosen minimum for PKCS #1 padding. The ciphertext is returned in little-endian format.
def Encrypt(self, originalData, originalDataLength, encData, encDataSize) -> "int":
    encDataLen = CIPHER_ERROR

    if (not mhProv) or (not mhRSAKey):
        return RSA_SYSTEM_ERROR

    if not originalData:
        return NULL_INPUTDATA

    if not encData:
        return NULL_OUTPUTDATA

    if (encDataSize > (BUFFER_SIZE-1)) or (encDataSize <originalDataLength):
        return INVALID_OUTPUTDATA_SIZE

    if originalDataLength > (BUFFER_SIZE-1):
        return INVALID_INPUTDATA_LENGTH

    encryptLen = 0, encLoop =0, i=0
    buf = [None] * BASE_BUFFER_SIZE  # was char[BASE_BUFFER_SIZE]

    if originalDataLength > RSA1024BIT_ENCBLOCK_SIZE:
        encLoop = originalDataLength / RSA1024BIT_ENCBLOCK_SIZE

    if originalDataLength % RSA1024BIT_ENCBLOCK_SIZE:
        encLoop += 1

    errMsg = [None] * BASE_BUFFER_SIZE  # was WCHAR[BASE_BUFFER_SIZE]

    for i in range(0, encLoop):
        memset(buf,0,len(buf))

        if i == (encLoop -1):  #last block
            encDataLen = originalDataLength % RSA1024BIT_ENCBLOCK_SIZE
            memcpy(buf,originalData+i*RSA1024BIT_ENCBLOCK_SIZE, encDataLen)

            if not CryptEncrypt(mhRSAKey,0,True,0,buf,(DWORD*)&encDataLen,encDataSize):
                PrintError(GetLastError(),BASE_BUFFER_SIZE,errMsg)
                encDataLen = CIPHER_ERROR
                break
        else:
            encDataLen = RSA1024BIT_ENCBLOCK_SIZE
            memcpy(buf,originalData+i*RSA1024BIT_ENCBLOCK_SIZE, RSA1024BIT_ENCBLOCK_SIZE)

            if not CryptEncrypt(mhRSAKey,0,False,0,buf,(DWORD*)&encDataLen,encDataSize):
                PrintError(GetLastError(),BASE_BUFFER_SIZE,errMsg)
                encDataLen = CIPHER_ERROR
                break

        if encDataLen:
            memcpy(encData+encryptLen,buf,encDataLen)
            encryptLen += encDataLen

    return encryptLen

# decryption function
#128 bytes block
def Decrypt(self, originalData, originalDataLength, decData, decDataSize) -> "int":
    decDataLen = CIPHER_ERROR

    if (not mhProv) or (not mhRSAKey):
        return RSA_SYSTEM_ERROR

    if not originalData:
        return NULL_INPUTDATA

    if not decData:
        return NULL_OUTPUTDATA

    if (decDataSize > (BUFFER_SIZE-1)) or (decDataSize <originalDataLength):
        return INVALID_OUTPUTDATA_SIZE

    if originalDataLength > (BUFFER_SIZE-1):
        return INVALID_INPUTDATA_LENGTH

    i = 0, decLoop = 0,decryptLen = 0
    buf = [None] * BASE_BUFFER_SIZE  # was char[BASE_BUFFER_SIZE]
    errMsg = [None] * BASE_BUFFER_SIZE  # was WCHAR[BASE_BUFFER_SIZE]

    decLoop = originalDataLength / RSA1024BIT_DECBLOCK_SIZE

    for i in range(0, decLoop):
        memset(buf,0,len(buf))
        decDataLen = RSA1024BIT_DECBLOCK_SIZE
        memcpy(buf,originalData+i*RSA1024BIT_DECBLOCK_SIZE, RSA1024BIT_DECBLOCK_SIZE)

        if i == (decLoop -1):  #last block
            if not CryptDecrypt(mhRSAKey,0,True,0,buf,(DWORD*)&decDataLen):
                PrintError(GetLastError(),BASE_BUFFER_SIZE,errMsg)
                decDataLen = CIPHER_ERROR
                break
        else:
            if not CryptDecrypt(mhRSAKey,0,False,0,buf,(DWORD*)&decDataLen):
                PrintError(GetLastError(),BASE_BUFFER_SIZE,errMsg)
                decDataLen = CIPHER_ERROR
                break

        if decDataLen:
            memcpy(decData+decryptLen,buf,decDataLen)
            decryptLen += decDataLen


    return decryptLen


#////////////////////////////////////////////////////////////////////
# 3Des algorithm (with windows cryptographic)
def __init__(self):
    mhProv =0
    mhTripleDesKey = 0
def __del__(self):
    ReleaseCipher()

def ReleaseCipher(self) -> None:
    if mhTripleDesKey:
        CryptDestroyKey(mhTripleDesKey)
        mhTripleDesKey = 0

    if mhProv:
        CryptReleaseContext(mhProv,0)
        mhProv = 0
# Setting cipher Key
# [IN]		cipherKey		: 3des cipher key
#			cipherKeyLength	: cipherKey Length
def SetKey(self, cipherKey, cipherKeyLength) -> "int":
    ret = MS_ACQCONTEXT_ERROR

    if not cipherKey:
        return NULL_CIPHER_KEY

    if cipherKeyLength > TRIPLEDES_MAX_KEY_SIZE:
        return INVALID_KEY_LENGTH

    errNum = 0
    hHash: "HCRYPTHASH" = None

    if not CryptAcquireContext(mhProv,None,MS_ENHANCED_PROV, PROV_RSA_FULL,0):
        errNum = GetLastError()
        if errNum == NTE_BAD_KEYSET:
            if not CryptAcquireContext(mhProv,None,MS_ENHANCED_PROV,PROV_RSA_FULL,CRYPT_NEWKEYSET ):
                errNum = GetLastError()
            else:
                errNum = 0

    if not errNum:
        if CryptCreateHash(mhProv,CALG_MD5,0, 0,hHash):
            #Hash the password string.
            if CryptHashData(hHash,cipherKey,cipherKeyLength,0):
                if CryptDeriveKey(mhProv,CALG_3DES,hHash,0,mhTripleDesKey):
                    if CryptSetKeyParam(mhTripleDesKey,KP_IV,cipherKey,0):
                        ret = CIPHER_SUCCESS
                    else:
                        errNum = GetLastError()
                else:
                    errNum = GetLastError()
            else:
                errNum = GetLastError()

            CryptDestroyHash(hHash)
        else:
            errNum =GetLastError()

    if errNum:
        errMsg = [None] * BASE_BUFFER_SIZE  # was WCHAR[BASE_BUFFER_SIZE]
        PrintError(errNum,BASE_BUFFER_SIZE,errMsg)

    return ret

# display formats a message string
# [IN]		errNum			: error number
#			errMessageSize	: error message buffer size
# [OUT]	errMessage		: error message buffer
def PrintError(self, errNum, errMessageSize, errMessage) -> None:
    if (errNum > 0) and (errMessage):
        len = 0

        len = FormatMessageW(FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS , None, errNum, MAKELANGID(LANG_NEUTRAL, SUBLANG_DEFAULT),errMessage,errMessageSize,0)
        errMessage[len] = '\0'

# this cipher algorithm  is 64 bits(8bytes) block encryption routine
def Encrypt(self, originalData, originalDataLength, encData, encDataSize) -> "int":
    encDataLen = CIPHER_ERROR
    encBlockDataLen = 0

    if (not mhProv) or (not mhTripleDesKey):
        return encDataLen

    if not originalData:
        return NULL_INPUTDATA

    if not encData:
        return NULL_OUTPUTDATA

    encBlockDataLen = originalDataLength / DES_BLOCK_SIZE + DES_BLOCK_SIZE
    if (encDataSize > (BUFFER_SIZE-1)) or (encDataSize < encBlockDataLen ):
        return INVALID_OUTPUTDATA_SIZE

    if originalDataLength > (BUFFER_SIZE-1):
        return INVALID_INPUTDATA_LENGTH

    buf = [None] * BUFFER_SIZE  # was char[BUFFER_SIZE]

    memset(buf,0,len(buf))
    memcpy(buf,originalData, originalDataLength)

    encDataLen = originalDataLength

    if not CryptEncrypt(mhTripleDesKey,0,True,0,buf,(DWORD*)&encDataLen,encDataSize):
        errMsg = [None] * BASE_BUFFER_SIZE  # was WCHAR[BASE_BUFFER_SIZE]
        PrintError(GetLastError(),BASE_BUFFER_SIZE,errMsg)
        encDataLen = CIPHER_ERROR

    if encDataLen:
        memcpy(encData,buf,encDataLen)

    return encDataLen

def Decrypt(self, originalData, originalDataLength, decData, decDataSize) -> "int":
    decDataLen = CIPHER_ERROR

    if (not mhProv) or (not mhTripleDesKey):
        return decDataLen

    if not originalData:
        return NULL_INPUTDATA

    if not decData:
        return NULL_OUTPUTDATA

    if (decDataSize > (BUFFER_SIZE-1)) or (decDataSize < originalDataLength):
        return INVALID_OUTPUTDATA_SIZE
    if originalDataLength > (BUFFER_SIZE-1):
        return INVALID_INPUTDATA_LENGTH

    buf = [None] * BUFFER_SIZE  # was char[BUFFER_SIZE]


    memset(buf,0,len(buf))
    memcpy(buf,originalData, originalDataLength)
    decDataLen = originalDataLength
    if not CryptDecrypt(mhTripleDesKey,0,True,0,buf,(DWORD*)&decDataLen):
        errMsg = [None] * BASE_BUFFER_SIZE  # was WCHAR[BASE_BUFFER_SIZE]
        PrintError(GetLastError(),BASE_BUFFER_SIZE,errMsg)
        decDataLen = CIPHER_ERROR

    if decDataLen:
        memcpy(decData,buf,decDataLen)

    return decDataLen
