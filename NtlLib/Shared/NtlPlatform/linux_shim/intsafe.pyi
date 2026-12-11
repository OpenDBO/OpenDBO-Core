# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/linux_shim/intsafe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/linux_shim/intsafe.h` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Linux stand-in for <intsafe.h>: the server's Win32 surface comes from NtlPlatform.
# See NtlLib/Shared/NtlPlatform/NtlPlatform.h.
# pragma once: Python only imports a module once, so this is now a feature
from ...NtlPlatform import *  # noqa: F403 (it is fine)
