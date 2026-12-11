# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DumpTargetFile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Parser/DumpTargetFile.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DumpTargetFile.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 26
# Abstract		: DBO dump target file
#
# Desc         :
#

# #ifndef __DUMPTARGET_FILE_H__  (preprocessor? i barely know her)
__DUMPTARGET_FILE_H__ = True

from NtlConsole import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)

class CDumpTargetFile(CNtlDumpTarget):
    # private:  (we are all consenting adults here)

    self.m_pcFileName = [None] * 250  # was char[250]  #/ Dump File Name		woosungs_test 20090804

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Dump(self) -> None: ...
    def Active(self, bActive) -> None: ...
    #/ access
    def GetDumpFileName(self) -> "char":
        return m_pcFileName
    def SetDumpFileName(self, pcFileName) -> None: ...

# #endif
