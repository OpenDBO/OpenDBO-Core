# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrSaver.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrSaver.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCRSAVER_H_  (preprocessor? i barely know her)
_NTL_TSSCRSAVER_H_ = True


from NtlTSScrProperty import *  # noqa: F403 (it is fine)


CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrFactory = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrFactoryType = object  # forward declaration (python: "what is a forward declaration")


#
# Script saver


class CNtlTSScrSaver:
    # Declaration
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sOBJ_INFO:
        def __init__(self, pObjType):
            return

        self.pObj: "CNtlTSScrObject" = None
        self.pObjType: "CNtlTSScrFactoryType" = None
        self.Property: "CNtlTSScrProperty" = None

        list listChildren

    mapdef_ObjInfoList = dict
    mapdef_ObjInfoListMap = dict
    mapdef_Object_ObjInfo_MapList = dict

    # Member variables
    # public:  (we are all consenting adults here)
    self.m_pObjFactory: "CNtlTSScrFactory" = None
    self.m_defObjInfoListMap: "mapdef_ObjInfoListMap" = None
    self.m_defObjObjInfoMapList: "mapdef_Object_ObjInfo_MapList" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pObjFactory): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def Save(self, strScriptName, vecRootObjList) -> "bool": ...

    # Implementations
    # private:  (we are all consenting adults here)
    def MakeObjectInfoList(self, pRootObj) -> "bool": ...
    def BuildObjectInfoTree(self, pRootObj, defObjInfoList) -> "bool": ...
    def WriteToFile(self, strScriptName) -> "bool": ...
    def WriteObj(self, pFile, pstObjInfo, nDepth) -> "bool": ...


# #endif
