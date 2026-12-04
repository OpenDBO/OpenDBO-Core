#include "precomp_soundenvironment.h"
#include "SoundInfo.h"

#include <stdarg.h>

CSoundInfo::CSoundInfo()
{
}

CSoundInfo::~CSoundInfo()
{
}

bool CSoundInfo::Create()
{
	return true;
}

void CSoundInfo::Destory()
{
}

bool CSoundInfo::ReportSoundEnvironment()
{
	FILE* fp = NULL;
	if( fopen_s(&fp, "SoundInfo.txt", "wt") != 0 || !fp )
	{
		printf_s("Can not open 'SoundInfo.txt'\n");
		return false;
	}

	// FMOD system
	FMOD::System* pFMODSystem = NULL;
	FMOD_RESULT result = FMOD::System_Create(&pFMODSystem);
	if( IsExistError(fp, result) )
	{
		fclose(fp);
		return false;
	}

	const bool bReported = DisplaySoundEnvironment(fp, pFMODSystem);

	pFMODSystem->close();
	pFMODSystem->release();

	fclose(fp);

	return bReported;
}

bool CSoundInfo::DisplaySoundEnvironment(FILE* fp, FMOD::System* pFMODSystem)
{
	// the client's fmod.lib (from fmod.def) has the whole C api but only the C++ methods the client
	// uses; a C++ FMOD object is its C handle
	FMOD_SYSTEM* pCSystem = reinterpret_cast<FMOD_SYSTEM*>(pFMODSystem);

	// library version, 0xaaaabbcc: aaaa.bb.cc
	unsigned int uiVersion = 0;
	FMOD_RESULT result = pFMODSystem->getVersion(&uiVersion);
	if( IsExistError(fp, result) )
		return false;

	Print(fp, "FMOD Version : %x.%02x.%02x\n\n", uiVersion >> 16, (uiVersion >> 8) & 0xff, uiVersion & 0xff);

	// every sound driver of the computer, the default one first
	int iDriverCount = 0;
	result = FMOD_System_GetNumDrivers(pCSystem, &iDriverCount);
	if( IsExistError(fp, result) )
		return false;

	Print(fp, "Drivers : %d\n", iDriverCount);

	for( int i = 0; i < iDriverCount; ++i )
	{
		char				acDriverName[256] = "";
		int					iSystemRate = 0;
		FMOD_SPEAKERMODE	speakerMode = FMOD_SPEAKERMODE_DEFAULT;
		int					iSpeakerModeChannels = 0;

		result = FMOD_System_GetDriverInfo(pCSystem, i, acDriverName, sizeof(acDriverName), NULL, &iSystemRate, &speakerMode, &iSpeakerModeChannels);
		if( IsExistError(fp, result) )
			return false;

		Print(fp, "  [%d] %s\n", i, acDriverName);
		Print(fp, "      Sample rate  : %d Hz\n", iSystemRate);
		Print(fp, "      Speaker mode : %s, %d channels\n", GetSpeakerModeName(speakerMode), iSpeakerModeChannels);
	}

	// the output the game gets with the default settings
	result = pFMODSystem->init(100, FMOD_INIT_NORMAL, 0);
	if( IsExistError(fp, result) )
		return false;

	FMOD_OUTPUTTYPE outputType = FMOD_OUTPUTTYPE_UNKNOWN;
	int iDriver = 0;
	int iSampleRate = 0;
	FMOD_SPEAKERMODE speakerMode = FMOD_SPEAKERMODE_DEFAULT;
	int iRawSpeakers = 0;

	result = FMOD_System_GetOutput(pCSystem, &outputType);
	if( IsExistError(fp, result) )
		return false;

	result = FMOD_System_GetDriver(pCSystem, &iDriver);
	if( IsExistError(fp, result) )
		return false;

	result = pFMODSystem->getSoftwareFormat(&iSampleRate, &speakerMode, &iRawSpeakers);
	if( IsExistError(fp, result) )
		return false;

	Print(fp, "\nOutput : %s, driver %d\n", GetOutputTypeName(outputType), iDriver);
	Print(fp, "Mixer  : %d Hz, %s\n", iSampleRate, GetSpeakerModeName(speakerMode));

	return true;
}

void CSoundInfo::Print(FILE* fp, const char* pcFormat, ...)
{
	va_list args;

	va_start(args, pcFormat);
	vprintf(pcFormat, args);
	va_end(args);

	va_start(args, pcFormat);
	vfprintf(fp, pcFormat, args);
	va_end(args);
}

const char* CSoundInfo::GetSpeakerModeName(FMOD_SPEAKERMODE mode)
{
	switch(mode)
	{
	case FMOD_SPEAKERMODE_DEFAULT:			return "default";
	case FMOD_SPEAKERMODE_RAW:				return "raw (no specific speaker mode)";
	case FMOD_SPEAKERMODE_MONO:				return "mono";
	case FMOD_SPEAKERMODE_STEREO:			return "stereo";
	case FMOD_SPEAKERMODE_QUAD:				return "quad (front left/right, rear left/right)";
	case FMOD_SPEAKERMODE_SURROUND:			return "surround (front left/right, center, rear left/right)";
	case FMOD_SPEAKERMODE_5POINT1:			return "5.1";
	case FMOD_SPEAKERMODE_7POINT1:			return "7.1";
	case FMOD_SPEAKERMODE_7POINT1POINT4:	return "7.1.4";
	default:								return "unknown";
	}
}

const char* CSoundInfo::GetOutputTypeName(FMOD_OUTPUTTYPE type)
{
	switch(type)
	{
	case FMOD_OUTPUTTYPE_AUTODETECT:	return "autodetect";
	case FMOD_OUTPUTTYPE_NOSOUND:		return "no sound";
	case FMOD_OUTPUTTYPE_WAVWRITER:		return "wav writer";
	case FMOD_OUTPUTTYPE_WASAPI:		return "WASAPI";
	case FMOD_OUTPUTTYPE_ASIO:			return "ASIO";
	case FMOD_OUTPUTTYPE_WINSONIC:		return "Windows Sonic";
	default:							return "unknown";
	}
}

bool CSoundInfo::IsExistError(FILE* fp, FMOD_RESULT result)
{
	if( result == FMOD_OK )
		return false;

	Print(fp, "FMOD error! (%d) %s\n", result, FMOD_ErrorString(result));
	return true;
}
