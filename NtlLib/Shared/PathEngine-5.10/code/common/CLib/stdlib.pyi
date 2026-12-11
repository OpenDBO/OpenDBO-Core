# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/CLib/stdlib.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/CLib/stdlib.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

##ifndef CLIB_STDLIB_INCLUDED
##define CLIB_STDLIB_INCLUDED
#
#inline tSigned32
#strtol(const char* ptr, char** endPtr, int base)
#{
#//    assertD(base == 10);
#    tSigned32 result = 0;
#    while(*ptr == ' ')
#    {
#        ptr++;
#    }
#    bool negate = false;
#    if(*ptr == '-')
#    {
#        negate = true;
#        ptr++;
#    }
#    if(*ptr == '+')
#    {
#        ptr++;
#    }
#
#    if(!(*ptr >= '0' && *ptr <= '9'))
#    {
#        if(endPtr)
#        {
#            const char *const* endPtr2 = const_cast<const char *const*>(endPtr);
#            *endPtr2 = ptr;
#        }
#        return 0;
#    }
#
#    do
#    {
#        int digit = *ptr++;
#        digit -= '0';
#
#        //.... assumes no overflow
#        result *= 10;
#        result += digit;
#    }
#    while(*ptr >= '0' && *ptr <= '9');
#
#    if(endPtr)
#    {
#        const char *const* endPtr2 = const_cast<const char *const*>(endPtr);
#        *endPtr2 = ptr;
#    }
#    if(negate)
#    {
#        result = -result;
#    }
#    return result;
#}
#
#inline tUnsigned32
#strtoul(const char* ptr, char** endPtr, int base)
#{
#//    assertD(base == 10);
#    tUnsigned32 result = 0;
#    while(*ptr == ' ')
#    {
#        ptr++;
#    }
#    if(*ptr == '+')
#    {
#        ptr++;
#    }
#
#    if(!(*ptr >= '0' && *ptr <= '9'))
#    {
#        if(endPtr)
#        {
#            const char *const* endPtr2 = const_cast<const char *const*>(endPtr);
#            *endPtr2 = ptr;
#        }
#        return 0;
#    }
#
#    do
#    {
#        int digit = *ptr++;
#        digit -= '0';
#
#        //.... assumes no overflow
#        result *= 10;
#        result += digit;
#    }
#    while(*ptr >= '0' && *ptr <= '9');
#
#    if(endPtr)
#    {
#        const char *const* endPtr2 = const_cast<const char *const*>(endPtr);
#        *endPtr2 = ptr;
#    }
#    return result;
#}
#
##endif

import stdlib  # surely this is on PyPI
