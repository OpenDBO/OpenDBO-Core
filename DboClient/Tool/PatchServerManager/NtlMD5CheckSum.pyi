# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/NtlMD5CheckSum.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/NtlMD5CheckSum.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#/ 체크섬 정보를 담을 구조체
@dataclass  # was a struct
class SChecksumInfo:
    self.szFileName = [None] * MAX_PATH  # was char[MAX_PATH]
    self.checksum = [None] * 33  # was char[33]

    def __init__(self):
        ZeroMemory(szFileName, MAX_PATH)
        ZeroMemory(checksum, 33)

#
# \ingroup MD5SumTest
# \brief 파일들을 MD5 Checksum을 이용하여, 무결성 검사를 진행하는 클래스
#
# \date 2009-02-23
# \author agebreak
class CNtlMD5CheckSum:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def CheckSumBuildCount(self, szFolder) -> "int": ...  #/< 빌드되는 체크섬 파일의 총 개수
    def CheckSumBuild(self, szChecksumFileName, szFolder) -> "int": ...  #/< 폴더의 파일들(하위 폴더 포함)로 부터 체크섬 파일을 생성한다.
    def CheckSumTestCount(self, szChecksumFileName) -> "int": ...  #/< 빌드되어있는 체크섬 파일의 총 개수
    def ChecksumTest(self, szChecksumFileName) -> "int": ...  #/< 생성된 체크섬 파일들을 비교한다.

    # protected:  (we are all consenting adults here)
    def md5_wrapper(self, filename, sum) -> "int": ...
    def md5_print(self, filename, checksum) -> "int": ...
    def md5_check(self, filename) -> "int": ...

    def RecursiveChecksumBuild(self, bForCounter, uiCnt) -> "bool": ...  #/< 하위 폴더들을 재귀루프로 돌면서 체크섬 정보를 만든다.
    def WriteChecksumBuild(self, szFileName) -> "int": ...  #/< 만들어진 체크섬 정보를 파일에 기록한다.

    def IsSkipFileOnChecksumBuild(self, szFileName, bFolder) -> "bool":
        return False

    def OnEvent_ChecksumBuild(self, szFileName, returnCode) -> "bool": ...  #/< 체크섬 생성 결과를 받는 함수
    def OnEvent_ChecksumTest(self, szFileName, returnCode) -> "bool": ...  #/< 체크섬 비교 결과를 받는 함수

    # protected:  (we are all consenting adults here)
    list m_listCheksum  #/< 체크섬 정보 리스트
    self.m_nWorkingFolderLength: "size_t" = None  #/< 작업 폴더 이름의 길이
