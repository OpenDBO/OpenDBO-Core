# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/NtlClientService.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/NtlClientService.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlClientService.h
# Abstract		: Stand-in for the original NCS-style publisher/service
# abstraction, which was not part of this source drop.
# This fork only targets the NTL/Dev publisher, so the
# interface below always resolves to that publisher.
#


# pragma once: Python only imports a module once, so this is now a feature


class eDBO_SERVICE_PUBLISHER(IntEnum):
    eDBO_SERVICE_PUBLISHER_NTL = 0
    eDBO_SERVICE_PUBLISHER_CJI_KOR = auto()


class INtlClientService:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass

    @abstractmethod
    def Begin(self, szServiceCmd) -> "bool": ...
    @abstractmethod
    def End(self) -> None: ...
    @abstractmethod
    def GetPublisherID(self) -> "int": ...

def GetServiceInterface() -> "INtlClientService": ...
