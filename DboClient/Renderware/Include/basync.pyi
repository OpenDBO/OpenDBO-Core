# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/basync.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/basync.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : basync.h                                                      *
# *
# Purpose : Lighting a world                                              *
# *

# #ifndef RWSYNC_H  (preprocessor? i barely know her)
RWSYNC_H = True

#
# Includes

from baframe import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# Function prototypes

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Sync all the dirty frames
    extern RwBool _rwFrameSyncDirty(void)

    # Syncing the LTMs in a hierarchy
    extern void _rwFrameSyncHierarchyLTM(RwFrame *frame)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWSYNC_H */
