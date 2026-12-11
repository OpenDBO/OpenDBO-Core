# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/PacketHead.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/MasterServer/PacketHead.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#AUTH SERVER
from NtlPacketAM import *  # noqa: F403 (it is fine)
from NtlPacketMA import *  # noqa: F403 (it is fine)

#CHAR SERVER
from NtlPacketCM import *  # noqa: F403 (it is fine)
from NtlPacketMC import *  # noqa: F403 (it is fine)

#CHAT SERVER
from NtlPacketTM import *  # noqa: F403 (it is fine)
from NtlPacketMT import *  # noqa: F403 (it is fine)

#GAMESERVER
from NtlPacketGM import *  # noqa: F403 (it is fine)
from NtlPacketMG import *  # noqa: F403 (it is fine)

#WEB SERVER
from NtlPacketWM import *  # noqa: F403 (it is fine)
from NtlPacketMW import *  # noqa: F403 (it is fine)


from NtlResultCode import *  # noqa: F403 (it is fine)
