# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPDef.h` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

FILTER_CONFIG = L"Config File(*.xml)|*.xml||"

##define ONLY_GRAPHIC_PANE               ///< 그래픽 설정만 보이게 컴파일하는 옵션
