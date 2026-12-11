# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEPropContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEPropContainer.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from ntlplpropertycontainer import *  # noqa: F403 (it is fine)

class CNtlWEPropContainer(CNtlPLPropertyContainer):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Load(self, pFileName) -> "RwBool": ...
