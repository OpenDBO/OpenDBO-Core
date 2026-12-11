# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQTeleCastMsgGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TMQTeleCastMsgGui.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from NtlPLGui import *  # noqa: F403 (it is fine)

class CTMQTeleCastMsgGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    # public:  (we are all consenting adults here)
    def __del__(self): ...
