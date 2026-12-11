# -*- coding: utf-8 -*-
"""
DboClient/DirectShow/DShow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/DirectShow/DShow.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#------------------------------------------------------------------------------
# File: DShow.h
#
# Desc: DirectShow top-level include file
#
# Copyright (c) 2000-2001, Microsoft Corporation.  All rights reserved.
#------------------------------------------------------------------------------

# #ifndef __DSHOW_INCLUDED__  (preprocessor? i barely know her)
__DSHOW_INCLUDED__ = True

#/////////////////////////////////////////////////////////////////////////
# Set up constants & pragmas for the compiler
#/////////////////////////////////////////////////////////////////////////
# #ifdef  _MSC_VER
# disable some level-4 warnings, use #pragma warning(default:###) to re-enable
# #pragma warning(disable:4100) // warning C4100: unreferenced formal parameter
# #pragma warning(disable:4201) // warning C4201: nonstandard extension used : nameless struct/union
# #pragma warning(disable:4511) // warning C4511: copy constructor could not be generated
# #pragma warning(disable:4512) // warning C4512: assignment operator could not be generated
# #pragma warning(disable:4514) // warning C4514: "unreferenced inline function has been removed"

# #if _MSC_VER>=1100
AM_NOVTABLE = __declspec(novtable)
# #else
AM_NOVTABLE = True
# #endif
# #endif  // MSC_VER

#/////////////////////////////////////////////////////////////////////////
# Include standard Windows files
#/////////////////////////////////////////////////////////////////////////
import windows  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import olectl  # surely this is on PyPI
import ddraw  # surely this is on PyPI
import mmsystem  # surely this is on PyPI

# #ifndef NO_DSHOW_STRSAFE
NO_SHLWAPI_STRFCNS = True
import strsafe  # surely this is on PyPI
# #endif

# #ifndef NUMELMS
NUMELMS = lambda aa: (len(aa)/len((aa)[0]))
# #endif

#/////////////////////////////////////////////////////////////////////////
# Include DirectShow include files
#/////////////////////////////////////////////////////////////////////////
import strmif.h_____.._generated_idl_header_file_for_streams_interfaces  # surely this is on PyPI
import amvideo.h____.._activemovie_video_interfaces_and_definitions  # surely this is on PyPI
import amaudio.h____.._activemovie_audio_interfaces_and_definitions  # surely this is on PyPI
import control.h____.._generated_from_control.odl  # surely this is on PyPI
import evcode.h_____.._event_code_definitions  # surely this is on PyPI
import uuids.h______.._declaration_of_type_guids_and_well_known_clsids  # surely this is on PyPI
import errors.h_____.._hresult_status_and_error_definitions  # surely this is on PyPI
import edevdefs.h___.._external_device_control_interface_defines  # surely this is on PyPI
import audevcod.h___.._audio_filter_device_error_event_codes  # surely this is on PyPI
import dvdevcod.h___.._dvd_error_event_codes  # surely this is on PyPI

#/////////////////////////////////////////////////////////////////////////
# Define OLE Automation constants
#/////////////////////////////////////////////////////////////////////////
# #ifndef OATRUE
OATRUE = (-1)
# #endif // OATRUE
# #ifndef OAFALSE
OAFALSE = (0)
# #endif // OAFALSE

#/////////////////////////////////////////////////////////////////////////
# Define Win64 interfaces if not already defined
#/////////////////////////////////////////////////////////////////////////

# InterlockedExchangePointer
# #ifndef InterlockedExchangePointer
InterlockedExchangePointer = lambda Target, Value: None
InterlockedExchange((Target), (Value))
# #endif


# #endif // __DSHOW_INCLUDED__
