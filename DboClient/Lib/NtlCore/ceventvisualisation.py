# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/ceventvisualisation.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/ceventvisualisation.cpp` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     CEventVisualization.cpp
#
# Abstract :
#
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
# Copyright (c) 2000 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#
from precomp_ntlcore import *  # noqa: F403 (it is fine)
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
# 형석
# #include "memoryhandler.h"

# #ifdef RWS_EVENTVISUALIZATION  (preprocessor? i barely know her)

#////////////////////////////////////////////////////////////////
#
# RenderWare Studio Includes
#
from CEventVisualisation import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from debugmacros import *  # noqa: F403 (it is fine)

class RWS:  # namespace (namespaces are just classes if you squint)
    RwBool CEventVisualization.m_bVisualizingEvent = False

    #
    #
    # If RWS_EVENTVISUALIZATION is defined EventReceived is called just before an event handler receives an event.
    #
    # \param rEventData Reference to an EventData class containing the source, destination and type of the event.
    #
    # \note Order of events for visualization send, received, sent.
    def EventReceived(self, rEventData) -> None:
        RWS_FUNCTION("RWS::CEventVisualization::EventReceived")

        if not m_bVisualizingEvent:
            m_bVisualizingEvent = True

            CMsg Msg(iMsgEventReceived, rEventData)

            SendMsg(Msg)

            m_bVisualizingEvent = False

        RWS_RETURNVOID()

    #
    #
    # if RWS_EVENTVISUALIZATION is defined EventSend is called just once for each event just before it is sent, as
    # events are received EventReceived is called.
    #
    # \param rCRegisteredMsgs Reference to a CRegisteredMsgs class.
    #
    # \note Order of events for visualization send, received, sent.
    def EventSend(self, rCRegisteredMsgs) -> None:
        RWS_FUNCTION("RWS::CEventVisualization::EventSend")

        if not m_bVisualizingEvent:
            m_bVisualizingEvent = True

            CMsg Msg(iMsgEventSend, rCRegisteredMsgs)

            SendMsg(Msg)

            m_bVisualizingEvent = False

        RWS_RETURNVOID()

    #
    #
    # if RWS_EVENTVISUALIZATION is defined EventSent is called just once for each event that has been sent.
    #
    # \param rCRegisteredMsgs Reference to a CRegisteredMsgs class.
    #
    # \note Order of events for visualization send, received, sent.
    def EventSent(self, rCRegisteredMsgs) -> None:
        RWS_FUNCTION("RWS::CEventVisualization::EventSent")

        if not m_bVisualizingEvent:
            m_bVisualizingEvent = True

            CMsg Msg(iMsgEventSent, rCRegisteredMsgs)

            SendMsg(Msg)

            m_bVisualizingEvent = False

        RWS_RETURNVOID()
    #
    #
    # If RWS_EVENTVISUALIZATION is defined EventUnRegistered is called just before an event is finally
    # unregistered. An event is only finally unregistered when its reference count is zero.
    #
    # \param rCRegisteredMsgs Reference to a CRegisteredMsgs class.
    #
    def EventUnRegistered(self, rCRegisteredMsgs) -> None:
        RWS_FUNCTION("RWS::CEventVisualization::EventUnRegistered")

        if not m_bVisualizingEvent:
            m_bVisualizingEvent = True

            CMsg Msg(iMsgEventUnRegistered, rCRegisteredMsgs)

            SendMsg(Msg)

            m_bVisualizingEvent = False

        RWS_RETURNVOID()
#namespace RWS

# #endif
