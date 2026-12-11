# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/bafrmlock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/bafrmlock.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# bafrmlock.h
#
# Lock around the dirty frame list, see bafrmlock.c

# #ifndef BAFRMLOCK_H  (preprocessor? i barely know her)
BAFRMLOCK_H = True

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void _rwFrameDirtyListLockOpen(void)
    extern void _rwFrameDirtyListLockClose(void)
    extern void _rwFrameDirtyListLock(void)
    extern void _rwFrameDirtyListUnlock(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* BAFRMLOCK_H */
