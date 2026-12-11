# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/PacketAuthServer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/AuthServer/PacketAuthServer.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketUA import *  # noqa: F403 (it is fine)
from NtlPacketAU import *  # noqa: F403 (it is fine)
from NtlPacketAM import *  # noqa: F403 (it is fine)
from NtlPacketMA import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
