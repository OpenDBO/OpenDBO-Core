# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/stdafx.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/stdafx.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# NtlSystem.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)

# TODO: reference any additional headers you need in STDAFX.H
# and not in this file
