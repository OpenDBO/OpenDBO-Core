# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Finder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Finder.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Changer import *  # noqa: F403 (it is fine)


class CFinder(CChanger):
    # public:  (we are all consenting adults here)
    mapdef_FindList = dict

    @dataclass  # was a struct
    class sFIND_ENTITY:
        self.tId: "NTL_TS_T_ID" = None
        self.tgId: "NTL_TS_TG_ID" = None
        self.tcId: "NTL_TS_TC_ID" = None
        self.taId: "NTL_TS_TA_ID" = None
        self.strType: "CString" = None
        self.strAttr: "CString" = None

    vecdef_FindResultList = list

    # protected:  (we are all consenting adults here)
    self.m_defFindList: "mapdef_FindList" = None
    self.m_defFindResultList: "vecdef_FindResultList" = None


    # public:  (we are all consenting adults here)
    def __init__(self, pTSTrigger): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Entity(self, tID, tgID, tcID, strType, pAttr) -> "CString": ...

    # public:  (we are all consenting adults here)
    def AddFindEntity(self, strType) -> None: ...

    def GetFindResult(self) -> "vecdef_FindResultList":
        return &m_defFindResultList
