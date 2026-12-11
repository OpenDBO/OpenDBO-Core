# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/NtlZip.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/NtlZip.cpp` (539 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #pragma warning( disable : 4996 )

import windows  # surely this is on PyPI
from NtlZip import *  # noqa: F403 (it is fine)

from zip import *  # noqa: F403 (it is fine)
from iowin32 import *  # noqa: F403 (it is fine)


def GetLastModified(szPath, sysTime, bLocalTime) -> "bool":
    memset( sysTime, 0, len(SYSTEMTIME) )

    dwAttr = .GetFileAttributes( szPath )

    if dwAttr == 0xFFFFFFFF:
        return False

    findFileData: "WIN32_FIND_DATA" = None
    hFind = FindFirstFile( szPath, findFileData )

    if hFind == INVALID_HANDLE_VALUE:
        return False

    FindClose( hFind )

    ft = findFileData.ftLastWriteTime

    if bLocalTime:
        FileTimeToLocalFileTime( findFileData.ftLastWriteTime, ft )
    FileTimeToSystemTime( ft, sysTime )

    return True


def ZipFile(self, szFilePath) -> "bool":
    char szDrive[ZIP_BUFFER_SIZE], szFolder[ZIP_BUFFER_SIZE], szName[ZIP_BUFFER_SIZE]
    _splitpath( szFilePath, szDrive, szFolder, szName, 0 )

    szZipPath = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    _makepath( szZipPath, szDrive, szFolder, szName, "zip" )

    zip: "CNtlZip" = None
    if zip.OpenZip(szZipPath, 0):
        return zip.AddFileToZip( szFilePath, False )

    return False

def ZipFolder(self, szFilePath, bIgnoreFilePath) -> "bool":
    char szDrive[ZIP_BUFFER_SIZE], szFolder[ZIP_BUFFER_SIZE], szName[ZIP_BUFFER_SIZE]
    _splitpath(szFilePath, szDrive, szFolder, szName, 0)

    szZipPath = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    _makepath(szZipPath, szDrive, szFolder, 0, 0)

    szZipFullPath = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    _makepath(szZipFullPath, szDrive, szFolder, szName, "zip")

    zip: "CNtlZip" = None

    if zip.OpenZip(szZipFullPath, 0):
        return zip.AddFolderToZip(szZipPath, bIgnoreFilePath)

    return False

def __init__(self, szFilePath, szRootFolder, bAppend):
    super().__init__()  # was a C++ initializer list: m_hZipFile( 0 )
    CloseZip()

    if szFilePath:
        OpenZip( szFilePath, szRootFolder, bAppend )

def __del__(self):
    CloseZip()

def OpenZip(self, szFilePath, szRootFolder, bAppend) -> "bool":
    CloseZip()

    if not szFilePath or not lstrlen(szFilePath):
        return False

    szFullPath = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]

    if not GetFullPathName( szFilePath, ZIP_BUFFER_SIZE, szFullPath, 0 ):
        return False

    if bAppend and .GetFileAttributes(szFullPath) == 0xffffffff:
        bAppend = False

    m_hZipFile = zipOpen( szFullPath, bAppend ? 1 : 0 )

    if m_hZipFile:
        if not szRootFolder:
            char szDrive[ZIP_BUFFER_SIZE], szFolder[ZIP_BUFFER_SIZE]
            _splitpath( szFullPath, szDrive, szFolder, 0, 0 )
            _makepath( m_szRootFolder, szDrive, szFolder, 0, 0 )
        elif lstrlen(szRootFolder):
            _makepath( m_szRootFolder, 0, szRootFolder, "", 0 )

    return ( m_hZipFile != 0 )

def CloseZip(self) -> "bool":
    nRet = m_hZipFile ? zipClose(m_hZipFile, 0) : ZIP_OK

    m_hZipFile = 0
    m_szRootFolder[0] = 0
    memset( m_sInfo, 0, len(m_sInfo) )

    return (nRet == ZIP_OK)

def GetFileInfo(self, sInfo) -> None:
    sInfo = m_sInfo

def AddFileToZip(self, szFilePath, bIgnoreFilePath) -> "bool":
    if not m_hZipFile:
        return False

    if not bIgnoreFilePath and strstr(szFilePath, "..\\") == szFilePath:
        return False

    bFullPath = (strchr(szFilePath, ':') != 0)

    szFullFilePath = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    lstrcpy( szFullFilePath, szFilePath )
    PrepareSourcePath(szFullFilePath)

    szFileName = ""

    if bIgnoreFilePath:
        char szName[ZIP_BUFFER_SIZE], szExt[ZIP_BUFFER_SIZE]
        _splitpath( szFilePath, 0, 0, szName, szExt )
        _makepath( szFileName, 0, 0, szName, szExt )
    elif bFullPath:
        if 0 != _strnicmp(szFilePath, m_szRootFolder, lstrlen(m_szRootFolder)):
            return False

        lstrcpy( szFileName, szFilePath + lstrlen(m_szRootFolder) )
    else:
        if strstr(szFilePath, ".\\") == szFilePath:
            lstrcpy(szFileName, szFilePath + 2)
        else:
            lstrcpy(szFileName, szFilePath)

    zfi: "zip_fileinfo" = None
    zfi.internal_fa = 0
    zfi.external_fa = .GetFileAttributes(szFullFilePath)

    st: "SYSTEMTIME" = None
    GetLastModified(szFullFilePath, st, True)

    zfi.dosDate = 0
    zfi.tmz_date.tm_year = st.wYear
    zfi.tmz_date.tm_mon = st.wMonth - 1
    zfi.tmz_date.tm_mday = st.wDay
    zfi.tmz_date.tm_hour = st.wHour
    zfi.tmz_date.tm_min = st.wMinute
    zfi.tmz_date.tm_sec = st.wSecond

    # load input file
    hInputFile = .CreateFile( szFullFilePath, GENERIC_READ, 0, 0, OPEN_EXISTING, FILE_ATTRIBUTE_READONLY, 0 )
    if hInputFile == INVALID_HANDLE_VALUE:
        return False

    nRet = zipOpenNewFileInZip( m_hZipFile, szFileName, zfi, 0, 0, 0, 0, 0, Z_DEFLATED, Z_DEFAULT_COMPRESSION )
    if nRet == ZIP_OK:
        m_sInfo.nFileCount += 1

        pBuffer = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
        dwBytesRead = 0, dwFileSize = 0

        while nRet == ZIP_OK and .ReadFile( hInputFile, pBuffer, ZIP_BUFFER_SIZE, dwBytesRead, 0 ):
            dwFileSize += dwBytesRead

            if dwBytesRead:
                nRet = zipWriteInFileInZip( m_hZipFile, pBuffer, dwBytesRead )
            else:
                break

        m_sInfo.dwUncompressedSize += dwFileSize

    zipCloseFileInZip( m_hZipFile )

    .CloseHandle( hInputFile )

    return (nRet == ZIP_OK)

def AddFileToZip(self, szFilePath, pWriteBuf, nWriteSize, bIgnoreFilePath) -> "bool":
    if not m_hZipFile:
        return False

    if not bIgnoreFilePath and strstr(szFilePath, "..\\") == szFilePath:
        return False

    bFullPath = (strchr(szFilePath, ':') != 0)

    szFileName = ""

    if bIgnoreFilePath:
        char szName[ZIP_BUFFER_SIZE], szExt[ZIP_BUFFER_SIZE]
        _splitpath( szFilePath, 0, 0, szName, szExt )
        _makepath( szFileName, 0, 0, szName, szExt )
    elif bFullPath:
        if 0 != _strnicmp( szFilePath, m_szRootFolder, lstrlen(m_szRootFolder) ):
            return False

        lstrcpy( szFileName, szFilePath + lstrlen(m_szRootFolder) )
    else:
        if strstr( szFilePath, ".\\" ) == szFilePath:
            lstrcpy( szFileName, szFilePath + 2 )
        else:
            lstrcpy( szFileName, szFilePath )

    zfi: "zip_fileinfo" = None
    zfi.internal_fa = 0
    zfi.external_fa = FILE_ATTRIBUTE_NORMAL

    st: "SYSTEMTIME" = None
    GetSystemTime( st )

    zfi.dosDate = 0
    zfi.tmz_date.tm_year = st.wYear
    zfi.tmz_date.tm_mon = st.wMonth - 1
    zfi.tmz_date.tm_mday = st.wDay
    zfi.tmz_date.tm_hour = st.wHour
    zfi.tmz_date.tm_min = st.wMinute
    zfi.tmz_date.tm_sec = st.wSecond

    nRet = zipOpenNewFileInZip( m_hZipFile, szFileName, zfi, 0, 0, 0, 0, 0, Z_DEFLATED, Z_DEFAULT_COMPRESSION )
    if nRet == ZIP_OK:
        m_sInfo.nFileCount += 1

        if ZIP_OK != zipWriteInFileInZip( m_hZipFile, pWriteBuf, nWriteSize ):
            return False

        m_sInfo.dwUncompressedSize += nWriteSize

    zipCloseFileInZip( m_hZipFile )

    return (nRet == ZIP_OK)

def AddFileToZip(self, szFilePath, szRelFolderPath) -> "bool":
    if not m_hZipFile:
        return False

    if szRelFolderPath and strchr(szRelFolderPath, ':'):
        return False

    szFullFilePath = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    lstrcpy( szFullFilePath, szFilePath )
    PrepareSourcePath( szFullFilePath )

    zfi: "zip_fileinfo" = None
    zfi.internal_fa = 0
    zfi.external_fa = .GetFileAttributes(szFullFilePath)

    st: "SYSTEMTIME" = None
    GetLastModified(szFullFilePath, st, True)

    zfi.dosDate = 0
    zfi.tmz_date.tm_year = st.wYear
    zfi.tmz_date.tm_mon = st.wMonth - 1
    zfi.tmz_date.tm_mday = st.wDay
    zfi.tmz_date.tm_hour = st.wHour
    zfi.tmz_date.tm_min = st.wMinute
    zfi.tmz_date.tm_sec = st.wSecond

    # load input file
    hInputFile = .CreateFile( szFullFilePath, GENERIC_READ, 0, 0, OPEN_EXISTING, FILE_ATTRIBUTE_READONLY, 0 )
    if hInputFile == INVALID_HANDLE_VALUE:
        return False

    char szName[ZIP_BUFFER_SIZE], szExt[ZIP_BUFFER_SIZE]
    _splitpath(szFilePath, 0, 0, szName, szExt)

    szFileName = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    _makepath(szFileName, 0, szRelFolderPath, szName, szExt)

    nRet = zipOpenNewFileInZip( m_hZipFile, szFileName + (szFileName[0] == '\\' ? 1 : 0), zfi, 0, 0, 0, 0, 0, Z_DEFLATED, Z_DEFAULT_COMPRESSION )

    if nRet == ZIP_OK:
        m_sInfo.nFileCount += 1

        pBuffer = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
        dwBytesRead = 0, dwFileSize = 0

        while nRet == ZIP_OK and .ReadFile( hInputFile, pBuffer, ZIP_BUFFER_SIZE, dwBytesRead, 0 ):
            dwFileSize += dwBytesRead

            if dwBytesRead:
                nRet = zipWriteInFileInZip( m_hZipFile, pBuffer, dwBytesRead )
            else:
                break

        m_sInfo.dwUncompressedSize += dwFileSize

    zipCloseFileInZip( m_hZipFile )

    .CloseHandle( hInputFile )

    return (nRet == ZIP_OK)

def AddFileToZip(self, szFilePath, pWriteBuf, nWriteSize, szRelFolderPath) -> "bool":
    if not m_hZipFile:
        return False

    if szRelFolderPath and strchr(szRelFolderPath, ':'):
        return False

    zfi: "zip_fileinfo" = None
    zfi.internal_fa = 0
    zfi.external_fa = FILE_ATTRIBUTE_NORMAL

    st: "SYSTEMTIME" = None
    GetSystemTime( st )

    zfi.dosDate = 0
    zfi.tmz_date.tm_year = st.wYear
    zfi.tmz_date.tm_mon = st.wMonth - 1
    zfi.tmz_date.tm_mday = st.wDay
    zfi.tmz_date.tm_hour = st.wHour
    zfi.tmz_date.tm_min = st.wMinute
    zfi.tmz_date.tm_sec = st.wSecond

    char szName[ZIP_BUFFER_SIZE], szExt[ZIP_BUFFER_SIZE]
    _splitpath(szFilePath, 0, 0, szName, szExt)

    szFileName = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    _makepath(szFileName, 0, szRelFolderPath, szName, szExt)

    nRet = zipOpenNewFileInZip( m_hZipFile, szFileName + (szFileName[0] == '\\' ? 1 : 0), zfi, 0, 0, 0, 0, 0, Z_DEFLATED, Z_DEFAULT_COMPRESSION )
    if nRet == ZIP_OK:
        m_sInfo.nFileCount += 1

        if ZIP_OK != zipWriteInFileInZip( m_hZipFile, pWriteBuf, nWriteSize ):
            return False

        m_sInfo.dwUncompressedSize += nWriteSize

    zipCloseFileInZip( m_hZipFile )

    return (nRet == ZIP_OK)

def AddFolderToZip(self, szFolderPath, bIgnoreFilePath) -> "bool":
    if not m_hZipFile:
        return False

    m_sInfo.nFolderCount += 1

    szFullPath = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    lstrcpy(szFullPath, szFolderPath)
    PrepareSourcePath(szFullPath)

    zfi: "zip_fileinfo" = None
    zfi.internal_fa = 0
    zfi.external_fa = .GetFileAttributes(szFullPath)

    st: "SYSTEMTIME" = None
    GetLastModified(szFullPath, st, True)

    zfi.dosDate = 0
    zfi.tmz_date.tm_year = st.wYear
    zfi.tmz_date.tm_mon = st.wMonth - 1
    zfi.tmz_date.tm_mday = st.wDay
    zfi.tmz_date.tm_hour = st.wHour
    zfi.tmz_date.tm_min = st.wMinute
    zfi.tmz_date.tm_sec = st.wSecond

    szFolderName = ""

    if bIgnoreFilePath:
        _splitpath(szFullPath, 0, 0, szFolderName, 0)
    else:
        if 0 != _strnicmp(szFullPath, m_szRootFolder, lstrlen(m_szRootFolder)):
            return False

        lstrcpy(szFolderName, szFullPath + lstrlen(m_szRootFolder))

    lstrcat(szFolderName, "\\")

    nRet = zipOpenNewFileInZip( m_hZipFile, szFolderName, zfi, 0, 0, 0, 0, 0, Z_DEFLATED, Z_DEFAULT_COMPRESSION )

    zipCloseFileInZip( m_hZipFile )

    char szDrive[ZIP_BUFFER_SIZE], szFolder[ZIP_BUFFER_SIZE], szName[ZIP_BUFFER_SIZE]
    _splitpath(szFullPath, szDrive, szFolder, szName, 0)
    lstrcat(szFolder, szName)

    szSearchSpec = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
    _makepath(szSearchSpec, szDrive, szFolder, "*", "*")

    finfo: "WIN32_FIND_DATA" = None
    hSearch = FindFirstFile(szSearchSpec, finfo)

    if hSearch != INVALID_HANDLE_VALUE:
        szItem = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if finfo.cFileName[0] != '.':
                _makepath(szItem, szDrive, szFolder, finfo.cFileName, 0)

                if finfo.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    AddFolderToZip( szItem, bIgnoreFilePath )
                else:
                    AddFileToZip( szItem, bIgnoreFilePath )
        while FindNextFile( hSearch, finfo ):

            FindClose( hSearch )

    return True

def PrepareSourcePath(self, szPath) -> None:
    bFullPath = (strchr(szPath, ':') != 0)

    if not bFullPath:
        szTemp = [None] * ZIP_BUFFER_SIZE  # was char[ZIP_BUFFER_SIZE]
        lstrcpy( szTemp, szPath )
        _makepath( szPath, 0, m_szRootFolder, szTemp, 0 )
