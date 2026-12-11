# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/multiTexEffect.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/multiTexEffect.c` (1329 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# multiTexEffect.c
#
# Multi-texturing effects: 'base class' functionality.

#
# Includes
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from multiTex import *  # noqa: F403 (it is fine)
from multiTexEffect import *  # noqa: F403 (it is fine)

#
# Defines
MAXPLATFORMID = (rwID_PCD3D9)
DEFAULTPATHSIZE = 256

#
# Local types

RpPtrMTEffect = union RpPtrMTEffect
class RpPtrMTEffect:
    self.ptrMTEffect: "RpMTEffect" = None
    self.constptrMTEffect: "RpMTEffect" = None

RpPtrMTEffectDict = union RpPtrMTEffectDict
class RpPtrMTEffectDict:
    self.ptrMTEffectDict: "RpMTEffectDict" = None
    self.constptrMTEffectDict: "RpMTEffectDict" = None

EffectRegEntry = struct EffectRegEntry
@dataclass  # was a struct
class EffectRegEntry:
    self.platformID: "RwPlatformID" = None

    self.destroy: "rpMTEffectDestroyCallBack" = None
    self.streamRead: "rpMTEffectStreamReadCallBack" = None
    self.streamWrite: "rpMTEffectStreamWriteCallBack" = None
    self.streamGetSize: "rpMTEffectStreamGetSizeCallBack" = None

BinaryEffectDict = struct BinaryEffectDict
@dataclass  # was a struct
class BinaryEffectDict:
    self.numEffects: "RwUInt32" = None

BinaryEffect = struct BinaryEffect
@dataclass  # was a struct
class BinaryEffect:
    self.platformID: "RwUInt32" = None

Iterator = struct Iterator
@dataclass  # was a struct
class Iterator:
    self.cur: "RwLLLink" = None
    self.end: "RwLLLink" = None

#
# Local variables
EffectRegEntries = [None] * MAXPLATFORMID+1  # was EffectRegEntry[MAXPLATFORMID+1]

DummyDict = None

#
# Macros

rwLLLinkGetConstData = lambda linkvar,type,entry: None
((((linkvar))-offsetof(type,entry)))

# Linked-list iterator
IteratorInit = lambda _iter, _list: None
MACRO_START \
{ \
(_iter).end = rwLinkListGetTerminator(&(_list)); \
(_iter).cur = rwLinkListGetFirstLLLink(&(_list)); \
\
MACRO_STOP

IteratorValid = lambda _iter: ((_iter).cur != (_iter).end)
IteratorNext = lambda _iter: ((_iter).cur = rwLLLinkGetNext((_iter).cur))

IteratorGetEffect = lambda _iter: None
(rwLLLinkGetData((_iter).cur, RpMTEffect, dictLink))

IteratorGetDict = lambda _iter: None
(rwLLLinkGetData((_iter).cur, RpMTEffectDict, dictListLink))

IteratorGetConstEffect = lambda _iter: None
(rwLLLinkGetConstData((_iter).cur, RpMTEffect, dictLink))

IteratorGetConstDict = lambda _iter: None
(rwLLLinkGetConstData((_iter).cur, RpMTEffectDict, dictListLink))

#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# SPI functions.
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
RwBool
_rpMTEffectSystemInit()
    RWFUNCTION(RWSTRING("_rpMTEffectSystemInit"))

    # Initialize the registry
    memset(EffectRegEntries, 0, len(EffectRegEntries))

    RWRETURN(True)

#
RwBool
_rpMTEffectRegisterPlatform(RwPlatformID platformID, rpMTEffectStreamReadCallBack streamRead, rpMTEffectStreamWriteCallBack streamWrite, rpMTEffectStreamGetSizeCallBack streamGetSize, rpMTEffectDestroyCallBack destroy)
    regEntry: "EffectRegEntry" = None

    RWFUNCTION(RWSTRING("_rpMTEffectRegisterPlatform"))
    RWASSERT(platformID and platformID < MAXPLATFORMID)
    RWASSERT(streamRead)
    RWASSERT(streamWrite)
    RWASSERT(streamGetSize)

    regEntry = EffectRegEntries[platformID]
    regEntry.platformID = platformID
    regEntry.streamRead = streamRead
    regEntry.streamWrite = streamWrite
    regEntry.streamGetSize = streamGetSize
    regEntry.destroy = destroy

    RWRETURN(True)

#
RwBool
_rpMTEffectOpen()
    RwUInt32 pathSize, totalSize
    path: "RwChar" = None

    RWFUNCTION(RWSTRING("_rpMTEffectOpen"))

    rwLinkListInitialize(RPMULTITEXTUREGLOBAL(effect.dictList))

    # Create a default dictionary
    DummyDict = RpMTEffectDictCreate()
    if not DummyDict:
        RWRETURN(False)

    RPMULTITEXTUREGLOBAL(effect.currentDict) = DummyDict

    # Set up a default effects path and scratch mem for filenames
    pathSize = len(RwChar) * DEFAULTPATHSIZE
    totalSize = 2*pathSize + len(RwChar) * rpMTEFFECTNAMELENGTH
    path = RwMalloc(totalSize, rwID_MULTITEXPLUGIN | rwMEMHINTDUR_GLOBAL)
    if not path:
        RpMTEffectDictDestroy(RPMULTITEXTUREGLOBAL(effect.currentDict))
        RWERROR((E_RW_NOMEM, totalSize))
        RWRETURN(False)

    memset(path, 0, totalSize)
    RPMULTITEXTUREGLOBAL(effect.path) = path
    RPMULTITEXTUREGLOBAL(effect.scratchMem) = path + DEFAULTPATHSIZE
    RPMULTITEXTUREGLOBAL(effect.pathSize) = pathSize

    RWRETURN(True)

#
RwBool
_rpMTEffectClose()
    iter: "Iterator" = None
    effectDictsExistOnShutdown: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpMTEffectClose"))

    # Free the effect path and scratch mem
    if RPMULTITEXTUREGLOBAL(effect.path):
        RwFree(RPMULTITEXTUREGLOBAL(effect.path))
        RPMULTITEXTUREGLOBAL(effect.path) = None
        RPMULTITEXTUREGLOBAL(effect.scratchMem) = None
        RPMULTITEXTUREGLOBAL(effect.pathSize) = 0

    #
    # Look for the dummy dictionary we created in _rpMTEffectOpen and
    # destroy it if it still exists. Any other dictionaries should have
    # been destroyed by the app (where they must have been created), so
    # assert if there are any.
    IteratorInit(iter, RPMULTITEXTUREGLOBAL(effect.dictList))
    while IteratorValid(iter):
        dict = IteratorGetConstDict(iter)

        if dict == DummyDict:
            RpMTEffectDictDestroy(DummyDict)
            DummyDict = None
            break

        IteratorNext(iter)

    # Check if anything left in the list
    effectDictsExistOnShutdown =
    not rwLinkListEmpty(RPMULTITEXTUREGLOBAL(effect.dictList))

    RWASSERT(False == effectDictsExistOnShutdown)
    RWRETURN(True)

#
RpMTEffect *
_rpMTEffectInit(RpMTEffect *effect, RwPlatformID platformID)
    RWFUNCTION(RWSTRING("_rpMTEffectInit"))
    RWASSERT(effect)

    memset(effect, 0, len(RpMTEffect))

    effect.platformID = platformID
    effect.refCount = 1
    rwLLLinkInitialize(effect.dictLink)

    #
    # Add the effect to the current dictionary unless this
    # is a dummy effect (no platform ID).
    if platformID and RPMULTITEXTUREGLOBAL(effect.currentDict):
        RpMTEffectDictAddEffect( RPMULTITEXTUREGLOBAL(effect.currentDict), effect)

    RWRETURN(effect)

#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpmultitex
# \ref RpMTEffectSetPath
# adds a path to the search paths for the effect and effects dictionary files
# \param path The path to be added to the search paths
# \return A valid \ref RwChar pointer if successful, NULL otherwise
# \see RpMTEffectGetPath
const RwChar *
def RpMTEffectSetPath(path):
    newPathSize: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectSetPath"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(path)

    # How big is the string (incl NULL)
    newPathSize = (rwstrlen(path) + 1) * len(RwChar)

    # Is the buffer big enough
    if newPathSize > RPMULTITEXTUREGLOBAL(effect.pathSize):
        totalSize: "RwUInt32" = None
        newPath: "RwChar" = None

        # Need to realloc
        totalSize = 2*newPathSize + len(RwChar)*rpMTEFFECTNAMELENGTH
        newPath = (RwChar *)
        RwRealloc(RPMULTITEXTUREGLOBAL(effect.path), totalSize, rwID_MULTITEXPLUGIN | rwMEMHINTDUR_GLOBAL | rwMEMHINTFLAG_RESIZABLE)

        if not newPath:
            RWERROR((E_RW_NOMEM, totalSize))
            RWRETURN(None)

        RPMULTITEXTUREGLOBAL(effect.path) = newPath
        RPMULTITEXTUREGLOBAL(effect.scratchMem) =
        (newPath + newPathSize)
        RPMULTITEXTUREGLOBAL(effect.pathSize) = newPathSize

    # Copy the path (including NUL terminator)
    memcpy(RPMULTITEXTUREGLOBAL(effect.path), path, newPathSize)

    RWRETURN(path)

#
# \ingroup rpmultitex
# \ref RpMTEffectGetPath
# get the current search paths for effect files and effects dictionary files
# \return A valid \ref RwChar pointer to the path
# \see RpMTEffectSetPath
RwChar *
def RpMTEffectGetPath():
    RWAPIFUNCTION(RWSTRING("RpMTEffectGetPath"))
    RWASSERT(_rpMultiTextureModule.numInstances)

    RWRETURN(RPMULTITEXTUREGLOBAL(effect.path))

#
# RpMTEffectDict functions

#
# \ingroup rpmultitex
# \ref RpMTEffectDictStreamGetSize
# gets the size of the effect dictionary file for streaming.
# \param dict The RpMTEffectDict we need the information for.
# \return A \ref RwUInt32, the size of the effect dictionary.
# \see RpMTEffectDictStreamWrite
# \see RpMTEffectDictStreamRead
RwUInt32
def RpMTEffectDictStreamGetSize(dict):
    size: "RwUInt32" = None
    iter: "Iterator" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictStreamGetSize"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(dict)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    # First get the size of the effectDictionary without the extension chunks
    size = rwCHUNKHEADERSIZE + len(BinaryEffectDict)

    # Now find out the size of all the textures
    IteratorInit(iter, dict.effectList)
    while IteratorValid(iter):
        effect = IteratorGetConstEffect(iter)

        size += rwCHUNKHEADERSIZE + RpMTEffectStreamGetSize(effect)

        IteratorNext(iter)

    RWRETURN(size)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictStreamWrite
# writes an effect dictionary to a stream.
# \param dict The RpMTEffectDict to be written to the stream.
# \param stream The \ref RwStream to be written to.
# \return A valid RpMTEffectDict pointer if successful, NULL otherwise.
# \see RpMTEffectDictStreamRead
# \see RpMTEffectDictStreamGetSize
const RpMTEffectDict *
def RpMTEffectDictStreamWrite(dict, stream):
    length: "RwUInt32" = None
    binDict: "BinaryEffectDict" = None
    iter: "Iterator" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictStreamWrite"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(dict)
    RWASSERT(stream)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    length = RpMTEffectDictStreamGetSize(dict)
    if not length:
        RWRETURN(None)

    if not RwStreamWriteChunkHeader(stream, rwID_MTEFFECTDICT, length):
        RWRETURN(None)

    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, len(RwUInt32)):
        RWRETURN(None)

    # Write out the header
    binDict.numEffects = 0

    IteratorInit(iter, dict.effectList)
    while IteratorValid(iter):
        binDict.numEffects += 1
        IteratorNext(iter)

    RwMemLittleEndian32(binDict, len(binDict))
    if not RwStreamWrite(stream, binDict, len(binDict)):
        RWRETURN(None)

    # Write all the effects
    IteratorInit(iter, dict.effectList)
    while IteratorValid(iter):
        effect = IteratorGetConstEffect(iter)

        if not RpMTEffectStreamWrite(effect, stream):
            RWRETURN(None)

        IteratorNext(iter)

    # And we're all done
    RWRETURN(dict)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictStreamRead
# reads an effect dictionary from a stream.
#
# The sequence to locate and read a multi-texture effect dictionary
# from a binary stream is as follows:
# \code
# RwStream *stream;
# RpMTEffectDict *newMTEffectDict;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_MTEFFECTDICT, NULL, NULL) )
# {
# newMTEffectDict = RpMTEffectDictStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream The stream the effect dicitonary is to be read from.
#
# \return A valid pointer to a RpMTEffectDict if successful, NULL otherwise.
#
# \see RpMTEffectDictStreamWrite
# \see RpMTEffectDictStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
#
RpMTEffectDict *
def RpMTEffectDictStreamRead(stream):
    RwUInt32 size, version
    binDict: "BinaryEffectDict" = None
    dict: "RpMTEffectDict" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictStreamRead"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(stream)

    # Read header
    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if not RwStreamRead(stream, binDict, size):
        RWRETURN(None)

    RwMemNative32(binDict, len(binDict))

    # Create a new dictionary
    dict = RpMTEffectDictCreate()
    if not dict:
        RWRETURN(None)

    # Read in the effects
    while binDict.numEffects -= 1:
        effect: "RpMTEffect" = None

        if not RwStreamFindChunk(stream, rwID_MTEFFECTNATIVE, size, version) or not (effect = RpMTEffectStreamRead(stream)):
            # Tidy up and exit
            RpMTEffectDictDestroy(dict)
            RWRETURN(None)

        RpMTEffectDictAddEffect(dict, effect)

        # Dict holds ref count
        RpMTEffectDestroy(effect)

    # And we're all done
    RWRETURN(dict)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictCreate
# creates an empty effect dictionary. \ref RpMTEffectDictAddEffect can be used to add
# effects to the effect dictionary
# \return A valid pointer to a RpMTEffectDict if successful, NULL otherwise
# \see RpMTEffectDictDestroy
# \see RpMTEffectDictAddEffect
RpMTEffectDict *
def RpMTEffectDictCreate():
    dict: "RpMTEffectDict" = None
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictCreate"))
    RWASSERT(_rpMultiTextureModule.numInstances)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    # Allocate the memory
    size = len(RpMTEffectDict)
    dict = RwMalloc(size, rwID_MULTITEXPLUGIN | rwMEMHINTDUR_EVENT)
    if not dict:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    rwLinkListInitialize(dict.effectList)

    # Add to global list of dictionaries
    rwLinkListAddLLLink( RPMULTITEXTUREGLOBAL(effect.dictList), dict.dictListLink)

    RWRETURN(dict)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictDestroy
# destroys an effect dictionary. The reference counts of all the effects contained in the
# dictionary are decreased and the memory associated with the dictionary freed.
# \param dict The dictionary to be destroyed
# \see RpMTEffectDictCreate
void
def RpMTEffectDictDestroy(dict):
    iter: "Iterator" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictDestroy"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(dict)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    # Unset current dict if it's this one
    if dict == RPMULTITEXTUREGLOBAL(effect.currentDict):
        RPMULTITEXTUREGLOBAL(effect.currentDict) = None

    # Remove all the effects (handles ref counts)
    IteratorInit(iter, dict.effectList)
    while IteratorValid(iter):
        PtrMTEffect: "RpPtrMTEffect" = None

        PtrMTEffect.constptrMTEffect = IteratorGetConstEffect(iter)

        IteratorNext(iter)

        RpMTEffectDictRemoveEffect(PtrMTEffect.ptrMTEffect)

    # Remove from global list of dictionaries
    rwLinkListRemoveLLLink(dict.dictListLink)

    # Free the memory
    RwFree(dict)

    RWRETURNVOID()

#
# \ingroup rpmultitex
# \ref RpMTEffectDictForAllDictionaries
# executes a callback function for all active effect dictionaries. The callback function
# can have specified user datas.
# \param callBack The callback function to be executed for all dictionaries.
# \param data The user specified data passed on to the callback function for each dictionary.
# \return A \ref RwBool (always TRUE at the moment)
# \see RpMTEffectDictForAllEffects
RwBool
def RpMTEffectDictForAllDictionaries(callBack, data):
    iter: "Iterator" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictForAllDictionaries"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(callBack)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    IteratorInit(iter, RPMULTITEXTUREGLOBAL(effect.dictList))
    while IteratorValid(iter):
        PtrMTEffectDict: "RpPtrMTEffectDict" = None

        PtrMTEffectDict.constptrMTEffectDict = IteratorGetConstDict(iter)

        IteratorNext(iter)
        if not callBack(PtrMTEffectDict.ptrMTEffectDict, data):
            # Early out
            RWRETURN(True)

    RWRETURN(True)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictForAllEffects
# executes a callback for every effect contained in an effect dictionary.
# \param dict A pointer to the RpMTEffectDict.
# \param callBack The callback function to be executed for every effect
# \param data The user specified data passed on to the callback function for each effect.
# \return A valid pointer to a RpMTEffectDict.
# \see RpMTEffectDictForAllDictionaries
const RpMTEffectDict *
def RpMTEffectDictForAllEffects(dict, callBack, data):
    iter: "Iterator" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictForAllEffects"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(dict)
    RWASSERT(callBack)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    IteratorInit(iter, dict.effectList)
    while IteratorValid(iter):
        PtrMTEffect: "RpPtrMTEffect" = None

        PtrMTEffect.constptrMTEffect = IteratorGetConstEffect(iter)

        IteratorNext(iter)
        if not callBack(PtrMTEffect.ptrMTEffect, data):
            # Early out
            RWRETURN(dict)

    RWRETURN(dict)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictAddEffect
# adds an effect to an effect dictionary. The dictionary must have been initialized before
# calling this function
# \param dict The effect dictionary the effect it to be added to
# \param effect The effect to be added to the effect dictionary
# \return A valid pointer to the RpMTEffectDict
# \see RpMTEffectDictForAllEffects
# \see RpMTEffectDictCreate
RpMTEffectDict *
def RpMTEffectDictAddEffect(dict, effect):
    RWAPIFUNCTION(RWSTRING("RpMTEffectDictAddEffect"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)
    RWASSERT(dict)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    # Is it already in a dictionary?
    if effect.dictLink.next:
        # Remove and kill ref
        rwLinkListRemoveLLLink(effect.dictLink)
        RpMTEffectDestroy(effect)

    # Add to new dictionary, incrementing ref count
    rwLinkListAddLLLink(dict.effectList, effect.dictLink)
    RpMTEffectAddRef(effect)

    RWRETURN(dict)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictRemoveEffect
# removes an effect from the current effect dictionary. The effect's reference count is decreased.
# If the effect's reference count reaches zero, the effect is destroyed
# \param effect The effect to be removed
# \return A valid pointer to the RpMTEffect if its refence count is not zero, NULL
# otherwise
# \see RpMTEffectDictAddEffect
RpMTEffect *
def RpMTEffectDictRemoveEffect(effect):
    RWAPIFUNCTION(RWSTRING("RpMTEffectDictRemoveEffect"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)

    # Is it in a dictionary?
    if effect.dictLink.next:
        # Remove and kill ref
        rwLinkListRemoveLLLink(effect.dictLink)
        RpMTEffectDestroy(effect)

    RWRETURN(effect)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictFindNamedEffect
# finds an effect in an effect dictionary using the effect's name.
# \param dict The effect dictionary to be looked into.
# \param name The name of the effect to look for.
# \return A valid pointer to a RpMTEffect if the effect is found,
# NULL otherwise
# \see RpMTEffectFind
# \see RpMTEffectSetName
RpMTEffect *
def RpMTEffectDictFindNamedEffect(dict, name):
    iter: "Iterator" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectDictFindNamedEffect"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(dict)
    RWASSERT(name)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    IteratorInit(iter, dict.effectList)
    while IteratorValid(iter):
        PtrMTEffect: "RpPtrMTEffect" = None

        PtrMTEffect.constptrMTEffect = IteratorGetConstEffect(iter)

        if 0 == rwstrcmp(PtrMTEffect.constptrMTEffect.name, name):
            RWRETURN(PtrMTEffect.ptrMTEffect)

        IteratorNext(iter)

    # Not found
    RWRETURN(None)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictSetCurrent
# Sets the current effect dictionary.
# \param dict The dictionary to be set as current
# \return A valid pointer to a RpMTEffectDict
# \see RpMTEffectDictGetCurrent
RpMTEffectDict *
def RpMTEffectDictSetCurrent(dict):
    RWAPIFUNCTION(RWSTRING("RpMTEffectDictSetCurrent"))
    RWASSERT(_rpMultiTextureModule.numInstances)

    RPMULTITEXTUREGLOBAL(effect.currentDict) = dict

    RWRETURN(dict)

#
# \ingroup rpmultitex
# \ref RpMTEffectDictGetCurrent
# Gets the current dictionary.
# \return A pointer to the current RpMTEffectDict.
# \see RpMTEffectDictSetCurrent
RpMTEffectDict *
def RpMTEffectDictGetCurrent():
    RWAPIFUNCTION(RWSTRING("RpMTEffectDictGetCurrent"))
    RWASSERT(_rpMultiTextureModule.numInstances)

    RWRETURN(RPMULTITEXTUREGLOBAL(effect.currentDict))

#
# RpMTEffect functions

#
# \ingroup rpmultitex
# \ref RpMTEffectCreateDummy
# Creates a dummy effect. The effect is not named and the initial setup is a
# default one.
# \return A pointer to the created RpMTEffect
# \see RpMTEffectSetName
# \see RpMTEffectDestroy
RpMTEffect *
def RpMTEffectCreateDummy():
    effect: "RpMTEffect" = None
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectCreateDummy"))
    RWASSERT(_rpMultiTextureModule.numInstances)

    # Allocate memory
    size = len(RpMTEffect)
    effect = RwMalloc(size, rwID_MULTITEXPLUGIN | rwMEMHINTDUR_EVENT)
    if not effect:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    # Initialize the data
    _rpMTEffectInit(effect, (RwPlatformID) 0)

    RWRETURN(effect)

#
# \ingroup rpmultitex
# \ref RpMTEffectDestroy
# destroys the effect if it's the last reference to it, otherwise decreases the
# reference count of the effect.
# \param effect The effect to be destroyed.
# \see RpMTEffectCreateDummy
void
def RpMTEffectDestroy(effect):
    RWAPIFUNCTION(RWSTRING("RpMTEffectDestroy"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)

    effect -= 1.refCount

    # Is this the last reference?
    if 0 == effect.refCount:
        RpMTEffectDictRemoveEffect(effect)

        if effect.platformID:
            # Check for platform specific destructor
            regEntry = &EffectRegEntries[effect.platformID]
            RWASSERT(regEntry)
            if regEntry.destroy:
                regEntry.destroy(effect)
                RWRETURNVOID()

        # It's just a single block of memory
        RwFree(effect)

    RWRETURNVOID()

#
# \ingroup rpmultitex
# \ref RpMTEffectStreamGetSize
# Gets the size of the effect for streaming use.
# \param effect The effect we want the size of.
# \return The size of the effect, a \ref RwUInt32
# \see RpMTEffectStreamWrite
# \see RpMTEffectStreamRead
RwUInt32
def RpMTEffectStreamGetSize(effect):
    regEntry: "EffectRegEntry" = None
    size: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectStreamGetSize"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)
    RWASSERT(effect.platformID)

    regEntry = EffectRegEntries[effect.platformID]
    RWASSERT(regEntry.streamGetSize)

    # Header size  - platform ID and name
    size = rwCHUNKHEADERSIZE
    + len(BinaryEffect)
    + rwCHUNKHEADERSIZE
    + _rwStringStreamGetSize(effect.name)

    # Platform specific data
    RWASSERT(regEntry.streamGetSize)
    size += rwCHUNKHEADERSIZE
    + regEntry.streamGetSize(effect)

    RWRETURN(size)

#
# \ingroup rpmultitex
# \ref RpMTEffectStreamWrite
# writes an effect to a stream.
# \param effect The effect to be written
# \param stream The \ref RwStream to write to.
# \return A valid pointer to the RpMTEffect if successful, NULL otherwise.
# \see RpMTEffectStreamGetSize
# \see RpMTEffectStreamRead
const RpMTEffect *
def RpMTEffectStreamWrite(effect, stream):
    effectOut = None
    chunkSize: "RwInt32" = None
    binEffect: "BinaryEffect" = None
    regEntry: "EffectRegEntry" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectStreamWrite"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)
    RWASSERT(stream)

    # Write the header
    chunkSize = RpMTEffectStreamGetSize(effect)
    binEffect.platformID = effect.platformID
    RwMemLittleEndian32(binEffect, len(binEffect))

    if not RwStreamWriteChunkHeader(stream, rwID_MTEFFECTNATIVE, chunkSize) or not RwStreamWriteChunkHeader(stream, rwID_STRUCT, len(binEffect)) or not RwStreamWrite(stream, binEffect, len(binEffect)):
        RWRETURN(None)

    # Write the effect name
    if not _rwStringStreamWrite(effect.name, stream):
        RWRETURN(None)

    # Write platform specific extension
    regEntry = EffectRegEntries[effect.platformID]
    RWASSERT(regEntry.streamWrite)

    effectOut = regEntry.streamWrite(effect, stream)

    RWRETURN(effectOut)

#
# \ingroup rpmultitex
# \ref RpMTEffectStreamRead
# reads an effect from a stream.
#
# The sequence to locate and read a multi-texture effect from a binary
# stream is as follows:
# \code
# RwStream *stream;
# RpMTEffect *newMTEffect;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_MTEFFECTNATIVE, NULL, NULL) )
# {
# newMTEffect = RpMTEffectStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream The stream to read from
#
# \return A valid pointer to a RpMTEffect if successful, NULL otherwise.
#
# \see RpMTEffectStreamWrite
# \see RpMTEffectStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
RpMTEffect *
def RpMTEffectStreamRead(stream):
    binEffect: "BinaryEffect" = None
    regEntry: "EffectRegEntry" = None
    effect: "RpMTEffect" = None
    name = [None] * rpMTEFFECTNAMELENGTH  # was RwChar[rpMTEFFECTNAMELENGTH]
    RwUInt32 version, length

    RWAPIFUNCTION(RWSTRING("RpMTEffectStreamRead"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(stream)

    # Read header
    if not RwStreamFindChunk(stream, rwID_STRUCT, None, None) or not RwStreamRead(stream, binEffect, len(binEffect)):
        RWRETURN(None)

    # Get registry entry for this platform
    RwMemNative32(binEffect, len(binEffect))
    RWASSERT(binEffect.platformID and (binEffect.platformID <= MAXPLATFORMID))
    regEntry = EffectRegEntries[binEffect.platformID]
    if not regEntry.streamRead:
        RWRETURN(None)

    # Read the effect name
    if not _rwStringStreamFindAndRead(name, stream):
        RWRETURN(None)

    # Now read platform specific extension
    if not RwStreamFindChunk(stream, rwID_EXTENSION, length, version):
        RWRETURN(None)

    effect = regEntry.streamRead(stream, binEffect.platformID, version, length)
    if not effect:
        RWRETURN(None)

    # Copy across the name
    RpMTEffectSetName(effect, name)

    RWRETURN(effect)

#
# \ingroup rpmultitex
# \ref RpMTEffectFind
# If an effect is found in a dictionary, it's reference count will be
# increased, or otherwise will be created with a reference count of one.
#
# \param name The name of the effect to be found.
# \return A valid pointer to the RpMTEffect if successful, NULL otherwise
# \see RpMTEffectCreateDummy
# \see RpMTEffectSetName
RpMTEffect *
def RpMTEffectFind(name):
    effect = None
    stream: "RwStream" = None
    scratch: "RwChar" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectFind"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(name)
    RWASSERT(rwstrlen(name) < rpMTEFFECTNAMELENGTH)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    # Look in the current effect dictionary if one is defined
    if RPMULTITEXTUREGLOBAL(effect.currentDict):
        effect = RpMTEffectDictFindNamedEffect( RPMULTITEXTUREGLOBAL(effect.currentDict), name)
    else:
        iter: "Iterator" = None

        # Try searching all dictionaries
        IteratorInit(iter, RPMULTITEXTUREGLOBAL(effect.dictList))
        while IteratorValid(iter):
            dict = IteratorGetConstDict(iter)

            effect = RpMTEffectDictFindNamedEffect(dict, name)
            if effect:
                break

            IteratorNext(iter)

    # Return if we found it
    if effect:
        RpMTEffectAddRef(effect)
        RWRETURN(effect)

    # Otherwise try opening a file
    scratch = RPMULTITEXTUREGLOBAL(effect.scratchMem)
    rwstrcpy(scratch, RPMULTITEXTUREGLOBAL(effect.path))
    rwstrncat(scratch, name, rpMTEFFECTNAMELENGTH - 1)
    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, scratch)
    if not stream:
        RWRETURN(None)

    # Look for native multitexture effect chunk
    if not RwStreamFindChunk(stream, rwID_MTEFFECTNATIVE, None, None):
        RwStreamClose(stream, None)
        RWRETURN(None)

    # Read effect - it will be automatically added to the dictionary
    effect = RpMTEffectStreamRead(stream)
    RwStreamClose(stream, None)

    RWRETURN(effect)

#
# \ingroup rpmultitex
# \ref RpMTEffectWrite
# writes an effect to a file. The name used for the file is the name of the effect,
# as defined by \ref RpMTEffectSetName.
# \param effect The effect to be written.
# \return A valid pointer to the RpMTEffect if successful, NULL otherwise.
# \see RpMTEffectSetName
# \see RpMTEffectStreamWrite
# \see RpMTEffectStreamGetSize
# \see RpMTEffectStreamRead
const RpMTEffect *
def RpMTEffectWrite(effect):
    effectOut = None
    stream: "RwStream" = None

    RWAPIFUNCTION(RWSTRING("RpMTEffectWrite"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)
    RWASSERT(rwstrlen(effect.name) > 0)
    RWASSERT(effect.platformID)

    # Open the file
    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, effect.name)
    if stream:
        # Write the effect
        effectOut = RpMTEffectStreamWrite(effect, stream)

        RwStreamClose(stream, None)

    RWRETURN(effectOut)

#
# \ingroup rpmultitex
# \ref RpMTEffectSetName
# sets the name of the effect. The name is used for writing the effect to a file
# and find functions
# \param effect The effect to be named
# \param name The name of the effect
# \return A valid pointer to the RpMTEffect
# \see RpMTEffectWrite
# \see RpMTEffectFind
# \see RpMTEffectDictFindNamedEffect
# \see RpMTEffectGetName
RpMTEffect *
def RpMTEffectSetName(effect, name):
    RWAPIFUNCTION(RWSTRING("RpMTEffectSetName"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)
    RWASSERT(name and rwstrlen(name) < rpMTEFFECTNAMELENGTH)

    rwstrncpy(effect.name, name, rpMTEFFECTNAMELENGTH - 1)

    RWRETURN(effect)

#
# \ingroup rpmultitex
# \ref RpMTEffectGetName
# gets the name of the effect.
# \param effect The effect to be queried.
# \return A pointer to a \ref RwChar containing the name of the effect.
# \see RpMTEffectSetName
# \see RpMTEffectWrite
# \see RpMTEffectFind
# \see RpMTEffectDictFindNamedEffect
RwChar *
def RpMTEffectGetName(effect):
    RWAPIFUNCTION(RWSTRING("RpMTEffectGetName"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)

    RWRETURN(effect.name)

#
# \ingroup rpmultitex
# \ref RpMTEffectAddRef
# increases the reference count of the effect.
# \param effect A pointer to the RpMTEffect.
# \return A valid pointer to the RpMTEffect.
# \see RpMTEffectDestroy
RpMTEffect *
def RpMTEffectAddRef(effect):
    RWAPIFUNCTION(RWSTRING("RpMTEffectAddRef"))
    RWASSERT(_rpMultiTextureModule.numInstances)
    RWASSERT(effect)

    effect += 1.refCount

    RWRETURN(effect)
