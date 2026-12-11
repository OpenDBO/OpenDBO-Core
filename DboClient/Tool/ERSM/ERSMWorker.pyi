# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/ERSMWorker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSM/ERSMWorker.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#/ 에러 리포트 파일 구조체
@dataclass  # was a struct
class SErrorReportFile:
    self.m_strFolderName: "str" = None  #/< 파일이 위치한 폴더명
    self.m_strFileName: "str" = None  #/< 파일 이름 (폴더 제외)
    self.m_strUserID: "str" = None  #/< 유저 ID
    self.m_strFileDate: "str" = None  #/< 파일 생성 날짜 (20070130 형식)

#/ 실제 스레드로 작동하면서 작업을 처리하는 클래스
class CERSMWorker:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def ProcessErrReports(self) -> "bool": ...  #/< 에러 리포트 파일들의 처리를 수행한다.

    # protected:  (we are all consenting adults here)
    def GetListZipFiles(self, strFolderName) -> "bool": ...  #/< 폴더로부터 Zip파일을 가져와서 벡터를 생성한다.
    def GetUserIDFromZipFile(self, strZipFileName) -> "str": ...  #/< Zip파일로부터 유저 ID를 가져온다.
    def RenameZipFiles(self) -> "bool": ...  #/< ZipFile들의 이름을 변경한다.

    def Clear(self) -> None: ...  #/< 벡터내의 내용을 비운다.
    def GetTime(self) -> "string": ...  #/< 현재 시간을 문자열로 반환한다.

    # protected:  (we are all consenting adults here)
    list m_vecErrorReportFiles  #/< 에러 리포트 파일 구조체들의 벡터
