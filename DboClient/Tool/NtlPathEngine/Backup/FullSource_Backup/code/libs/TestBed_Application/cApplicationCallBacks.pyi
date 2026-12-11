# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cApplicationCallBacks.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cApplicationCallBacks.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __C_APPLICATION_CALLBACKS_H__  (preprocessor? i barely know her)
__C_APPLICATION_CALLBACKS_H__ = True

from cOSInterface import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI
import windows  # surely this is on PyPI
import stdio  # surely this is on PyPI

class cConfig:
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "cConfig":
        instance: "cConfig" = None
        return instance

    self.useDInput: "bool" = None
    self.sizeX: "tSigned32" = None
    self.sizeY: "tSigned32" = None

    def __init__(self): ...

class cApplicationCallBacks(iApplicationCallBacks):
    # public:  (we are all consenting adults here)
    def __init__(self, hWnd): ...
    def __del__(self):
        pass

    def isMinimised(self) -> "bool": ...
    def update(self) -> None: ...
    def update_DontBeginScene(self) -> None: ...
    def update_Redraw(self) -> None: ...
    def beginScene(self) -> None: ...
    def exit(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.hWnd: "HWND" = None

# #endif
