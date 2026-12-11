# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/ceventvisualisation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/ceventvisualisation.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     CEventVisualization.h
#
# Abstract : Debugging system for visualizing events.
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

# #ifdef RWS_EVENTVISUALIZATION  (preprocessor? i barely know her)

# #ifndef __CEVENTVISUALIZATION_H__
__CEVENTVISUALIZATION_H__ = True

class RWS:  # namespace (namespaces are just classes if you squint)
    CRegisteredMsgs = object  # forward declaration (python: "what is a forward declaration")
    EventData = object  # forward declaration (python: "what is a forward declaration")
    CMsg = object  # forward declaration (python: "what is a forward declaration")

    #
    #
    # \ingroup CEventVisualization
    #
    # \page CEventVisualizationOverview Overview
    #
    # Base class providing a generic interface for event Visualization. The event Visualization
    # system needs to be able to determine the 3D position of any event handler. Event handlers
    # can be used for much more than handling the events of 3D objects, therefore they may or may
    # not have a 3D position. It is the responsibility of the event handler to provide a CEventVisualization
    # class in order to obtain this position, this is done in the constructor of the \ref CEventHandler
    # class.
    #
    # \note This class is only available if RWS_EVENTVISUALIZATION is defined.

    #
    #
    # \ingroup CEventVisualization
    #
    # Declaration of CEventVisualization object.
    #

    class CEventVisualization:
        # public:  (we are all consenting adults here)

        def __del__(self):
            pass

        #
        #
        # This virtual function is called by the event handler system in order
        # to obtain the world co-ordinates of an event handler for use when visualizing events
        #
        # The default for an event handler is to not have a position and so returns 0.
        #
        # \return A pointer to a RenderWare Gfx RwV3d object, containing the world co-ordinates used when
        # visualizing an event sent to or from an event handler, otherwise 0.
        # false.
        #
        def GetWorldPos(self) -> "RwV3d":
            return 0

        def EventSend(self, rCRegisteredMsgs) -> None: ...

        def EventSent(self, rCRegisteredMsgs) -> None: ...

        def EventReceived(self, pEventData) -> None: ...

        def EventUnRegistered(self, rCRegisteredMsgs) -> None: ...

        # private:  (we are all consenting adults here)

        self.m_bVisualizingEvent: "RwBool" = None
        /**< This is used to prevent the event visualization event
        visualizing themselves.*/

# #endif//__CEVENTVISUALIZATION_H__
# #endif//RWS_EVENTVISUALIZATION
