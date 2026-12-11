# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/NtlPluginWorldGlobal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/NtlPluginWorldGlobal.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_PLUGIN_WORLD_GLOBAL_H  (preprocessor? i barely know her)
NTL_PLUGIN_WORLD_GLOBAL_H = True

from rwplcore import *  # noqa: F403 (it is fine)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    NTL_DDS_MIPMAP_SKIP_CNT: "RwUInt32" = None

    extern void SetNtlDDSMipmapSkipCnt(RwUInt32 uiSkipCnt)
    extern RwUInt32 GetNtlDDSMipmapSkipCnt()

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# #endif /*NTL_PLUGIN_WORLD_GLOBAL_H*/
