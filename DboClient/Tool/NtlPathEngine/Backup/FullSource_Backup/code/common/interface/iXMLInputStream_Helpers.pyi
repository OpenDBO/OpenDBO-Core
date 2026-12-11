# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iXMLInputStream_Helpers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iXMLInputStream_Helpers.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
