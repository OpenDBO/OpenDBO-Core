# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/RandomSeed.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/RandomSeed.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON_RANDOM_SEED_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_RANDOM_SEED_INCLUDED = True

#// headered here to avoid inclusion of windows.h
#__declspec(dllimport) tUnsigned32 __stdcall timeGetTime(void);
#
#namespace nPlatformCommon
#{
#
#tUnsigned32
#generateRandomSeed()
#{
#    tUnsigned32 result = timeGetTime();
#    return result;
#}
#
#}

from platform_common.Timer import *  # noqa: F403 (it is fine)

class nPlatformCommon:  # namespace (namespaces are just classes if you squint)

    tUnsigned32
    generateRandomSeed()
        tUnsigned32 high, low
        DoRDTSC(high, low)
        return low


# #endif
