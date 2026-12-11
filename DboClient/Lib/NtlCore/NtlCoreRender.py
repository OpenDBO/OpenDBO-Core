# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCoreRender.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCoreRender.cpp` (2 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlCoreRender import *  # noqa: F403 (it is fine)
