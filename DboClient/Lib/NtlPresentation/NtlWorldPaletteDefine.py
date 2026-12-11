# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldPaletteDefine.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldPaletteDefine.cpp` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldpalettedefine import *  # noqa: F403 (it is fine)

g_PaletteMode = ePM_DEFAULT
g_MapEditMode = eMEM_RAISE
g_ObjEditMode = eOEM_IDLE
g_WaterEditMode = eWEM_IDLE
g_SpawnEditMode = eSEM_IDLE
