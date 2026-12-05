#include "precomp_soundenvironment.h"

#include <windows.h>
#include <conio.h>
#include "SoundInfo.h"


int _tmain(int argc, _TCHAR* argv[])
{
	CSoundInfo soundInfo;

	if( !soundInfo.Create() )
		return 1;

	const bool bReported = soundInfo.ReportSoundEnvironment();

	soundInfo.Destory();

	// only wait when the input is a console (not redirected, not run from a script)
	DWORD dwMode = 0;
	if( GetConsoleMode( GetStdHandle( STD_INPUT_HANDLE ), &dwMode ) )
	{
		printf("\nPress any key to exit\n");
		_getch();
	}

	return bReported ? 0 : 1;
}
