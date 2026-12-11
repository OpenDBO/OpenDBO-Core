# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/rwsguid.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/rwsguid.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     rwsguid.h
#
# Abstract : Definition of a struct holding a globally unique identifier.
# Used to identify attribute handlers (behaviors) and resources.
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2003 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #if !defined(RWSGUID_H_)  (preprocessor? i barely know her)
RWSGUID_H_ = True

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # This struct represents an integer representation of the GUID strings
    # used to uniquely identify RenderWare Studio database objects in the
    # workspace.
    #
    # When an entity or asset is built into the stream sent to the framework,
    # it's GUID string is converted into the format used here.
    #
    # This servers two purposes:
    #
    # 1) Save memory by using a single 128bit value rather than a 38 character
    # string.
    # 2) Speed up the searching for an object by Id, by using an integer
    # compare instead of a string compare.
    #
    # \note The GUID string in the workspace is of the form
    # "{XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX}" where each X represents
    # a hexadecimal character.
    # E.g. "{274352f6-2c97-485b-a46f-96fe5a7acc5}"
    #
    class RWSGUID:
        # public:  (we are all consenting adults here)
        #
        #
        # Sets the value of GUID to 0.
        #
        def Clear(self) -> None:
            m_Data[0] = 0
            m_Data[1] = 0
            m_Data[2] = 0
            m_Data[3] = 0

        #
        #
        # operator == for the RWSGUID type
        #
        self.operator = = ( const RWSGUID & Guid ) const
            return (m_Data[0] == Guid.m_Data[0] and m_Data[1] == Guid.m_Data[1] and m_Data[2] == Guid.m_Data[2] and m_Data[3] == Guid.m_Data[3])

        #
        #
        # operator !=
        #

        bool operator != ( const RWSGUID & Guid) const
            return (not (*self == Guid))

        #
        #
        # operator < for the RWSGUID type
        #
        def __operator__3c__(self, Guid) -> "bool":
            if m_Data[0] != Guid.m_Data[0]:
                return (m_Data[0] < Guid.m_Data[0])
            else:
                if m_Data[1] != Guid.m_Data[1]:
                    return (m_Data[1] < Guid.m_Data[1])
                else:
                    if m_Data[2] != Guid.m_Data[2]:
                        return (m_Data[2] < Guid.m_Data[2])
                    else:
                        return (m_Data[3] < Guid.m_Data[3])

        # public:  (we are all consenting adults here)
        self.m_Data = [None] * 4  # was RwUInt32[4]


#/////////////////////////////////////////////////////////////////////////////
# Inline << operators so that RWSGUIDs can be used with RWS_TRACE.
# #if !defined(NDEBUG)

from ...macros.debugmacros import *  # noqa: F403 (it is fine)

def __operator__3c_3c__(s, Guid) -> "std.ostream":
    s << "{" << RWS_HEX(Guid.m_Data[0])
    << ", " << RWS_HEX(Guid.m_Data[1])
    << ", " << RWS_HEX(Guid.m_Data[2])
    << ", " << RWS_HEX(Guid.m_Data[3]) << "}"

    return s

def __operator__3c_3c__(s, pGuid) -> "std.ostream":
    s << "{" << RWS_HEX(pGuid.m_Data[0])
    << ", " << RWS_HEX(pGuid.m_Data[1])
    << ", " << RWS_HEX(pGuid.m_Data[2])
    << ", " << RWS_HEX(pGuid.m_Data[3]) << "}"

    return s

# #endif // !NDEBUG


# #endif // RWSGUID_H_
