# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/Exporter.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/Exporter.cpp` (502 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from Exporter import *  # noqa: F403 (it is fine)
from MayaMeshWrapper import *  # noqa: F403 (it is fine)
from AnchorsAndShapesFromMaya import *  # noqa: F403 (it is fine)
from MayaErrorHandler import *  # noqa: F403 (it is fine)
from GetAllOfType import *  # noqa: F403 (it is fine)
from ImportMesh_Maya import *  # noqa: F403 (it is fine)
from ImportAnchorsAndShapes_Maya import *  # noqa: F403 (it is fine)
import maya.mdagpath  # surely this is on PyPI
import maya.mstatus  # surely this is on PyPI
import maya.mstring  # surely this is on PyPI
import maya.mobject  # surely this is on PyPI
import maya.mglobal  # surely this is on PyPI
import maya.mfndagnode  # surely this is on PyPI
import maya.mfn  # surely this is on PyPI
from platform_common.FileOutputStream import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.AnchorsAndShapesFromIMesh import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.Import import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.CombinedFaceVertexMeshes import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.Export import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.AnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.LoadFaceVertexMeshSet import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseXML import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.DocumentHandler import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParallelHandler import *  # noqa: F403 (it is fine)
from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
import fstream  # surely this is on PyPI
import sstream  # surely this is on PyPI
import vector  # surely this is on PyPI

void*
def creator(self):
    return cExporter()

bool
def haveWriteMethod(self):
    return True
bool
def haveReadMethod(self):
    return True

bool: "static" = None
def LookupBoolOption(optionList, name):
    theOption: "MStringArray" = None
    for i in range(0, optionList.length()):
        theOption.clear()
        optionList[i].split('=', theOption)
        if theOption.length () == 0:
            # empty option
            continue
        if theOption[0] == MString(name):
            return (theOption[1].asInt() != 0)
    return False  # not found - default to false
int: "static" = None
def LookupIntOption(optionList, name):
    theOption: "MStringArray" = None
    for i in range(0, optionList.length()):
        theOption.clear()
        optionList[i].split('=', theOption)
        if theOption.length () == 0:
            # empty option
            continue
        if theOption[0] == MString(name):
            return theOption[1].asInt()
    return 0  # not found - default to zero
float: "static" = None
def LookupFloatOption(optionList, name):
    theOption: "MStringArray" = None
    for i in range(0, optionList.length()):
        theOption.clear()
        optionList[i].split('=', theOption)
        if theOption.length () == 0:
            # empty option
            continue
        if theOption[0] == MString(name):
            return theOption[1].asFloat()
    return 0.  # not found - default to zero

class cWrappersDeleter:
    list& _toDelete
    # public:  (we are all consenting adults here)
    def __init__(self, toDelete):
        def _toDelete(self, toDelete):
            pass  # TODO(snake): port the rest of this
    def __del__(self):
        for i in range(0, SizeL(_toDelete)):
            del _toDelete[i]

MStatus
def writer(self, file, optionsString, mode):
    toConsider: "list" = None
    if MPxFileTranslator.kExportAccessMode == mode:
        GetAllOfType(MFn.kMesh, toConsider)
    elif MPxFileTranslator.kExportActiveAccessMode == mode:
        GetAllSelectedOfType(MFn.kMesh, toConsider)
    else:
        Error("NonFatal", "Unsupported write mode. Only supports 'export selected' and 'export all'. Aborting.")
        return MStatus.kFailure
    toExport: "list" = None
    for i in range(0, toConsider.size()):
        status: "MStatus" = None
        MFnDagNode dagNode(toConsider[i], status)
        assertR(status == MStatus.kSuccess)
        if status != MStatus.kSuccess:
            continue
        name = dagNode.name(status)
        assertR(status == MStatus.kSuccess)
        if status != MStatus.kSuccess:
            continue
        if strncmp(name.asChar(), "ground_", 7) == 0:
            toExport.push_back(toConsider[i])

    oss: "std.ostringstream" = None
    oss << "Attempting to export " << SizeL(toExport) << " pieces"
    MGlobal.displayInfo(oss.str().c_str())

    for i in range(0, toExport.size()):
        if not cMayaMeshWrapper.checkCanConstructFrom(toExport[i]):
            return MStatus.kFailure

    optionList: "MStringArray" = None
    if optionsString.length () > 0:
        optionsString.split(';', optionList)

    scale = LookupFloatOption(optionList, "scaleField")

    list wrappers
    for i in range(0, toExport.size()):
        wrappers.push_back(cMayaMeshWrapper(toExport[i], scale))
    cWrappersDeleter wrappersDeleter(wrappers)

    anchorsAndShapes: "cAnchorsAndPinnedShapes" = None
        toConsider: "list" = None
        if MPxFileTranslator.kExportAccessMode == mode:
            GetAllOfType(MFn.kNurbsCurve, toConsider)
        elif MPxFileTranslator.kExportActiveAccessMode == mode:
            GetAllSelectedOfType(MFn.kNurbsCurve, toConsider)
        BuildAnchorsAndShapesFromMaya(toConsider, scale, anchorsAndShapes)

    fileNameMString = file.fullName()
    fileName = fileNameMString.asChar()

    class eFileType(IntEnum):
        GROUND_MESH = auto()
        CONTENT_CHUNK = auto()
        SOURCE_CONTENT = auto()
    tokenise: "bool" = None
    if LookupBoolOption(optionList, "manualFormatAndTypeCheckBox"):
        if LookupBoolOption(optionList, "selectXMLGroundButton"):
            tokenise = False
            fileType = GROUND_MESH
        elif LookupBoolOption(optionList, "selectTOKGroundButton"):
            tokenise = True
            fileType = GROUND_MESH
        elif LookupBoolOption(optionList, "selectXMLContentButton"):
            tokenise = False
            fileType = SOURCE_CONTENT
        elif LookupBoolOption(optionList, "selectTOKContentButton"):
            tokenise = True
            fileType = SOURCE_CONTENT
        elif LookupBoolOption(optionList, "selectChunkButton"):
            tokenise = True
            fileType = CONTENT_CHUNK
        else:
            Error("Warning", "Bad options string, manual format and type specified but no format and type selected, defaulting to XML ground mesh export.")
            tokenise = False
            fileType = GROUND_MESH
    else:
        length = strlen(fileName)
        if length > 18 and strcmp(fileName + length - 18, ".sourceContent.tok") == 0:
            tokenise = True
            fileType = SOURCE_CONTENT
        elif length > 18 and strcmp(fileName + length - 18, ".sourceContent.xml") == 0:
            tokenise = False
            fileType = SOURCE_CONTENT
        elif length > 17 and strcmp(fileName + length - 17, ".contentChunk.tok") == 0:
            tokenise = True
            fileType = CONTENT_CHUNK
        elif length > 17 and strcmp(fileName + length - 17, ".contentChunk.xml") == 0:
            Error("NonFatal", "Invalid file suffix '.contentChunk.xml', content chunks may only be exported in tokenised XML format. Aborting.")
            return MStatus.kFailure
        elif length > 4 and strcmp(fileName + length - 4, ".tok") == 0:
            tokenise = True
            fileType = GROUND_MESH
        elif length > 4 and strcmp(fileName + length - 4, ".xml") == 0:
            tokenise = False
            fileType = GROUND_MESH
        else:
            Error("Warning", "Unrecognised file suffix, defaulting to xml ground mesh export. (Use a '.xml' file suffix to avoid this warning.)")
            tokenise = False
            fileType = GROUND_MESH

    format = "xml"
    if tokenise:
        format = "tok"

    if fileType == SOURCE_CONTENT:
        cFileOutputStream fos(fileName)
        nSingletons.pathEngine().saveContentData( wrappers.front(), SizeL(wrappers), anchorsAndShapes, format, fos )
        MGlobal.displayInfo("Saved source content snapshot to " + fileNameMString + ".")
        return MS.kSuccess
    else:
        if fileType == CONTENT_CHUNK:
            assertR(tokenise)
            #        if(wrappers.size() > 1)
            #        {
            #            Error("NonFatal", "Only one ground element currently supported for content chunk export.");
            #            return MS::kFailure;
            #        }
            #
            #        iFaceVertexMesh* ground = 0;
            #        if(!wrappers.empty())
            #        {
            #            ground = wrappers.front();
            #            if(ground->faces() == 0)
            #            {
            #                ground = 0;
            #            }
            #        }
            cCombinedFaceVertexMeshes combinedWrappers(wrappers)

            aaps = 0
            if anchorsAndShapes.numberOfAnchors():
                aaps = anchorsAndShapes
            #        if(ground == 0 && aaps == 0)
            if combinedWrappers.faces() == 0 and aaps == 0:
                Error("Warning", "Nothing to export!")
                return MS.kFailure

            #        iContentChunk* chunk = nSingletons::pathEngine().newContentChunk(ground, aaps, 0);
            chunk = nSingletons.pathEngine().newContentChunk(combinedWrappers, aaps, 0)

            if LookupBoolOption(optionList, "preValidateCheckBox"):
                cMayaErrorHandler.refInstance().setContext("Pre-validating content chunk", toExport, combinedWrappers)
                validatedOK = chunk.preValidate(LookupIntOption(optionList, "preValidateScaleField"), LookupIntOption(optionList, "preValidateRangeField"))
                cMayaErrorHandler.refInstance().clearContext()
                if not validatedOK:
                    del chunk
                    return MS.kFailure

            cFileOutputStream fos(fileName)
            chunk.save(fos)

            del chunk
            MGlobal.displayInfo("Saved content chunk to " + fileNameMString + ".")
            return MS.kSuccess
    else:
        attributes: "cAttributesBuilder" = None

        if LookupBoolOption(optionList, "filterFacesCheckBox"):
            attributes.add("filterFacesWithSlopeAbove", LookupFloatOption(optionList, "maxSlopeField"))
        if LookupBoolOption(optionList, "optimiseCheckBox"):
            attributes.add("optimiseWithThreshold", LookupFloatOption(optionList, "maxErrorField"))

        cMayaErrorHandler.refInstance().setContext("Calling iPathEngine::buildMeshFromContent()", toExport)
        mesh = nSingletons.pathEngine().buildMeshFromContent(wrappers.front(), SizeL(wrappers), attributes.get())
        cMayaErrorHandler.refInstance().clearContext()

        if mesh:
            AddAnchorsAndPinnedShapes(nSingletons.pathEngine(), mesh, anchorsAndShapes, "", 1)
            cFileOutputStream fos(fileName)

            mesh.saveGround(format, LookupBoolOption(optionList, "addMappingCheckBox"), fos)

            del mesh

            MGlobal.displayInfo("Export to " + fileNameMString + " successful.")
            return MS.kSuccess
        else:
            MGlobal.displayInfo("Export to " + fileNameMString + " failed.")
            return MS.kFailure


MStatus
def reader(self, file, optionsString, mode):
    if MPxFileTranslator.kImportAccessMode != mode:
        Error("NonFatal", "Unsupported read mode. Only mode supported is 'import'. Aborting.")
        return MStatus.kFailure

    optionList: "MStringArray" = None
    if optionsString.length () > 0:
        optionsString.split(';', optionList)

    scale = LookupFloatOption(optionList, "scaleField")

    fileNameMS = file.fullName()
    fileName = fileNameMS.asChar()

    buffer: "list" = None

    LoadBinary(fileName, buffer)

    if buffer.empty():
        Error("NonFatal", "Failed to load file for import. Aborting")
        return MS.kFailure

    format = "xml"
    for i in range(0, SizeL(buffer)):
        if buffer[i] == 0:
            format = "tok"
            break

        setLoader: "cFaceVertexMeshSetLoader" = None
        anchorsAndShapes: "cAnchorsAndPinnedShapes" = None
        cNestedHandler nestedHandler(anchorsAndShapes, "anchorsAndPinnedShapes")
        parallelHandler: "cParallelHandler" = None
        parallelHandler.addHandler(setLoader)
        parallelHandler.addHandler(nestedHandler)
        cDocumentHandler documentHandler(parallelHandler, "content")
        ParseXML(format, buffer.front(), SizeL(buffer), documentHandler)
        if documentHandler.matched():
            lastImported: "MObject" = None
            i: "tSigned32" = None
            for i in range(0, setLoader.size()):
                lastImported = ImportMesh_Maya(*setLoader[i], scale)
            if setLoader.size():
                ImportAnchorsAndShapes_Maya(anchorsAndShapes, scale, lastImported, LookupFloatOption(optionList, "anchorHeightField") / 3.)
            return MS.kSuccess

    pathEngine = nSingletons.pathEngineI()

    mesh = pathEngine.loadMeshFromBuffer(format, buffer.front(), SizeL(buffer), 0)
    if not mesh:
        Error("NonFatal", "iPathEngine::loadMeshFromBuffer() failed. Aborting")
        return MS.kFailure

    asFaceVertex = ConstructMesh3DWrapper(mesh)
    importedGround = ImportMesh_Maya(*asFaceVertex, scale)
    del asFaceVertex

    anchorsAndShapes: "cAnchorsAndPinnedShapes" = None
    AnchorsAndShapesFromIMesh(*mesh, LookupFloatOption(optionList, "anchorHeightField"), anchorsAndShapes)
    ImportAnchorsAndShapes_Maya(anchorsAndShapes, scale, importedGround, LookupFloatOption(optionList, "anchorHeightField") / 3.)

    del mesh

    return MS.kSuccess
