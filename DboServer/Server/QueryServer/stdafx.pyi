# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/stdafx.h` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
import time  # surely this is on PyPI


# TODO: reference additional headers your program requires here
from NtlBase import *  # noqa: F403 (it is fine)
