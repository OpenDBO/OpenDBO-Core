# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboExtraErrorReport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboExtraErrorReport.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlXMLDoc import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief 추가 정보를 에러리포트에 기록하는 클래스
# \date 2007-01-25
# \author agebreak
class CDboExtraErrorReport(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Open(self) -> "RwBool": ...  #/< 파일을 오픈한다.
    def Save(self, szFileName) -> "RwBool": ...  #/< 파일을 기록하고 저장한다.

    def WriteInfo(self, szNodeName, szInfo) -> None: ...  #/< 파일에 정보를 기록한다.
    def WriteInfo(self, szNodeName, szInfo) -> None: ...  #/< 파일에 정보를 기록한다.
    def SetDXDiagLog(self) -> None: ...  #/< Dxdiag 로그를 기록한다.

    # protected:  (we are all consenting adults here)
    def SetIndent(self) -> "RwBool": ...  #/< XML에 스타일 시트를 적용한다. (indent.xls)

    # protected:  (we are all consenting adults here)
    self.m_pRootElem: "IXMLDOMElement" = None  #/< Root Element
