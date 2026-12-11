# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSUtil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSUtil.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Table import *  # noqa: F403 (it is fine)


CTableContainer = object  # forward declaration (python: "what is a forward declaration")


def CreateTableContainer(pPath, eLoadingMethod) -> "CTableContainer": ...
def DeleteTableContainer(pTblContainer) -> None: ...
