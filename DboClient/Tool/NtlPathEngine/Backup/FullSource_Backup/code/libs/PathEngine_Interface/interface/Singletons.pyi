# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/Singletons.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/Singletons.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef SINGLETONS_INCLUDED  (preprocessor? i barely know her)
SINGLETONS_INCLUDED = True

cPathEngine = object  # forward declaration (python: "what is a forward declaration")
iPathEngine = object  # forward declaration (python: "what is a forward declaration")

class nSingletons:  # namespace (namespaces are just classes if you squint)

    def init_StandAlone() -> None: ...
    def shutDown_StandAlone() -> None: ...
    def isInitialised_StandAlone() -> "bool": ...

    def pathEngine() -> "cPathEngine": ...
    def pathEngineI() -> "iPathEngine": ...


# #endif
