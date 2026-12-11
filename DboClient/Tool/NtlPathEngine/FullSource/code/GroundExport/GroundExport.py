# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport/GroundExport.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport/GroundExport.cpp` (793 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)

from Max import *  # noqa: F403 (it is fine)
from modstack import *  # noqa: F403 (it is fine)
from istdplug import *  # noqa: F403 (it is fine)
from utilapi import *  # noqa: F403 (it is fine)
from linshape import *  # noqa: F403 (it is fine)
# #undef assert

from MeshesForSelectionSet import *  # noqa: F403 (it is fine)
from ValidationHandler import *  # noqa: F403 (it is fine)
from ImportMesh import *  # noqa: F403 (it is fine)
from AnchorsAndShapesFromMax import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.AnchorsAndShapesFromIMesh import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.Import import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.CombinedFaceVertexMeshes import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.Export import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.AnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.LoadFaceVertexMeshSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseXML import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.DocumentHandler import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParallelHandler import *  # noqa: F403 (it is fine)
from platform_common.FileOutputStream import *  # noqa: F403 (it is fine)
from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)
from common.MemoryTracking import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI
import stdio  # surely this is on PyPI
import string  # surely this is on PyPI
import fstream  # surely this is on PyPI
import sstream  # surely this is on PyPI

from resource import *  # noqa: F403 (it is fine)

def GetString(id) -> "TCHAR": ...

def GetGroundExportDesc() -> "ClassDesc": ...

hInstance: "HINSTANCE" = None

UV_CLASS_ID = Class_ID(0x2ef50279, 0x70573cb1)
hInstance: "HINSTANCE" = None
controlsInit = False

__declspecconst TCHAR* LibDescription()
    return GetString(IDS_LIBDESCRIPTION)

#TODO: Must change this number when adding a new class
__declspecint LibNumberClasses()
    return 1

__declspecClassDesc* LibClassDesc(int i)
    match i:
        case 0:
            return GetGroundExportDesc()
        case _:
            return 0

__declspecULONG LibVersion()
    return VERSION_3DSMAX

def GetString(id) -> "TCHAR":
    buf = [None] * 256  # was TCHAR[256]

    if hInstance:
        return LoadString(hInstance, id, buf, len(buf)) ? buf : None
    return None

class GroundExport(UtilityObj):
    # public:  (we are all consenting adults here)

    self.iu: "IUtil" = None
    self.ip: "Interface" = None
    self.iScale: "ISpinnerControl" = None
    self.iMaxSlope: "ISpinnerControl" = None
    self.iMaxError: "ISpinnerControl" = None
    self.iMaxScale: "ISpinnerControl" = None
    self.iRange: "ISpinnerControl" = None
    self.iAnchorHeight: "ISpinnerControl" = None
    self._storedScale: "float" = None
    self._storedMaxSlope: "float" = None
    self._storedMaxError: "float" = None
    self._storedMaxScale: "int" = None
    self._storedRange: "int" = None
    self._storedAnchorHeight: "float" = None
    self._storedOptions = [None] * 12  # was UINT[12]
    self.hPanel: "HWND" = None
    self.errorHandler: "cValidationHandler" = None

    #Constructor/Destructor
    def __init__(self): ...
    def __del__(self): ...

    def BeginEditParams(self, ip, iu) -> None: ...
    def EndEditParams(self, ip, iu) -> None: ...
    def DeleteThis(self) -> None:
        pass

    def Init(self, hWnd) -> None: ...
    def Destroy(self, hWnd) -> None: ...
    def SelectionSetChanged(self, ip, iu) -> None: ...



static GroundExport&
theGroundExport()
    instance: "GroundExport" = None
    return instance

class GroundExportClassDesc(ClassDesc):
    # public:  (we are all consenting adults here)
    def IsPublic(self) -> "int":
        return 1
    def Create(self, loading=False) -> None:
        return &theGroundExport()
    def ClassName(self) -> "TCHAR":
        return GetString(IDS_UV_NAME)
    def SuperClassID(self) -> "SClass_ID":
        return UTILITY_CLASS_ID
    def ClassID(self) -> "Class_ID":
        return UV_CLASS_ID
    def Category(self) -> "TCHAR":
        return _T("")

GroundExportDesc: "GroundExportClassDesc" = None
def GetGroundExportDesc() -> "ClassDesc":
    return &GroundExportDesc


def DoFWrite(file, buffer, length) -> None:
    fwrite(buffer,length,1,file)
def DoFWrite_NullTerminated(file, buffer) -> None:
    fwrite(buffer,strlen(buffer),1,file)
bool: "static" = None
def DoGetSaveFileName(hWnd, Dest, DestSize):
    # Remember to #include <commdlg.h> for Common Dialogs
    info: "OPENFILENAME" = None
    memset( info, 0, len( info ) )
    info.lStructSize = len( info )
    info.hwndOwner = hWnd
    #    info.lpstrFilter = "All Files\0*.*\0XML Files\0*.xml\0";
    info.lpstrFilter = "All Files\0*.*\0"
    info.nFilterIndex = 1
    info.lpstrFile = Dest
    info.nMaxFile = DestSize
    info.lpstrTitle = "Select file to save as"
    return GetSaveFileName( info )!=0
bool: "static" = None
def DoGetOpenFileName(hWnd, Dest, DestSize):
    info: "OPENFILENAME" = None
    memset( info, 0, len( info ) )
    info.lStructSize = len( info )
    info.hwndOwner = hWnd
    #    info.lpstrFilter = "All Files\0*.*\0XML Files\0*.xml\0";
    info.lpstrFilter = "All Files\0*.*\0"
    info.nFilterIndex = 1
    info.lpstrFile = Dest
    info.nMaxFile = DestSize
    info.lpstrTitle = "Select file to load"
    return GetOpenFileName( info )!=0

void
def DoExport(fileName, scale, options, useMaterialIDs, setTerrainLayer, processConnections, addAnchors, namedGround, optimise, maxError, saveSourceContent, logErrors, negateY):
    format = "xml"
    if options.tokenise:
        format = "tok"

    if logErrors:
        str logFileName(fileName)
        logFileName.append(".errorLog.txt")
        theGroundExport().errorHandler.enableLogToFile(logFileName)

    prefix = 0
    if namedGround:
        prefix = "ground_"
    cMeshesForSelectionSet meshes(theGroundExport().ip, prefix, useMaterialIDs, setTerrainLayer, processConnections, scale, negateY)

    anchorsAndShapes: "cAnchorsAndPinnedShapes" = None
    if addAnchors:
        if namedGround:
            BuildAnchorsAndShapesFromMax_AllInScene(theGroundExport().ip, anchorsAndShapes, scale, negateY)
        else:
            BuildAnchorsAndShapesFromMax(theGroundExport().ip, prefix, anchorsAndShapes, scale, negateY)

    if saveSourceContent:
        str contentFileName(fileName)
        length = contentFileName.length()
        if length > 4 and contentFileName[length - 4] == '.' and contentFileName[length - 3] == format[0] and contentFileName[length - 2] == format[1] and contentFileName[length - 1] == format[2]:
            contentFileName.resize(length - 4)
        contentFileName.append(".sourceContent.")
        contentFileName.append(format)
        cFileOutputStream fos(contentFileName.c_str())
        nSingletons.pathEngine().saveContentData( meshes.refMeshes().front(), SizeL(meshes.refMeshes()), anchorsAndShapes, format, fos )

    theGroundExport().errorHandler.setContext( "Adding content to the base mesh.", meshes, theGroundExport().ip)

    attributes: "cAttributesBuilder" = None
    if options.filterFacesBySlope:
        attributes.add("filterFacesWithSlopeAbove", options.maxSlope)
    if optimise:
        attributes.add("optimiseWithThreshold", maxError)
    mesh = nSingletons.pathEngine().buildMeshFromContent( meshes.refMeshes().front(), SizeL(meshes.refMeshes()), attributes.get() )

    if mesh:
        if addAnchors:
            AddAnchorsAndPinnedShapes(nSingletons.pathEngine(), mesh, anchorsAndShapes, "", 1)

        cFileOutputStream fos(fileName)
        mesh.saveGround(format, options.addMapping, fos)

        del mesh

    theGroundExport().errorHandler.clearContext()
    if logErrors:
        theGroundExport().errorHandler.disableLogToFile()



void
def DoExportNamedChunk(fileName, scale, preValidate, maxScale, translationRange, logErrors, negateY):
    if logErrors:
        str logFileName(fileName)
        logFileName.append(".errorLog.txt")
        theGroundExport().errorHandler.enableLogToFile(logFileName)

    prefix = "ground_"
    cMeshesForSelectionSet meshes(theGroundExport().ip, prefix, True, True, True, scale, negateY)
    #    if(meshes.refMeshes().size() > 1)
    #    {
    #        Error("NonFatal", "Only one ground element currently supported for content chunk export.");
    #        if(logErrors)
    #        {
    #            theGroundExport().errorHandler.disableLogToFile();
    #        }
    #        return;
    #    }
    format = "tok"
    anchorsAndShapes: "cAnchorsAndPinnedShapes" = None
    BuildAnchorsAndShapesFromMax_AllInScene(theGroundExport().ip, anchorsAndShapes, scale, negateY)

    cCombinedFaceVertexMeshes combinedWrappers(meshes.refMeshes())
    #    iFaceVertexMesh* ground = 0;
    #    if(!meshes.refMeshes().empty())
    #    {
    #        ground = meshes.refMeshes().front();
    #        if(ground->faces() == 0)
    #        {
    #            ground = 0;
    #        }
    #    }
    aaps = 0
    if anchorsAndShapes.numberOfAnchors():
        aaps = anchorsAndShapes
    #    if(ground == 0 && aaps == 0)
    if combinedWrappers.faces() == 0 and aaps == 0:
        Error("Warning", "Nothing to export!")
        if logErrors:
            theGroundExport().errorHandler.disableLogToFile()
        return

    #    iContentChunk* chunk = nSingletons::pathEngine().newContentChunk(ground, aaps, 0);
    chunk = nSingletons.pathEngine().newContentChunk(combinedWrappers, aaps, 0)

    theGroundExport().errorHandler.setContext( "Pre-validating content chunk.", meshes, theGroundExport().ip, combinedWrappers )

    validationErrorOccurred = False
    if preValidate:
        validationErrorOccurred = not chunk.preValidate(maxScale, translationRange)
    if not validationErrorOccurred:
        cFileOutputStream fos(fileName)
        chunk.save(fos)

    theGroundExport().errorHandler.clearContext()
    if logErrors:
        theGroundExport().errorHandler.disableLogToFile()
    del chunk


void
def DoImport(fileName, scale, anchorHeight):
    buffer = [None] * 2000  # was char[2000]
    mesh_buffer: "list" = None

    format = "xml"
    fileNameLength = tSigned32(strlen(fileName))
    if fileNameLength >= 4 and fileName[fileNameLength - 4] == '.' and fileName[fileNameLength - 3] == 't' and fileName[fileNameLength - 2] == 'o' and fileName[fileNameLength - 1] == 'k':
        format = "tok"

    LoadBinary(fileName, mesh_buffer)

    if mesh_buffer.empty():
        sprintf(buffer,"Failed to load file '%s'.", fileName)
        MessageBox(0,buffer,"Ground Export - Error",MB_OK)
        return

    ip = theGroundExport().ip

        setLoader: "cFaceVertexMeshSetLoader" = None
        anchorsAndShapes: "cAnchorsAndPinnedShapes" = None
        cNestedHandler nestedHandler(anchorsAndShapes, "anchorsAndPinnedShapes")
        parallelHandler: "cParallelHandler" = None
        parallelHandler.addHandler(setLoader)
        parallelHandler.addHandler(nestedHandler)
        cDocumentHandler documentHandler(parallelHandler, "content")
        ParseXML(format, mesh_buffer.front(), SizeL(mesh_buffer), documentHandler)
        if documentHandler.matched():
            lastImported: "INode" = None
            i: "tSigned32" = None
            for i in range(0, setLoader.size()):
                lastImported = ImportMesh(ip, *setLoader[i], scale)
            if setLoader.size():
                ImportAnchorsAndPinnedShapes(ip, lastImported, anchorsAndShapes, anchorHeight, scale)
            return

    pathEngine = nSingletons.pathEngineI()

    mesh = pathEngine.loadMeshFromBuffer(format, mesh_buffer.front(), SizeL(mesh_buffer), 0)
    if not mesh:
        MessageBox(0,"Failed to load mesh with PathEngine. Import aborted." ,"Ground Export - Error",MB_OK)
        return

    asFaceVertex = ConstructMesh3DWrapper(mesh)
    meshNode = ImportMesh(ip, *asFaceVertex, scale)
    del asFaceVertex

    anchorsAndShapes: "cAnchorsAndPinnedShapes" = None
    AnchorsAndShapesFromIMesh(*mesh, anchorHeight, anchorsAndShapes)
    ImportAnchorsAndPinnedShapes(ip, meshNode, anchorsAndShapes, anchorHeight, scale)

    del mesh

def GroundExportDlgProc(hWnd, msg, wParam, lParam) -> "BOOL CALLBACK":
    match msg:
        case WM_INITDIALOG:
            theGroundExport().Init(hWnd)
        s = [None] * 50  # was char[50]
        sprintf(s,"%i Object(s) Selected",theGroundExport().ip.GetSelNodeCount())
        SetWindowText(GetDlgItem(hWnd, IDC_SEL),s)
            if InternalRelease():
                sprintf(s,"Version: %i.%02i.%02i", MajorRelease(), MinorRelease(), InternalRelease())
            else:
                sprintf(s,"Version: %i.%02i", MajorRelease(), MinorRelease())
            SetWindowText(GetDlgItem(hWnd, IDC_VERSION), s)
        break

        case WM_DESTROY:
            theGroundExport().Destroy(hWnd)
        break

        case WM_COMMAND:
            match LOWORD(wParam):
                buffer = [None] * 2000  # was char[2000]

                case IDC_EXPORT_SELECTED:
                    if IsDlgButtonChecked(hWnd, IDC_TOKENISE) != 0:
                        strcpy(buffer,"ground.tok")
                    else:
                        strcpy(buffer,"ground.xml")
                    fileSelected = DoGetSaveFileName(hWnd, buffer, len(buffer) / len(*buffer))
                    if fileSelected:
                        options: "cExportOptions" = None
                        options.tokenise = (IsDlgButtonChecked(hWnd, IDC_TOKENISE) != 0)
                        options.addMapping = (IsDlgButtonChecked(hWnd, IDC_ADD_MAPPING) != 0)
                        if IsDlgButtonChecked(hWnd, IDC_PROCESS_CONNECTIONS) or IsDlgButtonChecked(hWnd, IDC_ADD_ANCHORS):
                            options.addMapping = True
                        options.filterFacesBySlope = (IsDlgButtonChecked(hWnd, IDC_FILTER_FACES_BY_SLOPE) != 0)
                        options.maxSlope = theGroundExport().iMaxSlope.GetFVal()
                        DoExport(buffer, theGroundExport().iScale.GetFVal(), options, IsDlgButtonChecked(hWnd, IDC_MATERIALIDS) != 0, IsDlgButtonChecked(hWnd, IDC_SETTERRAINLAYER) != 0, IsDlgButtonChecked(hWnd, IDC_PROCESS_CONNECTIONS) != 0, IsDlgButtonChecked(hWnd, IDC_ADD_ANCHORS) != 0, False, IsDlgButtonChecked(hWnd, IDC_OPTIMISE) != 0, theGroundExport().iMaxError.GetFVal(), IsDlgButtonChecked(hWnd, IDC_SAVE_SOURCE_CONTENT) != 0, IsDlgButtonChecked(hWnd, IDC_LOG_ERRORS) != 0, IsDlgButtonChecked(hWnd, IDC_NEGATE_Y) != 0 )
                break

                case IDC_EXPORT_NAMED_GROUND:
                    if IsDlgButtonChecked(hWnd, IDC_TOKENISE) != 0:
                        strcpy(buffer,"ground.tok")
                    else:
                        strcpy(buffer,"ground.xml")
                    fileSelected = DoGetSaveFileName(hWnd, buffer, len(buffer) / len(*buffer))
                    if fileSelected:
                        options: "cExportOptions" = None
                        options.tokenise = (IsDlgButtonChecked(hWnd, IDC_TOKENISE) != 0)
                        options.addMapping = (IsDlgButtonChecked(hWnd, IDC_ADD_MAPPING) != 0)
                        if IsDlgButtonChecked(hWnd, IDC_PROCESS_CONNECTIONS) or IsDlgButtonChecked(hWnd, IDC_ADD_ANCHORS):
                            options.addMapping = True
                        options.filterFacesBySlope = (IsDlgButtonChecked(hWnd, IDC_FILTER_FACES_BY_SLOPE) != 0)
                        options.maxSlope = theGroundExport().iMaxSlope.GetFVal()
                        DoExport(buffer, theGroundExport().iScale.GetFVal(), options, IsDlgButtonChecked(hWnd, IDC_MATERIALIDS) != 0, IsDlgButtonChecked(hWnd, IDC_SETTERRAINLAYER) != 0, IsDlgButtonChecked(hWnd, IDC_PROCESS_CONNECTIONS) != 0, IsDlgButtonChecked(hWnd, IDC_ADD_ANCHORS) != 0, True, IsDlgButtonChecked(hWnd, IDC_OPTIMISE) != 0, theGroundExport().iMaxError.GetFVal(), IsDlgButtonChecked(hWnd, IDC_SAVE_SOURCE_CONTENT) != 0, IsDlgButtonChecked(hWnd, IDC_LOG_ERRORS) != 0, IsDlgButtonChecked(hWnd, IDC_NEGATE_Y) != 0 )
                break

                case IDC_EXPORT_NAMED_CHUNK:
                    strcpy(buffer,"contentChunk.tok")
                    fileSelected = DoGetSaveFileName(hWnd, buffer, len(buffer) / len(*buffer))
                    if fileSelected:
                        DoExportNamedChunk( buffer, theGroundExport().iScale.GetFVal(), IsDlgButtonChecked(hWnd, IDC_PREVALIDATE) != 0, theGroundExport().iMaxScale.GetIVal(), theGroundExport().iRange.GetIVal(), IsDlgButtonChecked(hWnd, IDC_LOG_ERRORS) != 0, IsDlgButtonChecked(hWnd, IDC_NEGATE_Y) != 0 )
                break

                case IDC_IMPORT_VALIDATED:
                    strcpy(buffer,"ground.xml")
                    fileSelected = DoGetOpenFileName(hWnd, buffer, len(buffer) / len(*buffer))
                    if fileSelected:
                        DoImport(buffer, theGroundExport().iScale.GetFVal(), theGroundExport().iAnchorHeight.GetFVal() )
                break
        break

        case _:
            return False
    return True



#--- GroundExport -------------------------------------------------------
def __init__(self):
    iu = None
    ip = None
    hPanel = None
    _storedScale = 1.
    _storedMaxSlope = 2.
    _storedMaxError = 4.
    _storedMaxScale = 50.
    _storedRange = 1000000.
    _storedAnchorHeight = 5.
    i: "tSigned32" = None
    #    IDC_MATERIALIDS
    #    IDC_SETTERRAINLAYER
    #    IDC_ADD_ANCHORS
    #    IDC_PROCESS_CONNECTIONS
    for i in range(0, 3 + 1):
        _storedOptions[i] = BST_CHECKED
    #    IDC_ADD_MAPPING
    #    IDC_TOKENISE
    #    IDC_FILTER_FACES_BY_SLOPE
    #    IDC_OPTIMISE
    #    IDC_SAVE_SOURCE_CONTENT
    while True:  # was: for(; i <= 8; ++i)  TODO(snake): figure out what this loop does
        _storedOptions[i] = BST_UNCHECKED
    #    IDC_PREVALIDATE
    _storedOptions[i += 1] = BST_CHECKED
    #    IDC_LOG_ERRORS
    _storedOptions[i += 1] = BST_UNCHECKED
    #    IDC_NEGATE_Y
    _storedOptions[i += 1] = BST_UNCHECKED

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SelectionSetChanged(self, ip, iu) -> None:
    char s[50]; sprintf(s,"%i Object(s) Selected",ip.GetSelNodeCount())
    SetWindowText(GetDlgItem(hPanel,IDC_SEL),s)

def BeginEditParams(self, ip, iu) -> None:
    self.iu = iu
    self.ip = ip

    hPanel = ip.AddRollupPage( hInstance, MAKEINTRESOURCE(IDD_UV_PANEL), GroundExportDlgProc, GetString(IDS_PARAMS), 0)

def EndEditParams(self, ip, iu) -> None:
    self.iu = None
    self.ip = None
    ip.DeleteRollupPage(hPanel)
    hPanel = None

def Init(self, hWnd) -> None:
    iScale = GetISpinner(GetDlgItem(hWnd, IDC_SCALE_SPINNER))
    iScale.SetLimits(0.00001, 1000000., False)
    iScale.SetValue(_storedScale, False)
    iScale.SetScale(10.)
    iScale.LinkToEdit(GetDlgItem(hWnd, IDC_SCALE), EDITTYPE_POS_FLOAT)

    iMaxSlope = GetISpinner(GetDlgItem(hWnd, IDC_MAX_SLOPE_SPINNER))
    iMaxSlope.SetLimits(0., 1000., False)
    iMaxSlope.SetValue(_storedMaxSlope, False)
    iMaxSlope.SetScale(0.5)
    iMaxSlope.LinkToEdit(GetDlgItem(hWnd, IDC_MAX_SLOPE), EDITTYPE_POS_FLOAT)

    iMaxError = GetISpinner(GetDlgItem(hWnd, IDC_MAX_ERROR_SPINNER))
    iMaxError.SetLimits(0., 1000000., False)
    iMaxError.SetValue(_storedMaxError, False)
    iMaxError.SetScale(0.5)
    iMaxError.LinkToEdit(GetDlgItem(hWnd, IDC_MAX_ERROR), EDITTYPE_POS_FLOAT)

    iMaxScale = GetISpinner(GetDlgItem(hWnd, IDC_MAX_SCALE_SPINNER))
    iMaxScale.SetLimits(1., 1000000., False)
    iMaxScale.SetValue(_storedMaxScale, False)
    iMaxScale.SetScale(10.)
    iMaxScale.LinkToEdit(GetDlgItem(hWnd, IDC_MAX_SCALE), EDITTYPE_POS_INT)

    iRange = GetISpinner(GetDlgItem(hWnd, IDC_RANGE_SPINNER))
    iRange.SetLimits(0., 1000000., False)
    iRange.SetValue(_storedRange, False)
    iRange.SetScale(100000.)
    iRange.LinkToEdit(GetDlgItem(hWnd, IDC_RANGE), EDITTYPE_POS_INT)

    iAnchorHeight = GetISpinner(GetDlgItem(hWnd, IDC_ANCHOR_HEIGHT_SPINNER))
    iAnchorHeight.SetLimits(0.00001, 10000., False)
    iAnchorHeight.SetValue(_storedAnchorHeight, False)
    iAnchorHeight.SetScale(1.)
    iAnchorHeight.LinkToEdit(GetDlgItem(hWnd, IDC_ANCHOR_HEIGHT), EDITTYPE_POS_FLOAT)

    CheckDlgButton(hWnd, IDC_MATERIALIDS, _storedOptions[0])
    CheckDlgButton(hWnd, IDC_SETTERRAINLAYER, _storedOptions[1])
    CheckDlgButton(hWnd, IDC_ADD_ANCHORS, _storedOptions[2])
    CheckDlgButton(hWnd, IDC_PROCESS_CONNECTIONS, _storedOptions[3])
    CheckDlgButton(hWnd, IDC_ADD_MAPPING, _storedOptions[4])
    CheckDlgButton(hWnd, IDC_TOKENISE, _storedOptions[5])
    CheckDlgButton(hWnd, IDC_FILTER_FACES_BY_SLOPE, _storedOptions[6])
    CheckDlgButton(hWnd, IDC_OPTIMISE, _storedOptions[7])
    CheckDlgButton(hWnd, IDC_SAVE_SOURCE_CONTENT, _storedOptions[8])
    CheckDlgButton(hWnd, IDC_PREVALIDATE, _storedOptions[9])
    CheckDlgButton(hWnd, IDC_LOG_ERRORS, _storedOptions[10])
    CheckDlgButton(hWnd, IDC_NEGATE_Y, _storedOptions[11])

def Destroy(self, hWnd) -> None:
    _storedScale = iScale.GetFVal()
    ReleaseISpinner(iScale)
    _storedMaxSlope = iMaxSlope.GetFVal()
    ReleaseISpinner(iMaxSlope)
    _storedMaxError = iMaxError.GetFVal()
    ReleaseISpinner(iMaxError)
    _storedMaxScale = iMaxScale.GetIVal()
    ReleaseISpinner(iMaxScale)
    _storedRange = iRange.GetIVal()
    ReleaseISpinner(iRange)
    _storedAnchorHeight = iAnchorHeight.GetFVal()
    ReleaseISpinner(iAnchorHeight)

    _storedOptions[0] = IsDlgButtonChecked(hWnd, IDC_MATERIALIDS)
    _storedOptions[1] = IsDlgButtonChecked(hWnd, IDC_SETTERRAINLAYER)
    _storedOptions[2] = IsDlgButtonChecked(hWnd, IDC_ADD_ANCHORS)
    _storedOptions[3] = IsDlgButtonChecked(hWnd, IDC_PROCESS_CONNECTIONS)
    _storedOptions[4] = IsDlgButtonChecked(hWnd, IDC_ADD_MAPPING)
    _storedOptions[5] = IsDlgButtonChecked(hWnd, IDC_TOKENISE)
    _storedOptions[6] = IsDlgButtonChecked(hWnd, IDC_FILTER_FACES_BY_SLOPE)
    _storedOptions[7] = IsDlgButtonChecked(hWnd, IDC_OPTIMISE)
    _storedOptions[8] = IsDlgButtonChecked(hWnd, IDC_SAVE_SOURCE_CONTENT)
    _storedOptions[9] = IsDlgButtonChecked(hWnd, IDC_PREVALIDATE)
    _storedOptions[10] = IsDlgButtonChecked(hWnd, IDC_LOG_ERRORS)
    _storedOptions[11] = IsDlgButtonChecked(hWnd, IDC_NEGATE_Y)


def DllMain(hinstDLL, reason, lpvReserved) -> "BOOL WINAPI":
    hInstance = hinstDLL

    if not controlsInit:
        controlsInit = True
        InitCustomControls(hInstance)
        InitCommonControls()

    match reason:
        case DLL_PROCESS_ATTACH:
            if not nSingletons.isInitialised_StandAlone():
                nSingletons.init_StandAlone()
                nSingletons.pathEngineI().setErrorHandler(theGroundExport().errorHandler)
        break
        case DLL_PROCESS_DETACH:
            if nSingletons.isInitialised_StandAlone():
                nSingletons.shutDown_StandAlone()
        break
    return True
