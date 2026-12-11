# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlTokenOption.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlTokenOption.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
