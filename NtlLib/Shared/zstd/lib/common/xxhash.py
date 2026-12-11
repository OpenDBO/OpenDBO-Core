# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/xxhash.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/xxhash.c` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# xxHash - Extremely Fast Hash algorithm
# Copyright (c) Yann Collet - Meta Platforms, Inc
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

#
# xxhash.c instantiates functions defined in xxhash.h

XXH_STATIC_LINKING_ONLY = /* access advanced declarations */
XXH_IMPLEMENTATION = /* access definitions */

from xxhash import *  # noqa: F403 (it is fine)
