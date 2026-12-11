# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/precomp_ntlsimulation.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/precomp_ntlsimulation.cpp` (2 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
