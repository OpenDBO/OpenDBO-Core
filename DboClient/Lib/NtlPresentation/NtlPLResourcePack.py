# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLResourcePack.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLResourcePack.cpp` (2121 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

import sys.types  # surely this is on PyPI
import sys.stat  # surely this is on PyPI
import io  # surely this is on PyPI
import fcntl  # surely this is on PyPI
import share  # surely this is on PyPI
import memory  # surely this is on PyPI
import vector  # surely this is on PyPI
import atomic  # surely this is on PyPI
import winternl  # surely this is on PyPI

# shared

from NtlPLResourcePack import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlPackImage import *  # noqa: F403 (it is fine)

from zstd.lib.zstd import *  # noqa: F403 (it is fine)



#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, iUnknownFirstByte):
    m_piUnknownFirstByte = int
    *m_piUnknownFirstByte = iUnknownFirstByte

def __del__(self):
    ClearHeader()

def ClearHeader(self) -> None:
    it: "HMapPackHeader.iterator" = None
    for it in range(m_hmapPackHeader.begin(), m_hmapPackHeader.end()):
        NTL_DELETE( (*it).second )

    m_hmapPackHeader.clear()

def RegistHeaderName(self, pFileName) -> None:
    m_strHeaderName = pFileName

def RegistDataName(self, pFileName) -> None:
    m_strDataName = pFileName


def FindHeader(self, str) -> "SFilePackHeaderElement":
    it = m_hmapPackHeader.find(str)
    if it == m_hmapPackHeader.end():
        return None

    return (*it).second

def FindHeader(self, pFileName) -> "SFilePackHeaderElement":
    it = m_hmapPackHeader.find(pFileName)
    if it == m_hmapPackHeader.end():
        return None

    return (*it).second

def AddHeader(self, byUnit, pFileName, uiSize, uiOffset, uiStoredSize, byCodec) -> None:
    if not FindHeader(pFileName):
        pHeader = NTL_NEW SFilePackHeaderElement
        memset(pHeader, 0, len(SFilePackHeaderElement))

        pHeader.byUnitKey = byUnit
        strcpy_s(pHeader.chName, NTL_FILEPACK_NAME_SIZE, pFileName)
        pHeader.uiSize = uiSize
        pHeader.uiOffset = uiOffset
        pHeader.uiStoredSize = uiStoredSize
        pHeader.byCodec = byCodec

        for i in range(0, NTL_FILEPACK_NAME_SIZE):
            pHeader.chName[i] = RwChar(tolower(char(pHeader.chName[i])))

        m_hmapPackHeader[pHeader.chName] = pHeader

def GetHeaders(self) -> "CNtlPLResourcePack.HMapPackHeader":
    return m_hmapPackHeader

def GetElementCount(self) -> "RwInt32":
    return m_hmapPackHeader.size()


def GetPackDataFileName(self, byUnit, strPackDataFileName) -> None:
    chBuffer = [None] * 10  # was RwChar[10]

    strPackDataFileName = m_strDataName
    sprintf_s(chBuffer, 10, "%d", byUnit)
    strPackDataFileName += chBuffer
    strPackDataFileName += ".pak"

def LoadPack(self, pFileName) -> "RwInt32":
    ClearHeader()

    s: "CNtlFileSerializer" = None

    bSuccess = s.LoadFile(pFileName, True, NTL_PACK_CRYPT_KEY)
    # #if defined(_WIN64)  (preprocessor? i barely know her)
    OutputDebugStringA("LoadPack file: ")
    OutputDebugStringA(pFileName)
    OutputDebugStringA(bSuccess ? " OK" : " FAILED")
    OutputDebugStringA("\n")
    # #endif
    if not bSuccess:
        return NTL_FILEPACK_ERROR

    # a v2 index starts with its magic value and entry size; a v1 index starts with the unit of its first entry
    bV2 = False
    if s.GetDataSize() >= RwInt32(len(RwUInt32) * 2):
        auiHead = [None] * 2  # was RwUInt32[2]
        memcpy(auiHead, s.GetData() + s.GetStartPointer(), len(auiHead))
        if auiHead[0] == NTL_PACK_INDEX_V2_MAGIC:
            if auiHead[1] != len(SFilePackHeaderElement):
                return NTL_FILEPACK_ERROR

            s.Out(auiHead, len(auiHead))
            bV2 = True

    if bV2:
        while s.CheckOutBuffer(len(SFilePackHeaderElement)):
            pHeader = NTL_NEW SFilePackHeaderElement
            s.Out(pHeader, len(SFilePackHeaderElement))
            pHeader.chName[NTL_FILEPACK_NAME_SIZE - 1] = 0
            m_hmapPackHeader[pHeader.chName] = pHeader
    else:
        while s.CheckOutBuffer(len(SFilePackHeaderElementV1)):
            sV1: "SFilePackHeaderElementV1" = None
            s.Out(sV1, len(SFilePackHeaderElementV1))

            pHeader = NTL_NEW SFilePackHeaderElement
            memset(pHeader, 0, len(SFilePackHeaderElement))
            pHeader.byUnitKey = sV1.byUnitKey
            memcpy(pHeader.chName, sV1.chName, NTL_FILEPACK_NAME_SIZE)
            pHeader.chName[NTL_FILEPACK_NAME_SIZE - 1] = 0
            pHeader.uiSize = sV1.uiSize
            pHeader.uiOffset = sV1.uiOffset
            pHeader.uiStoredSize = sV1.uiSize
            pHeader.byCodec = NTL_PACK_CODEC_STORED
            m_hmapPackHeader[pHeader.chName] = pHeader

    return NTL_FILEPACK_SUCCESS

def SavePack(self, pFileName) -> "RwInt32":
    if m_strHeaderName.size() == 0:
        return NTL_FILEPACK_ERROR

    szPath = [None] * 4096  # was char[4096]
    szName = [None] * 1024  # was char[1024]
    szExt = [None] * 128  # was char[128]
    strExt: "str" = None

    _splitpath_s( pFileName, 0, 0, szPath, 4096, szName, 1024, szExt, 128 )
    strExt = szExt

    if strExt == "zip":
        return NTL_FILEPACK_NOT_USEFILE

    dwFileAttribute = .GetFileAttributes(pFileName)
    if INVALID_FILE_ATTRIBUTES != dwFileAttribute:
        if dwFileAttribute & FILE_ATTRIBUTE_READONLY:
            return NTL_FILEPACK_FILEREADONLY

    CNtlFileSerializer s(1024*1024*5, 1024*1024*5)

    auiHead = [ NTL_PACK_INDEX_V2_MAGIC, len(SFilePackHeaderElement) ]
    s.In(auiHead, len(auiHead))

    it: "HMapPackHeader.iterator" = None
    for it in range(m_hmapPackHeader.begin(), m_hmapPackHeader.end()):
        s.In((*it).second, len(SFilePackHeaderElement))

    s.SaveFile(pFileName, True, NTL_PACK_CRYPT_KEY)

    return NTL_FILEPACK_SUCCESS

#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    CreateAllPack()

    m_uiFlags = 0
    m_bLooseObjectFirst = False
    m_iMemSize = 0
    m_pMemBuffer = None

    m_pCallMakePackNotify = None

def __del__(self):
    CloseVolumes()
    CloseTempFiles()
    DeleteAllPack()

    NTL_ARRAY_DELETE( m_pMemBuffer )

    NTL_DELETE(m_pCallMakePackNotify)

def GetInstance(self) -> "CNtlPLResoucePackManager":
    ResPackMgr: "CNtlPLResoucePackManager" = None
    return &ResPackMgr

def SetActiveTypeFlags(self, uiFlags) -> None:
    m_uiFlags = uiFlags

def CreateAllPack(self) -> None:
    nUnknown: "int" = None

    for i in range(0, MAX_NTL_PACK_TYPE):
        match i:
            case NTL_PACK_TYPE_TEXTURE:
                nUnknown = 3
                break
            case NTL_PACK_TYPE_OBJECT:
                nUnknown = 3
                break
            case NTL_PACK_TYPE_GUI:
                nUnknown = 3
                break
            case NTL_PACK_TYPE_FLASH:
                nUnknown = 5
                break
            case NTL_PACK_TYPE_SOUND:
                nUnknown = 5
                break
            case NTL_PACK_TYPE_LANGUAGE:
                nUnknown = 4
                break
            case NTL_PACK_TYPE_SCRIPT:
                nUnknown = 3
                break
            case NTL_PACK_TYPE_TABLE:
                nUnknown = 3
                break
            case NTL_PACK_TYPE_PROPERTY:
                nUnknown = 4
                break
            case NTL_PACK_TYPE_TERRAIN:
                nUnknown = 7
                break

        m_pResPack[i] = NTL_NEW CNtlPLResourcePack(nUnknown)

    pResPack: "CNtlPLResourcePack" = None

    # texture
    pResPack = m_pResPack[NTL_PACK_TYPE_TEXTURE]
    pResPack.RegistHeaderName(NTL_PACKNAME_TEXTURE_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_TEXTURE_DATA)

    # obejct
    pResPack = m_pResPack[NTL_PACK_TYPE_OBJECT]
    pResPack.RegistHeaderName(NTL_PACKNAME_OBJECT_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_OBJECT_DATA)

    # terrain
    pResPack = m_pResPack[NTL_PACK_TYPE_TERRAIN]
    pResPack.RegistHeaderName(NTL_PACKNAME_TERRAIN_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_TERRAIN_DATA)

    # terrain
    pResPack = m_pResPack[NTL_PACK_TYPE_GUI]
    pResPack.RegistHeaderName(NTL_PACKNAME_GUI_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_GUI_DATA)

    # flash
    pResPack = m_pResPack[NTL_PACK_TYPE_FLASH]
    pResPack.RegistHeaderName( NTL_PACKNAME_FLASH_HEADER )
    pResPack.RegistDataName(NTL_PACKNAME_FLASH_DATA)

    # sound
    pResPack = m_pResPack[NTL_PACK_TYPE_SOUND]
    pResPack.RegistHeaderName( NTL_PACKNAME_SOUND_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_SOUND_DATA)

    # language
    pResPack = m_pResPack[NTL_PACK_TYPE_LANGUAGE]
    pResPack.RegistHeaderName(NTL_PACKNAME_LANGUAGE_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_LANGUAGE_DATA)

    # script
    pResPack = m_pResPack[NTL_PACK_TYPE_SCRIPT]
    pResPack.RegistHeaderName(NTL_PACKNAME_SCRIPT_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_SCRIPT_DATA)

    # table
    pResPack = m_pResPack[NTL_PACK_TYPE_TABLE]
    pResPack.RegistHeaderName(NTL_PACKNAME_TABLE_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_TABLE_DATA)

    # Property
    pResPack = m_pResPack[NTL_PACK_TYPE_PROPERTY]
    pResPack.RegistHeaderName(NTL_PACKNAME_PROPERTY_HEADER)
    pResPack.RegistDataName(NTL_PACKNAME_PROPERTY_DATA)


def DeleteAllPack(self) -> None:
    for i in range(0, MAX_NTL_PACK_TYPE):
        NTL_DELETE( m_pResPack[i] )

# files that end up in the asset folders but are never loaded: explorer thumbnails and editor backups
def IsPackJunkFile(pFileName) -> "RwBool":
    if _stricmp(pFileName, "thumbs.db") == 0 or _stricmp(pFileName, "desktop.ini") == 0:
        return True

    pExt = strrchr(pFileName, '.')
    if pExt == None:
        return False

    return _stricmp(pExt, ".bak") == 0 or _stricmp(pExt, ".bak2") == 0 or _stricmp(pExt, ".old") == 0

def GetAllFiles(self, strOffsetFolder, listFiles) -> None:
    strCurPath = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    GetCurrentDirectory(NTL_MAX_DIR_PATH, strCurPath)

    str strFullFileName, strFileName, strCurrOffsetFolder

    strCurrOffsetFolder = strOffsetFolder

    FindFileData: "WIN32_FIND_DATA" = None
    hFile = FindFirstFile("*.*", FindFileData)
    if hFile == INVALID_HANDLE_VALUE:
        return

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strFullFileName = strCurPath
        strFullFileName += "\\"
        strFullFileName += FindFileData.cFileName

        if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            #  ���丮�̸�
            if FindFileData.cFileName[0] == '.':
                pass  # TODO(snake): port the rest of this
                #  Dot ���丮�� ��ŵ�Ѵ�.
            else:
                SetCurrentDirectory(strFullFileName.c_str())

                strOffsetFolder = strCurrOffsetFolder

                strOffsetFolder += "\\"
                strOffsetFolder += FindFileData.cFileName

                GetAllFiles(strOffsetFolder, listFiles)
        elif not IsPackJunkFile(FindFileData.cFileName):
            strFileName = strCurrOffsetFolder
            strFileName += "\\"
            strFileName += FindFileData.cFileName

            listFiles.push_back(strFileName.c_str())
    if not (FindNextFile(hFile, FindFileData)): break  # end of do-while

    FindClose(hFile)

    strOffsetFolder = strCurrOffsetFolder

# an entry is compressed with zstd at this level when that saves at least NTL_PACK_MIN_SAVING_PERCENT of it
constexpr int NTL_PACK_ZSTD_LEVEL = 12
constexpr RwUInt64 NTL_PACK_MIN_SAVING_PERCENT = 10

# files whose bytes are compressed already are stored as they are, and so is .bmp: RenderWare reads it
# from the volume itself, through the file system hooks of NtlPackImage
def IsPackCompressible(pFileName, pData, uiSize) -> "RwBool":
    static const RwChar *const s_aszStored[] = [ ".png", ".jpg", ".jpeg", ".ogg", ".mp3", ".zip", ".bmp" ]

    pExt = strrchr(pFileName, '.')
    if pExt == None:
        return True

    for pStoredExt in s_aszStored:
        if _stricmp(pExt, pStoredExt) == 0:
            return False

    # a .swf that starts with CWS or ZWS is compressed already
    if _stricmp(pExt, ".swf") == 0 and uiSize >= 3 and (pData[0] == 'C' or pData[0] == 'Z') and pData[1] == 'W' and pData[2] == 'S':
        return False

    return True

def PackHashBytes(pData, uiSize) -> "RwUInt64":
    uiHash = 14695981039346656037
    for i in range(0, uiSize):
        uiHash ^= RwUInt8(pData[i])
        uiHash *= 1099511628211

    return uiHash

def SavePackFile(self, pResPack, listFiles, pPackDataFileName) -> "RwInt32":
    if listFiles.size() == 0:
        return NTL_FILEPACK_ERROR

    # the volumes are about to be rewritten
    CloseVolumes()

    @dataclass  # was a struct
    class SStoredEntry:
        self.byUnit: "RwUInt8" = None
        self.uiOffset: "RwUInt32" = None
        self.uiSize: "RwUInt32" = None
        self.uiStoredSize: "RwUInt32" = None
        self.byCodec: "RwUInt8" = None

    iPackDataSerial = 0
    uiDataOffset = 0
    uiFileSize = 0
    uiTotalFileNum = RwUInt32(listFiles.size())
    uiProcFileNum = 0

    std.unordered_multimap<RwUInt64, SStoredEntry> mapStored  # by hash of the file: identical files are stored once
    list vecCompressed, vecCheck, vecCheckRaw

    fp = None
    strPackFileName: "str" = None

    GetVolumeName = [pPackDataFileName](RwInt32 iSerial) . str
        strName = NTL_PACK_FILE_PATH
        strName += pPackDataFileName
        strName += std.to_string(iSerial)
        strName += ".pak"
        return strName

    OpenVolume = [&](RwInt32 iSerial) . RwInt32
        strPackFileName = GetVolumeName(iSerial)

        dwAttribute = .GetFileAttributes(strPackFileName.c_str())
        if dwAttribute != INVALID_FILE_ATTRIBUTES and (dwAttribute & FILE_ATTRIBUTE_READONLY):
            return NTL_FILEPACK_FILEREADONLY

        # readable while it is written: identical files are checked against the bytes already in it
        fp = _fsopen(strPackFileName.c_str(), "wb", _SH_DENYWR)
        if fp == None:
            return NTL_FILEPACK_CREATEFAIL

        return NTL_FILEPACK_SUCCESS

    # whether an entry already written holds exactly these bytes
    IsSameEntry = [&](const SStoredEntry& sEntry, const RwChar *pData, RwUInt64 uiSize) . RwBool
        if sEntry.uiSize != uiSize:
            return False

        if sEntry.byUnit == iPackDataSerial and fp:
            fflush(fp)

        fpCheck = _fsopen(GetVolumeName(sEntry.byUnit).c_str(), "rb", _SH_DENYNO)
        if fpCheck == None:
            return False

        vecCheck.resize(sEntry.uiStoredSize)
        fseek(fpCheck, sEntry.uiOffset, SEEK_SET)
        uiRead = fread(vecCheck.data(), 1, sEntry.uiStoredSize, fpCheck)
        fclose(fpCheck)
        if uiRead != sEntry.uiStoredSize:
            return False

        pStored = vecCheck.data()
        if sEntry.byCodec == NTL_PACK_CODEC_ZSTD:
            vecCheckRaw.resize(sEntry.uiSize)
            uiDecoded = ZSTD_decompress(vecCheckRaw.data(), sEntry.uiSize, vecCheck.data(), sEntry.uiStoredSize)
            if ZSTD_isError(uiDecoded) or uiDecoded != sEntry.uiSize:
                return False

            pStored = vecCheckRaw.data()

        return memcmp(pStored, pData, size_t(uiSize)) == 0

    std.unique_ptr<ZSTD_CCtx, decltype(ZSTD_freeCCtx)> pCCtx(ZSTD_createCCtx(), ZSTD_freeCCtx)
    if not pCCtx:
        return NTL_FILEPACK_ERROR

    ZSTD_CCtx_setParameter(pCCtx.get(), ZSTD_c_compressionLevel, NTL_PACK_ZSTD_LEVEL)
    ZSTD_CCtx_setParameter(pCCtx.get(), ZSTD_c_checksumFlag, 1)

    iRes = OpenVolume(iPackDataSerial)
    if iRes != NTL_FILEPACK_SUCCESS:
        return iRes

    it: "list.iterator" = None
    for it in range(listFiles.begin(), listFiles.end()):
        pMem = DumpFile((*it).c_str(), uiFileSize)
        if pMem == None or uiFileSize == 0:
            continue

        uiHash = PackHashBytes(pMem, uiFileSize)

        # a file identical to one already written points at those bytes
        bShared = False
        range = mapStored.equal_range(uiHash)
        for itStored in range(range.first, range.second):
            sEntry = itStored.second
            if IsSameEntry(sEntry, pMem, uiFileSize):
                pResPack.AddHeader(sEntry.byUnit, (*it).c_str(), sEntry.uiSize, sEntry.uiOffset, sEntry.uiStoredSize, sEntry.byCodec)
                bShared = True
                break

        if not bShared:
            pStore = pMem
            uiStoredSize = RwUInt32(uiFileSize)
            byCodec = NTL_PACK_CODEC_STORED

            if IsPackCompressible((*it).c_str(), pMem, uiFileSize):
                vecCompressed.resize(ZSTD_compressBound(size_t(uiFileSize)))
                uiCompressed = ZSTD_compress2(pCCtx.get(), vecCompressed.data(), vecCompressed.size(), pMem, size_t(uiFileSize))
                if not ZSTD_isError(uiCompressed) and RwUInt64(uiCompressed) * 100 <= uiFileSize * (100 - NTL_PACK_MIN_SAVING_PERCENT):
                    pStore = vecCompressed.data()
                    uiStoredSize = RwUInt32(uiCompressed)
                    byCodec = NTL_PACK_CODEC_ZSTD

            # a volume holds up to NTL_MAX_FILEPACK_SIZE bytes; a bigger file gets one of its own
            if uiDataOffset > 0 and RwUInt64(uiDataOffset) + uiStoredSize > NTL_MAX_FILEPACK_SIZE:
                fclose(fp)
                fp = None

                uiDataOffset = 0
                iPackDataSerial += 1

                # the unit of an entry is one byte
                iRes = iPackDataSerial > 255 ? NTL_FILEPACK_ERROR : OpenVolume(iPackDataSerial)
                if iRes != NTL_FILEPACK_SUCCESS:
                    return iRes

            if fwrite(pStore, uiStoredSize, 1, fp) != 1:
                fclose(fp)
                return NTL_FILEPACK_ERROR

            sEntry = [ RwUInt8(iPackDataSerial), uiDataOffset, RwUInt32(uiFileSize), uiStoredSize, byCodec ]
            mapStored.insert(std.make_pair(uiHash, sEntry))

            pResPack.AddHeader(sEntry.byUnit, (*it).c_str(), sEntry.uiSize, sEntry.uiOffset, sEntry.uiStoredSize, sEntry.byCodec)

            uiDataOffset += uiStoredSize

        if m_pCallMakePackNotify:
            uiProcFileNum += 1
            uiPercent = RwUInt32((RwReal(uiProcFileNum) / RwReal(uiTotalFileNum)) * 100.0)
            m_pCallMakePackNotify.Call(uintptr_t((*it).c_str()), uiPercent)

    if fp:
        fclose(fp)
        fp = None

    # volumes past the last one written belong to an older pack and no index reaches them
    DeleteStaleVolumes(pPackDataFileName, iPackDataSerial)

    return NTL_FILEPACK_SUCCESS

def DeleteStaleVolumes(self, pPackDataFileName, iLastSerial) -> None:
    strPattern = NTL_PACK_FILE_PATH
    strPattern += pPackDataFileName
    strPattern += "*.pak"

    uiPrefixLen = strlen(pPackDataFileName)

    FindData: "WIN32_FIND_DATA" = None
    hFind = .FindFirstFile(strPattern.c_str(), FindData)
    if hFind == INVALID_HANDLE_VALUE:
        return

    listStale: "list" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FindData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            continue

        pName = FindData.cFileName
        if _strnicmp(pName, pPackDataFileName, uiPrefixLen) != 0:
            continue

        # "<name>N.pak" only: the index "<name>.pak" has no number
        pNumber = pName + uiPrefixLen
        pEnd = pNumber
        while *pEnd >= '0' and *pEnd <= '9':
            pEnd += 1

        if pEnd == pNumber or _stricmp(pEnd, ".pak") != 0:
            continue

        if atoi(pNumber) > iLastSerial:
            listStale.push_back(str(NTL_PACK_FILE_PATH) + pName)
    if not (.FindNextFile(hFind, FindData)): break  # end of do-while

    .FindClose(hFind)

    it: "list.iterator" = None
    for it in range(listStale.begin(), listStale.end()):
        .DeleteFile((*it).c_str())

def DumpFile(self, pFileName, uiSize) -> "RwChar":
    fp = None

    if fopen_s(fp, pFileName, "rb") != 0:
        uiSize = 0
        return None

    fseek(fp, 0, SEEK_END)

    uiSize = ftell(fp)

    fseek(fp, 0, SEEK_SET)

    CheckMemoryBuffer(uiSize)

    fread(m_pMemBuffer, uiSize, 1, fp)

    fclose(fp)

    return m_pMemBuffer


def SavePack(self, byPackType, listFolder, pPackHeaderFileName, pPackDataFileName) -> "RwInt32":
    pResPack = m_pResPack[byPackType]

    pResPack.ClearHeader()

    #----------------------------------------------------
    # 占쏙옙占쏙옙占쏙옙 directory占쏙옙 占쏙옙占쏙옙占싼댐옙.
    strCurPath = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, strCurPath)

    bRet: "RwBool" = None
    strFullFileName: "str" = None
    listFiles: "list" = None

    #----------------------------------------------------
    # texture

    strOffsetFolder: "str" = None

    it: "list.iterator" = None
    for it in range(listFolder.begin(), listFolder.end()):
        strOffsetFolder = (*it)

        strFullFileName = strCurPath
        strFullFileName += strOffsetFolder
        bRet = .SetCurrentDirectory(strFullFileName.c_str())
        if not bRet:
            SetCurrentDirectory(strCurPath)
            return NTL_FILEPACK_FILENOTFOUND

        GetAllFiles(strOffsetFolder, listFiles)

    SetCurrentDirectory(strCurPath)

    #----------------------------------------------------
    # save pack data

    iSaveRes = SavePackFile(pResPack, listFiles, pPackDataFileName)

    if iSaveRes != NTL_FILEPACK_SUCCESS:
        return iSaveRes

    #----------------------------------------------------
    # save pack header
    str: "str" = None
    str = NTL_PACK_FILE_PATH
    str += pPackHeaderFileName

    return pResPack.SavePack(str.c_str())

def SaveTexturePack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_TEXTURE)

    return SavePack(NTL_PACK_TYPE_TEXTURE, listFolder, NTL_PACKNAME_TEXTURE_HEADER, NTL_PACKNAME_TEXTURE_DATA)


def SaveObjectPack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_OBJECT01)
    listFolder.push_back(NTL_FOLDER_OBJECT02)
    listFolder.push_back(NTL_FOLDER_OBJECT03)
    listFolder.push_back(NTL_FOLDER_OBJECT04)
    listFolder.push_back(NTL_FOLDER_OBJECT05)

    return SavePack(NTL_PACK_TYPE_OBJECT, listFolder, NTL_PACKNAME_OBJECT_HEADER, NTL_PACKNAME_OBJECT_DATA)

def SaveTerrainPack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_TERRAIN)

    return SavePack(NTL_PACK_TYPE_TERRAIN, listFolder, NTL_PACKNAME_TERRAIN_HEADER, NTL_PACKNAME_TERRAIN_DATA)

def SaveGuiPack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_GUI)

    return SavePack(NTL_PACK_TYPE_GUI, listFolder, NTL_PACKNAME_GUI_HEADER, NTL_PACKNAME_GUI_DATA)

def SaveFlashPack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_FLASH)

    return SavePack(NTL_PACK_TYPE_FLASH, listFolder, NTL_PACKNAME_FLASH_HEADER, NTL_PACKNAME_FLASH_DATA)

def SaveSoundPack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_SOUND)

    return SavePack(NTL_PACK_TYPE_SOUND, listFolder, NTL_PACKNAME_SOUND_HEADER, NTL_PACKNAME_SOUND_DATA)

def SaveLanguagePack(self) -> "RwInt32":
    listFoler: "list" = None
    listFoler.push_back(NTL_FOLDER_LANGUAGE)

    return SavePack(NTL_PACK_TYPE_LANGUAGE, listFoler, NTL_PACKNAME_LANGUAGE_HEADER, NTL_PACKNAME_LANGUAGE_DATA)


def SaveScriptPack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_SCRIPT)

    return SavePack(NTL_PACK_TYPE_SCRIPT, listFolder, NTL_PACKNAME_SCRIPT_HEADER, NTL_PACKNAME_SCRIPT_DATA)

def SaveTablePack(self) -> "RwInt32":
    listFoler: "list" = None
    listFoler.push_back(NTL_FOLDER_TABLE)

    return SavePack(NTL_PACK_TYPE_TABLE, listFoler, NTL_PACKNAME_TABLE_HEADER, NTL_PACKNAME_TABLE_DATA)

def SavePropertyPack(self) -> "RwInt32":
    listFolder: "list" = None
    listFolder.push_back(NTL_FOLDER_PROPERTY)

    return SavePack(NTL_PACK_TYPE_PROPERTY, listFolder, NTL_PACKNAME_PROPERTY_HEADER, NTL_PACKNAME_PROPERTY_DATA)

def UnPackSaveBuffer(self, pFileName, pBuffer, pElement) -> None:
    # �б� ���뵵 ����� �ֵ��� �Ӽ��� ��ȯ�Ѵ�.
    .SetFileAttributes(pFileName, FILE_ATTRIBUTE_NORMAL)

    fp = None

    if fopen_s(fp, pFileName, "wb") != 0:
        return

    fwrite(pBuffer, pElement.uiSize, 1, fp)

    fclose(fp)

def UnPack(self, pFileName, byPackType, pElement, uiPercent) -> None:
    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    chBuffer = [None] * 1024  # was RwChar[1024]
    memset(chBuffer, 0, 1024)

    nLen = strlen(pFileName)
    OutputDebugString(pFileName)
    for i in range(0, nLen):
        if pFileName[i] == '\\' and i > 0 and pFileName[i-1] != '.':
            memcpy(chBuffer, pFileName, i)
            chBuffer[i+1] = 0

            hFile = .FindFirstFile(chBuffer, finddata)
            if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
                .CreateDirectory(chBuffer, None)
            if hFile != INVALID_HANDLE_VALUE:
                .FindClose(hFile)

    pBuffer = BYTE(ReadEntryAlloc(byPackType, pElement))
    if pBuffer:
        UnPackSaveBuffer(pFileName, RwChar(pBuffer), pElement)

        if m_pCallMakePackNotify:
            m_pCallMakePackNotify.Call(uintptr_t(pFileName), uiPercent)

    NTL_ARRAY_DELETE(pBuffer)

def LoadPackHeader(self) -> "RwInt32":
    if m_pCallMakePackNotify:
        m_pCallMakePackNotify.Call((uintptr_t)"Load Pack Header...", 0)

    DeleteAllPack()
    CreateAllPack()

    # the volumes are opened by absolute path, so later changes of the current folder do not matter
    CloseVolumes()
    m_strPackRoot.clear()
    GetPackRoot()

    LoadPack(NTL_PACK_TYPE_TEXTURE, NTL_PACKNAME_TEXTURE_HEADER)
    LoadPack(NTL_PACK_TYPE_OBJECT, NTL_PACKNAME_OBJECT_HEADER)
    LoadPack(NTL_PACK_TYPE_TERRAIN, NTL_PACKNAME_TERRAIN_HEADER)
    LoadPack(NTL_PACK_TYPE_GUI, NTL_PACKNAME_GUI_HEADER)
    LoadPack(NTL_PACK_TYPE_FLASH, NTL_PACKNAME_FLASH_HEADER)
    LoadPack(NTL_PACK_TYPE_SOUND, NTL_PACKNAME_SOUND_HEADER)
    LoadPack(NTL_PACK_TYPE_LANGUAGE, NTL_PACKNAME_LANGUAGE_HEADER)
    LoadPack(NTL_PACK_TYPE_SCRIPT, NTL_PACKNAME_SCRIPT_HEADER)
    LoadPack(NTL_PACK_TYPE_TABLE, NTL_PACKNAME_TABLE_HEADER)
    LoadPack(NTL_PACK_TYPE_PROPERTY, NTL_PACKNAME_PROPERTY_HEADER)

    return NTL_FILEPACK_SUCCESS

def LoadPack(self, byPackType, pPackHeaderFileName) -> "RwInt32":
    pResPack = m_pResPack[byPackType]

    if pResPack == None:
        return NTL_FILEPACK_ERROR

    str: "str" = None
    str = NTL_PACK_FILE_PATH
    str += pPackHeaderFileName

    return pResPack.LoadPack(str.c_str())


def SavePack(self, byPackType) -> "RwInt32":
    if m_pCallMakePackNotify:
        m_pCallMakePackNotify.Call((uintptr_t)"Pack file ready !!!", 0)

    match byPackType:
        case NTL_PACK_TYPE_TEXTURE:
            return SaveTexturePack()
        case NTL_PACK_TYPE_OBJECT:
            return SaveObjectPack()
        case NTL_PACK_TYPE_TERRAIN:
            return SaveTerrainPack()
        case NTL_PACK_TYPE_GUI:
            return SaveGuiPack()
        case NTL_PACK_TYPE_FLASH:
            return SaveFlashPack()
        case NTL_PACK_TYPE_SOUND:
            return SaveSoundPack()
        case NTL_PACK_TYPE_LANGUAGE:
            return SaveLanguagePack()
        case NTL_PACK_TYPE_SCRIPT:
            return SaveScriptPack()
        case NTL_PACK_TYPE_TABLE:
            return SaveTablePack()
        case NTL_PACK_TYPE_PROPERTY:
            return SavePropertyPack()

    return NTL_FILEPACK_ERROR


def UnPack(self) -> "RwInt32":
    if m_pCallMakePackNotify:
        m_pCallMakePackNotify.Call((uintptr_t)"Pack file loading !!!", 0)

    LoadPackHeader()

    iCurrNum = 0
    iTotNum = 0

    str: "str" = None

    pElement: "SFilePackHeaderElement" = None

    for i in range(0, MAX_NTL_PACK_TYPE):
        if m_pResPack[i]:
            iTotNum += m_pResPack[i].GetElementCount()

    for i in range(0, MAX_NTL_PACK_TYPE):
        if m_pResPack[i]:
            it: "CNtlPLResourcePack.HMapPackHeader.iterator" = None
            mapPackHeader = m_pResPack[i].GetHeaders()

            for it in range(mapPackHeader.begin(), mapPackHeader.end()):
                str = (*it).first
                pElement = (*it).second

                uiPercent = ((iCurrNum/iTotNum) * 100.0)
                UnPack(str.c_str(), RwUInt8(i), pElement, uiPercent)

                iCurrNum += 1

    return NTL_FILEPACK_SUCCESS

def UnPack(self, ePackType) -> "RwInt32":
    if m_pCallMakePackNotify:
        m_pCallMakePackNotify.Call((uintptr_t)"Pack file loading !!!", 0)

    iCurrNum = 0
    iTotNum = 0

    str: "str" = None

    pElement: "SFilePackHeaderElement" = None

    if m_pResPack[ePackType]:
        iTotNum += m_pResPack[ePackType].GetElementCount()

    if m_pResPack[ePackType]:
        it: "CNtlPLResourcePack.HMapPackHeader.iterator" = None
        mapPackHeader = m_pResPack[ePackType].GetHeaders()

        for it in range(mapPackHeader.begin(), mapPackHeader.end()):
            str = (*it).first
            pElement = (*it).second

            uiPercent = ((iCurrNum/iTotNum) * 100.0)
            UnPack(str.c_str(), RwUInt8(ePackType), pElement, uiPercent)

            iCurrNum += 1

    return NTL_FILEPACK_SUCCESS

def FindResourcePack(self, byPackType) -> "CNtlPLResourcePack":
    return m_pResPack[byPackType]

def FindHeaderElement(self, byPackType, pFileName) -> "SFilePackHeaderElement":
    if m_pResPack[byPackType]:
        return m_pResPack[byPackType].FindHeader(pFileName)

    return None

#////////////////////////////////////////////////////////////////////////
# reading entries

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # one decompression context per thread: the loading thread reads entries too
    @dataclass  # was a struct
    class SZstdThreadContext:
        self.pDCtx = None
        def __del__(self):
            ifZSTD_freeDCtx(pDCtx)

    thread_local SZstdThreadContext t_ZstdContext

    def s_uiTempFileSerial() -> "std.atomic<RwUInt32>": ...

    constexpr size_t NTL_PACK_TEMP_FILE_POOL = 16

    using PFN_NtQueryObject = NTSTATUS (HANDLE, OBJECT_INFORMATION_CLASS, PVOID, ULONG, PULONG)

    def GetNtQueryObject() -> "PFN_NtQueryObject":
        s_pfnQuery = PFN_NtQueryObject(.GetProcAddress(.GetModuleHandleA("ntdll.dll"), "NtQueryObject"))
        return s_pfnQuery

    # the handles open on a file object; a pooled temporary file is free again when only the pool's own handle is left
    def GetFileHandleCount(hFile) -> "RwInt32":
        pfnQuery = GetNtQueryObject()
        if pfnQuery == None:
            return -1

        sInfo: "PUBLIC_OBJECT_BASIC_INFORMATION" = None
        ulLen = 0
        if pfnQuery(hFile, ObjectBasicInformation, sInfo, len(sInfo), ulLen) != 0:
            return -1

        return RwInt32(sInfo.HandleCount)

    # stays in the file cache and is deleted when its last handle is closed
    def CreateTempFile() -> "HANDLE":
        chTempDir = [None] * MAX_PATH  # was RwChar[MAX_PATH]
        dwLen = .GetTempPathA(MAX_PATH, chTempDir)
        if dwLen == 0 or dwLen >= MAX_PATH:
            return INVALID_HANDLE_VALUE

        chTempFile = [None] * MAX_PATH  # was RwChar[MAX_PATH]
        sprintf_s(chTempFile, MAX_PATH, "%sdbo_pack_%lu_%u.tmp", chTempDir, .GetCurrentProcessId(), RwUInt32(s_uiTempFileSerial += 1))

        return .CreateFileA(chTempFile, GENERIC_READ | GENERIC_WRITE, 0, None, CREATE_ALWAYS, FILE_ATTRIBUTE_TEMPORARY | FILE_FLAG_DELETE_ON_CLOSE, None)

    # makes the file hold exactly these bytes, positioned at the first one
    def WriteTempFile(hFile, pData, uiSize) -> "RwBool":
        sOverlapped = []

        dwWritten = 0
        if not .WriteFile(hFile, pData, uiSize, dwWritten, sOverlapped) or dwWritten != uiSize:
            return False

        sEndOfFile = []
        sEndOfFile.EndOfFile.QuadPart = uiSize
        if not .SetFileInformationByHandle(hFile, FileEndOfFileInfo, sEndOfFile, len(sEndOfFile)):
            return False

        liZero = []
        return .SetFilePointerEx(hFile, liZero, None, FILE_BEGIN)

def LendTempFile(self, pData, uiSize) -> None:
    # a pooled file is lent as a duplicate handle, which the FILE* owns; the file is free again once that is closed
    if GetNtQueryObject():
        std.lock_guard<std.mutex> lock(m_mutexTempFile)

        hPooled = INVALID_HANDLE_VALUE
        for hTempFile in m_vecTempFile:
            if GetFileHandleCount(hTempFile) == 1:
                hPooled = hTempFile
                break

        if hPooled == INVALID_HANDLE_VALUE and m_vecTempFile.size() < NTL_PACK_TEMP_FILE_POOL:
            hPooled = CreateTempFile()
            if hPooled != INVALID_HANDLE_VALUE:
                m_vecTempFile.push_back(hPooled)

        hLent = INVALID_HANDLE_VALUE
        if hPooled != INVALID_HANDLE_VALUE and WriteTempFile(hPooled, pData, uiSize) and .DuplicateHandle(.GetCurrentProcess(), hPooled, .GetCurrentProcess(), hLent, 0, False, DUPLICATE_SAME_ACCESS):
            return hLent

    # every pooled file is lent: a file of its own
    hFile = CreateTempFile()
    if hFile == INVALID_HANDLE_VALUE:
        return INVALID_HANDLE_VALUE

    if not WriteTempFile(hFile, pData, uiSize):
        .CloseHandle(hFile)
        return INVALID_HANDLE_VALUE

    return hFile

def CloseTempFiles(self) -> None:
    # a file still lent stays open through the FILE*'s handle and is deleted when that is closed
    std.lock_guard<std.mutex> lock(m_mutexTempFile)

    for hTempFile in m_vecTempFile:
        .CloseHandle(hTempFile)

    m_vecTempFile.clear()

def GetPackRoot(self) -> "str":
    if m_strPackRoot.empty():
        chPath = [None] * MAX_PATH  # was RwChar[MAX_PATH]
        dwLen = .GetFullPathName(NTL_PACK_FILE_PATH, MAX_PATH, chPath, None)
        if dwLen > 0 and dwLen < MAX_PATH:
            m_strPackRoot = chPath
        else:
            m_strPackRoot = NTL_PACK_FILE_PATH

    return m_strPackRoot

def GetVolumePath(self, byPackType, byUnit, strPath) -> None:
    strPackFileName: "str" = None
    m_pResPack[byPackType].GetPackDataFileName(byUnit, strPackFileName)

    strPath = GetPackRoot()
    strPath += strPackFileName

def FillPackFileData(self, byPackType, pElement, sPackFileData) -> None:
    GetVolumePath(byPackType, pElement.byUnitKey, sPackFileData.strPackFileName)

    sPackFileData.uiOffset = pElement.uiOffset
    sPackFileData.uiSize = pElement.uiSize
    sPackFileData.uiStoredSize = pElement.uiStoredSize
    sPackFileData.byCodec = pElement.byCodec

def ReadStored(self, strPath, uiOffset, pBuffer, uiSize) -> "RwBool":
    # a volume stays open for the next read; a loose file (the model tool edits them) is opened each time
    strRoot = GetPackRoot()
    bVolume = strPath.compare(0, strRoot.size(), strRoot) == 0

    hFile = INVALID_HANDLE_VALUE
    if bVolume:
        std.lock_guard<std.mutex> lock(m_mutexVolume)

        dict.iterator it = m_mapVolume.find(strPath)
        if it != m_mapVolume.end():
            hFile = (*it).second
        else:
            hFile = .CreateFile(strPath.c_str(), GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, None, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, None)
            if hFile == INVALID_HANDLE_VALUE:
                return False

            m_mapVolume[strPath] = hFile
    else:
        hFile = .CreateFile(strPath.c_str(), GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE, None, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, None)
        if hFile == INVALID_HANDLE_VALUE:
            return False

    # a positional read: there is no shared file position for the threads to race on
    bSuccess = True
    pDst = RwUInt8(pBuffer)
    uiPos = uiOffset
    uiLeft = uiSize
    while uiLeft > 0:
        sOverlapped = []
        sOverlapped.Offset = DWORD(uiPos & 0xFFFFFFFF)
        sOverlapped.OffsetHigh = DWORD(uiPos >> 32)

        dwRead = 0
        if not .ReadFile(hFile, pDst, uiLeft, dwRead, sOverlapped) or dwRead == 0:
            bSuccess = False
            break

        pDst += dwRead
        uiPos += dwRead
        uiLeft -= dwRead

    if not bVolume:
        .CloseHandle(hFile)

    return bSuccess

def ReadEntry(self, sPackFileData, pBuffer) -> "RwBool":
    if sPackFileData.byCodec == NTL_PACK_CODEC_STORED:
        return ReadStored(sPackFileData.strPackFileName, sPackFileData.uiOffset, pBuffer, sPackFileData.uiSize)

    if sPackFileData.byCodec != NTL_PACK_CODEC_ZSTD or sPackFileData.uiStoredSize == 0:
        return False

    list vecStored(sPackFileData.uiStoredSize)
    if not ReadStored(sPackFileData.strPackFileName, sPackFileData.uiOffset, vecStored.data(), sPackFileData.uiStoredSize):
        return False

    if t_ZstdContext.pDCtx == None:
        t_ZstdContext.pDCtx = ZSTD_createDCtx()

    if t_ZstdContext.pDCtx == None:
        return False

    uiDecoded = ZSTD_decompressDCtx(t_ZstdContext.pDCtx, pBuffer, sPackFileData.uiSize, vecStored.data(), sPackFileData.uiStoredSize)
    if ZSTD_isError(uiDecoded) or uiDecoded != sPackFileData.uiSize:
        DBO_WARNING_MESSAGE("pack entry does not decode: " << sPackFileData.strPackFileName << " offset " << sPackFileData.uiOffset)
        return False

    return True

def OpenEntryFile(self, sPackFileData) -> "FILE":
    if sPackFileData.byCodec == NTL_PACK_CODEC_STORED:
        fp = None
        if fopen_s(fp, sPackFileData.strPackFileName.c_str(), "rb") != 0:
            return None

        fseek(fp, sPackFileData.uiOffset, SEEK_SET)
        return fp

    if sPackFileData.uiSize == 0:
        return None

    list vecData(sPackFileData.uiSize)
    if not ReadEntry(sPackFileData, vecData.data()):
        return None

    # the readers seek and read through a FILE*, so they get a temporary file of the decoded bytes
    hFile = LendTempFile(vecData.data(), sPackFileData.uiSize)
    if hFile == INVALID_HANDLE_VALUE:
        return None

    iFd = _open_osfhandle(intptr_t(hFile), _O_RDONLY | _O_BINARY)
    if iFd == -1:
        .CloseHandle(hFile)
        return None

    fp = _fdopen(iFd, "rb")
    if fp == None:
        _close(iFd)
        return None

    setvbuf(fp, None, _IOFBF, 64 * 1024)
    return fp

def CloseVolumes(self) -> None:
    std.lock_guard<std.mutex> lock(m_mutexVolume)

    dict.iterator it
    for it in range(m_mapVolume.begin(), m_mapVolume.end()):
        .CloseHandle((*it).second)

    m_mapVolume.clear()

def ReadEntryAlloc(self, byPackType, pElement) -> None:
    if pElement.uiSize == 0:
        return None

    sPackFileData: "SPackResFileData" = None
    FillPackFileData(byPackType, pElement, sPackFileData)

    pData = NTL_NEW BYTE[pElement.uiSize]
    if not ReadEntry(sPackFileData, pData):
        NTL_ARRAY_DELETE(pData)
        return None

    return pData

def FilterPathBuffer(self, pPath, pFileName) -> None:
    iOffset = 0
    iLen = 0

    # 확장자 filter 만들기.
    iLen = strlen(pFileName)
    for i in range(0, iLen):
        m_chFileBuffer[iOffset] = tolower(pFileName[i])

        if m_chFileBuffer[iOffset] == '/':
            m_chFileBuffer[iOffset] = '\\'

        if m_chFileBuffer[iOffset] == '\\' and iOffset > 0:
            if m_chFileBuffer[iOffset-1] != '\\':
                iOffset += 1
        else:
            iOffset += 1

    m_chFileBuffer[iOffset] = 0

    if pPath == None:
        return

    # path를 소문자로 만들기.
    m_iCurrPathNum = 0
    iOffset = 0
    iLen = strlen(pPath)
    for i in range(0, iLen):
        if pPath[i] == ';':
            m_chPathBuffer[m_iCurrPathNum][iOffset] = 0
            iOffset = 0
            m_iCurrPathNum += 1

        m_chPathBuffer[m_iCurrPathNum][iOffset] = tolower(pPath[i])
        if m_chPathBuffer[m_iCurrPathNum][iOffset] == '/':
            m_chPathBuffer[m_iCurrPathNum][iOffset] = '\\'

        if m_chPathBuffer[m_iCurrPathNum][iOffset] == '\\':
            if iOffset > 0:
                if m_chPathBuffer[m_iCurrPathNum][iOffset-1] != '\\':
                    iOffset += 1
        else:
            iOffset += 1

    m_chPathBuffer[m_iCurrPathNum][iOffset] = 0


def CheckMemoryBuffer(self, iSize) -> None:
    if iSize > m_iMemSize:
        m_iMemSize = iSize

        NTL_ARRAY_DELETE( m_pMemBuffer )

        m_pMemBuffer = NTL_NEW RwChar [m_iMemSize]


def LoadTexture(self, pPath, pFileName, pMaskName) -> "RwTexture":
    if m_uiFlags == 0:
        return None

    FilterPathBuffer(pPath, pFileName)

    # find header.

    PACK_TEXUTRE_EXT_PNG = 0
    PACK_TEXUTRE_EXT_BMP = 1
    PACK_TEXUTRE_EXT_DDS = 2

    static RwChar chExt[3][5] = [".png", ".bmp", ".dds" ]

    pElement = None
    pResPack = m_pResPack[NTL_PACK_TYPE_TEXTURE]
    byExtType = 0

    for j in range(0, m_iCurrPathNum + 1):
        pPathRoot = rwstrstr(m_chPathBuffer[j], "texture")
        if pPathRoot == None:
            DBO_WARNING_MESSAGE("1 Load texture: " << pFileName << " path " << pPath)
            return None

        m_iBufferSize = 0
        byExtType = 0

        m_chFullBuffer[m_iBufferSize += 1] = '.'
        m_chFullBuffer[m_iBufferSize += 1] = '\\'

        strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
        m_iBufferSize += strlen(pPathRoot)

        strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, m_chFileBuffer)
        m_iBufferSize += strlen(m_chFileBuffer)

        extender = rwstrrchr(m_chFileBuffer, '.')
        if extender != None:
            m_chFullBuffer[m_iBufferSize] = 0

            for i in range(0, 3):
                if _stricmp(extender, chExt[i]) == 0:
                    byExtType = i
                    break

            pElement = pResPack.FindHeader(m_chFullBuffer)
            if pElement:
                raise GotoError('ResourcPackTextureLoad_Exit')  # python does not do goto. we are sorry.
        else:
            iTempOffset = m_iBufferSize

            for i in range(0, 3):
                m_iBufferSize = iTempOffset
                strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, chExt[i])
                m_iBufferSize += strlen(chExt[i])
                m_chFullBuffer[m_iBufferSize] = 0

                pElement = pResPack.FindHeader(m_chFullBuffer)
                if pElement:
                    byExtType = i
                    raise GotoError('ResourcPackTextureLoad_Exit')  # python does not do goto. we are sorry.

    ResourcPackTextureLoad_Exit:
        pass  # TODO(snake): port the rest of this

    if pElement == None:
        DBO_WARNING_MESSAGE("2 Load texture: " << pFileName << " path " << pPath)
        return None

    sPackFileData: "SPackResFileData" = None
    FillPackFileData(NTL_PACK_TYPE_TEXTURE, pElement, sPackFileData)

    sPackImage: "SNtlPackImage" = None
    sPackImage.pName = pFileName
    sPackImage.pMaskName = pMaskName
    sPackImage.strPackFileName = sPackFileData.strPackFileName
    sPackImage.uiPackOffset = sPackFileData.uiOffset
    sPackImage.uiPackSize = sPackFileData.uiSize

    # dds and png are decoded from memory; RenderWare reads a bmp from the volume itself, so the packer stores those as they are
    pPackData = None
    if byExtType != PACK_TEXUTRE_EXT_BMP:
        pPackData = RwUInt8(RwMalloc(sPackFileData.uiSize, rwMEMHINTDUR_GLOBAL))
        if pPackData == None or not ReadEntry(sPackFileData, pPackData):
            if pPackData:
                RwFree(pPackData)

            DBO_WARNING_MESSAGE("fail read texture: " << pFileName << " path " << pPath)
            return None

        sPackImage.pPackData = pPackData
    elif sPackFileData.byCodec != NTL_PACK_CODEC_STORED:
        DBO_WARNING_MESSAGE("compressed bmp in the texture pack: " << pFileName)
        return None

    pTexture = None
    if byExtType == PACK_TEXUTRE_EXT_DDS:
        pTexture = Ntl_D3D9DDSTextureRead(sPackImage)
    elif byExtType == PACK_TEXUTRE_EXT_PNG:
        pTexture = Ntl_PNGTextureRead(sPackImage)
    elif byExtType == PACK_TEXUTRE_EXT_BMP:
        pTexture = Ntl_BMPTextureRead(sPackImage)

    if pPackData:
        RwFree(pPackData)

    if not pTexture:
        DBO_WARNING_MESSAGE("fail Load texture: " << pFileName << " path " << pPath << " byExtType: " << byExtType)

    return pTexture

def LoadObject(self, pFileName, sPackFileData) -> "RwBool":
    if m_uiFlags == 0:
        return False

    # a loose file is handed out like a pack entry (whole file, offset 0): callers read it with fopen, not the RW file system
    if m_bLooseObjectFirst:
        struct _stat64 st
        if _stat64(pFileName, st) == 0 and (st.st_mode & _S_IFREG):
            sPackFileData.strPackFileName = pFileName
            sPackFileData.uiOffset = 0
            sPackFileData.uiSize = st.st_size
            sPackFileData.uiStoredSize = sPackFileData.uiSize
            sPackFileData.byCodec = NTL_PACK_CODEC_STORED
            return True

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    szPath = [None] * 4096  # was char[4096]
    szName = [None] * 1024  # was char[1024]
    strPath: "str" = None

    _splitpath_s( m_chFileBuffer, 0, 0, szPath, 4096, szName, 1024, 0, 0 )
    strPath = szPath

    if strPath.find( "character" ) != str.npos:
        pPathRoot = rwstrstr(m_chFileBuffer, "character")
    if strPath.find( "item" ) != str.npos:
        pPathRoot = rwstrstr(m_chFileBuffer, "item")
    if strPath.find( "object" ) != str.npos:
        pPathRoot = rwstrstr(m_chFileBuffer, "object")
    if strPath.find( "effect" ) != str.npos:
        pPathRoot = rwstrstr(m_chFileBuffer, "effect")
    if strPath.find( "world" ) != str.npos:
        pPathRoot = rwstrstr(m_chFileBuffer, "world")

    # a file outside the packed folders (the meshes of the world editor, tool/saber) is never in a pack
    if pPathRoot == None:
        return False

    m_iBufferSize = 0
    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    extender = rwstrrchr(m_chFileBuffer, '.')
    if extender == None:
        return False

    pResPack = m_pResPack[NTL_PACK_TYPE_OBJECT]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return False

    FillPackFileData(NTL_PACK_TYPE_OBJECT, pElement, sPackFileData)

    return True

def LoadTerrain(self, pFileName, sPackFileData) -> "RwBool":
    if m_uiFlags == 0:
        return False

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "world")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_TERRAIN]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return False

    FillPackFileData(NTL_PACK_TYPE_TERRAIN, pElement, sPackFileData)

    return True

def LoadGui(self, pFileName, pData, uiSize) -> None:
    *pData = None
    *uiSize = 0

    if m_uiFlags == 0:
        return

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "gui")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_GUI]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return

    *pData = ReadEntryAlloc(NTL_PACK_TYPE_GUI, pElement)
    if *pData:
        *uiSize = pElement.uiSize

    return

def LoadFlash(self, pFileName, pData, iSize) -> None:
    *pData = None
    *iSize = 0

    if m_uiFlags == 0:
        return

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "flash")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_FLASH]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return

    # Flash Size占쏙옙 int占쏙옙 占쏙옙占쏙옙.
    if pElement.uiSize >= 0x80000000:
        return

    *pData = ReadEntryAlloc(NTL_PACK_TYPE_FLASH, pElement)
    if *pData:
        *iSize = RwInt32(pElement.uiSize)

    return

def LoadSound(self, pFileName, pData, iSize) -> None:
    *pData = None
    *iSize = 0

    if m_uiFlags == 0:
        return

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "sound")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_SOUND]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return

    *pData = ReadEntryAlloc(NTL_PACK_TYPE_SOUND, pElement)
    if *pData:
        *iSize = RwInt32(pElement.uiSize)

    return


def LoadLanguage(self, pFileName, pData, iSize) -> None:
    *pData = None
    *iSize = 0

    if m_uiFlags == 0:
        return

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "language")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_LANGUAGE]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return

    *pData = ReadEntryAlloc(NTL_PACK_TYPE_LANGUAGE, pElement)
    if *pData:
        *iSize = RwInt32(pElement.uiSize)

    return

def LoadScript(self, pFileName, pData, iSize) -> None:
    *pData = None
    *iSize = 0

    if m_uiFlags == 0:
        return

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "script")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_SCRIPT]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    # #if defined(_WIN64)
    OutputDebugStringA("LoadScript lookup: ")
    OutputDebugStringA(m_chFullBuffer)
    OutputDebugStringA("\nPack keys:\n")
    headers = pResPack.GetHeaders()
    for h in headers:
        OutputDebugStringA(h.first.c_str())
        OutputDebugStringA("\n")
    OutputDebugStringA("---\n")
    # #endif
    if pElement == None:
        return

    *pData = ReadEntryAlloc(NTL_PACK_TYPE_SCRIPT, pElement)
    if *pData:
        *iSize = RwInt32(pElement.uiSize)

    return

def LoadProperty(self, pFileName, pData, iSize) -> None:
    *pData = None
    *iSize = 0

    if m_uiFlags == 0:
        return

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "property")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_PROPERTY]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return

    *pData = ReadEntryAlloc(NTL_PACK_TYPE_PROPERTY, pElement)
    if *pData:
        *iSize = RwInt32(pElement.uiSize)

def LoadTable(self, pFileName, pData, iSize) -> None:
    *pData = None
    *iSize = 0

    if m_uiFlags == 0:
        return

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "data")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_TABLE]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return

    *pData = ReadEntryAlloc(NTL_PACK_TYPE_TABLE, pElement)
    if *pData:
        *iSize = RwInt32(pElement.uiSize)

def IsExistSoundFile(self, pFileName) -> "bool":
    if m_uiFlags == 0:
        return False

    FilterPathBuffer(None, pFileName)

    pElement = None
    pPathRoot = None

    m_iBufferSize = 0

    pPathRoot = rwstrstr(m_chFileBuffer, "sound")

    m_chFullBuffer[m_iBufferSize += 1] = '.'
    m_chFullBuffer[m_iBufferSize += 1] = '\\'

    strcpy_s(m_chFullBuffer[m_iBufferSize], NTL_FILEPACK_BUFFER_SIZE - m_iBufferSize, pPathRoot)
    m_iBufferSize += strlen(pPathRoot)
    m_chFullBuffer[m_iBufferSize] = 0

    pResPack = m_pResPack[NTL_PACK_TYPE_SOUND]
    pElement = pResPack.FindHeader(m_chFullBuffer)
    if pElement == None:
        return False

    strVolume: "str" = None
    GetVolumePath(NTL_PACK_TYPE_SOUND, pElement.byUnitKey, strVolume)

    return .GetFileAttributes(strVolume.c_str()) != INVALID_FILE_ATTRIBUTES



def ResourcPackTextureLoad(pPath, pFileName, pMaskName) -> "RwTexture":
    return GetNtlResourcePackManager().LoadTexture(pPath, pFileName, pMaskName)

def GuiPackLoad(pFileName, pData, uiSize) -> None:
    GetNtlResourcePackManager().LoadGui(pFileName, pData, uiSize)

def FlashPackLoad(pFileName, pData, iSize) -> None:
    GetNtlResourcePackManager().LoadFlash( pFileName, pData, iSize )

def SoundPackLoad(pFileName, pData, iSize) -> None:
    GetNtlResourcePackManager().LoadSound( pFileName, pData, iSize )

def LanguagePackLoad(pFileName, pData, iSize) -> None:
    GetNtlResourcePackManager().LoadLanguage( pFileName, pData, iSize )

def ScriptPackLoad(pFileName, pData, iSize) -> None:
    GetNtlResourcePackManager().LoadScript( pFileName, pData, iSize )

def IsExistSoundFile(pFileName) -> "bool":
    return GetNtlResourcePackManager().IsExistSoundFile(pFileName)

#////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Call(self, pfilename, pSeralize, pszCryptPassword) -> "bool":
    if pszCryptPassword:
        pBuffer = None
        iBufferSize = 0

        GetNtlResourcePackManager().LoadTable( pfilename, (void**)&pBuffer, iBufferSize )
        if None == pBuffer or 0 == iBufferSize:
            NTL_ARRAY_DELETE( pBuffer )

            return False

        if not pSeralize.LoadFile( pBuffer, iBufferSize, True, pszCryptPassword ):
            NTL_ARRAY_DELETE( pBuffer )

            return False

        NTL_ARRAY_DELETE( pBuffer )
    else:
        pBuffer = None
        iBufferSize = 0


        GetNtlResourcePackManager().LoadTable( pfilename, (void**)&pBuffer, iBufferSize )
        if None == pBuffer or 0 == iBufferSize:
            NTL_ARRAY_DELETE( pBuffer )

            return False

        pSeralize.In( pBuffer, iBufferSize )

        NTL_ARRAY_DELETE( pBuffer )

    return True
