# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/stdafx.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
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
from NtlBase import *  # noqa: F403 (it is fine)
