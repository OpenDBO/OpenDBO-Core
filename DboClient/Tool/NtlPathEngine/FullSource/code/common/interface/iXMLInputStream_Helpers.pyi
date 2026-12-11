# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/interface/iXMLInputStream_Helpers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/interface/iXMLInputStream_Helpers.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_XML_OUTPUT_STREAM__HELPERS_INCLUDED  (preprocessor? i barely know her)
I_XML_OUTPUT_STREAM__HELPERS_INCLUDED = True

from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

bool: "inline" = None
def SkipElementsUntil(is, tag):
    nextElement = is.peekNextElement()
    while nextElement and strcmp(nextElement, tag):
        is.skipNextElement()
        nextElement = is.peekNextElement()
    return nextElement != 0

# #endif
