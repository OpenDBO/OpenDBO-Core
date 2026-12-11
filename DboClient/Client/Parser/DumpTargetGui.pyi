# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DumpTargetGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Parser/DumpTargetGui.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DumpTargetGui.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 26
# Abstract		: DBO dump target graphic user interface
#
# Desc         :
#

# #ifndef __DUMPTARGET_GUI_H__  (preprocessor? i barely know her)
__DUMPTARGET_GUI_H__ = True

from NtlConsole import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)

CDumpGui = object  # forward declaration (python: "what is a forward declaration")

class CDumpTargetGui(CNtlDumpTarget):
    # private:  (we are all consenting adults here)

    self.m_pDumpGui: "CDumpGui" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Dump(self) -> None: ...
    def Active(self, bActive) -> None: ...
    def Color(self, byRed, byGreen, byBlue) -> None: ...

# #endif
