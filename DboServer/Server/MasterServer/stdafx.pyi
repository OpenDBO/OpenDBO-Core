# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/MasterServer/stdafx.h` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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


# TODO: reference additional headers your program requires here
from NtlBase import *  # noqa: F403 (it is fine)
