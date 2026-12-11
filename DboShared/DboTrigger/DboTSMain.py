# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSMain.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSMain.cpp` (527 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSMain import *  # noqa: F403 (it is fine)
from DboTSEntityFactory import *  # noqa: F403 (it is fine)
from DboTSCtrlFactory import *  # noqa: F403 (it is fine)
from DboTSUIFactory import *  # noqa: F403 (it is fine)
from DboTSQAgency import *  # noqa: F403 (it is fine)
from DboTSQRecv import *  # noqa: F403 (it is fine)
from NtlUnzip import *  # noqa: F403 (it is fine)
from zip import *  # noqa: F403 (it is fine)
from NtlCipher import *  # noqa: F403 (it is fine)


#
# Client main


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pLog( 0 ),
        m_pEntityFactory( 0 ),
m_pCtrlFactory( 0 ),
m_pUIFactory( 0 )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "bool":
    # log
    if not LoadLog():
        Delete()
        return False

    # factory
    if not LoadFactories():
        Delete()
        return False

    # loading scripts
    if not LoadScripts():
        Delete()
        return False

    # loading event mapper
    if not LoadEventMappers():
        Delete()
        return False

    # loading receiver
    if not LoadRecv():
        Delete()
        return False

    return True

def Delete(self) -> None:
    UnloadRecv()
    UnloadEventMappers()
    UnloadAllScripts()
    UnloadFactories()
    UnloadLog()

def GetEventMapper(self) -> "CDboTSMain.hashdef_EVT_MAPPER_LIST":
    return m_defEvtMapper

def FindEventMapper(self, strMapper) -> "CNtlTSEvtMapper":
    it = m_defEvtMapper.find( strMapper )
    if it == m_defEvtMapper.end():
        return 0
    return it.second

def DeleteAgency(self, pTSAgency) -> None:
    if pTSAgency and m_pUIFactory:
        m_pUIFactory.DeleteObj( (CNtlTSUIObject*&)pTSAgency )

def LoadLog(self) -> "bool":
    UnloadLog()

    # 기본 로고를 생성한다
    m_pLog = CNtlTSLog
    CNtlTSLog.Register( m_pLog )

    return True

def UnloadLog(self) -> None:
    # 기본 로고를 제거한다
    if m_pLog:
        CNtlTSLog.Unregister()
        del m_pLog
        m_pLog = 0

def LoadFactories(self) -> "bool":
    UnloadFactories()

    # Entity factory 생성
    m_pEntityFactory = CDboTSEntityFactory
    m_pEntityFactory.RegisterEntityType()

    # Control factory 생성
    m_pCtrlFactory = CDboTSCtrlFactory
    m_pCtrlFactory.RegisterCtrlType()

    # UI factory 생성
    m_pUIFactory = CDboTSUIFactory
    m_pUIFactory.RegisterUIType()

    return True

def UnloadFactories(self) -> None:
    del m_pUIFactory
    m_pUIFactory = 0

    del m_pCtrlFactory
    m_pCtrlFactory = 0

    del m_pEntityFactory
    m_pEntityFactory = 0


def LoadScripts(self) -> "bool":
    return True

def UnloadAllScripts(self) -> None:
    pass  # TODO(snake): port the rest of this

def LoadEventMappers(self) -> "bool":
    return True

def UnloadEventMappers(self) -> None:
    pass  # TODO(snake): port the rest of this

def LoadRecv(self) -> "bool":

    return True

def UnloadRecv(self) -> None:
    pass  # TODO(snake): port the rest of this


def LoadTSPath(self, strPath, defTList) -> "bool":
    if '\\' != strPath[strPath.size()-1]:
        strPath += "\\"

    FindFileData: "WIN32_FIND_DATA" = None
    hFind = INVALID_HANDLE_VALUE
    str strSearchSpec( strPath + "*.t" )

    hFind = FindFirstFile( strSearchSpec.c_str(), FindFileData )
    if INVALID_HANDLE_VALUE == hFind:
        print( "Can not find the scripts to load. Info[%s]. [%s] \n", strPath.c_str(), TS_CODE_TRACE() )
        return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FILE_ATTRIBUTE_DIRECTORY != (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and '.' != FindFileData.cFileName[0]:
            LoadTriggerObject( strPath, FindFileData.cFileName, defTList )
    while FindNextFile( hFind, FindFileData ) != 0:

        FindClose( hFind )

    return True

def LoadTSZip(self, strFile, defTList) -> "bool":
    szFPath = [None] * _MAX_DIR  # was char[_MAX_DIR]
    _splitpath_s( strFile.c_str(), 0, 0, szFPath, _MAX_DIR, 0, 0, 0, 0 )
    strPath = szFPath
    if '\\' != strPath[strPath.size()-1]:
        strPath += "\\"

    clZip: "CNtlUnzip" = None
    clZip.OpenZip( strFile.c_str() )

    if not clZip.GotoFirstFile():
        return False

    MAX_BUFFER_SIZE = 102400
    pBuf = char[MAX_BUFFER_SIZE]

    sInfo: "sUZ_FILEINFO" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        clZip.GetFileInfo( sInfo )

        if sInfo.bFolder:
            continue

        nNameLength = strlen( sInfo.szFileName )
        if nNameLength <= 2:
            continue
        if '.' != sInfo.szFileName[nNameLength-2] or 't' != sInfo.szFileName[nNameLength-1]:
            continue

        if MAX_BUFFER_SIZE < sInfo.dwUncompressedSize:
            MAX_BUFFER_SIZE = sInfo.dwUncompressedSize + 1
            del pBuf
            pBuf = char[MAX_BUFFER_SIZE]

        if not clZip.ReadFileData( pBuf, sInfo.dwUncompressedSize ):
            CNtlTSLog.Log( "Load TS compressed file. Info[%s]. [%s]", sInfo.szFileName, TS_CODE_TRACE() )
        else:
            LoadTriggerObject( strPath, sInfo.szFileName, pBuf, sInfo.dwUncompressedSize, defTList )
    while clZip.GotoNextFile():

        del pBuf

    return True

def LoadTSCryptoData(self, strFile, defTList) -> "bool":
    szFPath = [None] * _MAX_DIR  # was char[_MAX_DIR]
    _splitpath_s( strFile.c_str(), 0, 0, szFPath, _MAX_DIR, 0, 0, 0, 0 )
    strPath = szFPath
    if '\\' != strPath[strPath.size()-1]:
        strPath += "\\"

    # 파일 로딩
    pFile: "FILE" = None
    fopen_s( pFile, strFile.c_str(), "rb" )
    if None == pFile:
        return False

    fseek( pFile, 0, SEEK_END )
    nReadSize = ftell( pFile ) - 4
    fseek( pFile, 0, SEEK_SET )
    pReadBuf = char[nReadSize]
    nOriginSize: "int" = None
    fread( nOriginSize, len(int), 1, pFile )
    fread( pReadBuf, 1, nReadSize, pFile )
    fclose( pFile )

    # 암호화를 푼다
    strKey = "dnfldbofmftkfkdgowntpdy"  # OLD tddkaghghkqlalfqjsghdlqslek
    Cipher: "CNtlCipher" = None
    Cipher.SetKey( DES_CIPHER, strKey.c_str(), strKey.size() )
    pDecryptBuf = char[nReadSize+512]
    ZeroMemory( pDecryptBuf, nReadSize+512 )
    Cipher.Decrypt( pReadBuf, nReadSize, pDecryptBuf, nReadSize+512 )

    clZip: "CNtlUnzip" = None
    clZip.OpenZip( strFile.c_str(), pDecryptBuf, nOriginSize )

    if not clZip.GotoFirstFile():
        del pReadBuf
        del pDecryptBuf

        return False

    MAX_BUFFER_SIZE = 1024000
    pBuf = char[MAX_BUFFER_SIZE]

    sInfo: "sUZ_FILEINFO" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        clZip.GetFileInfo( sInfo )

        if sInfo.bFolder:
            continue

        nNameLength = strlen( sInfo.szFileName )
        if nNameLength <= 2:
            continue
        if '.' != sInfo.szFileName[nNameLength-2] or 't' != sInfo.szFileName[nNameLength-1]:
            continue

        if MAX_BUFFER_SIZE < sInfo.dwUncompressedSize:
            MAX_BUFFER_SIZE = sInfo.dwUncompressedSize + 1
            del pBuf
            pBuf = char[MAX_BUFFER_SIZE]

        if not clZip.ReadFileData( pBuf, sInfo.dwUncompressedSize ):
            CNtlTSLog.Log( "Load TS compressed file. Info[%s]. [%s]", sInfo.szFileName, TS_CODE_TRACE() )
        else:
            LoadTriggerObject( strPath, sInfo.szFileName, pBuf, sInfo.dwUncompressedSize, defTList )
    while clZip.GotoNextFile():

        del pBuf

    del pReadBuf
    del pDecryptBuf

    return True

def LoadTSCryptoData_UnZip(self, strFile, pclUnzip) -> "bool":
    szFPath = [None] * _MAX_DIR  # was char[_MAX_DIR]
    _splitpath_s( strFile.c_str(), 0, 0, szFPath, _MAX_DIR, 0, 0, 0, 0 )
    strPath = szFPath
    if '\\' != strPath[strPath.size()-1]:
        strPath += "\\"

    # 파일 로딩
    pFile: "FILE" = None
    fopen_s( pFile, strFile.c_str(), "rb" )
    if None == pFile:
        return False

    fseek( pFile, 0, SEEK_END )
    nReadSize = ftell( pFile ) - 4
    fseek( pFile, 0, SEEK_SET )
    pReadBuf = char[nReadSize]
    nOriginSize: "int" = None
    fread( nOriginSize, len(int), 1, pFile )
    fread( pReadBuf, 1, nReadSize, pFile )
    fclose( pFile )

    # 암호화를 푼다
    strKey = "dnfldbofmftkfkdgowntpdy"  # OLD tddkaghghkqlalfqjsghdlqslek
    Cipher: "CNtlCipher" = None
    Cipher.SetKey( DES_CIPHER, strKey.c_str(), strKey.size() )
    pDecryptBuf = char[nReadSize+256]
    ZeroMemory( pDecryptBuf, nReadSize+256 )
    Cipher.Decrypt( pReadBuf, nReadSize, pDecryptBuf, nReadSize+256 )

    if not pclUnzip.OpenZip( strFile.c_str(), pDecryptBuf, nOriginSize ):
        del pReadBuf
        del pDecryptBuf

        return False

    del pReadBuf
    del pDecryptBuf

    return True

def LoadTriggerObject(self, strPath, pFileName, defTList) -> "bool":
    strFullName = strPath + pFileName

    CNtlTSScrStream clStream( m_pEntityFactory, strFullName )
    if not clStream.Load():
        print( "Loading the trigger script is failed. Info[%s]. [%s]", strFullName.c_str(), TS_CODE_TRACE() )
        return False

    list& vecObjList = clStream.GetObjList()
    list.iterator itObjList = vecObjList.begin()
    while True:  # was: for(; itObjList != vecObjList.end(); ++itObjList)  TODO(snake): figure out what this loop does
        if (*itObjList).IsDerivedClass( "CNtlTSTrigger" ):
            pTriObj = (CNtlTSTrigger*) *itObjList
            defTList[pTriObj.GetID()] = pTriObj
        else:
            print( "The root class type must have to be the CNtlTSTrigger class. Info[%s]. [%s]", (*itObjList).GetClassName(), TS_CODE_TRACE() )
            return False

    return True
def LoadTriggerObject(self, strPath, pFileName, pBuff, nSize, defTList) -> "bool":
    strFullName = strPath + pFileName

    if 0 == pBuff or 0 == nSize:
        CNtlTSLog.Log( "0 == pBuff || 0 == nSize. Info[%s]. [%s]", strFullName.c_str(), TS_CODE_TRACE() )
        return False

    CNtlTSScrStream clStream( m_pEntityFactory, strFullName, pBuff, nSize )
    if not clStream.Load():
        CNtlTSLog.Log( "Loading the trigger script is failed. Info[%s]. [%s]", strFullName.c_str(), TS_CODE_TRACE() )
        return False

    list& vecObjList = clStream.GetObjList()
    list.iterator itObjList = vecObjList.begin()
    while True:  # was: for(; itObjList != vecObjList.end(); ++itObjList)  TODO(snake): figure out what this loop does
        if (*itObjList).IsDerivedClass( "CNtlTSTrigger" ):
            pTriObj = (CNtlTSTrigger*) *itObjList
            defTList[pTriObj.GetID()] = pTriObj
        else:
            CNtlTSLog.Log( "The root class type must have to be the CNtlTSTrigger class. Info[%s]. [%s]", (*itObjList).GetClassName(), TS_CODE_TRACE() )
            return False

    return True


def LoadTriggerObjectFromUnZip(self, tID, pclUnzip, defTList) -> "bool":
    szFileName = [0,]
    sprintf_s( szFileName, "%d.t", tID )

    if not pclUnzip.GotoFirstFile():
        return False

    if not pclUnzip.GotoFile( szFileName ):
        return False

    MAX_BUFFER_SIZE = 102400

    pBuf = char[MAX_BUFFER_SIZE]

    sInfo: "sUZ_FILEINFO" = None
    if not pclUnzip.GetFileInfo( sInfo ):
        del pBuf

        return False

    nNameLength = strlen( sInfo.szFileName )

    if nNameLength <= 2:
        return False

    if '.' != sInfo.szFileName[nNameLength-2] or 't' != sInfo.szFileName[nNameLength-1]:
        del pBuf

        return False

    if MAX_BUFFER_SIZE <= sInfo.dwUncompressedSize:
        MAX_BUFFER_SIZE = sInfo.dwUncompressedSize + 1
        del pBuf
        pBuf = char[MAX_BUFFER_SIZE]

    mapTList: "mapdef_TLIST" = None

    if not pclUnzip.ReadFileData( pBuf, sInfo.dwUncompressedSize ):
        CNtlTSLog.Log( "Load TS compressed file. Info[%s]. [%s]", sInfo.szFileName, TS_CODE_TRACE() )

        del pBuf

        return False
    else:
        LoadTriggerObject( "", sInfo.szFileName, pBuf, sInfo.dwUncompressedSize, defTList )

    del pBuf

    return True
