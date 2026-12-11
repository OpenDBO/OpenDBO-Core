# -*- coding: utf-8 -*-
"""
DboClient/DirectShow/audevcod.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/DirectShow/audevcod.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#------------------------------------------------------------------------------
# File: AudEvCod.h
#
# Desc: List of Audio device error event codes and the expected params.
#
# Copyright (c) 1999 - 2001, Microsoft Corporation.  All rights reserved.
#------------------------------------------------------------------------------



# #ifndef __AUDEVCOD__  (preprocessor? i barely know her)
__AUDEVCOD__ = True


EC_SND_DEVICE_ERROR_BASE = 0x0200

class _tagSND_DEVICE_ERROR(IntEnum):

    SNDDEV_ERROR_Open = 1
    SNDDEV_ERROR_Close = 2
    SNDDEV_ERROR_GetCaps = 3
    SNDDEV_ERROR_PrepareHeader = 4
    SNDDEV_ERROR_UnprepareHeader = 5
    SNDDEV_ERROR_Reset = 6
    SNDDEV_ERROR_Restart = 7
    SNDDEV_ERROR_GetPosition = 8
    SNDDEV_ERROR_Write = 9
    SNDDEV_ERROR_Pause = 10
    SNDDEV_ERROR_Stop = 11
    SNDDEV_ERROR_Start = 12
    SNDDEV_ERROR_AddBuffer = 13
    SNDDEV_ERROR_Query = 14



# Sound device error event codes
# ==============================
#
# All audio device error events are always passed on to the application, and are
# never processed by the filter graph


EC_SNDDEV_IN_ERROR = (EC_SND_DEVICE_ERROR_BASE + 0x00)
EC_SNDDEV_OUT_ERROR = (EC_SND_DEVICE_ERROR_BASE + 0x01)
# Parameters: ( DWORD, DWORD)
# lParam1 is an enum SND_DEVICE_ERROR which notifies the app how the device was
# being accessed when the failure occurred.
#
# lParam2 is the error returned from the sound device call.
#

# #endif // __AUDEVCOD__
