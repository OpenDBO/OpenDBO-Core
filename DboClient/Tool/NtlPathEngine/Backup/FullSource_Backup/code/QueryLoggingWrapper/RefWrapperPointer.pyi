# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/RefWrapperPointer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/RefWrapperPointer.h` (14 lines of C++)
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
# Copyright (c) 2005-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")

def RefWrapperPointer(interfaceIndex, interfacePointer) -> "iAPIObjectWrapper": ...
