#include "precomp_guidevtool.h"
#include "GuiDevApplication.h"
#include "NtlDebug.h"

namespace
{
	// The form, surfaces, fonts and pages are read from the working folder. Started from DragonBall\ (a
	// double-click), that folder doesn't hold them: use the tool's own folder of the repository instead.
	bool UseDataFolder()
	{
		const char* const pDataFile = "GuiDevTest.frm";
		if (GetFileAttributesA(pDataFile) != INVALID_FILE_ATTRIBUTES)
			return true;

		char szExe[MAX_PATH] = {};
		if (GetModuleFileNameA(NULL, szExe, MAX_PATH) == 0)
			return false;

		char* pSlash = strrchr(szExe, '\\');
		if (pSlash)
			*pSlash = '\0';

		const char* const apFolders[] = { "", "\\..\\Tool\\GuiDevTool" };
		for (const char* pFolder : apFolders)
		{
			char szFolder[MAX_PATH] = {};
			char szFile[MAX_PATH] = {};
			sprintf_s(szFolder, "%s%s", szExe, pFolder);
			sprintf_s(szFile, "%s\\%s", szFolder, pDataFile);
			if (GetFileAttributesA(szFile) != INVALID_FILE_ATTRIBUTES)
				return SetCurrentDirectoryA(szFolder) != FALSE;
		}

		return false;
	}
}

int APIENTRY WinMain(HINSTANCE hInstance,
                     HINSTANCE hPrevInstance,
                     LPSTR    lpCmdLine,
                     int       nCmdShow)
{
	if (!UseDataFolder())
	{
		MessageBoxA(NULL, "GuiDevTool reads GuiDevTest.frm and its other data from DboClient\\Tool\\GuiDevTool.\n"
			"Start it with that folder as its working folder, or keep GuiDevTool.exe in DragonBall\\ next to the Tool folder.",
			"GuiDevTool", MB_OK | MB_ICONERROR);
		return 1;
	}

	CGuiDevApplication app;
	
	app.Init();
	if(!app.Create(hInstance, 0, 0, 1024, 768, FALSE))
	{
		NTL_ASSERTE("Application create failed!!!");
		return 1;
	}

	app.MessagePump();
	app.Destroy();
	
	return 0;
}
