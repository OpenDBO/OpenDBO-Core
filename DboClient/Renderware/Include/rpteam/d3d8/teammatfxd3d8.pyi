# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teammatfxd3d8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teammatfxd3d8.h` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMMATFXD3D8_H  (preprocessor? i barely know her)
TEAMMATFXD3D8_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# #endif /* TEAMMATFXD3D8_H */
