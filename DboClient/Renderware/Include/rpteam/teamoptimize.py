# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamoptimize.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamoptimize.c` (722 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)
from rpteam import *  # noqa: F403 (it is fine)

from teamoptimize import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

#
#
#
# .....   ......   ........  ......  .         .  ......   ........  .......
# =====.. ======.. ========. ======. =..       =. ======.  ========. =======.
# =======. =======. ========/ ======/ ==..     ==. ======/  ========. =======/
# ==.  ==. ==.  ==.    ==.      ==.   ===..   ===.   ==.         ==/  ==.
# ==.  ==. ==...==.    ==.      ==.   ====.. ====.   ==.        ==/   ==....
# ==.  ==. =======/    ==.      ==.   ==.==.==/==.   ==.       ==/    =====.
# ==.  ==. ======/     ==.      ==.   ==. ===/ ==.   ==.      ==/     =====/
# ==.  ==. ==.         ==.      ==.   ==.  =/  ==.   ==.     ==/      ==.
# ==...==. ==.         ==.     .==... ==.      ==.  .==...  ==/.....  ==......
# =======. ==.         ==.    ======. ==.      ==. ======. ========.  =======.
# =====/  ==/         ==/    ======/ ==/      ==/ ======/ ========/  =======/
#
#

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================
ROUNDUP16 = lambda x: (((x) + 16 - 1) & ~(16 - 1))

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================
static RpTeam *
def TeamOptimizeStatic(team):
    opData: "RpTeamOptStatic" = None
    data: "RpTeamOptElement" = None
    element: "RpTeamDictionaryElement" = None

    numUniqueElements: "RwUInt32" = None
    numRenderElements: "RwUInt32" = None

    size: "RwUInt32" = None

    memory: "RpTeamRenderStatic" = None

    map: "RwUInt32" = None

    RwUInt32 i, j

    # For now we're not going to optimize the optimizations as it were.
    # We also keep the optimized data completely out of the dictionary.

    # Ok this system isn't great when it comes to switching elements that
    # are active in the dictionary. For example is we want a single player
    # to switch his hands then we will have to reoptimize the entire static
    # structure. Hmm not great.
    #
    # Maybe change to totalNumber as apposed to number of selected
    # then we'll have sufficient space for some changes.

    RWFUNCTION(RWSTRING("TeamOptimizeStatic"))
    RWASSERT(None != team)

    opData = &(team.opData.stat)

    numUniqueElements = 0
    numRenderElements = 0

    # Count the static objects and their use.
    for i in range(0, team.dictionary.numOfElements):
        element = &(team.dictionary.elements[i])

        if rpTEAMELEMENTSTATIC == element.type:
            selected = team.selected[i]

            if 0 < selected:
                numUniqueElements += 1
                numRenderElements += selected

    # Do we need to optimize?
    if numRenderElements == 0:
        opData.numElements = 0

        # Mark the static data as optimized.
        _rpTeamSetElementTypeOptimized( team, rpTEAMELEMENTSTATIC, rpNATEAMLOCKMODE, True )

        # Return the empty static optimized team.
        RWRETURN(team)

    # Ok we've:
    # numUniqueElements different atomics.
    # numRenderElements different actual renders!
    # We need ...

    # ... a map from dictionary to static arrays and ...
    map = team.dictionary.map
    RWASSERT(None != map)

    size = (len(RpTeamOptElement) * numUniqueElements) +
    (len(RpTeamRenderStatic) * numRenderElements)

    RWASSERT(None != opData.data)
    RWASSERT( numUniqueElements <= RpTeamDictionaryGetNumOfElements(team.dictionary) )
    RWASSERT( numRenderElements <= (RpTeamGetNumberOfPlayers(team) * RpTeamGetNumberOfElements(team)) )

    # Clean memory.
    memset(opData.data, 0, size)

    opData.numElements = numUniqueElements
    opData.optimized = False

    # Need to fix up a few pointers.
    memory = ROUNDUP16(opData.data + numUniqueElements)

    # Need to position the matrix pointers.
    while True:  # was: for(i = 0, j = 0; j < opData->numElements; i++)  TODO(snake): figure out what this loop does
        selected = team.selected[i]

        # Make sure we don't over run the dictionary elements.
        RWASSERT(i < team.dictionary.numOfElements)

        # Create our map.
        map[i] = j

        # Grab the element.
        element = &(team.dictionary.elements[i])

        if (rpTEAMELEMENTSTATIC == element.type) and (0 < selected):
            # Grab the optimization data.
            data = &(opData.data[j])

            data.numClones = selected
            data.staticRender = memory
            data.lodAtomic = &(element.element)

            j += 1

            memory += selected

    # Right, time to strip the players of their matrices.
    for i in range(0, team.data.numOfPlayers):
        player = &(team.players[i])

        # Should the player be rendered? and
        # Does it have any static elements/
        if (player.flags & TEAMPLAYERSELECTED) and (player.elementFlags & rpTEAMELEMENTSTATIC):
            # Yes.
            hierarchy: "RpHAnimHierarchy" = None

            matrixArray: "RwMatrix" = None

            # Get the frames hierarchy.
            hierarchy = RpHAnimFrameGetHierarchy(player.frame)
            RWASSERT(None != hierarchy)

            matrixArray = RpHAnimHierarchyGetMatrixArray(hierarchy)
            RWASSERT(None != matrixArray)

            # Need to look throught all the elements.
            for j in range(0, team.data.numOfPlayerElements):
                index: "RwUInt32" = None

                index = player.elements[j]

                # Is there an atomic to render?
                if rpTEAMELEMENTUNUSED != index:
                    atomic: "RpAtomic" = None

                    # Grab the dictionary element.
                    element = &(team.dictionary.elements[index])
                    RWASSERT(None != element.element)

                    # And it's atomic.
                    atomic = element.element[rpTEAMELEMENTLODFIRST]
                    RWASSERT(None != atomic)

                    if rpTEAMELEMENTSTATIC == element.type:
                        frame: "RwFrame" = None
                        id: "RwInt32" = None
                        animIndex: "RwInt32" = None
                        matrix: "RwMatrix" = None

                        opIndex: "RwUInt32" = None
                        opStack: "RwUInt32" = None

                        # Grab the frame.
                        frame = RpAtomicGetFrame(atomic)
                        RWASSERT(None != frame)

                        # Get the ID.
                        id = RpHAnimFrameGetID(frame)

                        # Get the index.
                        animIndex = RpHAnimIDGetIndex(hierarchy, id)

                        # Grab the matrix.
                        matrix = &(matrixArray[animIndex])

                        # Get the optimized data index.
                        opIndex = map[index]

                        # Get the matrix stack.
                        opStack = opData.data[opIndex].stack

                        # Set the matrix.
                        opData.data[opIndex].staticRender[opStack].matrices =
                        matrix

                        # Set the player level.
                        opData.data[opIndex].staticRender[opStack].player =
                        player

                        # Increase the optimized data elements stack.
                        opData.data[opIndex].stack += 1

    # #if (defined(RWDEBUG))  (preprocessor? i barely know her)
    # Lets just check everything completed successfully.
    for i in range(0, opData.numElements):
        RWASSERT(opData.data[i].numClones == opData.data[i].stack)
        RWASSERT(None != opData.data[i].lodAtomic)

        for j in range(0, opData.data[i].numClones):
            RWASSERT(None != opData.data[i].staticRender)
            RWASSERT(None != opData.data[i].staticRender[j].matrices)
            RWASSERT(None != opData.data[i].staticRender[j].player)
    # #endif

    # Mark the static data as optimized.
    _rpTeamSetElementTypeOptimized( team, rpTEAMELEMENTSTATIC, rpNATEAMLOCKMODE, True )

    # Check memory.
    RWCRTCHECKMEMORY()

    RWRETURN(team)

static RpTeam *
def TeamOptimizeSkinned(team):
    opData: "RpTeamOptSkin" = None
    data: "RpTeamOptElement" = None
    element: "RpTeamDictionaryElement" = None

    numUniqueElements: "RwUInt32" = None
    numRenderElements: "RwUInt32" = None

    size: "RwUInt32" = None

    memory: "RpTeamRenderSkin" = None

    map: "RwUInt32" = None

    RwUInt32 i, j

    # THIS IS FAR FROM OPTIMAL - we're replicating information for each
    # that is constant for each atomic, ie frame is always the same.


    # For now we're not going to optimize the optimizations as it were.
    # We also keep the optimized data completely out of the dictionary.

    # Ok this system isn't great when it comes to switching elements that
    # are active in the dictionary. For example is we want a single player
    # to switch his hands then we will have to reoptimize the entire skin
    # structure. Hmm not great.
    #
    # Maybe change to totalNumber as apposed to number of selected
    # then we'll have sufficient space for some changes.

    RWFUNCTION(RWSTRING("TeamOptimizeSkinned"))
    RWASSERT(None != team)

    opData = &(team.opData.skin)

    numUniqueElements = 0
    numRenderElements = 0

    # Count the skinned objects and their use.
    for i in range(0, team.dictionary.numOfElements):
        element = &(team.dictionary.elements[i])

        if rpTEAMELEMENTSKINNED == element.type:
            selected = team.selected[i]

            if 0 < selected:
                numUniqueElements += 1
                numRenderElements += selected

            # Find the first skin.
            if None == opData.firstSkin:
                atomic: "RpAtomic" = None

                atomic = element.element[rpTEAMELEMENTLODFIRST]
                RWASSERT(None != atomic)

                opData.firstSkin = RpSkinGeometryGetSkin(RpAtomicGetGeometry(atomic))
                RWASSERT(None != opData.firstSkin)

    # Do we need to optimize?
    if numRenderElements == 0:
        opData.numElements = 0

        # Mark the skin data as optimized.
        _rpTeamSetElementTypeOptimized( team, rpTEAMELEMENTSKINNED, rpNATEAMLOCKMODE, True )

        # Return the empty skin optimized team.
        RWRETURN(team)

    # Ok we've:
    # numUniqueElements different atomics.
    # numRenderElements different actual renders!
    # We need ...

    # ... a map from dictionary to skin arrays and ...
    map = team.dictionary.map
    RWASSERT(None != map)

    size = (len(RpTeamOptElement) * numUniqueElements) +
    (len(RpTeamRenderSkin) * numRenderElements)

    RWASSERT(None != opData.data)
    RWASSERT( numUniqueElements <= RpTeamDictionaryGetNumOfElements(team.dictionary) )
    RWASSERT( numRenderElements <= (RpTeamGetNumberOfPlayers(team) * RpTeamGetNumberOfElements(team)) )

    # Clean memory.
    memset(opData.data, 0, size)

    opData.numElements = numUniqueElements
    opData.optimized = False

    # Need to fix up a few pointers.
    memory = (opData.data + numUniqueElements)

    # Need to position the matrix pointers.
    while True:  # was: for(i = 0, j = 0; j < opData->numElements; i++)  TODO(snake): figure out what this loop does
        selected = team.selected[i]

        # Make sure we don't over run the dictionary elements.
        RWASSERT(i < team.dictionary.numOfElements)

        # Create our map.
        map[i] = j

        # Grab the element.
        element = &(team.dictionary.elements[i])

        if (rpTEAMELEMENTSKINNED == element.type) and (0 < selected):
            # Grab the optimization data.
            data = &(opData.data[j])

            data.numClones = selected
            data.skinRender = memory
            data.lodAtomic = &(element.element)

            j += 1

            memory += selected

    # Right, time to strip the players of their matrices.
    for i in range(0, team.data.numOfPlayers):
        player = &(team.players[i])

        # Should the player be rendered? and
        # Does it have any skin elements/
        if (player.flags & TEAMPLAYERSELECTED) and (player.elementFlags & rpTEAMELEMENTSKINNED):
            # Need to look throught all the elements.
            for j in range(0, team.data.numOfPlayerElements):
                index: "RwUInt32" = None

                index = player.elements[j]

                # Is there an atomic to render?
                if rpTEAMELEMENTUNUSED != index:
                    # Grab the dictionary element.
                    element = &(team.dictionary.elements[index])
                    RWASSERT(None != element.element)

                    if rpTEAMELEMENTSKINNED == element.type:
                        opIndex: "RwUInt32" = None
                        opStack: "RwUInt32" = None

                        # Get the optimized data index.
                        opIndex = map[index]

                        # Get the matrix stack.
                        opStack = opData.data[opIndex].stack

                        # #if(!defined(TEAMMATRIXCACHECACHE))
                        # Set the matrixCache.
                        opData.data[opIndex].skinRender[opStack].matrixCache =
                        player.skinCache.matrixCache
                        # #endif

                        # Set the player level.
                        opData.data[opIndex].skinRender[opStack].player =
                        player

                        # Increase the optimized data elements stack.
                        opData.data[opIndex].stack += 1

    # #if (defined(RWDEBUG))
    # Lets just check everything completed successfully.
    for i in range(0, opData.numElements):
        RWASSERT(opData.data[i].numClones == opData.data[i].stack)
        RWASSERT(None != opData.data[i].lodAtomic)

        for j in range(0, opData.data[i].numClones):
            RWASSERT(None != opData.data[i].skinRender)
            # #if(!defined(TEAMMATRIXCACHECACHE))
            RWASSERT(None != opData.data[i].skinRender[j].matrixCache)
            # #endif
            RWASSERT(None != opData.data[i].skinRender[j].player)
    # #endif

    # Mark the skinned data as optimized.
    _rpTeamSetElementTypeOptimized( team, rpTEAMELEMENTSKINNED, rpNATEAMLOCKMODE, True )

    # Check memory.
    RWCRTCHECKMEMORY()

    RWRETURN(team)

static RpTeam *
def TeamOptimizePatch(team):
    RWFUNCTION(RWSTRING("TeamOptimizePatch"))
    RWASSERT(None != team)

    # Mark the patch data as optimized.
    _rpTeamSetElementTypeOptimized( team, rpTEAMELEMENTPATCH, rpNATEAMLOCKMODE, True )

    RWRETURN(team)

static RpTeam *
def TeamUnoptimizeStatic(team):
    opData: "RpTeamOptStatic" = None

    RWFUNCTION(RWSTRING("TeamUnoptimizeStatic"))
    RWASSERT(None != team)

    opData = &(team.opData.stat)
    opData.optimized = False
    opData.numElements = 0

    RWRETURN(team)

static RpTeam *
def TeamUnoptimizeSkinned(team):
    opData: "RpTeamOptSkin" = None

    RWFUNCTION(RWSTRING("TeamUnoptimizeSkinned"))
    RWASSERT(None != team)

    opData = &(team.opData.skin)
    opData.optimized = False
    opData.numElements = 0
    opData.firstSkin = None

    RWRETURN(team)

static RpTeam *
def TeamUnoptimizePatch(team):
    opData: "RpTeamOptPatch" = None

    RWFUNCTION(RWSTRING("TeamUnoptimizePatch"))
    RWASSERT(None != team)

    opData = &(team.opData.patch)
    opData.optimized = False

    RWRETURN(team)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
RpTeam *
_rpTeamOptimizeCreate( RpTeam *team, RwUInt32 type, RwUInt32 locked __RWUNUSED__ )
    stat = team
    skin = team
    patch = team

    RWFUNCTION(RWSTRING("_rpTeamOptimizeCreate"))
    RWASSERT(None != team)

    if (rpTEAMELEMENTSTATIC & type) and (False == team.opData.stat.optimized):
        stat = TeamUnoptimizeStatic(team)
        RWASSERT(stat == team)
        stat = TeamOptimizeStatic(team)
        RWASSERT(stat == team)

    if (rpTEAMELEMENTSKINNED & type) and (False == team.opData.skin.optimized):
        skin = TeamUnoptimizeSkinned(team)
        RWASSERT(skin == team)
        skin = TeamOptimizeSkinned(team)
        RWASSERT(skin == team)

    if (rpTEAMELEMENTPATCH & type) and (False == team.opData.patch.optimized):
        patch = TeamUnoptimizePatch(team)
        RWASSERT(patch == team)
        patch = TeamOptimizePatch(team)
        RWASSERT(patch == team)

    if (stat == team) and (skin == team) and (patch == team):
        RWRETURN(team)
    else:
        RWRETURN(None)

RpTeam *
_rpTeamOptimizeDestroy( RpTeam *team, RwUInt32 type, RwUInt32 locked )
    ret = None

    RWFUNCTION(RWSTRING("_rpTeamOptimizeDestroy"))
    RWASSERT(None != team)

    # Mark the data as no longer optimized, slighty ott.
    _rpTeamSetElementTypeOptimized(team, type, locked, False)

    # And destroy the data.
    if rpTEAMELEMENTSTATIC & type:
        ret = TeamUnoptimizeStatic(team)
        RWASSERT(team == ret)

    if rpTEAMELEMENTSKINNED & type:
        ret = TeamUnoptimizeSkinned(team)
        RWASSERT(team == ret)

    if rpTEAMELEMENTPATCH & type:
        ret = TeamUnoptimizePatch(team)
        RWASSERT(team == ret)

    RWRETURN(ret)


RpTeam *
_rpTeamSetElementTypeOptimized( RpTeam *team, RwUInt32 type, RwUInt32 locked __RWUNUSED__, RwBool optimized )
    RWFUNCTION(RWSTRING("_rpTeamSetElementTypeOptimized"))
    RWASSERT(None != team)

    if rpTEAMELEMENTSTATIC & type:
        team.opData.stat.optimized = optimized

    if rpTEAMELEMENTSKINNED & type:
        team.opData.skin.optimized = optimized

    if rpTEAMELEMENTPATCH & type:
        team.opData.patch.optimized = optimized

    # Updata global optimized flag.
    team.opData.optimized = team.opData.patch.optimized and
    team.opData.skin.optimized and
    team.opData.patch.optimized

    RWRETURN(team)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
