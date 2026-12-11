# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/NtlMD5CheckSum.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/NtlMD5CheckSum.cpp` (320 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "StdAfx.h"
from NtlMD5CheckSum import *  # noqa: F403 (it is fine)
from md5 import *  # noqa: F403 (it is fine)
from MD5ChekSumErrCode import *  # noqa: F403 (it is fine)


# #pragma warning (disable : 4996)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    for each(SChecksumInfo* pInfo in m_listCheksum)
        del pInfo

    m_listCheksum.clear()

def md5_wrapper(self, filename, sum) -> "int":
    ret = md5_file( filename, sum )

    if ret == 1:
        return CHECKSUM_FAILED_TO_OPEN_FILE

    if ret == 2:
        return CHECKSUM_FAILED_TO_READ_FILE

    return ( ret )

def md5_print(self, filename, checksum) -> "int":
    i = 0
    sum = [0,]

    if md5_wrapper(filename, sum ) != 0:
        return ( 1 )

    for i in range(0, 16):
        sprintf(checksum + (i * 2), "%02x", sum[i])

    return ( 0 )

def md5_check(self, filename) -> "int":
    i: "int" = None
    n: "size_t" = None
    f: "FILE" = None
    errCode = 0
    sum = [0,]
    char buf[33], line[2048]
    strFileName: "str" = None

    if fopen_s(f, filename, "rb") != 0:
        return CHECKSUM_FAILED_TO_OPEN_MD5

    uiCnt = 0
    fscanf_s( f, "%u ", uiCnt )

    memset( line, 0, len( line ) )

    n = len( line )

    while fgets( line, len(line) - 1, f ) != None:
        n = strlen( line )

        if n < 36:
            continue

        if line[32] != ' ' or line[33] != ':' or line[34] != ' ':
            continue

        if line[n - 1] == '\n':
            n -= 1
            line[n] = '\0'
        if line[n - 1] == '\r':
            n -= 1
            line[n] = '\0'


        # 35번째 이후부터가 파일 이름이다. 이것을 가지고 체크섬을 생성한다.
        strFileName = line + 35
        errCode = md5_wrapper(strFileName.c_str(), sum )
        if errCode != CHECKSUM_SUCCESS:
            if not OnEvent_ChecksumTest(strFileName.c_str(), errCode):
                fclose( f )

                return CHECKSUM_USER_BREAK

            continue


        for i in range(0, 16):
            sprintf( buf + i * 2, "%02x", sum[i] )

        if memcmp( line, buf, 32 ) != 0:
            if not OnEvent_ChecksumTest(strFileName.c_str(), CHECKSUM_FAILED_WRONG_CHECKSUM):
                fclose( f )

                return CHECKSUM_USER_BREAK
        else:
            # 체크섬 비교 성공
            if not OnEvent_ChecksumTest(strFileName.c_str(), CHECKSUM_SUCCESS):
                fclose( f )

                return CHECKSUM_USER_BREAK

        n = len( line )

    fclose( f )

    return CHECKSUM_SUCCESS

def CheckSumBuildCount(self, szFolder) -> "int":
    strCurPath = [None] * 1024  # was char[1024]
    GetCurrentDirectoryA(1024, strCurPath)
    SetCurrentDirectoryA(szFolder)

    bForCounter = True
    uiCnt = 0

    RecursiveChecksumBuild( bForCounter, uiCnt )

    SetCurrentDirectoryA(strCurPath)

    return uiCnt

def CheckSumBuild(self, szChecksumFileName, szFolder) -> "int":
    szCheckSumFolder = [ 0, ]
    GetFullPathNameA( szFolder, 1024, szCheckSumFolder, 0 )

    szCurPath = [None] * 1024  # was char[1024]
    GetCurrentDirectoryA( 1024, szCurPath )

    SetCurrentDirectoryA( szCheckSumFolder )
    m_nWorkingFolderLength = strlen( szCheckSumFolder ) - 1

    # 체크섬 정보를 만들어서 리스트에 저장한다.
    bForCounter = False
    uiCnt = 0

    if not RecursiveChecksumBuild( bForCounter, uiCnt ):
        SetCurrentDirectoryA( szCurPath )

        return CHECKSUM_USER_BREAK

    SetCurrentDirectoryA( szCurPath )

    # 파일에 출력한다.
    return WriteChecksumBuild( szChecksumFileName )

def RecursiveChecksumBuild(self, bForCounter, uiCnt) -> "bool":
    # 하위 폴더를 모두 돌면서 파일들의 체크섬을 만든다.
    strCurPath = [None] * 1024  # was char[1024]
    GetCurrentDirectoryA( 1024, strCurPath )

    strFullFileName: "str" = None
    retCode = CHECKSUM_SUCCESS

    FindFileData: "WIN32_FIND_DATAA" = None
    hFile = FindFirstFileA("*.*", FindFileData)

    if hFile == INVALID_HANDLE_VALUE:
        return True

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strFullFileName = strCurPath
        strFullFileName += "\\"
        strFullFileName += FindFileData.cFileName

        if FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
            #  디렉토리이면
            if FindFileData.cFileName[0] == '.':
                pass  # TODO(snake): port the rest of this
                #  Dot 디렉토리는 스킵한다.
            else:
                if not IsSkipFileOnChecksumBuild( FindFileData.cFileName, True ):
                    SetCurrentDirectoryA(strFullFileName.c_str())

                    if not RecursiveChecksumBuild( bForCounter, uiCnt ):
                        FindClose( hFile )
                        return False
        else:
            if not IsSkipFileOnChecksumBuild( FindFileData.cFileName, False ):
                if not bForCounter:
                    # 파일의 체크섬을 리스트에 저장한다.
                    pInfo = SChecksumInfo()

                    retCode = md5_print(strFullFileName.c_str(), pInfo.checksum)

                    # 상대 경로만 저장한다.
                    strFullFileName.replace(0, m_nWorkingFolderLength + 1, "")

                    if retCode == CHECKSUM_SUCCESS:
                        sprintf_s(pInfo.szFileName, "%s", strFullFileName.c_str())
                        m_listCheksum.push_back(pInfo)
                    else:
                        del pInfo

                    if not OnEvent_ChecksumBuild(strFullFileName.c_str(), retCode):
                        FindClose( hFile )
                        return False

                uiCnt += 1
    if not (FindNextFileA(hFile, FindFileData)): break  # end of do-while

    FindClose(hFile)

    return True

def WriteChecksumBuild(self, szFileName) -> "int":
    fp = None
    if fopen_s(fp, szFileName, "w") != 0:
        return CHECKSUM_NOT_CREATE_CHEKSUMFILE

    fprintf_s(fp, "%d\n", m_listCheksum.size())

    for each(SChecksumInfo* pInfo in m_listCheksum)
        fprintf_s(fp, "%s : %s\n", pInfo.checksum, pInfo.szFileName)

    fclose(fp)

    return CHECKSUM_SUCCESS

def CheckSumTestCount(self, szChecksumFileName) -> "int":
    fp = None

    if fopen_s(fp, szChecksumFileName, "rb") != 0:
        return 0

    uiCnt = 0
    fscanf_s( fp, "%u", uiCnt )

    fclose( fp )

    return uiCnt

def ChecksumTest(self, szChecksumFileName) -> "int":
    return md5_check(szChecksumFileName)

def OnEvent_ChecksumBuild(self, szFileName, returnCode) -> "bool":
    printf_s("[CheckSum Build] %s : ErrCode(%d)\n", szFileName, returnCode)
    return True

def OnEvent_ChecksumTest(self, szFileName, returnCode) -> "bool":
    printf_s("[Checksum Check] %s : ErrCode(%d)\n", szFileName, returnCode)
    return True
