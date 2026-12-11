# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLLocalConfig.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLLocalConfig.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLLocalConfig.h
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
# CDLLocalConfig
#
#////////////////////////////////////////////////////////////////////////


class CDLLocalConfig:
    # protected:  (we are all consenting adults here)
    self.m_strInitConnectionIP: "CString" = None  # 런처 초기 접속 서버 IP
    self.m_strInitConnectionPath: "CString" = None  # 런처 초기 접속 서버 Path
    self.m_strInitConnectionFileName: "CString" = None  # 런처 초기 접속 서버 FileName

    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Load(self, strPath) -> "bool": ...

    def GetInitConnectionSvrIP(self) -> "CString": ...
    def GetInitConnectionSvrPath(self) -> "CString": ...
    def GetInitConnectionSvrFileName(self) -> "CString": ...


g_clDLLocalConfig: "CDLLocalConfig" = None
