# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhsscheme.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhsscheme.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : nhsscheme.h                                                   *
# *
# Purpose : .                                                             *
# *

# #ifndef RTNHSSCHEME_H  (preprocessor? i barely know her)
RTNHSSCHEME_H = True

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from nhsworld import *  # noqa: F403 (it is fine)
from nhssplit import *  # noqa: F403 (it is fine)
from rtimport import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global types

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    _rtWorldImportGuidedKDStackPartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * status, void * userData)

    void: "extern" = None
    _rtWorldImportBuildSchemeCacheCleanUp(void)


    RwBool: "extern" = None
    _rtWorldImportCullMiddleMaterialBBox(RtWorldImportBuildSector *buildSector, RwBBox *materialBBox, RwBBox *newBBox, RwInt32 matIndex)

    RwReal: "extern" = None
    _rtWorldImportGuidedKDPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus * buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    _rtWorldImportFuzzyBalancedPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* RTNHSSPLIT_H */
