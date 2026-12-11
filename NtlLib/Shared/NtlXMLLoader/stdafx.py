# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlXMLLoader/stdafx.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlXMLLoader/stdafx.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# NtlXMLLoader.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)

# TODO: reference any additional headers you need in STDAFX.H
# and not in this file
