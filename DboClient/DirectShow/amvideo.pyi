# -*- coding: utf-8 -*-
"""
DboClient/DirectShow/amvideo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/DirectShow/amvideo.h` (434 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#------------------------------------------------------------------------------
# File: AMVideo.h
#
# Desc: Video related definitions and interfaces for ActiveMovie.
#
# Copyright (c) 1992 - 2001, Microsoft Corporation.  All rights reserved.
#------------------------------------------------------------------------------


# #ifndef __AMVIDEO__  (preprocessor? i barely know her)
__AMVIDEO__ = True

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif // __cplusplus

    import ddraw  # surely this is on PyPI


    # This is an interface on the video renderer that provides information about
    # DirectDraw with respect to its use by the renderer. For example it allows
    # an application to get details of the surface and any hardware capabilities
    # that are available. It also allows someone to adjust the surfaces that the
    # renderer should use and furthermore even set the DirectDraw instance. We
    # allow someone to set the DirectDraw instance because DirectDraw can only
    # be opened once per process so it helps resolve conflicts. There is some
    # duplication in this interface as the hardware/emulated/FOURCCs available
    # can all be found through the IDirectDraw interface, this interface allows
    # simple access to that information without calling the DirectDraw provider
    # itself. The AMDDS prefix is ActiveMovie DirectDraw Switches abbreviated.

    AMDDS_NONE = 0x00 // No use for DCI/DirectDraw
    AMDDS_DCIPS = 0x01 // Use DCI primary surface
    AMDDS_PS = 0x02 // Use DirectDraw primary
    AMDDS_RGBOVR = 0x04 // RGB overlay surfaces
    AMDDS_YUVOVR = 0x08 // YUV overlay surfaces
    AMDDS_RGBOFF = 0x10 // RGB offscreen surfaces
    AMDDS_YUVOFF = 0x20 // YUV offscreen surfaces
    AMDDS_RGBFLP = 0x40 // RGB flipping surfaces
    AMDDS_YUVFLP = 0x80 // YUV flipping surfaces
    AMDDS_ALL = 0xFF // ALL the previous flags
    AMDDS_DEFAULT = AMDDS_ALL // Use all available surfaces

    AMDDS_YUV = (AMDDS_YUVOFF | AMDDS_YUVOVR | AMDDS_YUVFLP)
    AMDDS_RGB = (AMDDS_RGBOFF | AMDDS_RGBOVR | AMDDS_RGBFLP)
    AMDDS_PRIMARY = (AMDDS_DCIPS | AMDDS_PS)

    # be nice to our friends in C
    # #undef INTERFACE
    INTERFACE = IDirectDrawVideo

    def DECLARE_INTERFACE_(arg0, arg1):
        # IUnknown methods

        STDMETHOD(THIS_ REFIID riid, LPVOID *ppvObj) PURE
        STDMETHOD_(ULONG,AddRef)PURE
        STDMETHOD_(ULONG,Release)PURE

        # IDirectDrawVideo methods

        STDMETHOD(THIS_ DWORD *pSwitches) PURE
        STDMETHOD(THIS_ DWORD Switches) PURE
        STDMETHOD(THIS_ DDCAPS *pCaps) PURE
        STDMETHOD(THIS_ DDCAPS *pCaps) PURE
        STDMETHOD(THIS_ DDSURFACEDESC *pSurfaceDesc) PURE
        STDMETHOD(THIS_ DWORD *pCount,DWORD *pCodes) PURE
        STDMETHOD(THIS_ LPDIRECTDRAW pDirectDraw) PURE
        STDMETHOD(THIS_ LPDIRECTDRAW *ppDirectDraw) PURE
        STDMETHOD(THIS_ DWORD *pSurfaceType) PURE
        STDMETHODPURE
        STDMETHOD(THIS_ long UseScanLine) PURE
        STDMETHOD(THIS_ long *UseScanLine) PURE
        STDMETHOD(THIS_ long UseOverlayStretch) PURE
        STDMETHOD(THIS_ long *UseOverlayStretch) PURE
        STDMETHOD(THIS_ long UseWhenFullScreen) PURE
        STDMETHOD(THIS_ long *UseWhenFullScreen) PURE


    # be nice to our friends in C
    # #undef INTERFACE
    INTERFACE = IQualProp

    def DECLARE_INTERFACE_(arg0, arg1):
        # IUnknown methods

        STDMETHOD(THIS_ REFIID riid, LPVOID *ppvObj) PURE
        STDMETHOD_(ULONG,AddRef)PURE
        STDMETHOD_(ULONG,Release)PURE

        # Compare these with the functions in class CGargle in gargle.h

        STDMETHOD(THIS_ int *pcFrames) PURE  # Out
        STDMETHOD(THIS_ int *pcFramesDrawn) PURE  # Out
        STDMETHOD(THIS_ int *piAvgFrameRate) PURE  # Out
        STDMETHOD(THIS_ int *iJitter) PURE  # Out
        STDMETHOD(THIS_ int *piAvg) PURE  # Out
        STDMETHOD(THIS_ int *piDev) PURE  # Out


    # This interface allows an application or plug in distributor to control a
    # full screen renderer. The Modex renderer supports this interface. When
    # connected a renderer should load the display modes it has available
    # The number of modes available can be obtained through CountModes. Then
    # information on each individual mode is available by calling GetModeInfo
    # and IsModeAvailable. An application may enable and disable any modes
    # by calling the SetEnabled flag with OATRUE or OAFALSE (not C/C++ TRUE
    # and FALSE values) - the current value may be queried by IsModeEnabled

    # A more generic way of setting the modes enabled that is easier to use
    # when writing applications is the clip loss factor. This defines the
    # amount of video that can be lost when deciding which display mode to
    # use. Assuming the decoder cannot compress the video then playing an
    # MPEG file (say 352x288) into a 320x200 display will lose about 25% of
    # the image. The clip loss factor specifies the upper range permissible.
    # To allow typical MPEG video to be played in 320x200 it defaults to 25%

    # be nice to our friends in C
    # #undef INTERFACE
    INTERFACE = IFullScreenVideo

    def DECLARE_INTERFACE_(arg0, arg1):
        # IUnknown methods

        STDMETHOD(THIS_ REFIID riid, LPVOID *ppvObj) PURE
        STDMETHOD_(ULONG,AddRef)PURE
        STDMETHOD_(ULONG,Release)PURE

        # IFullScreenVideo methods

        STDMETHOD(THIS_ long *pModes) PURE
        STDMETHOD(THIS_ long Mode,long *pWidth,long *pHeight,long *pDepth) PURE
        STDMETHOD(THIS_ long *pMode) PURE
        STDMETHOD(THIS_ long Mode) PURE
        STDMETHOD(THIS_ long Mode) PURE
        STDMETHOD(THIS_ long Mode,long bEnabled) PURE
        STDMETHOD(THIS_ long *pClipFactor) PURE
        STDMETHOD(THIS_ long ClipFactor) PURE
        STDMETHOD(THIS_ HWND hwnd) PURE
        STDMETHOD(THIS_ HWND *hwnd) PURE
        STDMETHOD(THIS_ long Monitor) PURE
        STDMETHOD(THIS_ long *Monitor) PURE
        STDMETHOD(THIS_ long Hide) PURE
        STDMETHODPURE
        STDMETHOD(THIS_ BSTR strCaption) PURE
        STDMETHOD(THIS_ BSTR *pstrCaption) PURE
        STDMETHODPURE


    # This adds the accelerator table capabilities in fullscreen. This is being
    # added between the original runtime release and the full SDK release. We
    # cannot just add the method to IFullScreenVideo as we don't want to force
    # applications to have to ship the ActiveMovie support DLLs - this is very
    # important to applications that plan on being downloaded over the Internet

    # be nice to our friends in C
    # #undef INTERFACE
    INTERFACE = IFullScreenVideoEx

    def DECLARE_INTERFACE_(arg0, arg1):
        # IUnknown methods

        STDMETHOD(THIS_ REFIID riid, LPVOID *ppvObj) PURE
        STDMETHOD_(ULONG,AddRef)PURE
        STDMETHOD_(ULONG,Release)PURE

        # IFullScreenVideo methods

        STDMETHOD(THIS_ long *pModes) PURE
        STDMETHOD(THIS_ long Mode,long *pWidth,long *pHeight,long *pDepth) PURE
        STDMETHOD(THIS_ long *pMode) PURE
        STDMETHOD(THIS_ long Mode) PURE
        STDMETHOD(THIS_ long Mode) PURE
        STDMETHOD(THIS_ long Mode,long bEnabled) PURE
        STDMETHOD(THIS_ long *pClipFactor) PURE
        STDMETHOD(THIS_ long ClipFactor) PURE
        STDMETHOD(THIS_ HWND hwnd) PURE
        STDMETHOD(THIS_ HWND *hwnd) PURE
        STDMETHOD(THIS_ long Monitor) PURE
        STDMETHOD(THIS_ long *Monitor) PURE
        STDMETHOD(THIS_ long Hide) PURE
        STDMETHODPURE
        STDMETHOD(THIS_ BSTR strCaption) PURE
        STDMETHOD(THIS_ BSTR *pstrCaption) PURE
        STDMETHODPURE

        # IFullScreenVideoEx

        STDMETHOD(THIS_ HWND hwnd,HACCEL hAccel) PURE
        STDMETHOD(THIS_ HWND *phwnd,HACCEL *phAccel) PURE
        STDMETHOD(THIS_ long KeepAspect) PURE
        STDMETHOD(THIS_ long *pKeepAspect) PURE


    # The SDK base classes contain a base video mixer class. Video mixing in a
    # software environment is tricky because we typically have multiple streams
    # each sending data at unpredictable times. To work with this we defined a
    # pin that is the lead pin, when data arrives on this pin we do a mix. As
    # an alternative we may not want to have a lead pin but output samples at
    # predefined spaces, like one every 1/15 of a second, this interfaces also
    # supports that mode of operations (there is a working video mixer sample)

    # be nice to our friends in C
    # #undef INTERFACE
    INTERFACE = IBaseVideoMixer

    def DECLARE_INTERFACE_(arg0, arg1):
        STDMETHOD(THIS_ int iPin) PURE
        STDMETHOD(THIS_ int *piPin) PURE
        STDMETHOD(THIS_ int *piPinCount) PURE
        STDMETHOD(THIS_ int *pbValue) PURE
        STDMETHOD(THIS_ int bValue) PURE
        STDMETHOD(THIS_ int *pbValue) PURE
        STDMETHOD(THIS_ int bValue) PURE

    iPALETTE_COLORS = 256 // Maximum colours in palette
    iEGA_COLORS = 16 // Number colours in EGA palette
    iMASK_COLORS = 3 // Maximum three components
    iTRUECOLOR = 16 // Minimum True colour device
    iRED = 0 // Index position for RED mask
    iGREEN = 1 // Index position for GREEN mask
    iBLUE = 2 // Index position for BLUE mask
    iPALETTE = 8 // Maximum colour depth using a palette
    iMAXBITS = 8 // Maximum bits per colour component


    # Used for true colour images that also have a palette

    @dataclass  # was a struct
    class tag_TRUECOLORINFO:
        self.dwBitMasks = [None] * iMASK_COLORS  # was DWORD[iMASK_COLORS]
        self.bmiColors = [None] * iPALETTE_COLORS  # was RGBQUAD[iPALETTE_COLORS]


    # The BITMAPINFOHEADER contains all the details about the video stream such
    # as the actual image dimensions and their pixel depth. A source filter may
    # also request that the sink take only a section of the video by providing a
    # clipping rectangle in rcSource. In the worst case where the sink filter
    # forgets to check this on connection it will simply render the whole thing
    # which isn't a disaster. Ideally a sink filter will check the rcSource and
    # if it doesn't support image extraction and the rectangle is not empty then
    # it will reject the connection. A filter should use SetRectEmpty to reset a
    # rectangle to all zeroes (and IsRectEmpty to later check the rectangle).
    # The rcTarget specifies the destination rectangle for the video, for most
    # source filters they will set this to all zeroes, a downstream filter may
    # request that the video be placed in a particular area of the buffers it
    # supplies in which case it will call QueryAccept with a non empty target

    @dataclass  # was a struct
    class tagVIDEOINFOHEADER:

        self.rcSource: "RECT" = None  # The bit we really want to use
        self.rcTarget: "RECT" = None  # Where the video should go
        self.dwBitRate: "DWORD" = None  # Approximate bit data rate
        self.dwBitErrorRate: "DWORD" = None  # Bit error rate for this stream
        self.AvgTimePerFrame: "REFERENCE_TIME" = None  # Average time per frame (100ns units)

        self.bmiHeader: "BITMAPINFOHEADER" = None


    # make sure the pbmi is initialized before using these macros
    TRUECOLOR = lambda pbmi: ((((LPBYTE)&((pbmi).bmiHeader))
    + (pbmi).bmiHeader.biSize))
    COLORS = lambda pbmi: ((((LPBYTE)&((pbmi).bmiHeader))
    + (pbmi).bmiHeader.biSize))
    BITMASKS = lambda pbmi: ((((LPBYTE)&((pbmi).bmiHeader))
    + (pbmi).bmiHeader.biSize))

    # All the image based filters use this to communicate their media types. It's
    # centred principally around the BITMAPINFO. This structure always contains a
    # BITMAPINFOHEADER followed by a number of other fields depending on what the
    # BITMAPINFOHEADER contains. If it contains details of a palettised format it
    # will be followed by one or more RGBQUADs defining the palette. If it holds
    # details of a true colour format then it may be followed by a set of three
    # DWORD bit masks that specify where the RGB data can be found in the image
    # (For more information regarding BITMAPINFOs see the Win32 documentation)

    # The rcSource and rcTarget fields are not for use by filters supplying the
    # data. The destination (target) rectangle should be set to all zeroes. The
    # source may also be zero filled or set with the dimensions of the video. So
    # if the video is 352x288 pixels then set it to (0,0,352,288). These fields
    # are mainly used by downstream filters that want to ask the source filter
    # to place the image in a different position in an output buffer. So when
    # using for example the primary surface the video renderer may ask a filter
    # to place the video images in a destination position of (100,100,452,388)
    # on the display since that's where the window is positioned on the display

    # !!! WARNING !!!
    # DO NOT use this structure unless you are sure that the BITMAPINFOHEADER
    # has a normal biSize == sizeof(BITMAPINFOHEADER) !
    # !!! WARNING !!!

    @dataclass  # was a struct
    class tagVIDEOINFO:

        self.rcSource: "RECT" = None  # The bit we really want to use
        self.rcTarget: "RECT" = None  # Where the video should go
        self.dwBitRate: "DWORD" = None  # Approximate bit data rate
        self.dwBitErrorRate: "DWORD" = None  # Bit error rate for this stream
        self.AvgTimePerFrame: "REFERENCE_TIME" = None  # Average time per frame (100ns units)

        self.bmiHeader: "BITMAPINFOHEADER" = None

        # union  (no idea what this block is)
        if True:
            bmiColors = [None] * iPALETTE_COLORS  # was RGBQUAD[iPALETTE_COLORS]  # Colour palette
            dwBitMasks = [None] * iMASK_COLORS  # was DWORD[iMASK_COLORS]  # True colour masks
            TrueColorInfo: "TRUECOLORINFO" = None  # Both of the above


    # These macros define some standard bitmap format sizes

    SIZE_EGA_PALETTE = (iEGA_COLORS * len(RGBQUAD))
    SIZE_PALETTE = (iPALETTE_COLORS * len(RGBQUAD))
    SIZE_MASKS = (iMASK_COLORS * len(DWORD))
    SIZE_PREHEADER = (FIELD_OFFSET(VIDEOINFOHEADER,bmiHeader))
    SIZE_VIDEOHEADER = (len(BITMAPINFOHEADER) + SIZE_PREHEADER)
    # !!! for abnormal biSizes
    # #define SIZE_VIDEOHEADER(pbmi) ((pbmi)->bmiHeader.biSize + SIZE_PREHEADER)

    # DIBSIZE calculates the number of bytes required by an image

    WIDTHBYTES = lambda bits: ((((bits)+31) & (~31)) / 8)
    DIBWIDTHBYTES = lambda bi: WIDTHBYTES((bi).biWidth * (bi).biBitCount)
    _DIBSIZE = lambda bi: (DIBWIDTHBYTES(bi) * (bi).biHeight)
    DIBSIZE = lambda bi: ((bi).biHeight < 0 ? (-1)*(_DIBSIZE(bi)) : _DIBSIZE(bi))

    # This compares the bit masks between two VIDEOINFOHEADERs

    BIT_MASKS_MATCH = lambda pbmi1,pbmi2: None
    (((pbmi1).dwBitMasks[iRED] == (pbmi2).dwBitMasks[iRED]) and \ ((pbmi1).dwBitMasks[iGREEN] == (pbmi2).dwBitMasks[iGREEN]) and \ ((pbmi1).dwBitMasks[iBLUE] == (pbmi2).dwBitMasks[iBLUE]))

    # These zero fill different parts of the VIDEOINFOHEADER structure

    # Only use these macros for pbmi's with a normal BITMAPINFOHEADER biSize
    RESET_MASKS = lambda pbmi: (ZeroMemory((pbmi).dwBitFields,SIZE_MASKS))
    RESET_HEADER = lambda pbmi: (ZeroMemory((pbmi),SIZE_VIDEOHEADER))
    RESET_PALETTE = lambda pbmi: (ZeroMemory((pbmi).bmiColors,SIZE_PALETTE));

    # #if 0
    # !!! This is the right way to do it, but may break existing code
    RESET_MASKS = lambda pbmi: (ZeroMemory((((pbmi).bmiHeader) +
    (pbmi).bmiHeader.biSize,SIZE_MASKS)))
    RESET_HEADER = lambda pbmi: (ZeroMemory((pbmi), SIZE_PREHEADER +
    len(BITMAPINFOHEADER)))
    RESET_PALETTE = lambda pbmi: (ZeroMemory((((pbmi).bmiHeader) +
    (pbmi).bmiHeader.biSize,SIZE_PALETTE))
    # #endif

    # Other (hopefully) useful bits and bobs

    PALETTISED = lambda pbmi: ((pbmi).bmiHeader.biBitCount <= iPALETTE)
    PALETTE_ENTRIES = lambda pbmi: ((DWORD) 1 << (pbmi).bmiHeader.biBitCount)

    # Returns the address of the BITMAPINFOHEADER from the VIDEOINFOHEADER
    HEADER = lambda pVideoInfo: (&(((pVideoInfo)).bmiHeader))


    # MPEG variant - includes a DWORD length followed by the
    # video sequence header after the video header.
    #
    # The sequence header includes the sequence header start code and the
    # quantization matrices associated with the first sequence header in the
    # stream so is a maximum of 140 bytes long.

    @dataclass  # was a struct
    class tagMPEG1VIDEOINFO:

        self.hdr: "VIDEOINFOHEADER" = None  # Compatible with VIDEOINFO
        self.dwStartTimeCode: "DWORD" = None  # 25-bit Group of pictures time code
        # at start of data
        self.cbSequenceHeader: "DWORD" = None  # Length in bytes of bSequenceHeader
        self.bSequenceHeader = [None] * 1  # was BYTE[1]  # Sequence header including
        # quantization matrices if any

    MAX_SIZE_MPEG1_SEQUENCE_INFO = 140
    SIZE_MPEG1VIDEOINFO = lambda pv: (FIELD_OFFSET(MPEG1VIDEOINFO, bSequenceHeader[0]) + (pv).cbSequenceHeader)
    MPEG1_SEQUENCE_INFO = lambda pv: ((pv).bSequenceHeader)


    # Analog video variant - Use this when the format is FORMAT_AnalogVideo
    #
    # rcSource defines the portion of the active video signal to use
    # rcTarget defines the destination rectangle
    #    both of the above are relative to the dwActiveWidth and dwActiveHeight fields
    # dwActiveWidth is currently set to 720 for all formats (but could change for HDTV)
    # dwActiveHeight is 483 for NTSC and 575 for PAL/SECAM  (but could change for HDTV)

    @dataclass  # was a struct
    class tagAnalogVideoInfo:
        self.rcSource: "RECT" = None  # Width max is 720, height varies w/ TransmissionStd
        self.rcTarget: "RECT" = None  # Where the video should go
        self.dwActiveWidth: "DWORD" = None  # Always 720 (CCIR-601 active samples per line)
        self.dwActiveHeight: "DWORD" = None  # 483 for NTSC, 575 for PAL/SECAM
        self.AvgTimePerFrame: "REFERENCE_TIME" = None  # Normal ActiveMovie units (100 nS)

    #
    # AM_KSPROPSETID_FrameStep property set definitions
    #
    # typedef enum  (no idea what this block is)
    if True:
        #  Step
        AM_PROPERTY_FRAMESTEP_STEP = 0x01,
        AM_PROPERTY_FRAMESTEP_CANCEL = 0x02,

        #  S_OK for these 2 means we can - S_FALSE if we can't
        AM_PROPERTY_FRAMESTEP_CANSTEP = 0x03,
        AM_PROPERTY_FRAMESTEP_CANSTEPMULTIPLE = 0x04

    @dataclass  # was a struct
    class _AM_FRAMESTEP_STEP:
        #  1 means step 1 frame forward
        #  0 is invalid
        #  n (n > 1) means skip n - 1 frames and show the nth
        self.dwFramesToStep: "DWORD" = None

    # #ifdef __cplusplus
# #endif // __cplusplus
# #endif // __AMVIDEO__
