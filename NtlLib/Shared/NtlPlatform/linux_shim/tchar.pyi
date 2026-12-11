# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/linux_shim/tchar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/linux_shim/tchar.h` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Linux stand-in for <tchar.h>: the server's Win32 surface comes from NtlPlatform.
# See NtlLib/Shared/NtlPlatform/NtlPlatform.h.
# pragma once: Python only imports a module once, so this is now a feature
from ...NtlPlatform import *  # noqa: F403 (it is fine)
