# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQTeleCastBoardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TMQTeleCastBoardGui.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from NtlPLGui import *  # noqa: F403 (it is fine)

class CTMQTeleCastBoardGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
