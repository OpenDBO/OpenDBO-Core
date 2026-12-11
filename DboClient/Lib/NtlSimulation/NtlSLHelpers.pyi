# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLHelpers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLHelpers.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLHelpers.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 14
# Abstract		: simulation helpers
#
# Desc         :
#

# #ifndef __NTL_SLHELPERS_H__  (preprocessor? i barely know her)
__NTL_SLHELPERS_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLServerDeclear import *  # noqa: F403 (it is fine)

def Helper_GetSLEventDataSize(pMsg) -> "RwInt32": ...

# #endif
