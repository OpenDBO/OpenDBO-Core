# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rplogo/rplogo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rplogo/rplogo.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Logo plugin


#
#
# File :     rplogo.h
#
# Abstract : Add CSL Logo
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

# #ifndef RPLOGO_H  (preprocessor? i barely know her)
RPLOGO_H = True

#
# \defgroup rplogo RpLogo
# \ingroup 2dtools
#
# Logo Plugin for RenderWare Graphics.

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rplogo.rpe__________.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

# --- Global Structures ---

class RpLogoPosition(IntEnum):
    rpNALOGOPOSITION = 0
    rpLOGOTOP = auto()
    rpLOGOCENTER = auto()
    rpLOGOBOTTOM = auto()
    rpLOGOLEFT = auto()
    rpLOGORIGHT = auto()
    rpLOGOTOPLEFT = auto()
    rpLOGOTOPRIGHT = auto()
    rpLOGOBOTTOMLEFT = auto()
    rpLOGOBOTTOMRIGHT = auto()
    rpLOGOPOSITIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpLogoPosition = enum RpLogoPosition

# --- Plugin API Functions ---

# #ifdef    __cplusplus
extern "C"
    # #endif         /* __cplusplus */

    RwBool RpLogoPluginAttach(void)
    RwBool RpLogoSetPosition(RpLogoPosition pos)
    RpLogoPosition RpLogoGetPosition(void)
    RwBool RpLogoSetState(RwCamera * cam, RwBool state)
    RwBool RpLogoGetState(RwCamera * cam)
    RwRect *RpLogoGetRenderingRect(void)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# #endif         /* RPLOGO_H */
