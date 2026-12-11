# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/ToolData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/ToolData.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _TOOL_DATA_  (preprocessor? i barely know her)
_TOOL_DATA_ = True

from NtlPLCharacterAnimTable import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class SToolAnimData:
    self.pAnimData: "SAnimData" = None
    self.uiAnimKey: "int" = None
    def __init__(self):
        pAnimData = None
        uiAnimKey = 0

# #endif
