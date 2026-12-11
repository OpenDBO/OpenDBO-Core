# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLPatcherSys.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLPatcherSys.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLPatcherSys.h
# Author		:
# Copyright	: (주)NTL
# Date			:
# Abstract		:
#
# Desc         : Patch Data를 Patch를 한다. ( Download가 아님 )
#


# pragma once: Python only imports a module once, so this is now a feature


from patchwin import *  # noqa: F403 (it is fine)
from DLEventDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLPatcherSys
#
#////////////////////////////////////////////////////////////////////////


class CDLPatcherSys:
    # protected:  (we are all consenting adults here)
    class ePATCH_SYS_CUR_STATE(IntEnum):
        ePATCH_SYS_CUR_STATE_NORMAL = auto()
        ePATCH_SYS_CUR_STATE_WARNING = auto()
        ePATCH_SYS_CUR_STATE_ERROR = auto()

    # protected:  (we are all consenting adults here)
    self.s_byPatchCurState: "BYTE" = None
    self.s_bPendingDestroy: "bool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def DLMessageProc(self, eMsg, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoPatch(self, strDestPatchPath, strCurFullPatchFileName) -> "bool": ...

    def CallBack(self, Id, lpParm) -> "LPVOID CALLBACK": ...
