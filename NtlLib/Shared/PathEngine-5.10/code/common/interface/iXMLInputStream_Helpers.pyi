# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/interface/iXMLInputStream_Helpers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/interface/iXMLInputStream_Helpers.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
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
