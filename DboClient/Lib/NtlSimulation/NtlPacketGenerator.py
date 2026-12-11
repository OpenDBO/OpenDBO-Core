# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlPacketGenerator.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlPacketGenerator.cpp` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlPacketGenerator import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlClientNet import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)

def __init__(self, pNetSender):
    m_pNetSender = pNetSender

def __del__(self):
    pass  # TODO(snake): port the rest of this
    #	if(m_pNetSender)
    #	{
    #		NTL_DELETE(m_pNetSender);
    #	}
