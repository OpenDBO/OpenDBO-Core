# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringA_Format.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringA_Format.cpp` (198 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringA_Format.cpp
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)

from CFixedStringW import *  # noqa: F403 (it is fine)

from CFixedStringA import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def USE_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Initialize Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Name			: CFixedStringA
    # Desc			:
    # Privilege	: public
    # Parameter	:
    # Return		:
    #-----------------------------------------------------------------------------
    #
    # CFixedStringA::CFixedStringA( char * pchFormat, void * pParam1, ... )
    # : m_pchBuffer( NULL ), m_nLength( 0 ), m_nKey( 0 )
    # {
    # if( pchFormat == NULL )
    # {
    # return;
    # }
    #
    # _TFixedStringSegmentListA	tList;
    #
    # // Parse Arguments
    #
    # va_list		tArgumentList;
    # va_start( tArgumentList, pchFormat );
    # size_t		nTotalLength = ParseFormat( pchFormat, &tList, tArgumentList );
    # va_end( tArgumentList );
    #
    # // Write Arguments
    #
    # char *		pResultBuffer = new char[nTotalLength + 1];
    #
    # if( WriteFormat( pResultBuffer, &tList ) != nTotalLength )
    # {
    # Assert( !"Invalid length" );
    #
    # delete[] pResultBuffer;
    #
    # return;
    # }
    #
    # Clear();
    #
    # // Create Buffer
    #
    # CreateBuffer( pResultBuffer, nTotalLength );
    #
    # delete[] pResultBuffer;
    #
    # GenerateKey();
    #
    # return;
    # }


    #-----------------------------------------------------------------------------
    # Name			: Format
    # Desc			:
    # Privilege	: public
    # Parameter	:
    # Return		:
    #-----------------------------------------------------------------------------

    def Format(self, pchFormat, *args) -> "size_t":
        if pchFormat == None:
            return 0

        #	_SFixedStringSegmentListA	sSegmentList;

        # Parse Arguments

        tArgumentList: "va_list" = None
        va_start( tArgumentList, pchFormat )

        nTotalLength = _vscprintf( pchFormat, tArgumentList )

        # Write Arguments

        pchResultBuffer = char[nTotalLength + 1]
        Assert( pchResultBuffer != None )

        if vsprintf_s( pchResultBuffer, nTotalLength + 1, pchFormat, tArgumentList ) != nTotalLength:
            Assert( not "Invalid length" )

            va_end( tArgumentList )

            del pchResultBuffer

            return 0

        va_end( tArgumentList )

        Clear()

        # Create Buffer

        CreateBuffer( pchResultBuffer, nTotalLength )

        del pchResultBuffer

        GenerateKey()

        return nTotalLength


#-----------------------------------------------------------------------------
# Name			: AppendFormat
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AppendFormat(self, pchFormat, *args) -> "size_t":
    if pchFormat == None:
        return 0

    #	_SFixedStringSegmentListA	sList;

    # Parse Arguments

    tArgumentList: "va_list" = None
    va_start( tArgumentList, pchFormat )

    nTotalLength = _vscprintf( pchFormat, tArgumentList )

    # Write Arguments

    pchResultBuffer = char[nTotalLength + 1]
    Assert( pchResultBuffer != None )

    if vsprintf_s( pchResultBuffer, nTotalLength + 1, pchFormat, tArgumentList ) != nTotalLength:
        Assert( not "Invalid length" )

        va_end( tArgumentList )

        del pchResultBuffer

        return 0

    va_end( tArgumentList )

    # Expand Buffer

    ExpandBuffer( pchResultBuffer, nTotalLength )

    del pchResultBuffer

    GenerateKey()

    return nTotalLength


#*****************************************************************************
#
# End of File : CFixedStringA_Format.cpp
#
#*****************************************************************************
