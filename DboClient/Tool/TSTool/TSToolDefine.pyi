# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSToolDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSToolDefine.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TSToolDefine.h
#


# pragma once: Python only imports a module once, so this is now a feature


#
# Version


class AnonymousEnum6844(IntEnum):
    eTS_VERSION = 0


#
# Select group type

class eSEL_GROUP_TYPE(IntEnum):
    eSEL_GROUP_TYPE_MAIN = auto()
    eSEL_GROUP_TYPE_EXCEPTION = auto()

    eSEL_GROUP_TYPE_INVALID = 0xffffffff


#
# Shapes


HSHAPE = int
