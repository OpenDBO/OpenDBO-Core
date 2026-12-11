# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/NtlClientService.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/NtlClientService.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlClientService import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    class CNtlClientService(INtlClientService):
        # public:  (we are all consenting adults here)
        def Begin(self, szServiceCmd) -> "bool":
            return True

        def End(self) -> None:
            pass  # TODO(snake): port the rest of this

        def GetPublisherID(self) -> "int":
            return eDBO_SERVICE_PUBLISHER_NTL

def GetServiceInterface() -> "INtlClientService":
    s_clService: "CNtlClientService" = None

    return &s_clService
