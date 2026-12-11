# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/SaveAnchorsAndPinnedShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/SaveAnchorsAndPinnedShapes.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
