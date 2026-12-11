# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/interface/iExtendedResourceLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/interface/iExtendedResourceLoader.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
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

# #ifndef I_EXTENDED_RESOURCE_LOADER_INCLUDED  (preprocessor? i barely know her)
I_EXTENDED_RESOURCE_LOADER_INCLUDED = True

class iExtendedResourceLoader:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    @abstractmethod
    def saveResource(self, filename, buffer, bufferSize) -> None: ...
    @abstractmethod
    def getDirectoryListing(self, path, listing, listingSize) -> None: ...

# #endif
