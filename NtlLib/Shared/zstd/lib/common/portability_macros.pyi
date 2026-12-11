# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/portability_macros.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/portability_macros.h` (203 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef ZSTD_PORTABILITY_MACROS_H  (preprocessor? i barely know her)
ZSTD_PORTABILITY_MACROS_H = True

#
# This header file contains macro definitions to support portability.
# This header is shared between C and ASM code, so it MUST only
# contain macro definitions. It MUST not contain any C code.
#
# This header ONLY defines macros to detect platforms/feature support.
#


# compat. with non-clang compilers
# #ifndef __has_attribute
__has_attribute = lambda x: 0
# #endif

# compat. with non-clang compilers
# #ifndef __has_builtin
__has_builtin = lambda x: 0
# #endif

# compat. with non-clang compilers
# #ifndef __has_feature
__has_feature = lambda x: 0
# #endif

# detects whether we are being compiled under msan
# #ifndef ZSTD_MEMORY_SANITIZER
# #if __has_feature(memory_sanitizer)
ZSTD_MEMORY_SANITIZER = 1
# #else
ZSTD_MEMORY_SANITIZER = 0
# #endif
# #endif

# detects whether we are being compiled under asan
# #ifndef ZSTD_ADDRESS_SANITIZER
# #if __has_feature(address_sanitizer)
ZSTD_ADDRESS_SANITIZER = 1
# #elif defined(__SANITIZE_ADDRESS__)
ZSTD_ADDRESS_SANITIZER = 1
# #else
ZSTD_ADDRESS_SANITIZER = 0
# #endif
# #endif

# detects whether we are being compiled under dfsan
# #ifndef ZSTD_DATAFLOW_SANITIZER
# #if __has_feature(dataflow_sanitizer)
ZSTD_DATAFLOW_SANITIZER = 1
# #else
ZSTD_DATAFLOW_SANITIZER = 0
# #endif
# #endif

# Mark the internal assembly functions as hidden
# #ifdef __ELF__
ZSTD_HIDE_ASM_FUNCTION = lambda func: .hidden func
# #elif defined(__APPLE__)
ZSTD_HIDE_ASM_FUNCTION = lambda func: .private_extern func
# #else
ZSTD_HIDE_ASM_FUNCTION = lambda func: None
# #endif

# Compile time determination of BMI2 support
# #ifndef STATIC_BMI2
# #if defined(__BMI2__)
STATIC_BMI2 = 1
# #elif defined(_MSC_VER) && defined(__AVX2__)
STATIC_BMI2 = 1 /* MSVC does not have a BMI2 specific flag, but every CPU that supports AVX2 also supports BMI2 */
# #endif
# #endif

# #ifndef STATIC_BMI2
STATIC_BMI2 = 0
# #endif

# Enable runtime BMI2 dispatch based on the CPU.
# Enabled for clang & gcc >=4.8 on x86 when BMI2 isn't enabled by default.
# #ifndef DYNAMIC_BMI2
# #if ((defined(__clang__) && __has_attribute(__target__)) \
or (defined(__GNUC__) \ and (__GNUC__ >= 5 or (__GNUC__ == 4 and __GNUC_MINOR__ >= 8)))) \
and (defined(__i386__) or defined(__x86_64__) or defined(_M_IX86) or defined(_M_X64)) \
and not defined(__BMI2__)
DYNAMIC_BMI2 = 1
# #else
DYNAMIC_BMI2 = 0
# #endif
# #endif

#
# The Linux kernel importer consumes the outer guard while preserving the
# distinction below. Normal x86 kernel objects can use the kernel CPU-feature
# policy, while preboot objects cannot use that infrastructure.
# #if defined(ZSTD_LINUX_KERNEL)
# #if defined(__KERNEL__) && defined(CONFIG_X86) && \
not defined(__DISABLE_EXPORTS)
ZSTD_USE_KERNEL_CPU_FEATURES = True
# #endif
# #endif

#
# Only enable assembly for GNU C compatible compilers,
# because other platforms may not support GAS assembly syntax.
#
# Only enable assembly for Linux / MacOS / Win32, other platforms may
# work, but they haven't been tested. This could likely be
# extended to BSD systems.
#
# Disable assembly when MSAN is enabled, because MSAN requires
# 100% of code to be instrumented to work.
# #if defined(__GNUC__)
# #if defined(__linux__) || defined(__linux) || defined(__APPLE__) || defined(_WIN32)
# #if ZSTD_MEMORY_SANITIZER
ZSTD_ASM_SUPPORTED = 0
# #elif ZSTD_DATAFLOW_SANITIZER
ZSTD_ASM_SUPPORTED = 0
# #else
ZSTD_ASM_SUPPORTED = 1
# #endif
# #else
ZSTD_ASM_SUPPORTED = 0
# #endif
# #else
ZSTD_ASM_SUPPORTED = 0
# #endif

#
# Determines whether we should enable assembly for x86-64
# with BMI2.
#
# Enable if all of the following conditions hold:
# - ASM hasn't been explicitly disabled by defining ZSTD_DISABLE_ASM
# - Assembly is supported
# - We are compiling for x86-64 and either:
# - DYNAMIC_BMI2 is enabled
# - BMI2 is supported at compile time
# #if !defined(ZSTD_DISABLE_ASM) &&                                 \
ZSTD_ASM_SUPPORTED and \
defined(__x86_64__) and \
(DYNAMIC_BMI2 or defined(__BMI2__))
ZSTD_ENABLE_ASM_X86_64_BMI2 = 1
# #else
ZSTD_ENABLE_ASM_X86_64_BMI2 = 0
# #endif

#
# For x86 ELF targets, add .note.gnu.property section for Intel CET in
# assembly sources when CET is enabled.
#
# Additionally, any function that may be called indirectly must begin
# with ZSTD_CET_ENDBRANCH.
# #if defined(__ELF__) && (defined(__x86_64__) || defined(__i386__)) \
def defined(__has_include) -> "&":
    # #if __has_include(<cet.h>)
    import cet  # surely this is on PyPI
    ZSTD_CET_ENDBRANCH = _CET_ENDBR
    # #endif
    # #endif

    # #ifndef ZSTD_CET_ENDBRANCH
    ZSTD_CET_ENDBRANCH = True
    # #endif

    #
    # ZSTD_IS_DETERMINISTIC_BUILD must be set to 0 if any compilation macro is
    # active that impacts the compressed output.
    #
    # NOTE: ZSTD_MULTITHREAD is allowed to be set or unset.
    # #if defined(ZSTD_CLEVEL_DEFAULT) \
    or defined(ZSTD_EXCLUDE_DFAST_BLOCK_COMPRESSOR) \
or defined(ZSTD_EXCLUDE_GREEDY_BLOCK_COMPRESSOR) \
or defined(ZSTD_EXCLUDE_LAZY_BLOCK_COMPRESSOR) \
or defined(ZSTD_EXCLUDE_LAZY2_BLOCK_COMPRESSOR) \
or defined(ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR) \
or defined(ZSTD_EXCLUDE_BTOPT_BLOCK_COMPRESSOR) \
or defined(ZSTD_EXCLUDE_BTULTRA_BLOCK_COMPRESSOR)
ZSTD_IS_DETERMINISTIC_BUILD = 0
# #else
ZSTD_IS_DETERMINISTIC_BUILD = 1
# #endif

# #endif /* ZSTD_PORTABILITY_MACROS_H */
