# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/precomp_ntlframework.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/precomp_ntlframework.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlframework import *  # noqa: F403 (it is fine)
