# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageDefine.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageDefine.cpp` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlStorageDefine import *  # noqa: F403 (it is fine)

g_acNtlStorageTypeString = [  # initializer list, now a list
    "[ACCOUNT]",
    "[GRAPHIC]",
    "[SOUND]",
    "[GAMEINFO]",
    "[ETC]",
    "[CHAT]",
    "[SCOUTER]",
    "[QUEST]",
    "[CHARACTER]",
    "[CHARACTER_ETC]",
    "[SCOUTER]",
    "[SYSTEM_ETC]",
    "[EXTRAFILTER]" ],
