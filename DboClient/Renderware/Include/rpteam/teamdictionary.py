# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamdictionary.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamdictionary.c` (980 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from rpteam import *  # noqa: F403 (it is fine)

# #if (defined(SKY2_DRVMODEL_H))  (preprocessor? i barely know her)
from rppds import *  # noqa: F403 (it is fine)
# #endif /* (defined(SKY2_DRVMODEL_H)) */

from teamdictionary import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

#
#
#
# .....   ......    ...  ......  ......    ..    ..  ..    ..    ....    ..  ..
# =====.. ======.   ===. ======. ======.   ==..  ==. ==.   ==..  ====..  ==. ==.
# ======. ======/  ====/ ======/ ======/  ====.. ==. ==.  ====.. =====.. ==. ==.
# ==. ==.   ==.   ==.      ==.     ==.   ==. ==. ===.==. ==. ==. ==. ==. ==. ==.
# ==. ==.   ==.   ==.      ==.     ==.   ==. ==. ===.==. ==..==. ==..==/ ==. ==.
# ==. ==.   ==.   ==.      ==.     ==.   ==. ==. ======. ======. =====/  ==..==/
# ==. ==.   ==.   ==.      ==.     ==.   ==. ==. ======. ======. ====..   ====/
# ==. ==.   ==.   ==.      ==.     ==.   ==. ==. ==.===. ==. ==. ==.==.    ==.
# ==..==.  .==... ==...    ==.    .==... ==..==/ ==.===. ==. ==. ==.==..   ==.
# ======/ ======. ====.    ==.   ======.  ====/  ==. ==. ==. ==. ==. ==.   ==.
# =====/  ======/  ===/    ==/   ======/   ==/   ==/ ==/ ==/ ==/ ==/ ==/   ==/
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

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================
static RpMaterial *
def TeamDictionaryReplaceMaterialPipelines(material, data):
    newPipelines: "RxPipeline" = None
    oldPipeline: "RxPipeline" = None
    index: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TeamDictionaryReplaceMaterialPipelines"))
    RWASSERT(None != material)
    RWASSERT(None != data)

    newPipelines = data
    RWASSERT(None != newPipelines)

    material = RpMaterialGetPipeline(material, oldPipeline)
    RWASSERT(None != material)

    # Only replace the pipeline is one exists.
    if None != oldPipeline:
        RWASSERT(rwID_TEAMPLUGIN == oldPipeline.pluginId)
        index = oldPipeline.pluginData

        RWASSERT(None != newPipelines[index])
        material = RpMaterialSetPipeline(material, newPipelines[index])
        RWASSERT(None != material)

    RWRETURN(material)

static RpAtomic *
def TeamDictionaryReplacePipelines(atomic, newPipelines):
    geometry: "RpGeometry" = None
    oldPipeline: "RxPipeline" = None
    index: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TeamDictionaryReplacePipelines"))
    RWASSERT(None != atomic)
    RWASSERT(None != newPipelines)

    # First replace the atomic pipeline.
    RpAtomicGetPipeline(atomic, oldPipeline)
    RWASSERT(None != oldPipeline)

    # #if (defined(TEAMPIPEEXTENSIONS))
    oldPipeline = (oldPipeline).render
    # #endif /* (defined(TEAMPIPEEXTENSIONS)) */

    # Get the pipelines index.
    RWASSERT(rwID_TEAMPLUGIN == oldPipeline.pluginId)
    index = oldPipeline.pluginData
    RWASSERT(None != newPipelines[index])

    # #if (defined(TEAMPIPEEXTENSIONS))
    ((atomic.pipeline)).render = newPipelines[index]
    # #else /* (defined(TEAMPIPEEXTENSIONS)) */
    atomic = RpAtomicSetPipeline(atomic, newPipelines[index])
    RWASSERT(None != atomic)
    # #endif /* (defined(TEAMPIPEEXTENSIONS)) */

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    geometry = RpGeometryForAllMaterials( geometry, TeamDictionaryReplaceMaterialPipelines, newPipelines )
    RWASSERT(None != geometry)

    RWRETURN(atomic)

static RpAtomic *
def TeamDictionaryRenderCallBack(atomic):
    RWFUNCTION(RWSTRING("TeamDictionaryRenderCallBack"))
    RWASSERT(None != atomic)

    if _rpTeamPipeRenderAtomic(atomic):
        RWRETURN(atomic)

    RWRETURN(None)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
RpTeamDictionaryElement *
_rpTeamDictionaryDestroyElement( RpTeamDictionaryElement *element )
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTeamDictionaryDestroyElement"))
    RWASSERT(None != element)

    for i in range(0, rpTEAMELEMENTLODSUP):
        _rpTeamDictionaryDestroyLODElement(element, i)

    element.type = rpNATEAMELEMENTTYPE

    RWRETURN(element)

RpTeamDictionaryElement *
_rpTeamDictionaryDestroyLODElement( RpTeamDictionaryElement *element, RwUInt32 lodIndex )
    RWFUNCTION(RWSTRING("_rpTeamDictionaryDestroyLODElement"))
    RWASSERT(None != element)
    RWASSERT(rpTEAMELEMENTLODSUP > lodIndex)

    if None != element.element[lodIndex]:
        atomic = element.element[lodIndex]

        # Special case destruction.
        match element.type:
            case rpTEAMELEMENTSTATIC:
                frame: "RwFrame" = None

                # Grab the atomics frame.
                frame = RpAtomicGetFrame(atomic)
                RWASSERT(None != frame)

                # Forget it.
                RpAtomicSetFrame(atomic, None)

                # Destroy it.
                RwFrameDestroy(frame)

                break
            case rpTEAMELEMENTSKINNED:
                case rpTEAMELEMENTPATCH:
                    break
            case _:
                # Shouldn't get here.
                RWASSERT(False)
                break

        # Destroy the atomic.
        RpAtomicDestroy(atomic)

        element.element[lodIndex] = None

    RWRETURN(element)

RpTeamPlayer *
_rpTeamDictionarySetElement( RpTeamPlayer *player, RwUInt32 playerIndex, RwUInt32 dictionaryIndex )
    dictionary: "RpTeamDictionary" = None
    element: "RpTeamDictionaryElement" = None

    present: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTeamDictionarySetElement"))
    RWASSERT(None != player)
    RWASSERT(player.team.data.numOfPlayerElements > playerIndex)

    # Get the present element;
    present = player.elements[playerIndex]

    # Get the team's dictionary.
    dictionary = player.team.dictionary
    RWASSERT(None != dictionary)

    # Is the slot already in use?
    if rpTEAMELEMENTUNUSED != present:
        # Make things a little easier.
        element = &(dictionary.elements[present])

        # Yes - then lets get rid of it.
        RWASSERT(0 < element.refCount)

        element.refCount -= 1

        player.elements[playerIndex] = rpTEAMELEMENTUNUSED

        # Is the player selected.
        if player.flags & TEAMPLAYERSELECTED:
            # Then also reduce the selection count.
            player.team.selected[present] --

            # Need to flag that type of element as no longer optimized.
            _rpTeamSetElementTypeOptimized( player.team, element.type, rpNATEAMLOCKMODE, False )

            RWASSERT( element.refCount >= player.team.selected[present] )

    # Now lets get the new element from the dictionary.

    # Are we setting an element.
    if rpTEAMELEMENTUNUSED != dictionaryIndex:
        # Yes - then lets use it.
        element = &(dictionary.elements[dictionaryIndex])

        RWASSERT(_rpTeamLODNumOf(element.element) > 0)

        # Increase reference count.
        element.refCount += 1

        # Is the player selected.
        if player.flags & TEAMPLAYERSELECTED:
            # Then also reduce the selection count.
            player.team.selected[dictionaryIndex] ++

            # Need to flag that type of element as no longer optimized.
            _rpTeamSetElementTypeOptimized( player.team, element.type, rpNATEAMLOCKMODE, False )

            RWASSERT( element.refCount >= player.team.selected[dictionaryIndex] )

    player.elements[playerIndex] = dictionaryIndex

    RWRETURN(player)

RpTeamDictionary *
_rpTeamDictionaryDestroy( RpTeamDictionary *dictionary )
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTeamDictionaryDestroy"))
    RWASSERT(None != dictionary)
    RWASSERT(None != dictionary.elements)

    # Now lets delete the dictionary elements.
    for i in range(0, dictionary.numOfElements):
        element = &(dictionary.elements[i])

        _rpTeamDictionaryDestroyElement(element)

        # #if (defined(RWDEBUG))
        if True:  # scoped block (python does not have those, so here is an if)
            j: "RwUInt32" = None

            for j in range(0, rpTEAMELEMENTLODSUP):
                RWASSERT(None == element.element[j])

            RWASSERT(rpNATEAMELEMENTTYPE == element.type)
        # #endif /* (defined(RWDEBUG)) */

    RWRETURN(dictionary)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

#
# _rpTeamDictionaryAtomicRights
#
# Team atomic rights callback. Setup the team dictionary atomic's pipeline,
# called if the atomic was streamout with the correct right plugin id.
# ie If the atomic was streamed out as part of a team dictionary.
#
# Inputs: object - RpAtomic object to setup.
# offset - Offset of team extension in atomic.
# size   - Size of team externsion data.
# extraData - Hint at the correct pipeline to attach.
# Outputs: RwBool - TRUE if pipeline was attached successfully.
RwBool
_rpTeamDictionaryAtomicRights( void *object, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__, RwUInt32 extraData )
    atomic: "RpAtomic" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpTeamDictionaryAtomicRights"))
    RWASSERT(None != object)
    atomic = object
    RWASSERT(None != atomic)

    # #if (defined(SKY2_DRVMODEL_H))
    # Get the pipeline from the pds system...
    pipeline = RpPDSGetPipe(extraData)
    # #else /* (defined(SKY2_DRVMODEL_H)) */
    if True:  # scoped block (python does not have those, so here is an if)
        pipelines: "RxPipeline" = None

        # Get the team pipelines.
        pipelines = _rpTeamGetRenderPipelines()
        RWASSERT(None != pipelines)
        RWASSERT(None != pipelines[extraData])

        pipeline = pipelines[extraData]
    # #endif /* (defined(SKY2_DRVMODEL_H)) */
    RWASSERT(None != pipeline)
    atomic = RpAtomicSetPipeline(atomic, pipeline)
    RWASSERT(None != atomic)

    RWRETURN(True)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpteam
# \ref RpTeamDictionaryGetNumOfElements returns the number of elements the
# team's dictionary can contain.
#
# \param dictionary Pointer to the dictionary to query.
#
# \return Returns total number elements the dictionary can contain.
#
# \see RpTeamCreate
# \see RpTeamGetDictionary
# \see RpTeamDictionarySetElement
# \see RpTeamDictionaryGetElement
# \see RpTeamDictionarySetLODElement
# \see RpTeamDictionaryGetLODElement
RwUInt32
def RpTeamDictionaryGetNumOfElements(dictionary):
    RWAPIFUNCTION(RWSTRING("RpTeamDictionaryGetNumOfElements"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != dictionary)

    RWRETURN(dictionary.numOfElements)

#
# \ingroup rpteam
# \ref RpTeamDictionarySetElement is used to set an atomic element into the
# dictionary. As no level of detail is specified it's assumed to be
# using \ref RpTeamElementLOD default rpTEAMELEMENTLODFIRST.
#
# To permanently remove an element from the dictionary, set a NULL element
# into the dictionary element.
#
# \param dictionary Pointer to the dictionary to added the element to.
# \param atomic     Pointer to the atomic to add.
# \param type       Element type.
# \param index      Location in the dictionary to add the element.
#
# \return Returns a pointer to the dictionary if successful or NULL if there
# is an error.
#
# \see RpTeamGetDictionary
# \see RpTeamLock
# \see RpTeamDictionaryGetNumOfElements
# \see RpTeamDictionaryGetElement
# \see RpTeamDictionarySetLODElement
# \see RpTeamDictionaryGetLODElement
# \see RpTeamPlayerSetElement
RpTeamDictionary *
def RpTeamDictionarySetElement(dictionary, atomic, type, index):
    retDictionary: "RpTeamDictionary" = None

    RWAPIFUNCTION(RWSTRING("RpTeamDictionarySetElement"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != dictionary)
    RWASSERT(dictionary.numOfElements > index)

    retDictionary =
    RpTeamDictionarySetLODElement( dictionary, atomic, type, rpTEAMELEMENTLODFIRST, index )

    RWRETURN(dictionary)

#
# \ingroup rpteam
# \ref RpTeamDictionaryGetElement is used to return an atomic element from the
# team dictionary. The element will remain in the dictionary.
#
# \param dictionary Pointer to the dictionary to query.
# \param index      Location in the dictionary to get the element.
#
# \return Returns a pointer to the atomic if successful or NULL if there
# is an error.
#
# \see RpTeamGetDictionary
# \see RpTeamDictionaryGetNumOfElements
# \see RpTeamDictionarySetElement
# \see RpTeamDictionarySetLODElement
# \see RpTeamDictionaryGetLODElement
# \see RpTeamPlayerGetElement
RpAtomic *
def RpTeamDictionaryGetElement(dictionary, index):
    element: "RpAtomic" = None

    RWAPIFUNCTION(RWSTRING("RpTeamDictionaryGetElement"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != dictionary)
    RWASSERT(dictionary.numOfElements > index)

    element = RpTeamDictionaryGetLODElement( dictionary, rpTEAMELEMENTLODFIRST, index )

    RWRETURN(element)

#
# \ingroup rpteam
# \ref RpTeamDictionarySetLODElement is used to set an atomic element into the
# dictionary. The dictionary elements are broken up into a number of levels of
# detail, defined by \ref rpTEAMELEMENTMAXLOD. The atomic element will be stored
# in the correct level of detail index.
#
# We define two extra special levels of detail called \ref rpTEAMELEMENTLODSHADOW1
# and \ref rpTEAMELEMENTLODSHADOW4, which should be used for shadow
# rendering geometry. This geometry should be low detail, none textured, with no
# pre-light colors. The geometry should also be generated from a single mesh.
#
# To permanently remove an element from the dictionary, set a NULL element
# into the dictionary element with the correct level of detail.
#
# \param dictionary Pointer to the dictionary to add the element to.
# \param atomic     Pointer to the atomic to add.
# \param type       Element type.
# \param lodIndex   Level of detail index.
# \param index      Location in the dictionary to add the element.
#
# \return Returns a pointer to the dictionary if successful or NULL if there
# is an error.
#
# \see RpTeamGetDictionary
# \see RpTeamLock
# \see RpTeamDictionaryGetNumOfElements
# \see RpTeamDictionaryGetLODElement
# \see RpTeamPlayerSetElement
RpTeamDictionary *
def RpTeamDictionarySetLODElement(dictionary, atomic, type, lodIndex, index):
    element: "RpTeamDictionaryElement" = None

    RWAPIFUNCTION(RWSTRING("RpTeamDictionarySetLODElement"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != dictionary)
    RWASSERT(dictionary.numOfElements > index)
    RWASSERT(rpTEAMELEMENTLODSUP > lodIndex)

    # Grab the element in question.
    element = &(dictionary.elements[index])

    # Check reference.
    RWASSERT(0 == element.refCount)

    # Lets destroy any previous element.
    _rpTeamDictionaryDestroyLODElement(element, lodIndex)
    RWASSERT(None == element.element[lodIndex])
    RWASSERT( (rpNATEAMELEMENTTYPE == element.type) or (element.type == type) )

    # Are we given a new atomic?
    if None != atomic:
        # Yes - then clone the atomic.
        newAtomic: "RpAtomic" = None

        # #if(defined(RWDEBUG))
        if True:  # scoped block (python does not have those, so here is an if)
            geometry: "RpGeometry" = None
            geomFlags: "RwUInt32" = None

            geometry = RpAtomicGetGeometry(atomic)
            RWASSERT(None != geometry)
            geomFlags = RpGeometryGetFlags(geometry)
            RWASSERT((geomFlags & rpGEOMETRYTRISTRIP) == rpGEOMETRYTRISTRIP)
        # #endif /*(defined(RWDEBUG))*/

        # Clone the given atomic.
        newAtomic = RpAtomicClone(atomic)
        RWASSERT(None != newAtomic)

        # We do not support user render callbacks
        newAtomic.renderCallBack = None

        # Store the newAtomic and it's type.
        element.element[lodIndex] = newAtomic
        element.type = type

        # Special case construction.
        match type:
            case rpTEAMELEMENTSTATIC:
                frame: "RwFrame" = None
                id: "RwInt32" = None

                # Grab the atomics frame ...
                frame = RpAtomicGetFrame(atomic)
                RWASSERT(None != frame)

                # and it's id.
                id = RpHAnimFrameGetID(frame)
                frame = None

                # Create the new atomic it's own frame.
                frame = RwFrameCreate()
                RWASSERT(None != frame)

                # Set the frames id.
                RpHAnimFrameSetID(frame, id)

                # Set the newAtomics frame.
                RpAtomicSetFrame(newAtomic, frame)

                # Attach static pipeline.
                newAtomic = _rpTeamStaticAttachCustomPipeline(newAtomic)
                break
            case rpTEAMELEMENTSKINNED:
                # Setup the atomic with some custom skinning.
                newAtomic = _rpTeamSkinAttachCustomPipeline(newAtomic)
                break
            case rpTEAMELEMENTPATCH:
                break
            case _:
                # Shouldn't get here.
                RWASSERT(False)
                break

        RWASSERT(None != newAtomic)

        # #if (defined (SKY2_DRVMODEL_H))

        newAtomic = _rpTeamSkyAttachMaterialPipeline(newAtomic, type)
        RWASSERT(None != newAtomic)

        # #else /* (defined (SKY2_DRVMODEL_H)) */

        # Do we need to overload the pipeline?
        if (rpTEAMELEMENTLODSHADOW1 == lodIndex) or (rpTEAMELEMENTLODSHADOW4 == lodIndex):
            newAtomic = _rpTeamShadowAttachPipeline(newAtomic, type, False)
        elif _rpTeamMatFXEffectsEnabled(newAtomic):
            newAtomic = _rpTeamMatFXAttachPipeline(newAtomic, type)

        RWASSERT(None != newAtomic)
        RWASSERT(None != dictionary.elements[index].element[lodIndex])
        RWASSERT(dictionary.elements[index].type == type)

        # #endif /* (defined (SKY2_DRVMODEL_H)) */


    RWRETURN(dictionary)

#
# \ingroup rpteam
# \ref RpTeamDictionaryGetLODElement is used to return an element's level of
# detail atomic from the team dictionary. The element will remain in the
# dictionary.
#
# \param dictionary      Pointer to the dictionary to query.
# \param lodIndex        Level of detail index.
# \param dictionaryIndex Location in the dictionary to get the element.
#
# \return Returns a pointer to the atomic if successful or NULL if there
# is an error.
#
# \see RpTeamGetDictionary
# \see RpTeamDictionaryGetNumOfElements
# \see RpTeamDictionarySetLODElement
# \see RpTeamPlayerGetElement
RpAtomic *
def RpTeamDictionaryGetLODElement(dictionary, lodIndex, dictionaryIndex):
    element: "RpAtomic" = None

    RWAPIFUNCTION(RWSTRING("RpTeamDictionaryGetLODElement"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != dictionary)
    RWASSERT(dictionary.numOfElements > dictionaryIndex)
    RWASSERT(rpTEAMELEMENTLODSUP > lodIndex)

    element = dictionary.elements[dictionaryIndex].element[lodIndex]

    RWRETURN(element)

#
# \ingroup rpteam
# \ref RpTeamDictionaryCreate is called to create an \ref RpTeamDictionary
# object. The team dictionary object contains the player elements used to
# construct a team's players.
#
# \param numOfDictionaryElements Number of elements the dictionary can hold.
#
# \return Returns a pointer to the team dictionary if successful or NULL if
# there is an error.
#
# \see RpTeamDictionaryDestroy
# \see RpTeamDestroy
# \see RpTeamCreate
# \see RpTeamSetDictionary
# \see RpTeamGetDictionary
RpTeamDictionary *
def RpTeamDictionaryCreate(numOfDictionaryElements):
    dictionary = None

    sizeDictionary = 0

    RWAPIFUNCTION(RWSTRING("RpTeamDictionaryCreate"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(0 < numOfDictionaryElements)

    # We first calculate how much memory is needed.
    sizeDictionary = len(RpTeamDictionary) +
    # --- TeamDictionary ---
    (len(RpTeamDictionaryElement) * numOfDictionaryElements) +
    # --- TeamOptimise map --
    (len(RwUInt32) * numOfDictionaryElements)

    # Malloc some space.
    # Determine size with slack for 16 byte alignment.
    dictionary = RwMalloc(sizeDictionary, rwID_TEAMDICTIONARY | rwMEMHINTDUR_EVENT)

    # Did we get some?
    if None != dictionary:
        memory: "void" = None

        # Blank the memory.
        memset(dictionary, 0, sizeDictionary)

        # Pointer fixup ...
        memory = (dictionary + 1)

        # ... the dictionary elements.
        dictionary.elements = memory

        # ... the dictionary map.
        memory = (void *)&(dictionary.elements[numOfDictionaryElements])
        dictionary.map = memory

        # Setup the requested data.
        dictionary.numOfElements = numOfDictionaryElements
    else:
        RWERROR((E_RW_NOMEM, sizeDictionary))

    # Return the dictionary.
    RWRETURN(dictionary)

#
# \ingroup rpteam
# \ref RpTeamDictionaryDestroy is called to destroy a team dictionary
# object. All the elements and all the levels of detail in the team
# dictionary will be destroyed.
#
# \param dictionary Pointer to the dictionary to destroy.
#
# \return Returns TRUE if successful or FALSE if there is an error.
#
# \see RpTeamDictionaryCreate
# \see RpTeamGetDictionary
# \see RpTeamDestroy
RwBool
def RpTeamDictionaryDestroy(dictionary):
    RWAPIFUNCTION(RWSTRING("RpTeamDictionaryDestroy"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != dictionary)
    RWASSERT(None != dictionary.elements)

    # Clean up and destroy the dictionary.
    _rpTeamDictionaryDestroy(dictionary)

    # Free the memory.
    RwFree(dictionary)

    RWRETURN(True)

#
# \ingroup rpteam
# \ref RpTeamDictionaryInstance is called to instance the dictionary
# elements. All elements in the dictionary and all levels of detail
# will be instanced. \ref RpAtomicInstance contains more details
# about the instancing process.
#
# This function must be called between \ref RwCameraBeginUpdate and
# \ref RwCameraEndUpdate as this function executes the rendering
# pipelines to guarantee that all the needed data is generated.
#
# NOTE: See the platform specific documentation to see if this feature is
# not supported on your target platform.
#
# \param dictionary Pointer to the dictionary to instance.
#
# \return Returns the dictionary if successful or NULL if there is an error.
#
# \see RpAtomicInstance
# \see RpTeamGetDictionary
RpTeamDictionary *
def RpTeamDictionaryInstance(dictionary):
    iElement: "RwUInt32" = None
    instancePipelines: "RxPipeline" = None
    renderPipelines: "RxPipeline" = None

    dummyFrame: "RwFrame" = None

    RWAPIFUNCTION(RWSTRING("RpTeamDictionaryInstance"))
    RWASSERT(0 < TeamModule.numInstances)
    RWASSERT(None != dictionary)
    RWASSERT(None != dictionary.elements)

    # Lets create a dummy frame.
    dummyFrame = RwFrameCreate()
    RWASSERT(None != dummyFrame)

    instancePipelines = _rpTeamInstancePipelinesCreate()
    if None != instancePipelines:
        renderPipelines = _rpTeamGetRenderPipelines()
        RWASSERT(None != renderPipelines)

        # We go throught the dictionary, instancing all the elements.
        for iElement in range(0, RpTeamDictionaryGetNumOfElements(dictionary)):
            element: "RpTeamDictionaryElement" = None

            iLod: "RwUInt32" = None

            # Grab the dictionary element.
            element = &(dictionary.elements[iElement])
            RWASSERT(None != element)

            for iLod in range(0, rpTEAMELEMENTLODSUP):
                atomic: "RpAtomic" = None

                # Grab the atomic.
                atomic = element.element[iLod]

                if None != atomic:
                    cacheFrame: "RwFrame" = None
                    instanceSuccess: "RwBool" = None

                    # Cache the atomics frame.
                    cacheFrame = RpAtomicGetFrame(atomic)
                    # Attach the dummy frame.
                    atomic = RpAtomicSetFrame(atomic, dummyFrame)
                    RWASSERT(None != atomic)

                    # Need an atomic render callback.
                    atomic.renderCallBack = TeamDictionaryRenderCallBack

                    atomic = TeamDictionaryReplacePipelines(atomic, instancePipelines)
                    RWASSERT(None != atomic)

                    instanceSuccess = RpAtomicInstance(atomic)
                    RWASSERT(instanceSuccess)
                    RWASSERT((atomic.geometry.flags & rpGEOMETRYNATIVE) == rpGEOMETRYNATIVE)

                    atomic = TeamDictionaryReplacePipelines(atomic, renderPipelines)
                    RWASSERT(None != atomic)

                    # Disable the callback.
                    atomic.renderCallBack = None

                    # Reattach the old frame.
                    atomic = RpAtomicSetFrame(atomic, cacheFrame)
                    RWASSERT(None != atomic)

        # Destroy the instancing pipelines.
        _rpTeamInstancePipelinesDestroy()
    else:
        # #if (defined (SKY2_DRVMODEL_H))
        # We go throught the dictionary, instancing all the elements.
        for iElement in range(0, RpTeamDictionaryGetNumOfElements(dictionary)):
            element: "RpTeamDictionaryElement" = None

            iLod: "RwUInt32" = None

            # Grab the dictionary element.
            element = &(dictionary.elements[iElement])
            RWASSERT(None != element)

            for iLod in range(0, rpTEAMELEMENTLODSUP):
                atomic: "RpAtomic" = None

                # Grab the atomic.
                atomic = element.element[iLod]

                if None != atomic:
                    cacheFrame: "RwFrame" = None
                    instanceSuccess: "RwBool" = None

                    # Cache the atomics frame.
                    cacheFrame = RpAtomicGetFrame(atomic)
                    # Attach the dummy frame.
                    atomic = RpAtomicSetFrame(atomic, dummyFrame)
                    RWASSERT(None != atomic)

                    # Need an atomic render callback.
                    atomic.renderCallBack = TeamDictionaryRenderCallBack

                    instanceSuccess = RpAtomicInstance(atomic)
                    RWASSERT(instanceSuccess)
                    RWASSERT((atomic.geometry.flags & rpGEOMETRYNATIVE) == rpGEOMETRYNATIVE)

                    # Disable the callback.
                    atomic.renderCallBack = None

                    # Reattach the old frame.
                    atomic = RpAtomicSetFrame(atomic, cacheFrame)
                    RWASSERT(None != atomic)
        # #else /* (defined (SKY2_DRVMODEL_H)) */
        RwDebugSendMessage(rwDEBUGMESSAGE, "Team plugin", "Platform does not support pre-instancing.")
        # #endif /* (defined (SKY2_DRVMODEL_H)) */

    # Lets destroy the dummy frame.
    RwFrameDestroy(dummyFrame)

    RWRETURN(dictionary)
