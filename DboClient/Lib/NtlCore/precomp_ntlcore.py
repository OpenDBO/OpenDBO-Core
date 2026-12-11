# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/precomp_ntlcore.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/precomp_ntlcore.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
