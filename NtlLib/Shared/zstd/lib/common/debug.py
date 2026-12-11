# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/debug.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/debug.c` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# debug
# Part of FSE library
# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# You can contact the author at :
# - Source repository : https://github.com/Cyan4973/FiniteStateEntropy
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.


#
# This module only hosts one global variable
# which can be used to dynamically influence the verbosity of traces,
# such as DEBUGLOG and RAWLOG

from debug import *  # noqa: F403 (it is fine)

# #if !defined(ZSTD_LINUX_KERNEL) || (DEBUGLEVEL>=2)  (preprocessor? i barely know her)
# We only use this when DEBUGLEVEL>=2, but we get -Werror=pedantic errors if a
# translation unit is empty. So remove this from Linux kernel builds, but
# otherwise just leave it in.
g_debuglevel = DEBUGLEVEL
# #endif
