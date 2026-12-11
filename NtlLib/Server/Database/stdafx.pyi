# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/stdafx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/Database/stdafx.h` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

WIN32_LEAN_AND_MEAN = // Exclude rarely-used stuff from Windows headers


# TODO: reference additional headers your program requires here
from NtlBase import *  # noqa: F403 (it is fine)
