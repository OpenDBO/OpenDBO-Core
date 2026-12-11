# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlPatchXmlSave.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlPatchXmlSave.h` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlXMLDoc import *  # noqa: F403 (it is fine)

class CNtlPatchXmlSave(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_pElemRoot: "IXMLDOMElement" = None  #/< Root Element

    # public:  (we are all consenting adults here)
    def SaveCurVersion(self, pszClientVersion, pszDate, pszLauncherVersion, pszFullPathFileName) -> "BOOL": ...
