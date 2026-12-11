# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DumpGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DumpGui.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DumpGui.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 27
# Abstract		: DBO dump gui.
#
# Desc         :
#

# #ifndef __DUMP_GUI_H__  (preprocessor? i barely know her)
__DUMP_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)

class CDumpGui(CNtlPLGui):
    # private:  (we are all consenting adults here)

    self.m_poutDisplay: "gui.COutputBox" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetDialog(self) -> "gui.CDialog": ...
    def GetOutputBox(self) -> "gui.COutputBox": ...

    # signal function
    # public:  (we are all consenting adults here)


# #endif
