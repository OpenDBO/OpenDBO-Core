# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathCS.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathCS.cpp` (2 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathCS import *  # noqa: F403 (it is fine)
