# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rplight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rplight.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# librw compatibility header for rplight.h

# #ifndef RPLIGHT_H  (preprocessor? i barely know her)
RPLIGHT_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# #endif // RPLIGHT_H
