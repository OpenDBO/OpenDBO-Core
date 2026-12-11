# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/bmi2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/bmi2.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

# #ifndef ZSTD_BMI2_H  (preprocessor? i barely know her)
ZSTD_BMI2_H = True

from portability_macros import *  # noqa: F403 (it is fine)

# #if defined(ZSTD_USE_KERNEL_CPU_FEATURES)
import asm.cpufeature  # surely this is on PyPI
# #endif

#
# Select between the BMI2 and default implementations at the final dispatch
# site. Integrations may ignore the caller-provided hint and consult their own
# CPU-feature policy instead.
#
# ZSTD_USE_BMI2() may not evaluate its argument. ZSTD_SET_BMI2() may not
# evaluate its value argument, which avoids executing the userspace CPUID
# probe when the integration supplies the dispatch decision.
# #if !DYNAMIC_BMI2
ZSTD_USE_BMI2 = lambda bmi2: 0
ZSTD_SET_BMI2 = lambda state, value: do { } while (0)
# #elif defined(ZSTD_USE_KERNEL_CPU_FEATURES)
ZSTD_USE_BMI2 = lambda bmi2: cpu_feature_enabled(X86_FEATURE_BMI2)
ZSTD_SET_BMI2 = lambda state, value: do { (state) = 0; } while (0)
# #else
ZSTD_USE_BMI2 = lambda bmi2: (bmi2)
ZSTD_SET_BMI2 = lambda state, value: do { (state) = (value); } while (0)
# #endif

# #endif /* ZSTD_BMI2_H */
