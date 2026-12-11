# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/AttrEntityMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/AttrEntityMng.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CAttr_Page = object  # forward declaration (python: "what is a forward declaration")


class CAttrEntityMng:
    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_OBJLIST = dict
    mapdef_OBJNAME = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defObjList: "mapdef_OBJLIST" = None
    self.m_defObjName: "mapdef_OBJNAME" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetPage(self, strType) -> "CAttr_Page": ...
    def GetName(self, strType) -> "CString": ...


def GetAttrEntityMng() -> "CAttrEntityMng": ...
