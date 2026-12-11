# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEditorMainControlBar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEditorMainControlBar.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef C_EDITOR_MAIN_CONTROL_BAR  (preprocessor? i barely know her)
C_EDITOR_MAIN_CONTROL_BAR = True

from CSizingTabControlBar import *  # noqa: F403 (it is fine)

class CEditorMainControlBar(CSizingTabControlBar):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AddViewes(self) -> "int": ...


# #endif //C_EDITOR_MAIN_CONTROL_BAR
