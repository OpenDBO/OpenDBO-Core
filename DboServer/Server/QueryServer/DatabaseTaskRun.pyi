# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/DatabaseTaskRun.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/DatabaseTaskRun.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlThread import *  # noqa: F403 (it is fine)


class CDatabaseTaskRun(CNtlRunObject):
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "int": ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Run(self) -> None: ...

    def Close(self) -> None: ...

#-----------------------------------------------------------------------------------
