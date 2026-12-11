# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PersistenceMacro.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PersistenceMacro.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef PERSISTENCEMACRO_INCLUDED  (preprocessor? i barely know her)
PERSISTENCEMACRO_INCLUDED = True

iInSerialiser = object  # forward declaration (python: "what is a forward declaration")
iOutSerialiser = object  # forward declaration (python: "what is a forward declaration")
PERSISTENCE = lambda classname: None
# friend void Load(classname&,iInSerialiser*); \  (python has no friends)
# friend void Save(const classname&,iOutSerialiser*)  (python has no friends)

# #endif
