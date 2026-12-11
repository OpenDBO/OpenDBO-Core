# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/linux_shim/psapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/linux_shim/psapi.h` (5 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Linux stand-in for <psapi.h>: the server's Win32 surface comes from NtlPlatform.
# See NtlLib/Shared/NtlPlatform/NtlPlatform.h.
# pragma once: Python only imports a module once, so this is now a feature
from ...NtlPlatform import *  # noqa: F403 (it is fine)
