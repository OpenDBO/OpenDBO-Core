# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/memoryhandler.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/memoryhandler.cpp` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     MemoryHandler.cpp
#
# Abstract : Memory handling and logging classes and functions.
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#
from precomp_ntlcore import *  # noqa: F403 (it is fine)
from memoryhandler import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
