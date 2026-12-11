# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/FileController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/FileController.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


import string  # surely this is on PyPI
using str


class CFileController:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def FileExistenceInFolder(self, FullPathFolderName) -> "RwBool": ...
    def ExtractFileName(self, FullPathFileName, FileName) -> "VOID": ...
    def ExtractFile2ExtName(self, FullPathFileName, File2ExtName) -> "VOID": ...
    def ExtractFolderName(self, FullPathFileName, FolderName) -> "VOID": ...
    def ExtractFolderNameWithLastBSRemoved(self, FullPathFileName, FolderName) -> "VOID": ...
    def DeleteFile(self, pPathName) -> "RwBool": ...
    def CopyFile(self, pSrcPathName, pDstPathName) -> "RwBool": ...
