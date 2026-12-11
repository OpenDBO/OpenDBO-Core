# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/RemapEntry.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/RemapEntry.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)

# template <class T> class iMeshTranslator  (duck typing has entered the chat)

void
def RemapEntry(translator, entry, entryLine, remappedEntry): ...
