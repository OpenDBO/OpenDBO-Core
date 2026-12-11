# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/stdafx.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/stdafx.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# SampleServer.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)

# TODO: reference any additional headers you need in STDAFX.H
# and not in this file
