# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/linux_shim/intrin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/linux_shim/intrin.h` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Linux stand-in for <intrin.h>.
# pragma once: Python only imports a module once, so this is now a feature
import x86intrin  # surely this is on PyPI
from ...NtlPlatform import *  # noqa: F403 (it is fine)
