# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringList.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringList.h
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___C_FIXED_STRING_LIST_H___  (preprocessor? i barely know her)
___C_FIXED_STRING_LIST_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from CFixedStringListA import *  # noqa: F403 (it is fine)
from CFixedStringListW import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Type Forward Definition Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Type Definition Table
    #-----------------------------------------------------------------------------

    # #ifdef _UNICODE
    CFixedStringList = CFixedStringListW
    # #else //_UNICODE
    CFixedStringList = CFixedStringListA
    # #endif //_UNICODE


    #-----------------------------------------------------------------------------
    # Macro, Inline & Template Function Table
    #-----------------------------------------------------------------------------

    def END_NAMESPACE(str):
        pass  # TODO(snake): port the rest of this

        # #endif //___C_FIXED_STRING_LIST_H___

        #*****************************************************************************
        #
        # End of File : CFixedStringList.h
        #
        #*****************************************************************************
