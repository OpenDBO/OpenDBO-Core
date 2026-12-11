# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldLight_Cube.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldLight_Cube.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
