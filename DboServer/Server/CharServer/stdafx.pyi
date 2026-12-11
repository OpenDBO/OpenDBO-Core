# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/stdafx.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


##define WIN32_LEAN_AND_MEAN		// Exclude rarely-used stuff from Windows headers
_WINSOCK_DEPRECATED_NO_WARNINGS = True

import tchar  # surely this is on PyPI
import stdio  # surely this is on PyPI
import ctime  # surely this is on PyPI

import set  # surely this is on PyPI


# TODO: reference additional headers your program requires here
from NtlBase import *  # noqa: F403 (it is fine)
