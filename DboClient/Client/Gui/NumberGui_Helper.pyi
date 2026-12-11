# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NumberGui_Helper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/NumberGui_Helper.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NumberGui_Helper.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 11. 21
# Abstract		:
#
# Desc			: CNumberGui에 여러가지 유요한 기능을 모아둔다

# pragma once: Python only imports a module once, so this is now a feature

CNumberGui = object  # forward declaration (python: "what is a forward declaration")

# core
from NtlCallbackWidget import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#	입력된 CNumberGui가 차례되로 크기가 변한다
#  1. AddNumberGui() 함수를 적용할 CNumberGui만큼 호출
#  2. Play(true) 호출
#  3. Update() 함수를 직접 호출해 준다
#////////////////////////////////////////////////////////////////////////

class CNumberGui_ZoomHelper:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sZoomData:
        self.bFinish: "RwBool" = None
        self.fStartRate: "RwReal" = None
        self.fEndRate: "RwReal" = None
        self.fRemainTime: "RwReal" = None
        self.fElapsed: "RwReal" = None
        self.pNumberGui: "CNumberGui" = None

    LIST_ZOOM = list


    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> "VOID": ...
    def Play(self, bPlay) -> "VOID": ...
    def Restart(self) -> "VOID": ...

    # fStartRate 에서 fEndRate 까지 fRemainTime 시간동안 크기가 변경된다
    # Scale 효과를 줄 CNumberGui의 추가에 실패할 경우 false를 반환한다
    def AddNumberGui(self, pNumberGui, fStartRate, fEndRate, fRemainTime) -> "RwBool": ...
    def RemoveAll(self) -> "VOID": ...

    def IsFinish(self) -> "RwBool": ...
    def IsPlay(self) -> "RwBool": ...


    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkFinishCallback(self, cbclass, callback) -> "VOID":
        if m_pCallback:
            NTL_DELETE(m_pCallback)

        m_pCallback = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)

    # protected:  (we are all consenting adults here)
    def GetCurData(self) -> "sZoomData": ...

    # protected:  (we are all consenting adults here)
    self.m_bFinish: "RwBool" = None
    self.m_bPlay: "RwBool" = None
    self.m_pCallback: "CNtlCallbackParam0" = None
    self.m_listZoom: "LIST_ZOOM" = None
    self.m_itCur: "LIST_ZOOM.iterator" = None
