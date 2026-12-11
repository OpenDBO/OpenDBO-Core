# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpptank/ptankprv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpptank/ptankprv.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     ptankprv.h
#
# Abstract : PTank plugin private header
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef PTANKPRV_H  (preprocessor? i barely know her)
PTANKPRV_H = True


# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)


# Warning messages
NOPOSMSG = True
(RWSTRING("No position specifed for PTank, rpPTANKDFLAGPOSITION added"))

POSANDMATMSG = True
(RWSTRING("rpPTANKDFLAGPOSITION and rpPTANKDFLAGMATRIX submited. \ rpPTANKDFLAGPOSITION is ignored"))

SIZANDMATMSG = True
(RWSTRING("rpPTANKDFLAGSIZE and rpPTANKDFLAGMATRIX submited. \ rpPTANKDFLAGSIZE is ignored"))

ROTANDMATMSG = True
(RWSTRING("rpPTANKDFLAGROTATE and rpPTANKDFLAGMATRIX submited. \ rpPTANKDFLAGROTATE is ignored"))

LOCKABORTMSG = True
(RWSTRING("Lock was aborted as data piece type is not supported"))


MATCONSCONFLICT = True
(RWSTRING("rpPTANKDFLAGMATRIX and rpPTANKDFLAGCNSMATRIX conflict"))

ROTCONSCONFLICT = True
(RWSTRING("rpPTANKDFLAG2DROTATE and rpPTANKDFLAGCNS2DROTATE conflict"))

VCOCONSCONFLICT = True
(RWSTRING("rpPTANKDFLAGVTXCOLOR and rpPTANKDFLAGCNSVTXCOLOR conflict"))

V2XCONSCONFLICT = True
(RWSTRING("rpPTANKDFLAGVTX2TEXCOORDS and rpPTANKDFLAGCNSVTX2TEXCOORDS conflict"))

V4XCONSCONFLICT = True
(RWSTRING("rpPTANKDFLAGVTX4TEXCOORDS and rpPTANKDFLAGCNSVTX4TEXCOORDS conflict"))


# --- Plugin API Functions ---

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Are normally in the platform files
    extern void *
    PTankOpen(void *object, RwInt32 __RWUNUSED__ offset, RwInt32 __RWUNUSED__ size)
    extern void *
    PTankClose(void *object, RwInt32 __RWUNUSED__ offset, RwInt32 __RWUNUSED__ size)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* PTANKPRV_H */
