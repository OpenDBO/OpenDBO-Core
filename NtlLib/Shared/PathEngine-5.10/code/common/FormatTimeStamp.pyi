# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/FormatTimeStamp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/FormatTimeStamp.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.ToAndFromByteBuffer import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
import time  # surely this is on PyPI

inline str
def FormatTimeStamp(timeStamp):
    afterPoint = UnsignedFromByteBuffer(timeStamp, 2)
    seconds = UnsignedFromByteBuffer(timeStamp + 2, 4)

    time = tSigned32(seconds)  #.. fails in 2038
    struct tm* t = localtime(time)  #.. might not be threadsafe on some platforms

    buffer = [None] * 100  # was char[100]
    strftime(buffer, len(buffer), "%Y %A %d %H:%M:%S", t)

    milliseconds = float(afterPoint) / 65.536

    os: "std.ostringstream" = None
    os << buffer << " "
    os.fill('0')
    os.width(3)
    os << tSigned32(milliseconds)
    return os.str()
