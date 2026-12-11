# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/precomp_trigger.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/precomp_trigger.cpp` (4 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
