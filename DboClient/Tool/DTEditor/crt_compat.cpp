// CRT compatibility shim for old pre-VS2015 libraries (the GFx libjpeg), as in the client's crt_compat.cpp

#include "stdafx.h"

#if defined(_MSC_VER) && _MSC_VER >= 1900

extern "C" FILE* __iob_func(unsigned index)
{
    switch (index)
    {
        case 0:  return stdin;
        case 1:  return stdout;
        case 2:  return stderr;
        default: return (FILE*)0;
    }
}

#endif

// NtlSimulation declares this event but the client defines it (Client/Main/DboEvent.cpp), the editor has to as well
#include "NtlSLEvent.h"
RWS::CEventId g_EventSobCreateDropItemInfo;
