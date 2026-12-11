# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/WrapperManagement.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/WrapperManagement.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef QUERY_LOGGING_WRAPPER__WRAPPER_MANAGEMENT_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER__WRAPPER_MANAGEMENT_INCLUDED = True

from RefWrapperPointer import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iAgent = object  # forward declaration (python: "what is a forward declaration")
iAgent_Wrapper = object  # forward declaration (python: "what is a forward declaration")

def WrapSingleton(iPathEngine) -> "iPathEngine": ...
def ExtractWrappedSingleton() -> "iPathEngine": ...

# template <class tInterfaceWrapper>  (duck typing has entered the chat)
typename tInterfaceWrapper.tWrapped*
def WrapNew(base):
    if not base:
        return base
    wrapperPointer = RefWrapperPointer(tInterfaceWrapper.interfaceIndex(), base)
    assertR(wrapperPointer == 0)
    wrapper = tInterfaceWrapper()
    wrapper._target = base
    wrapperPointer = wrapper
    return wrapper

# template <class tInterfaceWrapper>  (duck typing has entered the chat)
void
def ExtractWrapper(base):
    if not base:
        return
    wrapperPointer = RefWrapperPointer(tInterfaceWrapper.interfaceIndex(), base)
    assertR(wrapperPointer)
    base = tInterfaceWrapper(wrapperPointer)

def ExtractWrappers(resultsBuffer, numberOverlapped) -> None: ...

# template <class tInterfaceWrapper>  (duck typing has entered the chat)
const typename tInterfaceWrapper.tWrapped*
def ExtractWrapped(base):
    if not base:
        return base
    return tInterfaceWrapper(base)._target

# template <class tInterfaceWrapper>  (duck typing has entered the chat)
typename tInterfaceWrapper.tWrapped*
def ExtractWrapped(base):
    if not base:
        return base
    return tInterfaceWrapper(base)._target

# #endif
