# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/ResourceLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/ResourceLoader.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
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

# #ifndef RESOURCE_LOADER_INCLUDED  (preprocessor? i barely know her)
RESOURCE_LOADER_INCLUDED = True

from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)
from common.interface.iResourceLoader import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

class cResourceLoader(iResourceLoader):
    def __init__(self):
        pass

    # public:  (we are all consenting adults here)

    def loadResource(self, filename, buffer, bufferSize) -> None:
        fullFileName = "..\\resource\\"
        fullFileName += filename
        buffer = LoadBinary_AllocatedBuffer(fullFileName.c_str(), bufferSize)
    def freeBuffer(self, buffer) -> None:
        del buffer

    def refInstance(self) -> "cResourceLoader":
        theInstance: "cResourceLoader" = None
        return theInstance

# #endif
