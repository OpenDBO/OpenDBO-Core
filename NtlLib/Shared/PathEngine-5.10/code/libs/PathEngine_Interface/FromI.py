# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/FromI.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/FromI.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from FromI import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)

iPathEngine*
def ToI(ptr):
    return ptr
