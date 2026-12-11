# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/ceventhandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/ceventhandler.h` (1190 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     CEventHandler.h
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

#
#
# \ingroup CEventHandler
#
# \page CEventHandlerOverview Overview
#
# A common approach to games development is the decomposition of the game into a collection
# of inter-communicating entities or processes. This decomposition is typically reflected
# in the way that the code is structured, and in how the games designer combines these
# entities in order to create the game.
#
# There are many methods that a programmer can use to implement the communication between
# these game components. The specific method chosen is typically left to the individual
# programming team or programmer and frequently differs between teams, programmers and
# software development companies. This means that developers may find themselves unable
# to share or re-use components between projects, and are forced to repeatedly re-write
# components every time they begin a new project.
#
# As part of RenderWare Studio, the console framework provides a formalized method for performing
# communication between entities, thereby enabling greater re-use and sharing of game
# components between teams and projects.
# In addition to this RenderWare Studio provides genre specific modules providing behaviors common
# to certain game styles, for example action, driving, sports or real-time strategy.
# This will allow the games developer to concentrate on the areas that make their game
# unique rather than having to re-invent the proverbial wheel for every game.
#
# The event handler forms one of the core components of the console framework from which
# a finished game can be developed. All new behaviors inherit from the CEventHandler
# class, which provides the base methods for sending, receiving and processing events.
#

#
#
# \ingroup CEventHandler
#
# \page CEventHandlerKeyFeatures Key Features
#
# The event handler component provides the following key features:
#
# \li An efficient, formalized method for behaviors to send and receive events.
#
# \li A well defined order for behaviors to process events.
#
# \li The ability to create and destroy events at run-time; the RenderWare Studio
# Editor enables the game designer to name events and specify its senders and recipients.
#
# \li A many to many relationship for communication between behaviors, i.e. there
# can be many recipients of a particular event and similarly many senders.
#
# The following classes, CEventHandler, CEventId, CMsg provide the interface to the event
# handler system, with CLinkedMsg, and CRegisteredMsg being used internally.
#

#
# \ingroup CEventHandler
# \page CEventHandlerEvents System Events
# \li iMsgDeleteEventHandler
# Event handlers can link to this event to allow themselves to be deleted
# when CEventHandler::DeleteEventHandlers (iMsgDeleteEventHandler) is called.
# \li iMsgOnDeleteEntity
# This event is sent when an event handler is deleted,
# some event handlers may keep pointers to other event handlers, this event
# can be used to tell them that the entity they are tracking has been
# deleted.
# \li iMsgDeleteEntity
# This message is sent at the end of each game frame to delete entities
# this is a safe method of deleting an entity. Deleting an entity from
# within an entity could result in undesirable results due to the code
# returning to the same entity via a return
#
# i.e. This is unsafe as after processing MyEventB it returns to the code handling
# the MyEventA.
#
# \verbatim
#
# void HandleEvents(CMsg &pMsg)
# {
# if(m_p_Msg->Id == MyEventA)
# {
# SendMsg(MyEventB);
# .
# .
# . (this) has been deleted so following code may crash if any reference to
# . to class is made.
# }
# else if(m_p_Msg->Id == MyEventB)
# {
# delete this;
# }
# }
#
# \endverbatim
#
# The safe way to do this is...
#
# \verbatim
#
# void HandleEvents(CMsg &pMsg)
# {
# if(m_p_Msg->Id == MyEventA)
# {
# SendMsg(MyEventB);
# .
# .
# . (this) will not be deleted until the end of the current game frame
# . by calling CEventHandler::DeleteEventHandlers(iMsgDeleteEntity);
# }
# else if(m_p_Msg->Id == MyEventB)
# {
# Delete();
# }
# }
#
# \endverbatim
#
#


#
#
# \ingroup CEventHandler
#
# \page CEventHandlerProblems Known Problems
#
# 1) If an event handler contains a CEventId which references a global event i.e. iMsgRunningTick
# then it is possible for the lifetime management of the event to become corrupt generating an assert.
# "CEventId::~CEventId [EventName] not unlinked" for example...
#
# \verbatim
#
# CMyClass::CMyClass(const CAttributePacket& attr)
# {
# LinkMsg(iMsgRunningTick);
# UnLinkMsg(iMsgRunningTick); // Not linked to iMsgRunningTick
#
# RegisterMsg(m_Event,iMsgRunningTickStr, "RwUInt32"); // i.e. m_Event == iMsgRunningTick
#
# LinkMsg(m_Event);
# }
#
# CMyClass::~CMyClass(void)
# {
# UnLinkMsg(iMsgRunningTick); // Thinks CMyClass is linked to iMsgRunningTick due to LinkMsg(m_Event);
# //because m_Event == iMsgRunningTick
#
# UnLinkMsg(m_Event);
#
# UnRegisterMsg(m_Event); // Will generate an assert as m_Event linked ref-count will equal 1
# }
#
# \endverbatim
#
# The solution is to unlink from the global CEventId iMsgRunningTick last i.e.
#
# \verbatim
#
# CMyClass::~CMyClass(void)
# {
# UnLinkMsg(m_Event); // if m_Event was linked, CMyClass will unlink from iMsgRunningTick
#
# UnLinkMsg(iMsgRunningTick); // if CMyClass is linked to iMsgRunningTick will unlink
#
# UnRegisterMsg(m_Event);
# }
#
# \endverbatim
#
# This has not been fixed internally within the event handler system as it would generate
# a considerable memory/efficiency hit.
#

# #ifndef __CEVENTHANDLER_H__  (preprocessor? i barely know her)
__CEVENTHANDLER_H__ = True

# #ifdef DOXYGEN

#
#
# \ingroup Forms
#
# Define an event, this macro can be used to expose events defined within the
# console source code to the RenderWare Studio Workspace.
#
# \li string is a unique string used to register the event
#
# \li type is the second parameter passed to Register event and specifies the
# type of the message
#
# \li desc text description of the event
#
# Example
#
# \verbatim
#
# RWS_DEFINE_EVENT(iMsgDoRender ,0,"Sent each frame to begin rendering.")
#
# \endverbatim
#
RWS_DEFINE_EVENT = lambda name, type, desc: None

# #else

RWS_DEFINE_EVENT = lambda name, type, desc: const char * const name##Str = #name; extern CEventId name

# #endif

#////////////////////////////////////////////////////////////////
#
# RenderWare Studio Includes
#

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from ceventvisualisation import *  # noqa: F403 (it is fine)

RpAtomic = object  # forward declaration (python: "what is a forward declaration")  # forward reference to the RpAtomic struct, for the RpCEventHandlerAtomicPlugin functions.

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # \ingroup CEventHandler
    #
    # This class is used by the event handler system to maintain a list of event handlers.
    #

    class CLinkedMsg:
        # public:  (we are all consenting adults here)

        #
        #
        # \ref CLinkedMsg default constructor of the CLinkedMsg class.
        #

        def __init__(self):
            p_next(0),
        p_prev(0),
        pCEventHandler(0),
        iCountLinked(1),
        def m_priority(self, xffff):
            pass  # TODO(snake): port the rest of this

        #
        #
        # \ref CLinkedMsg This is an alternative constructor of the CLinkedMsg class, enabling the client
        # to specify the CEventHandler and the priority of the link.
        #
        # \param tpCEventHandler A pointer to the CEventHandler to be linked to the event.
        #
        # \param tpriority The priority of the link, determines the calling of HandleEvents when an
        # event is sent.
        #

        def __init__(self, tpCEventHandler, tpriority):
            p_next(0),
        p_prev(0),
        pCEventHandler(tpCEventHandler),
        iCountLinked(1),
        def m_priority(self, tpriority):
            pass  # TODO(snake): port the rest of this

        self.p_next: "CLinkedMsg" = None
        /**< Pointer to next registered message, CLinkedMsg */
        self.p_prev: "CLinkedMsg" = None
        /**< Pointer to prev registered message, CLinkedMsg */

        class CEventHandler *pCEventHandler
        /**< Pointer to an event handler which will
        respond to self event/message */

        self.iCountLinked: "RwInt32" = None
        /**< Count of the number of times a
        \ref CEventHandler has been linked
        to self event */

        self.m_priority: "RwUInt16" = None
        /**< Priority of the link maintained by self CLinkedMsg
        0xffff highest 0x0000 lowest, the priority of the
        CLinkedMsg determines the order that event handlers
        \ref CEventHandler are called.*/


        def __operator__6e_65_77__(self, size) -> None: ...
        def __operator__6e_65_77_5b_5d__(self, size) -> None: ...
        def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...
        def __operator__64_65_6c_65_74_65_5b_5d__(self, pObj) -> None: ...

        def InitMemHandler(self, arg1) -> None: ...
        def PurgeMem(self) -> None: ...
        def CloseMemHandler(self) -> None: ...

        # private:  (we are all consenting adults here)

        self.pFreeList: "RwFreeList" = None

        # #ifndef NDEBUG
        def CheckFreeListEmptyCallBack(self, pMem, pData) -> None: ...
        # #endif

    #
    #
    # \ingroup CEventHandler
    #
    # This class is used internally by the event handler system to maintain a link between a
    # registered event and a list of event handlers which have linked to that event.
    #

    class CRegisteredMsgs:
        # public:  (we are all consenting adults here)

        #
        #
        # \ref CRegisteredMsgs Default constructor of the RegisteredMsgs class.
        #

        def __init__(self):
            p_msgname(0),
        p_format(0),
        p_next(0),
        p_prev(0),
        iCountRegistered(0),
        PendingUnlink(False),
        def HandlingEvent(self, false):
            pass  # TODO(snake): port the rest of this

        self.Erm: "CLinkedMsg" = None
        /**< Start of the list of CLinkedMsg's */

        self.p_msgname: "RwChar" = None
        /**< Pointer to a string description of self event. */
        self.p_format: "RwChar" = None
        /**< Pointer to the string description of
        the format of self event. */

        self.ui_msgname: "RwUInt32" = None
        /**< Unique Id, generated from p_msgname */
        self.ui_format: "RwUInt32" = None
        /**< Unique Id, generated from p_format */

        self.p_next: "CRegisteredMsgs" = None
        /**< Pointer to the next CRegisteredMsgs */
        self.p_prev: "CRegisteredMsgs" = None
        /**< Pointer to the previous CRegisteredMsgs */

        self.iCountRegistered: "RwInt32" = None
        /**< A reference count, the number of times self
        event has been registered. */

        def Inc_registered_count(self) -> None:
            iCountRegistered += 1
        def Dec_registered_count(self) -> None:
            if (iCountRegistered > 0) iCountRegistered -= 1

        self.PendingUnlink: "RwBool" = None
        /**< Flag indicating that self event has pending unlink's. */
        self.HandlingEvent: "RwBool" = None
        /**< Flag indicating that self event is
        currently being processed */

        def __operator__6e_65_77__(self, size) -> None: ...
        def __operator__6e_65_77_5b_5d__(self, size) -> None: ...
        def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...
        def __operator__64_65_6c_65_74_65_5b_5d__(self, pObj) -> None: ...

        def InitMemHandler(self, arg1) -> None: ...
        def PurgeMem(self) -> None: ...
        def CloseMemHandler(self) -> None: ...

        # private:  (we are all consenting adults here)

        self.pFreeList: "RwFreeList" = None

        # #ifndef NDEBUG
        def CheckFreeListEmptyCallBack(self, pMem, pData) -> None: ...
        # #endif

    #
    #
    # \ingroup CEventHandler
    #
    # This class is used to store the clients reference to an event.
    # The CEventId class provides useful debugging tools, alerting the
    # client if they fail to unlink or unregister an event correctly.
    #

    class CEventId:
        # public:  (we are all consenting adults here)
        def __init__(self): ...

        def __del__(self): ...

        self.operator = (const CEventId rhs)

        self.operator = (const CRegisteredMsgs *rhs)

        #
        #
        # Typecast operator,
        #
        # \verbatim
        #
        # CEventId Id;
        #
        # CRegisteredMsgs *p_gfRMsg = Id;
        #
        # \endverbatim
        #

        operator CRegisteredMsgs*() const
            return CRegisteredMsgs(pEventId)

        #
        #
        # Equality operator, returns true if specified event is the same
        #
        # \verbatim
        #
        # CEventId E1,E2,E3;
        #
        # RegisterMsg(E1,"MyEvent",0);
        #
        # RegisterMsg(E2,"MyEvent",0);
        #
        # RegisterMsg(E3,"OtherEvent",0);
        #
        # if ( E1 == E2 )
        # {
        # .
        # .
        # Runs as E1 does equal E2
        # .
        # .
        # }
        #
        # if ( E1 == E3)
        # {
        # .
        # .
        # Never runs as E1 does not equal E3
        # .
        # .
        # }
        #
        # \endverbatim
        #

        inline RwBool operator==(const CEventId rhs) const
            return (pEventId == rhs.pEventId)

        #
        #
        # Inequality operator, returns false if specified event is the same
        #
        # \verbatim
        #
        # CEventId E1,E2,E3;
        #
        # RegisterMsg(E1,"MyEvent",0);
        #
        # RegisterMsg(E2,"MyEvent",0);
        #
        # RegisterMsg(E3,"OtherEvent",0);
        #
        # if ( E1 != E2 )
        # {
        # .
        # .
        # Never runs as E1 does equal E2
        # .
        # .
        # }
        #
        # if ( E1 != E3)
        # {
        # .
        # .
        # Runs as E1 does not equal E3
        # .
        # .
        # }
        #
        # \endverbatim
        #

        inline RwBool operator!=(const CEventId rhs) const
            return (pEventId != rhs.pEventId)

        #
        #
        # Pointer operator
        #

        const CRegisteredMsgs *operator.() const

        def Inc_registered_count(self) -> None: ...
        def Dec_registered_count(self) -> None: ...

        # \return The number of times (this) CEventId has been registered,
        # \ref CEventHandler::RegisterMsg

        def Get_registered_count(self) -> "RwInt32":
            return m_registered_count

        def Inc_linked_count(self) -> None: ...
        def Dec_linked_count(self) -> None: ...

        # \return  The number of times (this) CEventId has been linked,
        # \ref CEventHandler::LinkMsg

        def Get_linked_count(self) -> "RwInt32":
            return m_linked_count

        # \return The pointer to the CRegisteredMsgs specified by (this) CEventid

        def Get_pEventId(self) -> "CRegisteredMsgs":
            return pEventId

        #
        #
        # \return A pointer to a string containing the name of this event.
        def GetName(self) -> "char":
            pRMsg = self.Get_pEventId()
            if not pRMsg:
                return 0
            return pRMsg.p_msgname

        #
        #
        # \return A pointer to a string containing the format of this event.
        def GetFormat(self) -> "char":
            pRMsg = self.Get_pEventId()
            if not pRMsg:
                return 0
            return pRMsg.p_format

        # private:  (we are all consenting adults here)

        self.pEventId: "CRegisteredMsgs" = None
        /**< A pointer to the registered event/message.*/

        self.m_linked_count: "short" = None
        /**< A reference counter, the number of times self
        CEventId has been linked. A CEventId can be
        linked many times to one or more event
        handlers self counter is used to check that
        CEventHandler.UnLink has been called the
        correct number of times.*/

        self.m_registered_count: "short" = None
        /**< A reference counter, the number of times self
        <c CEventId> has been registered. A CEventId
        can be registered many times to one or more
        event handlers, <c CEventHandler> self counter
        is used to check that the correct number of
        <mf CEventHandler.UnRegister> operations have
        been performed for self event.*/

        CEventId(const CEventId& rhs); /**< Disable the copy constructor. */

    ERROR_NOT_A_VALID_MESSAGE_ID: "CEventId" = None

    #
    #
    # \ingroup CEventHandler
    #
    # This class is used to define an event.
    #
    # \note An event may be used to transfer data in which case it is referred to as a message. The event
    # handler treats both events and messages in the same way.
    #
    # The following example illustrates several different methods of generating an event/message and also
    # how SendMsg can be used to send the events to other event handlers.
    #
    # \verbatim
    #
    # void CMyClass::MyFunc(void)
    # {
    # CEventId Id;
    #
    # RegisterMsg (Id, "MyEvent", "RwUInt32");
    #
    # // -------------------------------------------
    #
    # CMsg Msg1;         // CMsg.Id = Undefined , CMsg.pData = Undefined
    #
    # Msg1.Id = Id;
    # Msg1.pData = 0;
    #
    # SendMsg (Msg1);
    #
    # // -------------------------------------------
    #
    # CMsg Msg2(Id);     // CMsg.Id = Id , CMsg.pData = 0
    #
    # SendMsg (Msg2);
    #
    # // -------------------------------------------
    #
    # CMsg Msg2(Id,50);  // CMsg.Id = Id , CMsg.pData = 50
    #
    # SendMsg (Msg3);
    #
    # UnRegister (Id);
    # }
    #
    # \endverbatim

    class CMsg:
        # public:  (we are all consenting adults here)

        #
        #
        # Default constructor for the CMsg class.
        #

        def __init__(self):
            pass

        #
        #
        # Alternate constructor for the \ref CMsg class enabling a
        # client to specify the event \ref CEventId.
        #
        # \param tId A reference to a \ref CEventId specifying the event, copied into the \ref Id field.
        #
        # \note pData field is cleared to 0
        #

        def __init__(self, tId):
            Id(tId),
        def pData(self):
            pass  # TODO(snake): port the rest of this

        #
        #
        # Alternate constructor for the \ref CMsg class
        # allowing the client to specify both the event \ref CEventId and the associated data.
        #
        # \param tId A reference to a \ref CEventId specifying the event, copied into the Id field.
        #
        # \param tpData The data associated with this message, copied into \ref pData
        #

        def __init__(self, tId, tpData):
            Id(tId),
        def pData(self, tpData):
            pass  # TODO(snake): port the rest of this

        self.Id: "CRegisteredMsgs" = None
        /**< The Id of the event. */

        self.pData: "void" = None
        /**< Pointer to message data 0 if no data specified. */

    #
    # \ingroup SystemEvents
    # \page EventSystemEvents Event System Events
    # \li iMsgDeleteEventHandler
    # This event is used to keep a list of CEventHandlers that have registered
    # themselves to be automatically deleted. All of the event handlers linked to
    # this event can be deleted by calling CEventHandler::DeleteEventHandlers (iMsgDeleteEventHandler).
    #
    # \see CEventHandler::UnRegisterForAutoDelete
    # \see CEventHandler::RegisterForAutoDelete
    #
    def RWS_DEFINE_EVENT(iMsgDeleteEventHandler, deleted): ...

    #
    # \ingroup SystemEvents
    # \page EventSystemEvents Event System Events
    # \li iMsgDeleteEntity
    # When \ref CEventHandler::Delete is called the CEventHandler is linked to iMsgDeleteEntity this allows
    # the event system to maintain a list of deleted event handlers that can be destroyed at a safe point in
    # the programs execution, typically a point in the main loop where no events are being processed.
    def RWS_DEFINE_EVENT(iMsgDeleteEntity, Delete): ...

    #
    # \ingroup SystemEvents
    # \page EventSystemEvents Event System Events
    # \li iMsgOnDeleteEntity
    # When a CEventHandler is destroyed this event is broadcast allowing other CEventHandlers to detect that
    # the specified CEventHandler is about to be destroyed. This is useful is CEventHandlers maintain
    # pointers to other CEventHandlers.
    def RWS_DEFINE_EVENT(iMsgOnDeleteEntity, arg1, CEventHandler): ...

    # #if defined RWS_EVENTVISUALIZATION
    #
    #
    # This class is used to encapsulate the data associated with an event and pass it to the
    # event visualization system.
    #
    class EventData:
        # public:  (we are all consenting adults here)

        def __init__(self, _pSrc, _pDst, _pRegisteredEvent):
            m_pSrc(_pSrc),
        m_pDst(_pDst),
        def m_pRegisteredEvent(self, _pRegisteredEvent):
            pass  # TODO(snake): port the rest of this

        def __del__(self):
            pass

        self.m_pSrc: "CEventHandler" = None
        /**< Pointer to the source of the event, if the event doesn't
        have an event handler as its source self will be 0.*/

        self.m_pDst: "CEventHandler" = None
        /**< The recipient of the event.*/

        self.m_pRegisteredEvent: "CRegisteredMsgs" = None
        /**< The registered event.*/

    #
    # \ingroup SystemEvents
    # \page EventSystemEvents Event Visualization System Events
    # \li iMsgEventSend
    #
    # Sent by the event system when an event is fired, i.e. in response to SendMsg
    # and SendMsgToEventHandler.
    def RWS_DEFINE_EVENT(iMsgEventSend, arg1, fired, SendMsgToEventHandler): ...
    #
    # \ingroup SystemEvents
    # \page EventSystemEvents Event Visualization System Events
    # \li iMsgEventReceived
    #
    # Sent by the event system for each recipient of an event when an event is fired,
    # i.e. in response to SendMsg and SendMsgToEventHandler.
    def RWS_DEFINE_EVENT(iMsgEventReceived, arg1, fired, SendMsgToEventHandler): ...

    #
    # \ingroup SystemEvents
    # \page EventSystemEvents Event Visualization System Events
    # \li iMsgEventSent
    #
    # Sent by the event system when an event has been fired, i.e. in response to SendMsg
    # and SendMsgToEventHandler.
    def RWS_DEFINE_EVENT(iMsgEventSent, arg1, fired, SendMsgToEventHandler): ...

    #
    # \ingroup SystemEvents
    # \page EventSystemEvents Event Visualization System Events
    # \li iMsgEventUnRegistered
    #
    # Sent by the event system when a registered message is completely unregistered.
    def RWS_DEFINE_EVENT(iMsgEventUnRegistered, arg1, unregistered): ...

    # #endif

    def _SendMsg(p_Msg) -> "RwBool": ...

    #
    #
    # \ref SendMsg Send the specified event \ref CMsg to each of the event handlers /CEventHandler
    # linked to the specified event, this is a performance critical function and is therefore partially
    # implemented inline.
    #
    # \note Defining RWS_EVENTVISUALIZATION modifies this function to enable event Visualization.
    #

    def SendMsg(p_Msg) -> "__ RwBool":
        if p_Msg.Id != ERROR_NOT_A_VALID_MESSAGE_ID and p_Msg.Id.Erm.p_next:
            return _SendMsg(p_Msg)
        else:
            return False

    #
    #
    # \ref SendMsg Send the specified event \ref CEventId to each of the event handlers /CEventHandler
    # linked to the specified event, this is a performance critical function and is therefore partially
    # implemented inline.
    #
    # \note Defining RWS_EVENTVISUALIZATION modifies this function to enable event Visualization.
    #

    def SendMsg(Id) -> "__ RwBool":
        if Id != ERROR_NOT_A_VALID_MESSAGE_ID and Id.Erm.p_next:
            CMsg iMsg(Id,0)

            return _SendMsg (iMsg)
        else:
            return False

    def SendMsgToEventHandler(p_Msg, pCEventHandler) -> None: ...
    def SendMsgToEventHandler(Id, pCEventHandler) -> None: ...

    #
    #
    # \ingroup CEventHandler
    #
    # This is the abstract base class which defines the interface to the event handling
    # system. A client wishing to make use of the event handling system should publicly
    # derive from this class as shown below:
    #
    # \verbatim
    #
    # #include "ceventhandler.h"
    #
    # class MyClass : public CEventHandler
    # {
    # }
    #
    # \endverbatim
    #

    class CEventHandler:

        # public:  (we are all consenting adults here)

        #
        #
        # Construct an instance of the CEventHandler class. Clients of CEventHandler should not call the
        # constructor directly but by using the \a InitCEventHandler macro, this is because the parameters
        # to the constructor change when \a RWS_EVENTVISUALIZATION is defined, the \a InitCEventHandler takes
        # care of this.
        #
        # \param pCEventVisualization A pointer to the CEventVisualization class which defines an interface
        # which if supported provides the 3D position of the event handler which is used by the event
        # Visualization system.
        #
        # \note Event Visualization is only enabled when RWS_EVENTVISUALIZATION is defined.
        #
        # Example showing the difference between using CEventHandler, and InitCEventHandler
        #
        # \verbatim
        #
        # class DisplayDebugTools : public CEventHandler
        # {
        # public:
        #
        # virtual void HandleEvents(CMsg &pMsg);
        #
        # DisplayDebugTools(void) : InitCEventHandler(m_pEntity) {}
        #
        # // using the constructor directly would require RWS_EVENTVISUALIZATION to be handled i.e.
        # //
        # #ifdef RWS_EVENTVISUALIZATION
        # DisplayDebugTools(void) : CEventHandler(m_pEntity) {}
        # #else
        # DisplayDebugTools(void) : CEventHandler() {}
        # #endif
        #
        # ~DisplayDebugTools(void);
        #
        # protected:
        #
        # C3DRwEntityPtr m_pEntity;  // Note: C3DRwEntity is derived from CEventVisualization
        # };
        #
        # \endverbatim
        #
        # \note If the event handler doesn't provide the CEventVisualization interface initialize the
        # event handler with 0 as the parameter, i.e. InitCEventHandler(0).

        # #ifdef RWS_EVENTVISUALIZATION
        def __init__(self, pCEventVisualization):
            def m_pCEventVisualization(self, true):
                pass  # TODO(snake): port the rest of this


        #
        #

        InitCEventHandler = lambda a: CEventHandler(a)

        # #else
        def __init__(self, true):
            pass  # TODO(snake): port the rest of this


        #
        #

        InitCEventHandler = lambda a: CEventHandler()
        # #endif

        def __del__(self): ...

        def Open(self, linkBlockSize=0, regBlockSize=0) -> None: ...
        def Close(self) -> None: ...

        def RegisterStreamChunkHandlers(self) -> None: ...

        def UnRegisterStreamChunkHandlers(self) -> None: ...

        #
        #
        # Purge - purges unused memory within the event system. Call can be slow.
        #

        def Purge(self) -> None:
            # Purges sub-objects which use 'RwFreeList'.

            CLinkedMsg.PurgeMem()
            CRegisteredMsgs.PurgeMem()


        #
        #
        # Translate and process messages for this event handler \ref CEventHandler, this is how event
        # handlers receive an event,
        #
        # \param pMsg A reference to an event \ref CMsg, this is the event that caused HandleEvents
        # to be called.
        #
        # \note calling BaseClass::HandleEvents will pass on the event to the baseclass, this can
        # be used to extend the behavior of previously define event handler.
        #

        @abstractmethod
        def HandleEvents(self, pMsg) -> None: ...

        def UnRegisterMsg(self, Id) -> None: ...

        def RegisterMsg(self, Id, p_msgname, p_formatstring) -> None: ...

        def ReplaceRegisteredMsg(self, Id, p_msgname, p_formatstring) -> None: ...

        def ReplaceLinkedMsg(self, Id, p_msgname, p_formatstring) -> None: ...

        def ReplaceLinkedMsg(self, rEventHand, Id, p_msgname, p_formatstring, priority=0x8000) -> None: ...

        def SetLinkPriority(self, rEventHand, Id, p_formatString, priority=0x8000) -> None: ...

        def DeleteEventHandlers(self, p_Msg) -> None: ...

        def DeleteEventHandlers(self, Id) -> None: ...

        def RegisterToDeleteEventHandlers(self, p_Msg) -> None: ...

        def RegisterToDeleteEventHandlers(self, Id) -> None: ...

        def LinkMsgToEventHandler(self, pCEventHandler, Id, p_formatstring=0, priority=0x8000) -> "RwBool": ...

        def LinkMsg(self, Id, p_formatstring=0, priority=0x8000) -> None: ...

        def IsLinked(self, Id) -> "RwBool": ...

        def GetLinkedPriority(self, Id) -> "RwInt32": ...

        def Delete(self, pCEventHandler) -> None: ...

        def Delete(self) -> None:
            Delete(self)

        def UnLinkMsg(self, Id) -> None: ...

        #
        #
        # \ref UnRegisterForAutoDelete Removes the CEventHandler from the list of
        # CEventHandlers to be deleted when
        # CEventHandler::DeleteEventHandlers() is called.
        #

        def UnRegisterForAutoDelete(self) -> None:
            UnLinkMsg(iMsgDeleteEventHandler)

        #
        #
        # \ref RegisterToAutoDelete
        #
        # Registers a CEventHandler with the auto delete event
        # \ref iMsgDeleteEventHandler. All of the event handlers
        # registered with this event can be destroyed at the end of a level
        # when CEventHandler::DeleteEventHandlers (iMsgDeleteEventHandler)
        # is called.
        #

        def RegisterForAutoDelete(self) -> None:
            LinkMsg(iMsgDeleteEventHandler)

        def ProcessPendingUnlinks(self, pErm) -> None: ...

        def SendMsgToEventHandler(self, p_Msg, pCEventHandler) -> None: ...

        def SendMsgToEventHandler(self, Id, pCEventHandler) -> None: ...

        # private:  (we are all consenting adults here)

        def __init__(self, rhs): ...  # Disable copy constructor

        self.operator = (const CEventHandler& rhs)  # Disable copy operator,

        # Following section is used to visualize events.
        #
        # #ifdef RWS_EVENTVISUALIZATION

        # public:  (we are all consenting adults here)

        def Get_m_pCEventVisualization(self) -> "CEventVisualization":
            return m_pCEventVisualization

        def Set_m_pCEventVisualization(self, pCEventVisualization) -> None:
            pass  # TODO(snake): port the rest of this


        # protected:  (we are all consenting adults here)

        #
        #
        # \ref m_pCEventVisualization Pointer to an event Visualization class, provides methods
        # for extracting the 3D position or the event handler.
        #
        # \see CEventHandler constructor
        #
        # \note m_pCEventVisualization is only available if RWS_EVENTVISUALIZATION is defined

        self.m_pCEventVisualization: "CEventVisualization" = None

        # protected:  (we are all consenting adults here)

        def _SendMsg(self, p_Msg) -> "RwBool": ...

        #
        #
        # Broadcast event plus data.
        #
        # \param p_Msg A reference to a CMsg class containing the Id of the event and any additional data.
        #
        # \return true if any event handlers are linked to the event, otherwise false.
        #
        def SendMsg(self, p_Msg) -> "RwBool":
            if p_Msg.Id != ERROR_NOT_A_VALID_MESSAGE_ID and p_Msg.Id.Erm.p_next:
                return _SendMsg(p_Msg)
            else:
                return False

        #
        #
        # Broadcast event. The data field of the sent message is set to 0.
        #
        # \param Id A reference to a CEventId class containing the Id of the event.
        #
        # \return true if any event handlers are linked to the event, otherwise false.
        #
        def SendMsg(self, Id) -> "RwBool":
            if Id != ERROR_NOT_A_VALID_MESSAGE_ID and Id.Erm.p_next:
                CMsg iMsg(Id,0)

                return _SendMsg (iMsg)
            else:
                return False
        # #endif

        # public:  (we are all consenting adults here)

        self.m_Active: "RwBool" = None
        /**< Used to block a CEventHandler from receiving any further
        events after Delete has been called. */

        # protected:  (we are all consenting adults here)


    class RpAtomicToEventHandler:  # namespace (namespaces are just classes if you squint)
        #
        #
        # Plugin for associating a CEventHandler with an RpAtomic
        #
        def PluginAttach() -> "RwBool": ...

        def SetEventHandler(atomic, pEventHandler) -> None: ...

        def GetEventHandler(atomic) -> "CEventHandler": ...


# Macro for easy use of event Send (by agebrak 2007.10.29)
SEND_MSG = lambda event, data: None
msg: "RWS.CMsg" = None
\
msg.Id = event
\
msg.pData = void(data);\
_SendMsg(msg)

# #endif
