# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/SaveAnchorsAndPinnedShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/SaveAnchorsAndPinnedShapes.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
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

iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
iAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")

void
def SaveAnchorsAndPinnedShapes(toSave, xos): ...
