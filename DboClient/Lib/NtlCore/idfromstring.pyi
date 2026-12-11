# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/idfromstring.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/idfromstring.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     IdFromString.h
#
# Abstract : Generates a fairly unique Id from a string, useful where many string
# compares can be rejected using the Id.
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

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # Utility functions used by the Game Framework core.
    #
    def GenerateUIntIdFromString(cptr) -> "RwUInt32": ...
