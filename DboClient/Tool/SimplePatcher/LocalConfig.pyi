# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/LocalConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SimplePatcher/LocalConfig.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: LocalConfig.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# CLocalConfig
#
#////////////////////////////////////////////////////////////////////////


class CLocalConfig:
    # protected:  (we are all consenting adults here)
    self.m_strPatchFileName: "CString" = None
    self.m_strPatchFileVer: "CString" = None
    self.m_strPatchFileDate: "CString" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Load(self, strPath) -> "bool": ...

    def GetPatchFileName(self) -> "CString": ...
    def GetPatchFileVer(self) -> "CString": ...
    def GetPatchFileDate(self) -> "CString": ...
