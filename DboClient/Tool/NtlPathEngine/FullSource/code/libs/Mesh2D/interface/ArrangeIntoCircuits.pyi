# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/ArrangeIntoCircuits.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/interface/ArrangeIntoCircuits.h` (211 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ARRANGE_INTO_CIRCUITS_INCLUDED  (preprocessor? i barely know her)
ARRANGE_INTO_CIRCUITS_INCLUDED = True

from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.HandleTarget import *  # noqa: F403 (it is fine)
from common.HandleList import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
typename cHandleList<T>.iterator
def FirstEntryAfterExit_Convex(exit, list):
    iterator = typename cHandleList<T>.iterator
    while 1:
        i: "iterator" = None
        result = list._list.end()
        for i in range(list._list.begin(), list._list.end()):
            entry = (*i).entryEdge()
            if entry == exit:
                assertD(result == list._list.end())  # we depend on the fact that a given edge can be entered at most once
                result = i
        if result != list._list.end():
            return result

        exit = exit.twin().prev().twin()

# assumes that at most one of the cuts passed in enters or exits any given mesh edge
# assumes also that entry will always come after entry within any given mesh edge
# these assumptions will be valid, for example, for overlapping polygons or boolean results
# leaves 'cuts' empty
# template <class T>  (duck typing has entered the chat)
def ArrangeIntoCircuits_Convex(cuts, circuits) -> None:
    if cuts._list.empty():
        return
    if cuts._list.size() == 1:
        # internal cut or circuit with only one cut
        circuits._list.push_back(cHandleList<T>)
        circuits._list.back()._list.swap(cuts._list)
        return

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        circuits._list.push_back(cHandleList<T>)
        exiting_cut = cuts._list.front()
        circuits._list.back()._list.push_back(exiting_cut)

        while 1:
            exit = exiting_cut.exitEdge()
            typename cHandleList<T>.iterator next_i =
            FirstEntryAfterExit_Convex(exit, cuts)

            if next_i == cuts._list.begin():
                break

            exiting_cut = *next_i
            circuits._list.back()._list.push_back(exiting_cut)
            cuts._list.erase(next_i)

        cuts._list.pop_front()
    while not cuts._list.empty():
        pass  # TODO(snake): port the rest of this


    # template <class T>  (duck typing has entered the chat)
typename cHandleList<T>.iterator
def FirstEntryAfterExit(exitEE, exitLine, list):
    iterator = typename cHandleList<T>.iterator

    # first, entries in the same element edge as the exit

    i: "iterator" = None
    result = list._list.end()
    for i in range(list._list.begin(), list._list.end()):
        entry = (*i).entryEdge()
        if entry == exitEE and EntryIsAfterExit(exitEE, exitLine, (*i).refEntryLine()):
            if result == list._list.end() or EntryIsAfterEntry(exitEE, (*i).refEntryLine(), (*result).refEntryLine()):
                result = i
    if result != list._list.end():
        return result

    # then follow external element edges

    loopCheck = exitEE

    exitEE = exitEE.twin().prev().twin()

    while 1:
        #.. TODO add check for infinite loop

        result = list._list.end()
        for i in range(list._list.begin(), list._list.end()):
            entry = (*i).entryEdge()
            if entry == exitEE:
                if result == list._list.end() or EntryIsAfterEntry(exitEE, (*i).refEntryLine(), (*result).refEntryLine()):
                    result = i
        if result != list._list.end():
            return result

        assertD(exitEE != loopCheck)

        exitEE = exitEE.twin().prev().twin()

# leaves 'cuts' empty
# template <class T>  (duck typing has entered the chat)
def ArrangeIntoCircuits(cuts, circuits) -> None:
    if cuts._list.empty():
        return
    if cuts._list.size() == 1:
        # internal cut or circuit with only one cut
        circuits._list.push_back(cHandleList<T>)
        circuits._list.back()._list.swap(cuts._list)
        return

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        circuits._list.push_back(cHandleList<T>)
        exiting_cut = cuts._list.front()
        circuits._list.back()._list.push_back(exiting_cut)

        while 1:
            exit = exiting_cut.exitEdge()
            typename cHandleList<T>.iterator next_i =
            FirstEntryAfterExit(exit, exiting_cut.refExitLine(), cuts)

            if next_i == cuts._list.begin():
                break

            exiting_cut = *next_i
            circuits._list.back()._list.push_back(exiting_cut)
            cuts._list.erase(next_i)

        cuts._list.pop_front()
    while not cuts._list.empty():
        pass  # TODO(snake): port the rest of this

    # #endif
