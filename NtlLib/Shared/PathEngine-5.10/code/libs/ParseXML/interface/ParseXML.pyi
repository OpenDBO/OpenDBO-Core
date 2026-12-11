# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/ParseXML/interface/ParseXML.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/ParseXML/interface/ParseXML.h` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

iXMLHandler = object  # forward declaration (python: "what is a forward declaration")

def ParseXML(buffer, buffer_size, handler) -> "bool": ...
def ParseTokenisedXML(buffer, buffer_size, handler) -> "bool": ...

def ParseXML(format, buffer, buffer_size, handler) -> "bool": ...
