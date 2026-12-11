# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpgeometry.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpgeometry.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# librw compatibility header for rpgeometry.h

# #ifndef RPGEOMETRY_H  (preprocessor? i barely know her)
RPGEOMETRY_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# #endif // RPGEOMETRY_H
