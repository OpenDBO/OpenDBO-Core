# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFlasher/precomp_ntlflasher.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFlasher/precomp_ntlflasher.cpp` (1 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlflasher import *  # noqa: F403 (it is fine)
