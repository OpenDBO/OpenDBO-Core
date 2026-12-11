# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/XMLInputStreamToHandler.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/XMLInputStreamToHandler.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.XMLInputStreamToHandler import *  # noqa: F403 (it is fine)
from interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)

bool
def XMLInputStreamToHandler(is, enclosingElementAttributes, handler):
    handler.init(enclosingElementAttributes)
    currentHandler = &handler
    nestedLevel = 0
    while 1:
        nextElement = is.peekNextElement()
        if not is.good():
            return False
        if nextElement:
            const char *const* attributes = is.openNextElement()
            if not is.good():
                return False
            currentHandler = currentHandler.start(nextElement, attributes)
            nestedLevel += 1
        elif nestedLevel:
            currentHandler = currentHandler.end()
            is.closeElement()
            nestedLevel -= 1
        else:
            currentHandler.completed()
            return is.good()
