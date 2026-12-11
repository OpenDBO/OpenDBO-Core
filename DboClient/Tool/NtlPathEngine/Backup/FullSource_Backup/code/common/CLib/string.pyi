# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/CLib/string.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/CLib/string.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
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

##ifndef CLIB_STRING_INCLUDED
##define CLIB_STRING_INCLUDED
#
#inline tSigned32 strlen(const char* ptr)
#{
#    tSigned32 result = 0;
#    while(*ptr++)
#    {
#        result++;
#    }
#    return result;
#}
#inline char* strcpy(char* dest, const char* source)
#{
#    char* result = dest;
#    do
#    {
#        *dest++ = *source;
#    }
#    while(*source++);
#    return result;
#}
#inline int strcmp(const char* lhs, const char* rhs)
#{
#    int difference;
#    while(1)
#    {
#        difference = static_cast<unsigned char>(*lhs);
#        difference -= static_cast<unsigned char>(*rhs);
#        if(difference != 0)
#        {
#            if(difference > 0)
#            {
#                return 1;
#            }
#            return -1;
#        }
#        if(*lhs == 0)
#        {
#            if(difference < 0)
#            {
#                return -1;
#            }
#            return 0;
#        }
#        ++lhs;
#        ++rhs;
#    }
#}
#
##endif

import string  # surely this is on PyPI
