/******************************************************************************
* File			: CSoundInfo.h
* Author		: Hong SungBock
* Copyright		: NTL Inc.
* Date			: 2007. 12. 18
* Abstract		:
* Update		: ported to FMOD Core (the FMOD Ex driver caps and hardware channels are gone)
*****************************************************************************
* Desc			: Reports the sound environment of the computer to the console and SoundInfo.txt
*****************************************************************************/

#pragma once

class CSoundInfo
{
public:
	CSoundInfo();
	virtual ~CSoundInfo();

	bool			Create();
	void			Destory();

	bool			ReportSoundEnvironment();

protected:
	bool			DisplaySoundEnvironment(FILE* fp, FMOD::System* pFMODSystem);

	void			Print(FILE* fp, const char* pcFormat, ...);
	const char*		GetSpeakerModeName(FMOD_SPEAKERMODE mode);
	const char*		GetOutputTypeName(FMOD_OUTPUTTYPE type);
	bool			IsExistError(FILE* fp, FMOD_RESULT result);
};
