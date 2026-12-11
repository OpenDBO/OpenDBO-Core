# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/stdafx.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.h : include file for standard system include files,
# or project specific include files that are used frequently, but
# are changed infrequently
#

# pragma once: Python only imports a module once, so this is now a feature


WIN32_LEAN_AND_MEAN = // Exclude rarely-used stuff from Windows headers



# TODO: reference additional headers your program requires here

from NtlSharedCommon import *  # noqa: F403 (it is fine)
