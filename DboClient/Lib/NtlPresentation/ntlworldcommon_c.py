# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldcommon_c.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldcommon.c` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldcommon_c
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : ntl world structure collection
#


#
# headers
from ntlworldcommon import *  # noqa: F403 (it is fine)


#
# global variables
NtlWorldGlobalOffset = -1
NtlWorldLocalOffset = -1
NtlWorldSectorLocalOffset = -1
NtlCommonTexCoord = None
D3D9NtlWorldSectorAtomicPipeline = None

NtlWorldParam: "sNtlWorldParam" = None
