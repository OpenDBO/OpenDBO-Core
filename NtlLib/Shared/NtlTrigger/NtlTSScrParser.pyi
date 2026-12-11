# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrParser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrParser.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCRPARSER_H_  (preprocessor? i barely know her)
_NTL_TSSCRPARSER_H_ = True


from NtlTSScrProperty import *  # noqa: F403 (it is fine)


CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrFactory = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrFactoryType = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrTokenizer = object  # forward declaration (python: "what is a forward declaration")


#
# Script parser


class CNtlTSScrParser:
    # Declaration
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sOBJ_INFO:
        def __init__(self, pObjType):
            return

        self.strName: "str" = None
        self.strType: "str" = None
        self.pObj: "CNtlTSScrObject" = None
        self.pObjType: "CNtlTSScrFactoryType" = None
        self.Property: "CNtlTSScrProperty" = None

        list listChildren

    mapdef_ObjMap = dict
    mmapdef_ObjSortMap = std.multimap<int, sOBJ_INFO>
    pairdef_VariablePair = std.pair<str, str>
    listdef_GlobalList = list

    # Member variables
    # private:  (we are all consenting adults here)
    self.m_pObjFactory: "CNtlTSScrFactory" = None

    self.m_pBuff: "char" = None
    self.m_nSize: "int" = None

    self.m_defObjMap: "mapdef_ObjMap" = None
    self.m_defObjSortedMap: "mmapdef_ObjSortMap" = None
    self.m_defGlobalList: "listdef_GlobalList" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pObjFactory):
        return
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def GetObjs(self) -> "mapdef_ObjMap":
        return m_defObjMap
    def GetSortedObjs(self) -> "mmapdef_ObjSortMap":
        return m_defObjSortedMap
    def GetGlobalList(self) -> "listdef_GlobalList":
        return m_defGlobalList

    def Parsing(self, strScriptName, vecCreatedRootObjList) -> "bool": ...
    def Parsing(self, strScriptName, pBuff, nSize, vecCreatedRootObjList) -> "bool": ...

    # Implementations
    # private:  (we are all consenting adults here)
    def Parsing(self, pLexer) -> "bool": ...
    def Building(self, vecCreatedRootObjList) -> "bool": ...


# #endif
