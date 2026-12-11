#include "precomp_ntlcore.h"
#include "NtlCoreUtil.h"
#include "NtlLog.h"
#include "NtlAsyncLog.h"
#include <string>

#include <ddraw.h>

float	g_fElapsedTime;

static bool	s_bEnableTrace		= true;
static bool	s_bInitTraceFile	= false;

fpFuncLastErrorHandler g_fpLastError = NULL;

void  g_SetElapsedTime(float fElapsedTime)
{
	g_fElapsedTime = fElapsedTime;
}

float g_GetElapsedTime()
{
	return g_fElapsedTime;
}



void NtlFileAttrReadOnlyRelease(const RwChar *pFileName)
{
	DWORD dwAttrs = ::GetFileAttributes(pFileName);
	if(dwAttrs == INVALID_FILE_ATTRIBUTES)
		return; 

	if( dwAttrs & FILE_ATTRIBUTE_READONLY) 
    { 
		dwAttrs &= ~FILE_ATTRIBUTE_READONLY;
		::SetFileAttributes(pFileName, dwAttrs); 
    } 
}

RwUInt32 NtlGetFileSize(const RwChar *pFileName)
{
	RwUInt32 uiFileSize = -1;

	FILE *fp = NULL;

	if(fopen_s(&fp, pFileName, "rb") != 0)
		return uiFileSize;

	fseek(fp, 0, SEEK_END);

	uiFileSize = (RwUInt32)ftell(fp);

	fclose(fp);

	return uiFileSize;
}

RwBool DeleteFolder(const RwChar* pFolderName)
{
	SHFILEOPSTRUCT	FileOp = {0};
	char			szTemp[MAX_PATH];

	strcpy_s(szTemp, MAX_PATH, pFolderName);
	szTemp[strlen(pFolderName) + 1] = NULL; 

	FileOp.hwnd						= NULL;
	FileOp.wFunc					= FO_DELETE;
	FileOp.pFrom					= NULL;
	FileOp.pTo						= NULL;
	FileOp.fFlags					= FOF_NOCONFIRMATION | FOF_NOERRORUI;
	FileOp.fAnyOperationsAborted	= false;
	FileOp.hNameMappings			= NULL;
	FileOp.lpszProgressTitle		= NULL;
	FileOp.pFrom					= szTemp;

	SHFileOperation(&FileOp);

	return TRUE;
}

RwChar g_chLogPath[MAX_PATH]	= "dbolog.txt";

// �α� ������ �뷮�� 10kb�� �Ѿ�� �����Ѵ�.
#define MAX_LOG_FILE_SIZE 10240
void NtlLogFileSizeCheck()
{
    HANDLE hFile = ::CreateFile(g_chLogPath, GENERIC_READ, 0, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
    if(hFile)
    {
        DWORD dwFileSize = ::GetFileSize(hFile, NULL);

        if(dwFileSize >= MAX_LOG_FILE_SIZE)
        {
            CloseHandle(hFile);
            ::DeleteFile(g_chLogPath);
        }
        else
        {
            CloseHandle(hFile);
        }        
    }
}

namespace
{
	// dbolog.txt is written by a background thread (NtlAsyncLog.h): each line used to open, write and close the
	// file on the calling thread, which is usually the main thread. DBO_SYNC_LOG=1 restores a write per call.
	// The writer is never destroyed. It is published once created, so a crash path never constructs it.
	ntl_async_log::Writer* volatile s_pLogWriter = NULL;

	ntl_async_log::Writer* CreateLogWriter()
	{
		char value[8] = {};
		const bool synchronous = GetEnvironmentVariableA("DBO_SYNC_LOG", value, sizeof(value)) == 1 && value[0] == '1';
		ntl_async_log::Writer* writer = new ntl_async_log::Writer(g_chLogPath, MAX_LOG_FILE_SIZE, synchronous);
		s_pLogWriter = writer;
		atexit([]() { NtlLogFileFlush(2000); });
		return writer;
	}

	ntl_async_log::Writer& LogWriter()
	{
		static ntl_async_log::Writer* writer = CreateLogWriter();
		return *writer;
	}

	// Same layout as before: date header, the text, then a line break (the file used to be opened in text mode).
	void SubmitLogLine(const char* body)
	{
		CNtlLog cLog;
		const char* header = cLog.GetDay();
		std::string line = header ? header : "";
		for (const char* p = body; *p; ++p)
		{
			if (*p == '\n')
				line += '\r';
			line += *p;
		}
		line += "\r\n";
		LogWriter().Append(line.c_str(), (DWORD)line.size());
	}
}

void NtlLogFilePath(RwChar *pFilePath)
{
	if(pFilePath == NULL)
		return;

	strcpy_s(g_chLogPath, _countof(g_chLogPath), pFilePath);
	LogWriter().SetPath(g_chLogPath);
}

void NtlLogFileFlush(unsigned long uiTimeoutMs)
{
	if (ntl_async_log::Writer* writer = s_pLogWriter)
		writer->Flush(uiTimeoutMs);
}

void NtlLogFilePrint(RwChar *pLog)
{
	if(pLog == NULL)
		return;

	SubmitLogLine(pLog);
}


void NtlLogFilePrintArgs(RwChar *fmt, ... )
{
	va_list args;
	va_start(args, fmt);
	const int length = _vscprintf(fmt, args);
	va_end(args);
	if (length < 0)
		return;

	std::string body(static_cast<size_t>(length) + 1, '\0');
	va_start(args, fmt);
	vsnprintf_s(&body[0], body.size(), _TRUNCATE, fmt, args);
	va_end(args);

	SubmitLogLine(body.c_str());
}

// Trace는 매일 새로운 파일을 생성하여 기록한다
RwChar g_chTracePath[MAX_PATH]	= "";

void NtlTraceEnable_inRelease(bool bEnable)
{
	s_bEnableTrace = bEnable;
}

void NtlTraceInitFilePath()
{
	if( !s_bEnableTrace )
		return;

	tm curTime;
	time_t timer = time(NULL);

	localtime_s(&curTime, &timer);

	curTime.tm_year += 1900;
	curTime.tm_mon	+= 1;

	sprintf(g_chTracePath, "%d%d%dTrace.txt", curTime.tm_year, curTime.tm_mon, curTime.tm_mday);
}

void NtlTraceInitFilePath(RwChar *pFilePath)
{
	if( !s_bEnableTrace )
		return;

	if(pFilePath == NULL)
		return;

	strcpy_s(g_chTracePath, _countof(g_chTracePath), pFilePath);

	s_bInitTraceFile = true;
	NtlTraceFilePrint("=============== Start Trace ===============\n");
}

void NtlTraceFilePrint(RwChar *pLog)
{
	if( !s_bEnableTrace )
		return;

	if( !s_bInitTraceFile )
	{
		s_bInitTraceFile = true;
		NtlTraceInitFilePath();
		NtlTraceFilePrint("=============== Start Trace ===============\n");
	}

	if(pLog == NULL)
		return;

	NtlFileAttrReadOnlyRelease(g_chTracePath);
	NtlLogFileSizeCheck();

	FILE *fp = NULL;

#if defined(_MSC_VER) && (_MSC_VER >= 1400)
	if(fopen_s(&fp, g_chTracePath, "a+") != 0)
		return;
#else
	fp = fopen(g_chTracePath, "a+");
	if(fp == NULL)
		return;
#endif

	CNtlLog cLog;
	RwChar *pHeaderLog = cLog.GetDay();
	if(pHeaderLog)
		fprintf(fp, pHeaderLog);

	fprintf(fp, pLog);
	fprintf(fp, "\n");

	fclose(fp);
}

void NtlTraceFilePrintArgs(RwChar *fmt, ... )
{
	if( !s_bEnableTrace )
		return;

	if( !s_bInitTraceFile )
	{
		s_bInitTraceFile = true;
		NtlTraceInitFilePath();
		NtlTraceFilePrint("=============== Start Trace ===============\n");
	}

	NtlFileAttrReadOnlyRelease(g_chTracePath);
	NtlLogFileSizeCheck();

	FILE *fp = NULL;

#if defined(_MSC_VER) && (_MSC_VER >= 1400)
	if(fopen_s(&fp, g_chTracePath, "a+") != 0)
		return;
#else
	fp = fopen(g_chTracePath, "a+");
	if(fp == NULL)
		return;
#endif

	CNtlLog cLog;
	RwChar *pHeaderLog = cLog.GetDay();
	if(pHeaderLog)
		fprintf(fp, pHeaderLog);

	va_list args;
	va_start(args, fmt);
	vfprintf_s(fp, fmt, args);
	va_end(args);
	fprintf(fp, "\n");

	fclose(fp);
}


void LinkLastErrorHandler(fpFuncLastErrorHandler fp)
{
	g_fpLastError = fp;
}

void UnLinkLastErrorHandler(void)
{
	g_fpLastError = NULL;
}

void NtlSetLastError(const RwChar *pError)
{
	if(g_fpLastError)
	{
		(*g_fpLastError)(pError);
	}
}

bool HaveMagicKeyword(const char* pcFileName, const char* pcKeyword)
{
	char acBuffer[1024] = "";
	FILE* fp;

	if( !pcFileName || !pcKeyword )
		return false;

	fopen_s(&fp, pcFileName, "r");
	if(!fp)
		return false;

	while( fgets(acBuffer, 1024, fp) )
	{
		if( strcmp(acBuffer, pcKeyword) == 0 )
		{
			fclose(fp);
			return true;
		}
	}

	fclose(fp);
	return false;
}

bool GetSystemMemorySize(unsigned __int64* pMemorySizeAvailPhys, unsigned __int64* pMemorySizeTotalPhys, unsigned __int64* pMemorySizeAvailVirtual, unsigned __int64* pMemorySizeTotalVirtual, unsigned __int64* pMemorySizeAvailPageFile, unsigned __int64* pMemorySizeTotalPageFile)
{
	MEMORYSTATUSEX MemStatus;
	MemStatus.dwLength = sizeof(MemStatus);
	GlobalMemoryStatusEx(&MemStatus);

	*pMemorySizeAvailPhys		= MemStatus.ullAvailPhys;
	*pMemorySizeAvailVirtual	= MemStatus.ullAvailVirtual;
	*pMemorySizeAvailPageFile	= MemStatus.ullAvailPageFile;

	*pMemorySizeTotalPhys		= MemStatus.ullTotalPhys;
	*pMemorySizeTotalVirtual	= MemStatus.ullTotalVirtual;
	*pMemorySizeTotalPageFile	= MemStatus.ullTotalPageFile;

	return true;
}

bool GetVideoMemorySize(DWORD* pMemorySizeAvail, DWORD* pMemorySizeTotal)
{
	// Creating a DirectDraw object takes milliseconds and the debug display asks twice a second,
	// so it is created once and kept for the life of the process.
	static LPDIRECTDRAW7	s_lpDD = nullptr;
	static bool				s_bCreateFailed = false;
	DDSCAPS2				ddsCaps2;
	HRESULT					hr;

	if (s_lpDD == nullptr)
	{
		if (s_bCreateFailed || FAILED(DirectDrawCreateEx(nullptr, reinterpret_cast<void**>(&s_lpDD), IID_IDirectDraw7, nullptr)))
		{
			s_lpDD = nullptr;
			s_bCreateFailed = true;
			return false;
		}
	}

	// Initialize the structure.
	ZeroMemory(&ddsCaps2, sizeof(ddsCaps2));

	ddsCaps2.dwCaps = DDSCAPS_VIDEOMEMORY | DDSCAPS_LOCALVIDMEM;
	hr				= s_lpDD->GetAvailableVidMem(&ddsCaps2, pMemorySizeTotal, pMemorySizeAvail);

	if (FAILED(hr))
	{
		return false;
	}
	return true;		
}
