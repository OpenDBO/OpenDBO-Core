# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSMng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSMng.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from DboTSCore import *  # noqa: F403 (it is fine)


CTSTrigger = object  # forward declaration (python: "what is a forward declaration")


class CTSMng(CDboTSMain):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def CreateTrigger(self, pTSTrigger) -> "CNtlTSTrigger": ...
    def DeleteTrigger(self, pNTLTrigger) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def LoadLog(self) -> "bool": ...
    def UnloadLog(self) -> None: ...

    def LoadFactories(self) -> "bool": ...
    def UnloadFactories(self) -> None: ...

    def LoadScripts(self) -> "bool":
        return True
    def UnloadAllScripts(self) -> None:
        return

    def LoadEventMappers(self) -> "bool":
        return True
    def UnloadEventMappers(self) -> None:
        return

    def LoadRecv(self) -> "bool":
        return True
    def UnloadRecv(self) -> None:
        return
