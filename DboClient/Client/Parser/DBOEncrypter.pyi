# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DBOEncrypter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Parser/DBOEncrypter.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from DboGlobal import *  # noqa: F403 (it is fine)

#/ DBO 관련 컨피그및 스크립트 파일들을 암호화/복호화 하는 클래스
class CDBOEncrypter:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # ConfigOptions.Xml
    def EncryptConfig(self, szFilePath) -> "RwBool": ...  #/< Config 파일을 Encrypt한다.
    def DecryptConfig(self, pConfigData, szFilePath) -> "RwBool": ...  #/< Config 파일을 Decrypt한다.

    # Lua 컴파일
    def CompileLuaFiles(self) -> "RwBool": ...  #/< Script 폴더안에 있는 모든 Lua 파일들을 컴파일한다.

    # protected:  (we are all consenting adults here)


    # ConfigOptions.Xml
    def LoadConfigOptions(self, pConfigData, szFilePath) -> "RwBool": ...  #/< Config 파일을 Load 한다.
    def SaveConfigOptions(self, pConfigData, szDestPath, szCryptPassword) -> "RwBool": ...

    # protected:  (we are all consenting adults here)


def GetDBOEncrypter() -> "CDBOEncrypter":
    dboEnctyper: "CDBOEncrypter" = None

    return &dboEnctyper
