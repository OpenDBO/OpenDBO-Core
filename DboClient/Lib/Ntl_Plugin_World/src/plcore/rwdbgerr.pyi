# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/rwdbgerr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/rwdbgerr.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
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
# to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Criterion Software Ltd.
#


# RWPUBLIC
RWECODE = lambda a,b: a,

# Construct an enum type with all the plugin error codes (for the app to use)
class RwErrorCodePlugin_errcore(IntEnum):
    from errcore.def import *  # noqa: F403 (it is fine)
    rwLASTERROR_errcore = RWFORCEENUMSIZEINT
RwErrorCodePlugin_errcore = enum RwErrorCodePlugin_errcore


# #undef RWECODE

# RWPUBLICEND

# #ifdef    __cplusplus  (preprocessor? i barely know her)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */
    RwChar *_rwdb_errcore(RwInt32 code, ...)
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */
