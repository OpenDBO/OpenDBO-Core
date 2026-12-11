# -*- coding: utf-8 -*-
"""
DboClient/Tool/SoundEnvironment/precomp_soundenvironment.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SoundEnvironment/precomp_soundenvironment.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# precomp_soundenvironment.h : the precompiled header of SoundEnvironment
#

# pragma once: Python only imports a module once, so this is now a feature


WIN32_LEAN_AND_MEAN = // Exclude rarely-used stuff from Windows headers
import stdio  # surely this is on PyPI
import tchar  # surely this is on PyPI

# FMOD (the client's FMOD Core, Lib\NtlSound\fmod)
from fmod import *  # noqa: F403 (it is fine)
from fmod_errors import *  # noqa: F403 (it is fine)
