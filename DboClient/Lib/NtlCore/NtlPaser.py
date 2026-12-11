# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlPaser.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlPaser.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
