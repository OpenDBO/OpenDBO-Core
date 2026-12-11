# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternSystem.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternSystem.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ActionPatternSystem import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()


def Create(self) -> "bool":
    return m_cContainerActionPatternSet.Create()

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this
