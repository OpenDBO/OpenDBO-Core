# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/GetWrapperPointerAccessFunction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/GetWrapperPointerAccessFunction.h` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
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

import windows  # surely this is on PyPI

def GetWrapperPointerAccessFunction(hi) -> "bool": ...
