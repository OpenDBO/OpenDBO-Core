# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlObject.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlObject.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlCharacterState.cpp
#
#	Begin		:	2006-05-22
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
const char * s_object_type_string[ MAX_OBJTYPE ] =
    "OBJTYPE_PC",
    "OBJTYPE_NPC",
    "OBJTYPE_MOB",
    "OBJTYPE_SUMMON_PET",
    "OBJTYPE_ITEM_PET",
    "OBJTYPE_DROPMONEY",
    "OBJTYPE_DROPITEM",
    "OBJTYPE_TOBJECT",
    "OBJTYPE_DYNAMIC",
    "OBJTYPE_ITEM",


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
def NtlGetObjectTypeString(eObjType) -> "char":
    if eObjType >= MAX_OBJTYPE:
        return "UNDEFINED_OBJECT_TYPE"

    return s_object_type_string[ eObjType ]
