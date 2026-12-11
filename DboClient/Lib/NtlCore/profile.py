# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/profile.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/profile.cpp` (650 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     Profile.cpp
#
# Abstract : Real time profiling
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
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

##include "framework/toolkits/debugtools/debugtools.h"
from precomp_ntlcore import *  # noqa: F403 (it is fine)
from debugmacros import *  # noqa: F403 (it is fine)
from memoryhandler import *  # noqa: F403 (it is fine)

from profile import *  # noqa: F403 (it is fine)
import new  # surely this is on PyPI

# #ifdef RWS_FUNCTIONPROFILE  (preprocessor? i barely know her)

class RWS:  # namespace (namespaces are just classes if you squint)
    class FunctionProfile:  # namespace (namespaces are just classes if you squint)

        @abstractmethod
        def RwUInt32(void): ...

        #//////////////////////////////////////////////////////////////////////////////////////////////
        #
        # CProfileNode
        #
        #//////////////////////////////////////////////////////////////////////////////////////////////

        #
        #
        # Constructor for a profiler node. A new node is created for each unique function called
        # containing an RWS_FUNCTION macro.
        #
        # \param pName Pointer to a static string which is the name of this profile node.
        # \param pParent Parent pointer.
        #
        # \note
        # The name is assumed to be a static pointer, only the pointer is stored and compared for
        # efficiency reasons.
        #
        def __init__(self, pName, pParent):
            m_pName( pName ),
        m_pFileName(0),
        m_LineNumber(0),
        m_TotalCalls( 0 ),
        m_TotalTime( 0 ),
        m_StartTime( 0 ),
        m_RecursionCounter( 0 ),
        m_AccumulatedCalls(0),
        m_AccumulatedTime(0.0),
        m_AccumulatedChildTimes(0.0),
        m_NumAccumulatedResults(0),
        m_pParent( pParent ),
        m_pChild( 0 ),
        m_pSibling( 0 )
            Reset()

        #
        #
        # Search through sub-nodes for a specific node. If the node can't be found create a new node and put
        # it in the profiler tree.
        #
        # \param pName Static string pointer to the name of the node we are searching for.
        #
        # \return Returns a pointer to a node in the profile tree.
        #
        # \note
        # All profile names are assumed to be static strings so this function uses pointer compares
        # to find the named node.
        #
        def GetSubNode(self, pName) -> "CProfileNode":
            # Try to find this sub-node.
            pChild = m_pChild

            while pChild:
                if pChild.m_pName == pName:
                    return pChild

                pChild = pChild.m_pSibling

            # If the number of currently allocated nodes is less than the total amount of space in
            # the memory block create a new Profiler node using 'placement new'.
            if CProfileManager.m_NumNodesAllocated < CProfileManager.m_NumNodesInBuffer:
                CProfileNode * pNode =
                NTL_NEW (CProfileManager.m_NodeBuffer) CProfileNode( RwChar(pName), self )

                CProfileManager.m_NodeBuffer += len(CProfileNode)
                CProfileManager.m_NumNodesAllocated += 1

                pNode.m_pSibling = m_pChild
                m_pChild = pNode
                return pNode
            else:
                RWS_ASSERTFAIL("You have run out of allocated profiler nodes. You can increase the amount of" " nodes in startup.cpp.  See CProfileManager::OpenProfiler(10000);. The number" " passed into OpenProfiler tells the profiler how many profile nodes to" " allocate.")

            return 0

        #
        #
        # Reset all profile times for this node.  This function doesn't destroy the node, it only resets
        # the recorded total times and number of calls.
        #
        def Reset(self) -> None:
            m_TotalCalls = 0
            m_TotalTime = 0.0

            if m_pChild:
                m_pChild.Reset()

            if m_pSibling:
                m_pSibling.Reset()

        #
        #
        # When a function encounters an RWS_FUNCTION macro this function will get called and log the starting
        # time of that function.
        #
        # \param pFilename The filename of the source file where the profiled function comes from.
        # \param Linenumber The line number of the function in the source code.
        #
        def Call(self, pFilename, Linenumber) -> None:
            m_TotalCalls += 1

            if m_RecursionCounter += 1 == 0:
                m_StartTime = g_pTimeFunc()


            m_pFileName = RwChar(pFilename)
            m_LineNumber = Linenumber

        #
        #
        # When a function that is being profiled, returns, this function will get called to calculate the
        # amount of time spent in that function.
        #
        # \return Return FALSE if a timer function has not been registered with the profiler.
        #
        def Return(self) -> "RwBool":
            if g_pTimeFunc:
                if m_RecursionCounter -= 1 == 0 and m_TotalCalls != 0:
                    Time = g_pTimeFunc()

                    Time -= m_StartTime
                    m_TotalTime += RwReal(Time) / 1000.0

                return ( m_RecursionCounter == 0 )
            else:
                return False

        #//////////////////////////////////////////////////////////////////////////////////////////////
        #
        # CProfileIterator
        #
        #//////////////////////////////////////////////////////////////////////////////////////////////

        #
        #
        # Constructor for a profiler tree iterator. This constructor sets a parent node and stores a pointer
        # to that parents child.
        #
        # \param pStart A pointer to a profiler node.  This node will get set as the parent for the iterator.
        #
        def __init__(self, pStart):
            m_pCurrentParent = pStart
            m_pCurrentChild = m_pCurrentParent.GetChild()

        #
        #
        # In the workspace profiler control, you can view a functions profiler data.  You can also double
        # click on one of these profile functions and it's children will be displayed. This function
        # allows you to enter a profiler node and access its children.
        #
        # \param Index Number of the child to be made a parent.
        #
        # \see EnterParent
        #
        def EnterChild(self, Index) -> None:
            m_pCurrentChild = m_pCurrentParent.GetChild()

            while (m_pCurrentChild != 0) and (Index != 0):
                Index -= 1
                m_pCurrentChild = m_pCurrentChild.GetSibling()

            if m_pCurrentChild != 0:
                m_pCurrentParent = m_pCurrentChild
                m_pCurrentChild = m_pCurrentParent.GetChild()

            _SendProfileNewChildFlag()

        #
        #
        # Make the current nodes parent the new node. When a new node is entered a message has to be sent
        # to the workspace to let it know new data is on its way.
        #
        # \see EnterChild,
        #
        def EnterParent(self) -> None:
            if m_pCurrentParent.GetParent() != 0:
                m_pCurrentParent = m_pCurrentParent.GetParent()

            m_pCurrentChild = m_pCurrentParent.GetChild()

            _SendProfileNewChildFlag()

        #//////////////////////////////////////////////////////////////////////////////////////////////
        #
        # CProfileManager
        #
        #//////////////////////////////////////////////////////////////////////////////////////////////

        char * CProfileManager.m_NodeBuffer = 0
        char * CProfileManager.m_NodeBufferOriginalPtr = 0
        def m_Root(self, arg1) -> "CProfileNode": ...
        CProfileNode * CProfileManager.m_pCurrentNode = CProfileManager.m_Root
        RwUInt32 CProfileManager.m_FrameCounter = 0
        RwUInt32 CProfileManager.m_ResetTime = 0
        CProfileIterator* CProfileManager.pIttr = 0
        RwUInt32 CProfileManager.m_NumNodesInBuffer = 0
        RwUInt32 CProfileManager.m_NumNodesAllocated = 0

        #
        #
        # This function allocates the memory buffer used to store the profile node classes.
        #
        # \param NumNodes The number of nodes which will be catered for in the memory buffer allocation.
        # If the number of nodes that need to be created exceeds the size of this buffer,
        # the profiler node class will assert telling you to increase this value.
        #
        # \see CloseProfiler
        #
        def OpenProfiler(self, NumNodes, void) -> None:
            iSize = len(CProfileNode) * NumNodes
            m_NodeBuffer = NTL_NEW char[iSize]

            RWS_ASSERT (m_NodeBuffer, "Memory for the profiler nodes was not allocated.")

            m_NodeBufferOriginalPtr = m_NodeBuffer
            m_NumNodesInBuffer = NumNodes

            g_pTimeFunc = pTimeFunc

            if pIttr == 0:
                pIttr = GetIterator()

            m_ResetTime = g_pTimeFunc()

            RWS_ASSERT (g_pTimeFunc, "No 'get time' function provided.")

        #
        #
        # Free up the memory used for the profiler node memory buffer.
        #
        # \see OpenProfiler
        #
        def CloseProfiler(self) -> None:
            RWS_ARRAY_DELETE(m_NodeBufferOriginalPtr)

            g_pTimeFunc = 0

            if pIttr:
                ReleaseIterator(pIttr)

        #
        #
        # Begin a named profile. Steps one level deeper into the tree, if a child already exists with
        # the specified name then it accumulates the profiling; otherwise a new child node is added to
        # the profile tree.
        #
        # \param pName      Name of function being profiled.
        # \param pFilename  Name of the file which this function belongs.
        # \param Linenumber Line number were this function appears in the source file.
        #
        # \note The string used is assumed to be a static string; pointer compares are used throughout
        # the profiling code for efficiency.
        #
        # \see StopProfiler
        #
        def StartProfile(self, pName, pFilename, Linenumber) -> None:
            # If the timer functions have been registered we can start taking reading.
            if g_pTimeFunc:
                if pName != m_pCurrentNode.GetName():
                    m_pCurrentNode = m_pCurrentNode.GetSubNode( pName )

                m_pCurrentNode.Call(pFilename, Linenumber)


        #
        #
        # Stop timing and record the results.
        #
        # \see StartProfiler
        #
        def StopProfile(self) -> None:
            # Return will indicate whether we should back up to our parent (we may
            # be profiling a recursive function).
            if m_pCurrentNode.Return():
                m_pCurrentNode = m_pCurrentNode.GetParent()

        #
        #
        # Reset the contents of the profiling system.
        #
        # This resets everything except for the tree structure.  All of the timing data is reset.
        #
        # \see GetTimeSinceReset
        # \see GetFrameCountSinceReset
        #
        def Reset(self) -> None:
            m_Root.Reset()
            m_FrameCounter = 0

            m_ResetTime = g_pTimeFunc()

        #
        #
        # Increment the frame counter.
        #
        def IncrementFrameCounter(self) -> None:
            m_FrameCounter += 1

        #
        #
        # Returns the elapsed time since last reset.
        #
        # \return Returns the elapsed time since last reset.
        #
        # \see GetFrameCountSinceReset
        # \see Reset
        #
        def GetTimeSinceReset(self) -> "RwReal":
            time = g_pTimeFunc()

            time -= m_ResetTime

            return RwReal(time) / MILLISECONDS_TO_SECONDS

        #
        #
        # Returns the frame count since the last reset.
        #
        # \return Returns the frame count since the last reset.
        #
        # \see GetTimeSinceReset
        # \see Reset
        #
        def GetFrameCountSinceReset(self) -> "RwUInt32":
            return m_FrameCounter

        #
        #
        # Get a pointer to an iterator starting at the root node.
        #
        # \return Pointer to an iterator.
        #
        # \see ReleaseIterator
        #
        def GetIterator(self) -> "CProfileIterator":
            return NTL_NEW CProfileIterator( m_Root )

        #
        #
        # Release an iterator.
        #
        # \param pIterator A pointer to an iterator.
        #
        # \see GetIterator
        #
        def ReleaseIterator(self, pIterator) -> None:
            NTL_DELETE( pIterator )

        #
        #
        # Broadcast the current child nodes to the workspace.
        #
        # \see BufferProfileTimes
        # \see SendAccumulatedData
        #
        def SendProfileDataToWorkspace(self) -> None:
            LastTime = g_pTimeFunc()

            # Delta time before frame rate is recalculated.
            #
            DeltaTimeLimit = BROADCASTRATE

            ThisTime = g_pTimeFunc()
            DeltaTime = ThisTime - LastTime

            AccumulateProfileTimes()

            # We'll send out the profile data every n seconds.
            if DeltaTime > DeltaTimeLimit:
                SendAccumulatedData()

                LastTime = ThisTime

            IncrementFrameCounter()

        #
        #
        # Calculates the total time for a nodes children. This is useful as you can subtract
        # this time from the total time of it's parent and see how much time was spent in the
        # parent only.
        #
        # \return Returns the time spent in the current child child.
        #
        def TotalChildTimes(self) -> "RwReal":
            Child = 0

            # Get child of current child
            pTempnode = pIttr.m_pCurrentChild.GetChild()
            if pTempnode:
                Child = pTempnode.GetTotalTime()

            # Iterate through siblings of this child and total up times.
            while not pTempnode == 0:
                pTempnode = pTempnode.GetSibling()

                if pTempnode:
                    Child = Child + pTempnode.GetTotalTime()

            return Child

        #
        #
        # Accumulate the profiler times until they are ready to be sent to the workspace.
        #
        # \see SendProfileDataToWorkspace
        # \see SendAccumulatedData
        #
        def AccumulateProfileTimes(self) -> None:
            # Get access to the first child of the current parent.
            pIttr.First()

            # Iterate through the siblings of the current child.
            while not pIttr.IsDone():
                AccumulatedCalls = pIttr.m_pCurrentChild.GetNumAccumulatedCalls()
                AccumulatedCalls += pIttr.GetCurrentTotalCalls()
                pIttr.m_pCurrentChild.SetNumAccumulatedCalls(AccumulatedCalls)

                AccumulatedTime = pIttr.m_pCurrentChild.GetNumAccumulatedTime()
                AccumulatedTime += pIttr.GetCurrentTotalTime()
                pIttr.m_pCurrentChild.SetNumAccumulatedTime(AccumulatedTime)

                AccumulatedChildTime = pIttr.m_pCurrentChild.GetNumAccumulatedChildTime()
                AccumulatedChildTime += TotalChildTimes()
                pIttr.m_pCurrentChild.SetNumAccumulatedChildTime(AccumulatedChildTime)

                AccumulatedReuslts = pIttr.m_pCurrentChild.GetNumAccumulatedResults()
                AccumulatedReuslts += 1
                pIttr.m_pCurrentChild.SetNumAccumulatedResults( AccumulatedReuslts )

                pIttr.Next()

        #
        #
        # Send the accumulated profiler data to the workspace.
        #
        # \param ThisTime. Time elapsed since last packet was sent across the network.
        #
        # \see SendProfileDataToWorkspace
        # \see AccumulateProfileTimes
        #
        def SendAccumulatedData(self) -> None:
            AccumulateCalls = 0
            AccumulateTime = 0.0
            AccumulateChild = 0.0
            Count = 0

            # Get access to the first child of the current parent.
            pIttr.First()

            # Iterate through the siblings of the current child.
            while not pIttr.IsDone():
                if pIttr.m_pCurrentChild.GetNumAccumulatedResults() > 0:
                    AccumulateCalls = pIttr.m_pCurrentChild.GetNumAccumulatedCalls() /
                    pIttr.m_pCurrentChild.GetNumAccumulatedResults()

                    AccumulateTime = pIttr.m_pCurrentChild.GetNumAccumulatedTime() /
                    RwReal(pIttr.m_pCurrentChild.GetNumAccumulatedResults())

                    AccumulateChild = pIttr.m_pCurrentChild.GetNumAccumulatedChildTime() /
                    RwReal(pIttr.m_pCurrentChild.GetNumAccumulatedResults())

                _SendProfileDataBuffer(Count, pIttr.m_pCurrentChild.GetChild() ?1:0, GetFrameCountSinceReset(), GetTimeSinceReset(), pIttr.GetCurrentParentName(), pIttr.GetCurrentName(), AccumulateCalls, AccumulateTime, pIttr.GetCurrentFileName(), pIttr.GetLineNumber(), AccumulateChild)

                pIttr.m_pCurrentChild.SetNumAccumulatedCalls(0)
                pIttr.m_pCurrentChild.SetNumAccumulatedTime(0.0)
                pIttr.m_pCurrentChild.SetNumAccumulatedChildTime(0.0)
                pIttr.m_pCurrentChild.SetNumAccumulatedResults(0)

                Count += 1

                pIttr.Next()

    # Profile
# RWS

# #endif // RWS_FUNCTIONPROFILE
