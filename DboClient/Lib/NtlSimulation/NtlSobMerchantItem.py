# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMerchantItem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMerchantItem.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
