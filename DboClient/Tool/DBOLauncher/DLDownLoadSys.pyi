# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLDownLoadSys.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLDownLoadSys.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLDownLoadSys.h
# Author		:
# Copyright	: (주)NTL
# Date			:
# Abstract		:
#
# Desc         : Http Protocol 을 이용한 다운로드 시스템
#


# pragma once: Python only imports a module once, so this is now a feature


from DLEventDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLDownLoadSys
#
#////////////////////////////////////////////////////////////////////////


class CDLDownLoadSys:
    # protected:  (we are all consenting adults here)
    self.m_bPendingDestroy: "bool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def DLMessageProc(self, eMsg, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDownload(self, strServerName, strServerPath, strServerFileName, strClientPath, strClientFileName) -> "bool": ...
