# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSystemTool.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlSystemTool.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlSystemTool import *  # noqa: F403 (it is fine)
from NtlString import *  # noqa: F403 (it is fine)
import sstream  # surely this is on PyPI

#-- SGpro --------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def GetIP(nIP, byIndex) -> "BYTE":
    byOut: "BYTE" = None

    nTemp = 0x000000FF
    nIP = nIP >> ( 8 /*len( BYTE )*/ * byIndex )
    byOut = ( nTemp & nIP )
    return byOut

#-- SGpro --------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def GetIP(nIP) -> "str":
    strIP: "CNtlString" = None

    strIP.Format( "%d.%d.%d.%d" , GetIP( nIP, 0 ) , GetIP( nIP, 1 ) , GetIP( nIP, 2 ) , GetIP( nIP, 3 ) )

    str strResult( strIP.c_str() )

    return strResult

def GetIP(strIP) -> "int":
    int nIP[4], nJustInCase(0)
    while str.npos!=strIP.find("."):
        strIP[strIP.find(".")] = ' '
        if nJustInCase += 1 > 5:  # ERROR
            return -1
    std.istringstream ss(strIP.c_str())

    ss >> nIP[0]
    ss >> nIP[1]
    ss >> nIP[2]
    ss >> nIP[3]

    uIPAddress: "uGM_TOOL_IP_ADDRESS" = None
    uIPAddress.achIP[0] = nIP[0]
    uIPAddress.achIP[1] = nIP[1]
    uIPAddress.achIP[2] = nIP[2]
    uIPAddress.achIP[3] = nIP[3]

    return uIPAddress.nIP
