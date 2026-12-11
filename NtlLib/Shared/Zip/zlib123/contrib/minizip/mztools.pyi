# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/contrib/minizip/mztools.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/contrib/minizip/mztools.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Additional tools for Minizip
# Code: Xavier Roche '2004
# License: Same as ZLIB (www.gzip.org)

# #ifndef _zip_tools_H  (preprocessor? i barely know her)
_zip_tools_H = True

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # #ifndef _ZLIB_H
    from zlib import *  # noqa: F403 (it is fine)
    # #endif

    from unzip import *  # noqa: F403 (it is fine)

    # Repair a ZIP file (missing central directory)
    # file: file to recover
    # fileOut: output file after recovery
    # fileOutTmp: temporary file name used for recovery
    extern int ZEXPORT unzRepair(const char* file, const char* fileOut, const char* fileOutTmp, uLong* nRecovered, uLong* bytesRecovered)

    # #endif
