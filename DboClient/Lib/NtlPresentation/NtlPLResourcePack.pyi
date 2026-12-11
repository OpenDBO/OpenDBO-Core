# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLResourcePack.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLResourcePack.h` (403 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : NtlPLResourcePack.h
* Author : HyungSuk, Jang
* Copyright : (주)NTL
* Date : 2007. 3. 20
* Abstract : Presentation layer resource pack class
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
* Adjust :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/
# #ifndef __NTL_PLRESOURCE_PACK_H__  (preprocessor? i barely know her)
__NTL_PLRESOURCE_PACK_H__ = True

import unordered_map  # surely this is on PyPI
import mutex  # surely this is on PyPI
import vector  # surely this is on PyPI
from NtlCallbackWidget import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlFileSerializer import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

NTL_PACK_CRYPT_KEY = "FFCF4403F048FFC683C30883FB1072E1SDFDF4D"

NTL_FILEPACK_NAME_SIZE = 128
NTL_FILEPACK_BUFFER_SIZE = 1024
NTL_MAX_FILEPACK_SIZE = 100000000 // 100mb

#------------------------------------------------------------------------------
# pack result

NTL_FILEPACK_SUCCESS = 0
NTL_FILEPACK_FILENOTFOUND = -1 // file을 찾을 수 없다.
NTL_FILEPACK_FILEREADONLY = -2 // file read only
NTL_FILEPACK_CREATEFAIL = -3 // file 생성 실패
NTL_FILEPACK_NOT_USEFILE = -4 // file 생성 실패
NTL_FILEPACK_ERROR = -5 // error


#------------------------------------------------------------------------------
# pack type

class EFilePackType(IntEnum):
    NTL_PACK_TYPE_TEXTURE = auto()
    NTL_PACK_TYPE_OBJECT = auto()
    NTL_PACK_TYPE_GUI = auto()
    NTL_PACK_TYPE_FLASH = auto()
    NTL_PACK_TYPE_SOUND = auto()
    NTL_PACK_TYPE_LANGUAGE = auto()
    NTL_PACK_TYPE_SCRIPT = auto()
    NTL_PACK_TYPE_TABLE = auto()
    NTL_PACK_TYPE_PROPERTY = auto()
    NTL_PACK_TYPE_TERRAIN = auto()
    MAX_NTL_PACK_TYPE = auto()

class ELocalizeFilePackType(IntEnum):
    NTL_LOCALIZE_PACK_TYPE_TEXTURE = auto()
    NTL_LOCALIZE_PACK_TYPE_GUI = auto()
    NTL_LOCALIZE_PACK_TYPE_FLASH = auto()
    NTL_LOCALIZE_PACK_TYPE_SCRIPT = auto()
    NTL_LOCALIZE_PACK_TYPE_TABLE = auto()
    MAX_LOCALIZE_NTL_PACK_TYPE = auto()

class EFilePackTypeFlag(IntEnum):
    NTL_PACK_TYPE_FLAG_TEXTURE = (1<<NTL_PACK_TYPE_TEXTURE)
    NTL_PACK_TYPE_FLAG_OBJECT = (1<<NTL_PACK_TYPE_OBJECT)
    NTL_PACK_TYPE_FLAG_GUI = (1<<NTL_PACK_TYPE_GUI)
    NTL_PACK_TYPE_FLAG_FLASH = (1<<NTL_PACK_TYPE_FLASH)
    NTL_PACK_TYPE_FLAG_SOUND = (1<<NTL_PACK_TYPE_SOUND)
    NTL_PACK_TYPE_FLAG_LANGUAGE = (1<<NTL_PACK_TYPE_LANGUAGE)
    NTL_PACK_TYPE_FLAG_SCRIPT = (1<<NTL_PACK_TYPE_SCRIPT)
    NTL_PACK_TYPE_FLAG_TABLE = (1<<NTL_PACK_TYPE_TABLE)
    NTL_PACK_TYPE_FLAG_PROPERTY = (1<<NTL_PACK_TYPE_PROPERTY)
    NTL_PACK_TYPE_FLAG_TERRAIN = (1<<NTL_PACK_TYPE_TERRAIN)


#------------------------------------------------------------------------------
# pack type file define

NTL_PACK_FILE_PATH = ".\\pack\\"

NTL_PACKNAME_TEXTURE_HEADER = "tex.pak"
NTL_PACKNAME_OBJECT_HEADER = "obj.pak"
NTL_PACKNAME_TERRAIN_HEADER = "ter.pak"
NTL_PACKNAME_GUI_HEADER = "gui.pak"
NTL_PACKNAME_FLASH_HEADER = "flash.pak"
NTL_PACKNAME_SOUND_HEADER = "sound.pak"
NTL_PACKNAME_LANGUAGE_HEADER = "lang.pak"
NTL_PACKNAME_SCRIPT_HEADER = "scr.pak"
NTL_PACKNAME_TABLE_HEADER = "tbl.pak"
NTL_PACKNAME_PROPERTY_HEADER = "prop.pak"

NTL_PACKNAME_TEXTURE_DATA = "tex"
NTL_PACKNAME_OBJECT_DATA = "obj"
NTL_PACKNAME_TERRAIN_DATA = "ter"
NTL_PACKNAME_GUI_DATA = "gui"
NTL_PACKNAME_FLASH_DATA = "flash"
NTL_PACKNAME_SOUND_DATA = "sound"
NTL_PACKNAME_LANGUAGE_DATA = "lang"
NTL_PACKNAME_SCRIPT_DATA = "scr"
NTL_PACKNAME_TABLE_DATA = "tbl"
NTL_PACKNAME_PROPERTY_DATA = "prop"

#------------------------------------------------------------------------------
# pack directory type

NTL_FOLDER_TEXTURE = ".\\texture"

NTL_FOLDER_OBJECT01 = ".\\character"
NTL_FOLDER_OBJECT02 = ".\\Item"
NTL_FOLDER_OBJECT03 = ".\\object"
NTL_FOLDER_OBJECT04 = ".\\effect"
NTL_FOLDER_OBJECT05 = ".\\world\\Mesh"

NTL_FOLDER_TERRAIN = ".\\world"
NTL_FOLDER_GUI = ".\\gui"
NTL_FOLDER_FLASH = ".\\flash"
NTL_FOLDER_SOUND = ".\\sound"
NTL_FOLDER_LANGUAGE = ".\\language"
NTL_FOLDER_TS = ".\\ts"
NTL_FOLDER_SCRIPT = ".\\script"
NTL_FOLDER_TABLE = ".\\data"
NTL_FOLDER_PROPERTY = ".\\property"


#------------------------------------------------------------------------------
# how an entry is stored in its volume

constexpr RwUInt8 NTL_PACK_CODEC_STORED = 0  # the bytes of the file as they are
constexpr RwUInt8 NTL_PACK_CODEC_ZSTD = 1  # one zstd frame

# a v2 index starts with this value and the size of one entry; a v1 index starts with its first entry
constexpr RwUInt32 NTL_PACK_INDEX_V2_MAGIC = 0x324B504E  # "NPK2"

# an entry of a v1 index, as the original packs store it
@dataclass  # was a struct
class SFilePackHeaderElementV1:
    self.byUnitKey: "RwUInt8" = None
    self.chName = [None] * NTL_FILEPACK_NAME_SIZE  # was RwChar[NTL_FILEPACK_NAME_SIZE]
    self.uiSize: "RwUInt32" = None
    self.uiOffset: "RwUInt32" = None

# an entry of the index in memory, and of a v2 index on disk
@dataclass  # was a struct
class SFilePackHeaderElement:
    self.byUnitKey: "RwUInt8" = None
    self.chName = [None] * NTL_FILEPACK_NAME_SIZE  # was RwChar[NTL_FILEPACK_NAME_SIZE]
    self.uiSize: "RwUInt32" = None  #/< size of the file
    self.uiOffset: "RwUInt32" = None  #/< offset of the stored bytes in the volume
    self.uiStoredSize: "RwUInt32" = None  #/< bytes in the volume: uiSize when stored, fewer when compressed
    self.byCodec: "RwUInt8" = None  #/< NTL_PACK_CODEC_*

# both are read and written as raw bytes, so their layout is the file format
static_assert(len(SFilePackHeaderElementV1) == 140, "v1 pack index entries are 140 bytes")
static_assert(len(SFilePackHeaderElement) == 148, "v2 pack index entries are 148 bytes")

#------------------------------------------------------------------------------

# where a file is: read it with CNtlPLResoucePackManager::ReadEntry or OpenEntryFile, which also decode it
@dataclass  # was a struct
class SPackResFileData:
    self.strPackFileName: "str" = None  #/< volume, or the loose file
    self.uiOffset = 0
    self.uiSize = 0  #/< size of the file
    self.uiStoredSize = 0
    self.byCodec = NTL_PACK_CODEC_STORED

#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlPLResourcePack:
    # public:  (we are all consenting adults here)

    HMapPackHeader = dict

    # protected:  (we are all consenting adults here)

    self.m_strHeaderName: "str" = None
    self.m_strDataName: "str" = None
    self.m_hmapPackHeader: "HMapPackHeader" = None
    self.m_piUnknownFirstByte: "int" = None

    # public:  (we are all consenting adults here)

    def __init__(self, iUnknownFirstByte): ...
    def __del__(self): ...

    def ClearHeader(self) -> None: ...
    def RegistHeaderName(self, pFileName) -> None: ...
    def RegistUnitFileName(self, byUnit, pFileName) -> None: ...
    def RegistDataName(self, pFileName) -> None: ...

    def FindHeader(self, str) -> "SFilePackHeaderElement": ...
    def FindHeader(self, pFileName) -> "SFilePackHeaderElement": ...

    def AddHeader(self, byUnit, pFileName, uiSize, uiOffset, uiStoredSize, byCodec) -> None: ...
    def GetHeaders(self) -> "HMapPackHeader": ...

    def GetElementCount(self) -> "RwInt32": ...

    def GetPackDataFileName(self, byUnit, strPackDataFileName) -> None: ...

    def LoadPack(self, pFileName) -> "RwInt32": ...
    def SavePack(self, pFileName) -> "RwInt32": ...


#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlPLResoucePackManager:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sPACK_DATA_INFO:
        self.pBuffer: "BYTE" = None
        self.nBuffSize: "RwInt32" = None

    mapdef_PackDataInfoList = dict

    # private:  (we are all consenting adults here)

    self.m_uiFlags: "RwUInt32" = None
    self.m_bLooseObjectFirst: "RwBool" = None  #/< an object file on disk is loaded before the packed one (tools)

    # pack을 풀기 위한 참조 함수.
    self.m_iBufferSize: "RwInt32" = None
    self.m_iCurrPathNum: "RwInt32" = None
    RwChar m_chPathBuffer[20][1024]
    self.m_chFullBuffer = [None] * NTL_FILEPACK_BUFFER_SIZE  # was RwChar[NTL_FILEPACK_BUFFER_SIZE]
    self.m_chFileBuffer = [None] * NTL_FILEPACK_BUFFER_SIZE  # was RwChar[NTL_FILEPACK_BUFFER_SIZE]

    self.m_iMemSize: "RwInt32" = None
    self.m_pMemBuffer: "RwChar" = None

    self.m_pResPack = [None] * MAX_NTL_PACK_TYPE  # was CNtlPLResourcePack[MAX_NTL_PACK_TYPE]

    self.m_pCallMakePackNotify: "CNtlCallbackParam2" = None

    # volumes kept open for reading, by path; positional reads, so the loading thread can share them
    self.m_strPackRoot: "str" = None  #/< absolute path of NTL_PACK_FILE_PATH, set when the indexes are loaded
    dict m_mapVolume
    self.m_mutexVolume: "std.mutex" = None

    # temporary files for the decoded entries opened as a FILE*, reused because creating and deleting a file costs
    # several times more than decoding the entry. One is lent to one FILE* at a time
    list m_vecTempFile
    self.m_mutexTempFile: "std.mutex" = None

    # private:  (we are all consenting adults here)

    def GetPackRoot(self) -> "str": ...
    def GetVolumePath(self, byPackType, byUnit, strPath) -> None: ...
    def FillPackFileData(self, byPackType, pElement, sPackFileData) -> None: ...
    def ReadEntryAlloc(self, byPackType, pElement) -> None: ...
    def ReadStored(self, strPath, uiOffset, pBuffer, uiSize) -> "RwBool": ...
    def DeleteStaleVolumes(self, pPackDataFileName, iLastSerial) -> None: ...
    def LendTempFile(self, pData, uiSize) -> None: ...
    def CloseTempFiles(self) -> None: ...

    def CreateAllPack(self) -> None: ...
    def DeleteAllPack(self) -> None: ...

    def GetAllFiles(self, strOffsetFolder, listFiles) -> None: ...
    def SavePackFile(self, pResPack, listFiles, pPackDataFileName) -> "RwInt32": ...
    def DumpFile(self, pFileName, uiSize) -> "RwChar": ...

    def FilterPathBuffer(self, pPath, pFileName) -> None: ...
    def CheckMemoryBuffer(self, iSize) -> None: ...

    def LoadPack(self, byPackType, pPackHeaderFileName) -> "RwInt32": ...
    def SavePack(self, byPackType, listFolder, pPackHeaderFileName, pPackDataFileName) -> "RwInt32": ...

    def SaveTexturePack(self) -> "RwInt32": ...
    def SaveObjectPack(self) -> "RwInt32": ...
    def SaveTerrainPack(self) -> "RwInt32": ...
    def SaveGuiPack(self) -> "RwInt32": ...
    def SaveFlashPack(self) -> "RwInt32": ...
    def SaveSoundPack(self) -> "RwInt32": ...
    def SaveLanguagePack(self) -> "RwInt32": ...
    def SaveScriptPack(self) -> "RwInt32": ...
    def SaveTablePack(self) -> "RwInt32": ...
    def SavePropertyPack(self) -> "RwInt32": ...

    def UnPackSaveBuffer(self, pFileName, pBuffer, pElement) -> None: ...
    def UnPack(self, pFileName, byPackType, pElement, uiPercent) -> None: ...

    def GetPakFileFromZip(self, pFileName) -> "FILE": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlPLResoucePackManager": ...

    def SetActiveTypeFlags(self, uiFlags) -> None: ...
    def GetActiveFlags(self) -> "RwUInt32": ...

    #/ the model tool edits loose files: when the file is on disk, LoadObject leaves it to be loaded from there
    def SetLooseObjectFirst(self, bLooseFirst) -> None:
        m_bLooseObjectFirst = bLooseFirst

    #/ reads a file out of the packs into pBuffer, which holds sPackFileData.uiSize bytes, decoding it when it is compressed
    def ReadEntry(self, sPackFileData, pBuffer) -> "RwBool": ...
    #/ opens a file out of the packs for the readers that take a FILE*, positioned at its first byte. A compressed file
    #/ is decoded into a temporary file, which is reused once the FILE* is closed
    def OpenEntryFile(self, sPackFileData) -> "FILE": ...
    #/ closes the volumes kept open for reading (before the packer rewrites them)
    def CloseVolumes(self) -> None: ...

    def FindResourcePack(self, byPackType) -> "CNtlPLResourcePack": ...
    def FindHeaderElement(self, byPackType, pFileName) -> "SFilePackHeaderElement": ...

    def LoadTexture(self, pPath, pFileName, pMaskName) -> "RwTexture": ...
    def LoadObject(self, pFileName, sPackFileData) -> "RwBool": ...
    def LoadTerrain(self, pFileName, sPackFileData) -> "RwBool": ...
    def LoadGui(self, pFileName, pData, uiSize) -> None: ...
    def LoadFlash(self, pFileName, pData, iSize) -> None: ...
    def LoadSound(self, pFileName, pData, iSize) -> None: ...
    def LoadLanguage(self, pFileName, pData, iSize) -> None: ...
    def LoadScript(self, pFileName, pData, iSize) -> None: ...
    def LoadTable(self, pFileName, pData, iSize) -> None: ...
    def LoadProperty(self, pFileName, pData, iSize) -> None: ...

    def LoadPackHeader(self) -> "RwInt32": ...
    def SavePack(self, byPackType) -> "RwInt32": ...
    def UnPack(self) -> "RwInt32": ...
    def UnPack(self, ePackType) -> "RwInt32": ...

    def IsExistSoundFile(self, pFileName) -> "bool": ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkMakePackNotify(self, cbclass, uiProgess) -> None:
        if m_pCallMakePackNotify:
            return

        m_pCallMakePackNotify = NTL_NEW CNtlCallbackWidget2<Callbackclass> (cbclass,callback)

    def UnLinkMakePackNotify(self) -> None:
        if m_pCallMakePackNotify:
            NTL_DELETE(m_pCallMakePackNotify)

def GetNtlResourcePackManager() -> "CNtlPLResoucePackManager":
    return CNtlPLResoucePackManager.GetInstance()


def GetActiveFlags(self) -> "RwUInt32":
    return m_uiFlags


def ResourcPackTextureLoad(pPath, pFileName, pMaskName) -> "RwTexture": ...
def GuiPackLoad(pFileName, pData, uiSize) -> None: ...
def FlashPackLoad(pFileName, pData, iSize) -> None: ...
def SoundPackLoad(pFileName, pData, iSize) -> None: ...
def LanguagePackLoad(pFileName, pData, iSize) -> None: ...
def ScriptPackLoad(pFileName, pData, iSize) -> None: ...

def IsExistSoundFile(pFileName) -> "bool": ...

#////////////////////////////////////////////////////////////////////////

#
# \ingroup NtlPresentation
# \brief 팩 테이블 데이터를 읽어오기 위한 클래스
# 서버쪽 코드에 맞춰서 테이블만 따로 클래스를 만든다.
# \date 2009-03-17
# \author agebreak
class CTablePackLoad(CTableContainer.ICallBack):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Call(self, pfilename, pSeralize, pszCryptPassword) -> "bool": ...  #/< 콜백되는 함수

# #endif
