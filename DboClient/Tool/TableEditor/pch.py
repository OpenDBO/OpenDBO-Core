# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/pch.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/pch.cpp` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pch.cpp: source file corresponding to the pre-compiled header

from pch import *  # noqa: F403 (it is fine)

# When you are using pre-compiled headers, this source file is necessary for compilation to succeed.
