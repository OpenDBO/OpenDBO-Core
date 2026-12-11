# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlPatchServerConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlPatchServerConfig.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPatchServerConfig.h
# Author		: agebreak
# Copyright	: (주)NTL
# Date			: 2007. 10. 4.
# Abstract		:
#
# Desc         : Patch Server에 존재하는 PatchServerConfig.XML파일의 내용을 읽어서 분석하는 클래스
#
# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI

#/ 패치서버에 존재하는 PatchServerConfig.XML 파일의 내용을 읽어서 분석하는 파일
class CNtlPatchServerConfig:
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPatchServerConfig": ...
    def DeleteInstance(self) -> None: ...

    def LoadServerConfigFile(self, pszXMLFileName) -> "BOOL": ...  #/< XML 파일을 로딩한다.

    def GetPatchEnable(self) -> "BOOL":  #/< 패치 가능 유무를 반환한다.
        return m_bPatchEnable
    def GetPatchErrMsg(self) -> "str":  #/< 에러메시지를 반환한다.
        return m_strErrorMsg
    def GetFullVerServerIP(self) -> "str":  #/< 풀버전이 있는 서버의 IP를 반환한다.
        return m_strFullVerServerIP
    def GetFullVerServerFolder(self) -> "str":  #/< 풀버전이 있는 서버의 폴더경로를 반환한다.
        return m_strFullVerServerFolder

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNtlPatchServerConfig" = None

    self.m_bPatchEnable: "BOOL" = None
    self.m_strFullVerServerIP: "str" = None
    self.m_strFullVerServerFolder: "str" = None
    self.m_strErrorMsg: "str" = None
