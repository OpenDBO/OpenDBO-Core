# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtfsyst/win/fsystplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtfsyst/win/fsystplatform.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#

#
#
# fsystplatform.h
#
# Copyright (C) 2001 Criterion Technologies.
#
# Purpose: Windows specific include for fsyst
#
# #ifndef FSYSTPLATFORM_H  (preprocessor? i barely know her)
FSYSTPLATFORM_H = True

# RWPUBLIC
from rtfswin import *  # noqa: F403 (it is fine)

section: "CRITICAL_SECTION" = None

RTFS_INITIALIZE_INTERRUPT_HANDLING = InitializeCriticalSection(section)
RTFS_DISABLE_INTERRUPT = EnterCriticalSection(section)
RTFS_ENABLE_INTERRUPT = LeaveCriticalSection(section)
RTFS_SHUTDOWN_INTERRUPT_HANDLING = DeleteCriticalSection(section)

# RWPUBLICEND

# #endif /* FSYSTPLATFORM_H */
