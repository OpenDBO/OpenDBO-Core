# -*- coding: utf-8 -*-
"""
DboClient/DirectShow/amaudio.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/DirectShow/amaudio.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#------------------------------------------------------------------------------
# File: AMAudio.h
#
# Desc: Audio related definitions and interfaces for ActiveMovie.
#
# Copyright (c) 1992 - 2001, Microsoft Corporation.  All rights reserved.
#------------------------------------------------------------------------------


# #ifndef __AMAUDIO__  (preprocessor? i barely know her)
__AMAUDIO__ = True

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif // __cplusplus

    import mmsystem  # surely this is on PyPI
    import dsound  # surely this is on PyPI

    # This is the interface the audio renderer supports to give the application
    # access to the direct sound object and buffers it is using, to allow the
    # application to use things like the 3D features of Direct Sound for the
    # soundtrack of a movie being played with Active Movie

    # be nice to our friends in C
    # #undef INTERFACE
    INTERFACE = IAMDirectSound

    def DECLARE_INTERFACE_(arg0, arg1):
        # IUnknown methods

        STDMETHOD(THIS_ REFIID riid, LPVOID *ppvObj) PURE
        STDMETHOD_(ULONG,AddRef)PURE
        STDMETHOD_(ULONG,Release)PURE

        # IAMDirectSound methods

        STDMETHOD(THIS_ LPDIRECTSOUND *lplpds) PURE
        STDMETHOD(THIS_ LPDIRECTSOUNDBUFFER *lplpdsb) PURE
        STDMETHOD(THIS_ LPDIRECTSOUNDBUFFER *lplpdsb) PURE
        STDMETHOD(THIS_ LPDIRECTSOUND lpds) PURE
        STDMETHOD(THIS_ LPDIRECTSOUNDBUFFER lpdsb) PURE
        STDMETHOD(THIS_ LPDIRECTSOUNDBUFFER lpdsb) PURE
        STDMETHOD(THIS_ HWND, BOOL) PURE
        STDMETHOD(THIS_ HWND *, BOOL*) PURE


    # #ifdef __cplusplus
# #endif // __cplusplus
# #endif // __AMAUDIO__
