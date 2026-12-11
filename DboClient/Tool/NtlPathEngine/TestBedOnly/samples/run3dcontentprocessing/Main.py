# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/run3dcontentprocessing/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/run3dcontentprocessing/Main.cpp` (150 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from MessageBox import *  # noqa: F403 (it is fine)
from LoadContentProcessing3D import *  # noqa: F403 (it is fine)
from FileOutputStream import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from i_contentprocessing3d import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI
import vector  # surely this is on PyPI

class cErrorHandler(iErrorHandler):
    def __init__(self):
        pass
    # public:  (we are all consenting adults here)
    def handle(self, error_type, error_string, attributes) -> "eAction":
        ShowMessageBox(error_type,error_string)
        return CONTINUE
    def refInstance(self) -> "cErrorHandler":
        the_instance: "cErrorHandler" = None
        return the_instance


class cSolidObjects(iSolidObjects):
    self._sizes: "list" = None
    list _dataPointers

    # public:  (we are all consenting adults here)

    def add(self, size, dataPointer) -> None:
        _sizes.push_back(size)
        _dataPointers.push_back(dataPointer)

    # interface to iSolidObjects

    def numberOfConvexSolids(self) -> "tSigned32":
        return tSigned32(_sizes.size())
    def convexSolid_Points(self, convexSolidIndex) -> "tSigned32":
        return _sizes[convexSolidIndex]
    void
    def convexSolid_Point(self, convexSolidIndex, pointIndex, x, y, z):
        x = _dataPointers[convexSolidIndex][pointIndex * 3]
        y = _dataPointers[convexSolidIndex][pointIndex * 3 + 1]
        z = _dataPointers[convexSolidIndex][pointIndex * 3 + 2]
    def convexSolid_Attribute(self, convexSolidIndex, attributeIndex) -> "tSigned32":
        return -1

APIENTRY: "int" = None
def WinMain(hInstance, hPrevInstance, lpCmdLine, nCmdShow):
    # load the 3D content processing DLL and obtain the root interface pointer

    cp3D = LoadContentProcessing3D("ContentProcessing3D.dll", cErrorHandler.refInstance())

    # check if the dll loaded is compatible with the headers used for compilation

    if cp3D.getInterfaceMajorVersion() != CONTENT_PROCESSING_3D_INTERFACE_MAJOR_VERSION or cp3D.getInterfaceMinorVersion() < CONTENT_PROCESSING_3D_INTERFACE_MINOR_VERSION:
        cErrorHandler.refInstance().handle("Fatal", "LoadPathEngine: 3D content processing dll version is incompatible with headers used for compilation.",0)
        return 0

    # the result of the content processing will be sent directly to this output stream

    cFileOutputStream outputStream("3DContentProcessingResult.tok")

    # a very basic 3D environment to process

    solidObjects: "cSolidObjects" = None
        # add a box from 0,0,0 to 100,100,100
        tSigned32 pointData[] =
            0, 0, 0,  # x, y, z
            100, 0, 0,
            0, 100, 0,
            100, 100, 0,
            0, 0, 100,
            100, 0, 100,
            0, 100, 100,
            100, 100, 100,
        solidObjects.add(len(pointData) / len(*pointData) / 3, pointData)
        # add a pyramid sunk into the centre of the box
        tSigned32 pointData[] =
            20, 20, 100,  # x, y, z
            80, 20, 100,
            20, 80, 100,
            80, 80, 100,
            50, 50, 120,
        solidObjects.add(len(pointData) / len(*pointData) / 3, pointData)

    # when reporting any issues in the 3D content processing the following call can be used
    # to generate a 'snapshot' of the exact source data being processed

    #    {
    #        cFileOutputStream snapshotOS("3DContentProcessingSnapshot.xml");
    #        cp3D->saveSnapshot(0, 0, &solidObjects, 40, 10, 20, 0, "xml", &snapshotOS);
    #    }

    # run the content processing

    cp3D.buildAndSaveGround( 0, 0, solidObjects, 40, 10, 20, 0, 0, "tok", True, outputStream )

    ShowMessageBox("'run3dcontentprocessing' example project", "3D content processing completed.")

    # the DLL will be unloaded on application shutdown, but could also be explicitly unloaded earlier, if desired

    return 0
