# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/Content_Processing_3D_Demo/OperandsLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/Content_Processing_3D_Demo/OperandsLoader.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONTENT_PROCESSING_3D_DEMO__OPERANDS_LOADER_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D_DEMO__OPERANDS_LOADER_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)

class cOperandsLoader(iXMLHandler):
    # public:  (we are all consenting adults here)

    list > _operands

    # iXMLHandler

    iXMLHandler*
    def element(self, el, attr):
        if strcmp(el, "obstacle3D") == 0:
            _operands.push_back(list())
            return self
        if strcmp(el, "point3D") == 0:
            assertD(not _operands.empty())
            _operands.back().push_back(ValueAsLong(attr, "x"))
            _operands.back().push_back(ValueAsLong(attr, "y"))
            _operands.back().push_back(ValueAsLong(attr, "z"))
            return 0
        return self

# #endif
