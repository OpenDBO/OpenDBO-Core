# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/idfromstring.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/idfromstring.cpp` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     IdFromString.cpp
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
# Copyright (c) 2002 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

from precomp_ntlcore import *  # noqa: F403 (it is fine)
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
# 형석
# #include "memoryhandler.h"


##define RWS_CALLSTACKENABLE
##define RWS_TRACEENABLE

from debugmacros import *  # noqa: F403 (it is fine)

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # Generate a fairly unique Id from a string,useful where many string
    # compares can be rejected using the Id, where the Id's match the strings
    # are then compared. i.e. two identical strings share the same Id, two different
    # strings may share the same Id but it is unlikely.
    #
    # \param cptr A pointer to a string.
    #
    # \return Returns an Id generated from the string.
    #
    def GenerateUIntIdFromString(cptr) -> "RwUInt32":
        RWS_FUNCTION("RWS::GenerateUIntIdFromString")

        if not cptr:
            RWS_RETURN(0)

        ptr = RwChar(cptr)

        id = 0

        while *ptr != 0:
            id = (id<<1) ^ (RwUInt32(*ptr))

            ptr += 1

        RWS_RETURN(id)
