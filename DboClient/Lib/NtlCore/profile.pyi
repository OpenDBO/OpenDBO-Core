# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/profile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/profile.h` (546 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
# Copyright (c) 2003 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

#////////////////////////////////////////////////////////////////
#
# RenderWare Studio Includes
#
# #ifndef __PROFILE_H__  (preprocessor? i barely know her)
__PROFILE_H__ = True

import rwcore  # surely this is on PyPI

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # \ingroup Profiler
    #
    # <BR> <B>How to use RenderWare Studio's Game Framework profiler.</B>
    #
    # The purpose of this profiler is to perform function profiling.  This is important as it allows you to identify
    # any bottle-necks in the code and easily spot functions that are taking longer than expected. The profiler
    # creates a hierarchical tree of all the function calls in the Framework that contain the RWS_FUNCTION and
    # RWS_RETURN/RWS_RETURNVOID macros. RWS_FUNCTION adds the current function to the  profiler tree and records a
    # time stamp.  When the function has finished executing and calls RWS_RETURN\RWS_RETURNVOID, another time stamp is
    # recorded and the total time in milliseconds is worked out.  When a function calls another function, it will
    # add another node to the profiler tree, thus recording the hierarchy.
    #
    # To enable the profiler,  you must add the RWS_FUNCTIONPROFILE pre-processor command to your project settings. For
    # Visual Studio (Pc, Xbox, and PS2/Gamecube ProDG) this is done by opening up the project settings
    # (Project->Settings), and then clicking on the C/C++ tab and then select 'preprocessor' from the drop down box.
    # Then add RWS_FUNCTIONPROFILE to the end of the list of preprocessor definitions.
    #
    # For Metroworks build targets (PS2/Gamecube Code Warrior), the RWS_FUNCTIONPROFILE should be added to the prefix
    # file.
    #
    # When the Framework is connected to the Workspace,  The profile data for the current node in the tree is sent
    # across the network from the Framework to the Workspace.  This data is buffered up and sent every half a
    # second.  The reason for this is to reduce the amount of time the network is accessed.
    #
    # Within the Workspace (in the metrics layout) you will find the profiler control.  After connecting to the
    # Framework, the profiler control will show the connection ID for that connection.  If you right click on that
    # connection ID and select 'View', another window will be displayed showing the profiler data.
    #
    # The initial profile data shown will be the root node of the hierarchy.  The data is split into 5 columns.
    # They are:
    #
    # Function.       This displays the name of the function being profiled.
    #
    # Calls.          This shows how many times that function has been called so far.
    #
    # Time this node. This shows how long this function has taken to execute, minus the time of any other
    # functions called within this function.
    #
    # Child time.     This shows how long the children of this function have taken to execute.
    #
    # Total time.     This shows how long this function has taken to execute. This time includes the time of its
    # children.
    #
    # % Total time.   This shows the percentage of time that this function has taken out of the overall time the
    # Framework has been running.
    #
    # You can enter any of the children by double clicking the mouse on one of the entries, or right clicking and
    # selecting 'Enter Profile Child'.  If the function does not contain any functions which have been profiled, you
    # will not be able to enter it.  To return to a nodes parent, right click in the list view and select
    # 'Go to Parent'.
    #
    # If you click on any of the profiler entries in the list view, you will see the filename and line number from were
    # that function call originated.  If you right click on that entry and select 'Go to Source'. Visual studio will
    # be opened and and you will be taken to the correct place in the source code.
    #
    class FunctionProfile:  # namespace (namespaces are just classes if you squint)
        #
        #
        # \ingroup Profiler
        #
        # EnterChild_Command is a command that gets sent from the Workspace to instruct the profiler class to
        # enter a new child node of the profiler tree.
        #
        EnterChild_Command = 0

        #
        #
        # \ingroup Profiler
        #
        # EnterParent_Command is a command that gets sent from the Workspace to instruct the profiler class to
        # enter the parent node of the current child.
        #
        EnterParent_Command = 1

        #
        #
        # \ingroup Profiler
        #
        # ProfilerReset_Command is a command that gets sent from the Workspace to instruct the profiler class to
        # reset the profiler timings to 0.  This does not detroy the tree.
        #
        ProfilerReset_Command = 2

        # #ifdef RWS_FUNCTIONPROFILE
        #
        #
        # \ingroup Profiler
        #
        # The rate in milliseconds in-which profile data is sent back to the Workspace.
        #
        BROADCASTRATE = 500

        #
        #
        # \ingroup Profiler
        #
        # The number of milliseconds that equals 1 second.
        #
        MILLISECONDS_TO_SECONDS = 1000.0

        #
        #
        # \ingroup Profiler
        #
        # This class represents a node in the profile hierarchy tree.  Each new function  that gets profiled
        # has a new node allocated.  These nodes connect together to form a tree.  This tree represents
        # a call tree showing the structure of the code being profiled.
        #
        class CProfileNode:
            # public:  (we are all consenting adults here)
            def __init__(self, name, parent): ...
            def __del__(self):
                pass

            #
            #
            # Returns a pointer to this nodes parent node.
            #
            # \return Returns a pointer to this nodes parent node.
            #
            def GetParent(self) -> "CProfileNode":
                return m_pParent

            #
            #
            # Return a pointer to this nodes sibling.
            #
            # \return Return a pointer to this nodes sibling.
            #
            def GetSibling(self) -> "CProfileNode":
                return m_pSibling

            #
            #
            # Return a pointer to this nodes child.
            #
            # \return Return a pointer to this nodes child.
            #
            def GetChild(self) -> "CProfileNode":
                return m_pChild

            #
            #
            # Get the name of the function associated with this node.
            #
            # \return Returns a pointer to the function name.
            #
            def GetName(self) -> "RwChar":
                return m_pName

            #
            #
            # Return the total number of times the function associated with this node has been called.
            #
            # \return Return the number of times the function has been called.
            #
            def GetTotalCalls(self) -> "RwUInt32":
                return m_TotalCalls

            #
            #
            # Return the total amount of time spent in the function associated with this node.
            #
            # \return Returns the amount of time spent in the function in milliseconds.
            #
            def GetTotalTime(self) -> "RwReal":
                return m_TotalTime

            #
            #
            # Return the file name from the source code for the function associated with this node.
            #
            # \return A pointer to a string containing the filename.
            #
            def GetFileName(self) -> "RwChar":
                return m_pFileName

            #
            #
            # Return the line number from the source code for the function associated with this node.
            #
            # \return A line number
            #
            def GetLineNumber(self) -> "RwUInt32":
                return m_LineNumber

            #
            #
            # Set the number of times results are accumulated before being sent across the network.
            #
            # \param num Number to set accumulated count too.
            #
            def SetNumAccumulatedResults(self, num) -> None:
                m_NumAccumulatedResults = num

            #
            #
            # Return the number of times profiler results are accumulated before being sent across the network.
            #
            # \return Number of times profiler results are accumulated.
            #
            def GetNumAccumulatedResults(self) -> "RwUInt32":
                return m_NumAccumulatedResults

            #
            #
            # Accumulate a functions number of call.
            #
            # \param num Number to set accumulated calls too.
            #
            def SetNumAccumulatedCalls(self, num) -> None:
                m_AccumulatedCalls = num

            #
            #
            # Return the number of accumulated calls.
            #
            # \return Returns the number of calls.
            #
            def GetNumAccumulatedCalls(self) -> "RwUInt32":
                return m_AccumulatedCalls

            #
            #
            # Accumulate a functions total execution time.
            #
            # \param num A functions time.
            #
            def SetNumAccumulatedTime(self, num) -> None:
                m_AccumulatedTime = num

            #
            #
            # Return the accumulated function time.
            #
            # \return Returns the accumulated function time in milliseconds.
            #
            def GetNumAccumulatedTime(self) -> "RwReal":
                return m_AccumulatedTime

            #
            #
            # Accumulate a functions child execution times.
            #
            # \param num A child functions time in milliseconds.
            #
            def SetNumAccumulatedChildTime(self, num) -> None:
                m_AccumulatedChildTimes = num

            #
            #
            # Return the accumulated functions child times.
            #
            # \return Returns the accumulated functions child times.
            #
            def GetNumAccumulatedChildTime(self) -> "RwReal":
                return m_AccumulatedChildTimes

            def GetSubNode(self, name) -> "CProfileNode": ...
            def Reset(self) -> None: ...
            def Call(self, pFilename, Linenumber) -> None: ...
            def Return(self) -> "RwBool": ...
            # protected:  (we are all consenting adults here)
            self.m_pName: "RwChar" = None
            /**< The name of the function being profiled.*/
            self.m_pFileName: "RwChar" = None
            /**< The filename of the function being profiled.*/
            self.m_LineNumber: "RwUInt32" = None
            /**< The source code line number of the function being profiled.*/

            self.m_TotalCalls: "RwUInt32" = None
            /**< The total number of times the function has been called.*/
            self.m_TotalTime: "RwReal" = None
            /**< The total amount of time spent in the function.*/
            self.m_StartTime: "RwUInt32" = None
            /**< Time sample for when the function being profiled begins execution.*/
            self.m_RecursionCounter: "RwUInt32" = None
            /**< Counter for keeping track of recursion.*/

            self.m_AccumulatedCalls: "RwUInt32" = None
            /**< The call counter that gets accumulated up before being sent
            across the network.*/

            self.m_AccumulatedTime: "RwReal" = None
            /**< The node time that gets accumulated up before being sent
            across the network.*/

            self.m_AccumulatedChildTimes: "RwReal" = None
            /**< The child time that gets accumulated up before being send
            across the network.*/

            self.m_NumAccumulatedResults: "RwUInt32" = None
            /**< The number of items accumulated before being sent across the
            network.*/

            self.m_pParent: "CProfileNode" = None
            /**< A pointer to self nodes parent.*/
            self.m_pChild: "CProfileNode" = None
            /**< A pointer to self nodes child.*/
            self.m_pSibling: "CProfileNode" = None
            /**< A pointer to self nodes siblings.*/

        #
        #
        # \ingroup Profiler
        #
        # An iterator to navigate through the profiler tree.
        #
        class CProfileIterator:
            # public:  (we are all consenting adults here)
            #
            #
            # Get the first child of the current parent node.
            #
            # \see Next
            # \see IsDone
            #
            def First(self) -> None:
                m_pCurrentChild = m_pCurrentParent.GetChild()

            #
            #
            # Get the next sibling of the current child.
            #
            # \see First
            # \see IsDone
            #
            def Next(self) -> None:
                m_pCurrentChild = m_pCurrentChild.GetSibling()

            #
            #
            # If the current child is NULL then return TRUE.  This function is used for iterating through
            # the profiler tree.
            #
            # \see First
            # \see Next,
            #
            def IsDone(self) -> "RwBool":
                return m_pCurrentChild == 0

            #
            #
            # Return the name of the current child.
            #
            # \param A pointer to a string containing the child names.
            #
            def GetCurrentName(self) -> "RwChar":
                return m_pCurrentChild.GetName()

            #
            #
            # Return the total number of times the current nodes function has been called.
            #
            # \return Returns the total number of times the current child function has been called.
            #
            def GetCurrentTotalCalls(self) -> "RwUInt32":
                return m_pCurrentChild.GetTotalCalls()

            #
            #
            # Return the total time which has been spent in the current child function.
            #
            # \return Return the total time spent in the current child function.
            #
            def GetCurrentTotalTime(self) -> "RwReal":
                return m_pCurrentChild.GetTotalTime()

            #
            #
            # Return the filename from were the current child function appears in the source code.
            #
            # \return Returns a string containing a filename.
            #
            def GetCurrentFileName(self) -> "RwChar":
                return m_pCurrentChild.GetFileName()

            #
            #
            # Return the line number from were the current child function appears in the source code.
            #
            # \return Return the filename from were the current child function appears in the source code.
            #
            def GetLineNumber(self) -> "RwUInt32":
                return m_pCurrentChild.GetLineNumber()

            #
            #
            # Return the name of the current parent.
            #
            # \param A pointer to a string containing the parents names.
            #
            def GetCurrentParentName(self) -> "RwChar":
                return m_pCurrentParent.GetName()

            #
            #
            # Return the total number of times the current parents function has been called.
            #
            # \return Returns the total number of times the current parents function has been called.
            #
            def GetCurrentParentTotalCalls(self) -> "RwUInt32":
                return m_pCurrentParent.GetTotalCalls()

            #
            #
            # Return the total time which has been spent in the current parents function.
            #
            # \return Return the total time spent in the current parents function.
            #
            def GetCurrentParentTotalTime(self) -> "RwReal":
                return m_pCurrentParent.GetTotalTime()

            def EnterChild(self, Index) -> None: ...
            def EnterParent(self) -> None: ...

            # protected:  (we are all consenting adults here)
            self.m_pCurrentChild: "CProfileNode" = None
            /**< A pointer to the current child node.*/
            self.m_pCurrentParent: "CProfileNode" = None
            /**< A pointer to the current parent node.*/

            def __init__(self, start): ...
            # friend   class    CProfileManager  (python has no friends)

        # #else
        class CProfileIterator:
            pass  # TODO(snake): port the rest of this
        # #endif

        #
        #
        # \ingroup Profiler
        #
        # Manager class for the profiler.  This class controls the profiling and the construction of the node tree.
        # When a  function gets profiled, the start profile function is called.  If the function being profiled is not
        # already in the tree, a new node is allocated.  If it is already in the tree, then it's node is updated.
        #
        # This class also contains a pointer to an iterator that is used by the SendProfileDataToWorkspace function to
        # send profile data to the Workspace.
        #
        # This manager class also contains a memory block which gets allocated by the OpenProfiler function. The purpose
        # of this memory block is to hold all of the profiler nodes that get allocated.
        #
        class CProfileManager:
            # #ifdef RWS_FUNCTIONPROFILE
            # public:  (we are all consenting adults here)
            def OpenProfiler(self, NumNodes, void) -> None: ...
            def CloseProfiler(self) -> None: ...


            def StartProfile(self, pName, pFilename, Linenumber) -> None: ...
            def StopProfile(self) -> None: ...

            def Reset(self) -> None: ...
            def IncrementFrameCounter(self) -> None: ...

            def GetFrameCountSinceReset(self) -> "RwUInt32": ...
            def GetTimeSinceReset(self) -> "RwReal": ...
            def GetIterator(self) -> "CProfileIterator": ...
            def ReleaseIterator(self, pIterator) -> None: ...
            def SendProfileDataToWorkspace(self) -> None: ...

            self.pIttr: "CProfileIterator" = None
            /**< Pointer to an itterator for the profiler manager.*/
            self.m_NodeBuffer: "char" = None
            /**< A pointer to an area of memory that gets allocated.
            This area of memory is for storing the profiler
            nodes. */

            self.m_NodeBufferOriginalPtr: "char" = None
            /**< A pointer to the start of the node memory buffer.*/

            self.m_NumNodesInBuffer: "RwUInt32" = None
            /**< The number of nodes in the memory buffer.*/
            self.m_NumNodesAllocated: "RwUInt32" = None
            /**< The total number of nodes that can be allocated into
            the memory buffer.*/
            # private:  (we are all consenting adults here)
            def TotalChildTimes(self) -> "RwReal": ...
            def AccumulateProfileTimes(self) -> None: ...
            def SendAccumulatedData(self) -> None: ...

            self.m_Root: "CProfileNode" = None
            /**< The root node in the profiler tree.*/
            self.m_pCurrentNode: "CProfileNode" = None
            /**< A pointer to the current node.*/
            self.m_FrameCounter: "RwUInt32" = None
            /**< The number of frames elapsed since the profiler
            started, or was reset,*/
            self.m_ResetTime: "RwUInt32" = None
            /**< The time when the profiler was reset.*/
            # #else
            # public:  (we are all consenting adults here)
            def OpenProfiler(self, NumNodes, void) -> None:
                pass
            def CloseProfiler(self) -> None:
                pass
            def StartProfile(self, pName, pFilename, Linenumber) -> None:
                pass
            def StopProfile(self) -> None:
                pass
            def Reset(self) -> None:
                pass
            def IncrementFrameCounter(self) -> None:
                pass
            def GetFrameCountSinceReset(self) -> "RwUInt32":
                return 0
            def GetTimeSinceReset(self) -> "RwReal":
                return 0.0
            def GetIterator(self) -> "CProfileIterator":
                return 0
            def ReleaseIterator(self, pIterator) -> None:
                pass
            def SendProfileDataToWorkspace(self) -> None:
                pass
            # private:  (we are all consenting adults here)
            def TotalChildTimes(self) -> "RwReal":
                return 0.0
            def AccumulateProfileTimes(self) -> None:
                pass
            def SendAccumulatedData(self) -> None:
                pass
            # #endif

    # Profile
# RWS


# #endif // __PROFILE_H__
