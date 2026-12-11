# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLMessageDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLMessageDef.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLMessageDef.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
# Message definition
#
#////////////////////////////////////////////////////////////////////////


class eDL_MSG(IntEnum):
    eDL_MSG_ERROR_NOT_PREPARED_LAUNCHER = auto()

    eDL_MSG_ERROR_DOWNLOAD_FAILED = auto()
    eDL_MSG_ERROR_PATCH_FAILED = auto()
    eDL_MSG_ERROR_INTEGRITY_CHECK_FAILED = auto()

    eDL_MSG_MUTEX_CHECK_CLIENT = auto()
    eDL_MSG_MUTEX_CHECK_LAUNCHER = auto()

    eDL_MSG_PREPARE_NEW_PATCH = auto()
