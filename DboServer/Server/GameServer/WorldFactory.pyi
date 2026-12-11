# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldFactory.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_FACTORY_H__  (preprocessor? i barely know her)
__WORLD_FACTORY_H__ = True


CWorld = object  # forward declaration (python: "what is a forward declaration")

class CWorldFactory:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self) -> "CWorld": ...  #not sure
    def Destroy(self, pWorld) -> None: ...




# #endif
