# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPlLightProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPlLightProperty.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef __NTL_PLOBJECT_PROPERTY_H__  (preprocessor? i barely know her)
__NTL_PLOBJECT_PROPERTY_H__ = True

import string  # surely this is on PyPI
from NtlPLProperty import *  # noqa: F403 (it is fine)

class CNtlPLLightProperty(CNtlPLProperty):
    # public:  (we are all consenting adults here)

    self.m_strVer: "int" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...

# #endif //__NTL_PLOBJECT_PROPERTY_H__
