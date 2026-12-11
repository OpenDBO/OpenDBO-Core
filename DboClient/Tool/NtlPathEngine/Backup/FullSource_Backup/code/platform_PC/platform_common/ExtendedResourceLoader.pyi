# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/ExtendedResourceLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/ExtendedResourceLoader.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef EXTENDED_RESOURCE_LOADER_INCLUDED  (preprocessor? i barely know her)
EXTENDED_RESOURCE_LOADER_INCLUDED = True

from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)
from common.interface.iExtendedResourceLoader import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI
import stdio  # surely this is on PyPI

class cExtendedResourceLoader(iExtendedResourceLoader):
    def __init__(self):
        pass

    # public:  (we are all consenting adults here)

    def saveResource(self, filename, buffer, bufferSize) -> None:
        fullFileName = "..\\resource\\"
        fullFileName += filename
        SaveBinary(fullFileName.c_str(), buffer, bufferSize)
    def getDirectoryListing(self, path, listingBuffer, listingSize) -> None:
        fullPath = "..\\resource\\"
        fullPath += path
        fullPath += "\\*"

        listing: "list" = None
        bufferSize = 0
        listingSize = 0

        data: "WIN32_FIND_DATA" = None
        handle: "HANDLE" = None

        handle = FindFirstFile(fullPath.c_str(), data)
        assertD(handle != INVALID_HANDLE_VALUE)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if data.cFileName[0] == '.':
                if data.cFileName[1] == 0 or (data.cFileName[1] == '.' and data.cFileName[2] == 0):
                    continue
            if data.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                continue
            listing.push_back(data.cFileName)
            bufferSize += SizeL(listing.back()) + 1
            listingSize += 1
        while FindNextFile(handle, data):
            assertD(GetLastError() == ERROR_NO_MORE_FILES)
        result = char[bufferSize]
        i: "tSigned32" = None
        pos = 0
        for i in range(0, listingSize):
            j: "tSigned32" = None
            for j in range(0, listing[i].size()):
                result[pos += 1] = listing[i][j]
            result[pos += 1] = 0
        listingBuffer = char(result)

    def refInstance(self) -> "cExtendedResourceLoader":
        theInstance: "cExtendedResourceLoader" = None
        return theInstance

# #endif
