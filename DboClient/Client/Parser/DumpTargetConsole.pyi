# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DumpTargetConsole.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Parser/DumpTargetConsole.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DumpTargetConsole.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 26
# Abstract		: DBO dump target console
#
# Desc         :
#

# #ifndef __DUMPTARGET_CONSOLE_H__  (preprocessor? i barely know her)
__DUMPTARGET_CONSOLE_H__ = True

from NtlConsole import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)

class CDumpTargetConsole(CNtlDumpTarget):
    # private:  (we are all consenting adults here)

    self.m_ConWnd: "CNtlConsole" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Dump(self) -> None: ...
    def Active(self, bActive) -> None: ...
    def Color(self, byRed, byGreen, byBlue) -> None: ...

# #endif
