#include "StdAfx.h"

#include "NtlDebug.h"
#include "NtlText.h"

#include "NtlPLSceneManagerFactory.h"
#include "NtlPLPropertyContainer.h"
#include "NtlPLApi.h"
#include "InputHandler.h"
#include "NtlPLCharacterParser.h"
#include "ModelToolApplication.h"
#include "NtlWorldMaterialPlugin.h"

#include "ClumpPane.h"
#include "MaterialPane.h"
#include "TreePCPane.h"
#include "AnimSetPane.h"
#include "AnimPlayPane.h"
#include "BoneEditPane.h"
#include "BBoxPane.h"
#include "LinkEffectPane.h"
#include "TreeMob.h"
#include "PropertyPane.h"
#include "TreeObjectPane.h"
#include "TreeItemPane.h"
#include "ItemViewPane.h"
#include "TreeNPCPane.h"
#include "TreeVehiclePane.h"
#include "NtlPLHelpers.h"
#include "NaviMeshPane.h"
#include "VehicleViewPane.h"

#include "NtlBugTrap.h"

#include "MTCharacterInfo.h" 
#include "NtlDefaultItemData.h"
#include "NtlSoundManager.h"
#include "NtlPLResourcePack.h"

// the background: where the client shows the avatar of a human in the character select, and the way
// it turns it to the camera (CLobbyStage::SetupDefaultCamerabyRace): the same backdrop as the client
#define STAGE_POS_X             (-350.37f)
#define STAGE_POS_Z             (328.73f)
#define STAGE_ANGLE_Y           (138.0f)


CModelToolApplication::CModelToolApplication(void)
{
    m_pCamera	  	 = NULL;
    m_pCharset		 = NULL;    
    m_pVisualManager = NULL;	
    m_pLtAmbient	 = NULL;
    m_pLtDirectional = NULL;			
    m_pCharacter	 = NULL;        
    m_lpDD           = NULL;
    m_pObject        = NULL;    
    m_pItem          = NULL;    
    m_pItemPool      = NULL;
	m_pWorldEntity	 = NULL;
	m_pPLEventHandler = NULL;

    
    // Obstacle Mesh�� ��� ����� ���Ƽ� �Ⱥ��̴� ��찡 �ִ�.
    // 배경 색상 설정 기능을 넣기 귀찮아서, 걍 랜덤으로 정해버린다. (그래픽팀과 협의 끝)
    srand( (unsigned)time( NULL ) );
    m_BackgroundColor.red	= (RwUInt8)NtlRandomNumber(0, 255);
    m_BackgroundColor.green = (RwUInt8)NtlRandomNumber(0, 255);
    m_BackgroundColor.blue	= (RwUInt8)NtlRandomNumber(0, 255);
    m_BackgroundColor.alpha = 255;

    m_ForegorundColor.red	= 0;
    m_ForegorundColor.green	= 0;
    m_ForegorundColor.blue	= 0;
    m_ForegorundColor.alpha	= 255;

    m_dwPrevLMouseDownTime  = 0;
    m_dwPrevRMouseDownTime	= 0;

    m_bViewWorld     = TRUE;
    m_vStagePos.x    = STAGE_POS_X;
    m_vStagePos.y    = 0.0f;
    m_vStagePos.z    = STAGE_POS_Z;
    m_fStageAngle    = STAGE_ANGLE_Y;
    m_fInkThickness  = DEFAULT_INK_THICKNESS;
    m_clrInk.red = m_clrInk.green = m_clrInk.blue = 0;
    m_clrInk.alpha   = 255;
    m_bInkChanged    = FALSE;
    m_bViewToon      = TRUE;
    m_bViewWire      = FALSE;
    m_bViewHierarchy = FALSE;
    m_bViewBBox      = FALSE;
    m_bHitEffect     = TRUE;
    m_bFrameFix      = FALSE;
    m_bEnableCameraDistAlpha = FALSE;
    m_bCameraShakeDisable = TRUE;

    GetCurrentDirectoryA(256, m_chCurrentPath);

    // the folders the tool saves its lists and scripts in, an install made of pack files has none of them
    const char* aszToolFolder[] = { MT_PATH_CHARACTER, MT_PATH_OBJECT, MT_PATH_ITEM, MT_PATH_TOOL };
    for(int i = 0; i < _countof(aszToolFolder); ++i)
    {
        std::string strFolder = m_chCurrentPath;
        strFolder += aszToolFolder[i];
        CreateFolder(strFolder.c_str());
    }

    m_handleMouseMove  = CInputHandler::GetInstance()->LinkMouseMove(this, &CModelToolApplication::MouseMoveHandler);    

    m_v2FaceCameraPos.x = 0.0f;
    m_v2FaceCameraPos.y = 0.0f;
    m_v2FaceCameraSize.x = 128.0f;
    m_v2FaceCameraSize.y = 128.0f;    

    m_eAppMode = m_ePrevAppMode = MT_MODE_NONE;
}

CModelToolApplication::~CModelToolApplication(void)
{
    CInputHandler::GetInstance()->UnLinkMouseMove(m_handleMouseMove);
}

void CModelToolApplication::SetErrorReport() 
{
    // 占쏙옙占쏙옙트占쏙옙占쏙옙 占쏙옙占쏙옙
    // BugTrap only exists for x86, as in the client
#ifndef _WIN64
    BT_SetAppName(MT_WINDOW_NAME);     
    BT_SetSupportServer(_T("10.0.0.73"), 9999);
#endif
}

RwBool CModelToolApplication::CreateSubSystem(RwUInt32 iWidth, RwUInt32 iHeight, RwBool zBuffer)
{
    NTL_FUNCTION(__FUNCTION__);

	CNtlApplication::CreateSubSystem(iWidth, iHeight, zBuffer);

    // BugTrap
    SetErrorReport();


	// Open the event handler module	
	RWS::CEventHandler::Open();
	RWS::CEventHandler::RegisterStreamChunkHandlers();

	API_CoreInit();
    API_PLInit();		// API_PLInit;

	GetNtlResourcePackManager()->LoadPackHeader();
	GetNtlResourcePackManager()->SetActiveTypeFlags(NTL_PACK_TYPE_FLAG_TEXTURE | NTL_PACK_TYPE_FLAG_OBJECT |
		NTL_PACK_TYPE_FLAG_TERRAIN | NTL_PACK_TYPE_FLAG_GUI |
		NTL_PACK_TYPE_FLAG_FLASH | NTL_PACK_TYPE_FLAG_LANGUAGE |
	NTL_PACK_TYPE_FLAG_TABLE | NTL_PACK_TYPE_FLAG_SCRIPT | NTL_PACK_TYPE_FLAG_PROPERTY);

	// a model saved by the tool is a loose file (PackEditor packs it), it is loaded instead of the packed one
	GetNtlResourcePackManager()->SetLooseObjectFirst(TRUE);


	m_pPLEventHandler = NTL_NEW CNtlPLEventHandler;
	if (!m_pPLEventHandler->Create())
	{
		NTL_ASSERTFAIL("CNtlPLEventHandler fail");
		NTL_RETURN(FALSE);
	}

	LinkTextureLoad(ResourcPackTextureLoad);
	//RwBool bLoadPropertyContainer = CNtlPLPropertyContainer::GetInstance()->Load();
	RwBool bLoadPropertyContainer = bLoadPropertyContainer = CNtlPLPropertyContainer::GetInstance()->LoadSerialize();

	if (!bLoadPropertyContainer)
	{
		NTL_ASSERTFAIL("Property container load fail");
		NTL_RETURN(FALSE);
	}


    // Camera 占쏙옙占쏙옙
    m_pCamera = NTL_NEW CNtlGameCamera();

    if(!m_pCamera->Create(iWidth, iHeight, zBuffer, 1.0f, 500.0f))
    {
		NTL_ASSERTFAIL("Create camera fail");
        NTL_RETURN(FALSE);
    }

    // Active Camera占쏙옙 占쏙옙占쏙옙占싼댐옙.
    CNtlPLGlobal::SetActiveCamera(m_pCamera->GetCamera());

    // looking at the models from where the client looks at the avatar
    m_pCamera->SetStage(m_vStagePos, m_fStageAngle);

    RwRGBA colorTextForeGround = {255, 255, 255, 255};
    RwRGBA colorTextBackGround = {0, 0, 0, 0};

    m_pCharset = RtCharsetCreate(&colorTextForeGround, &colorTextBackGround);
	if (!m_pCharset)
	{
		NTL_ASSERTFAIL("RtCharsetCreate fail");
		NTL_RETURN(FALSE);
	}

    // Visual Manager占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_pVisualManager = NTL_NEW CNtlPLVisualManager();
    if(!m_pVisualManager->Create())
    {
		NTL_ASSERTFAIL("CNtlPLVisualManager fail");
        NTL_RETURN(FALSE);
    }

    // Active Scene Manager占쏙옙 setting 占싼댐옙.
    CNtlPLSceneManagerFactory::ActiveSceneManager(m_pVisualManager);

    // Property Container占쏙옙 占쏙옙占쏙옙占싹곤옙, 占쏙옙占쏙옙占싶몌옙 Load 占싼댐옙.	
   /* if(!m_PropContainer.Load())
    {
        NTL_ASSERTFAIL("Property Container Load Fail!");
        NTL_RETURN(FALSE);
    }*/

	// Create a background.
	CreateWorld();

    // dummy world.
    //m_pDummyWorld = (CNtlPLDummyWorld*)m_pVisualManager->CreateEntity(PLENTITY_DUMMY_WORLD, "NULL", NULL);

    // RpWorld占쏙옙 Camea占쏙옙 Add占싼댐옙.
    RpWorldAddCamera(CNtlPLGlobal::m_pRpWorld, CNtlPLGlobal::m_RwCamera);

    // Ambient Light Create
    m_pLtAmbient = RpLightCreate(rpLIGHTAMBIENT);
    RwRGBAReal color = {0.9f, 0.9f, 0.9f, 1.0f};
    RpLightSetColor(m_pLtAmbient, &color);
    RpWorldAddLight(CNtlPLGlobal::m_pRpWorld, m_pLtAmbient);

    // Directional Light Create
    m_pLtDirectional = RpLightCreate(rpLIGHTDIRECTIONAL);
    if(m_pLtDirectional)
    {
        RwFrame* pFrame = NULL;		// Directional Light占쏙옙 占쏙옙占쏙옙 Frame
        RpLightSetColor(m_pLtDirectional, &color);

        pFrame = RwFrameCreate();
        if(pFrame)
        {
            RwFrameRotate(pFrame, &CNtlPLGlobal::m_vXAxisV3, 135.0f, rwCOMBINEREPLACE);
            RwFrameRotate(pFrame, &CNtlPLGlobal::m_vYAxisV3, -45.0f, rwCOMBINEPOSTCONCAT);

            RpLightSetFrame(m_pLtDirectional, pFrame);
            RpWorldAddLight(CNtlPLGlobal::m_pRpWorld, m_pLtDirectional);
        }
    }

    m_ResoureManager.Crate();		

    // �޸� ��볻���� ���ϱ� ���ؼ� DirectX7 ��ü�� �����Ѵ�.
    DirectDrawCreateEx(NULL, (void**)&m_lpDD, IID_IDirectDraw7, NULL);

    // Texture Path占쏙옙 占쏙옙占쏙옙占싼댐옙
    SetTexturePath();

    // Toon Data占쏙옙 占쏙옙占쏙옙占싼댐옙
    CMTClump::CreateCartoon();    

    // Sound Manager占쏙옙 占쏙옙占쏙옙占싼댐옙.
    GetSoundManager()->Init(".\\Sound\\");
    GetSoundManager()->SetListenerPosition(0.0f, 0.0f, 0.0f);

    // Face Camera占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_faceCamera.Create(FACE_CAMERA_SIZE, FACE_CAMERA_SIZE, 128, 128);
    
    // Item Pool占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_pItemPool = new CMTItemPool();
    
    // 占쏙옙占쏙옙占쏙옙 占싸듸옙(占쏙옙티 占쏙옙占쏙옙占쏙옙)占쏙옙 占쏙옙占쏙옙占싼댐옙.
    GetNtlResourceManager()->SetLoadScheduling(FALSE);

    NTL_RETURN(TRUE);
}

void CModelToolApplication::Destroy()
{
    NTL_FUNCTION(__FUNCTION__);
    
    m_faceCamera.Destroy();

    CMTClump::DestroyCartoon();

    // Sound Manager
    GetSoundManager()->Release();

    if(m_lpDD)
        m_lpDD->Release();

    NTL_DELETE(m_pItemPool);

    // Camera Destroy
    if(m_pCamera)
    {
        m_pCamera->Destroy();
        NTL_DELETE(m_pCamera);        
    }

    RwFrame* frame = RpLightGetFrame(m_pLtDirectional);

    RpLightSetFrame(m_pLtDirectional, NULL);
    RwFrameDestroy(frame);

    RpWorldRemoveLight(CNtlPLGlobal::m_pRpWorld, m_pLtDirectional);
    RpWorldRemoveLight(CNtlPLGlobal::m_pRpWorld, m_pLtAmbient);
    RpLightDestroy(m_pLtDirectional);
    RpLightDestroy(m_pLtAmbient);


	if(m_pWorldEntity)
	{
		GetSceneManager()->DeleteEntity(m_pWorldEntity);
		m_pWorldEntity = NULL;
	}

    m_ResoureManager.Destroy();   


    // visual Manager Destroy
    if(m_pVisualManager)
    {
        m_pVisualManager->Destroy();
        NTL_DELETE(m_pVisualManager);        
    }

    m_PropContainer.Destroy();
    

    // Character set Destroy
    if(m_pCharset)
    {
        RtCharsetClose();
        RwRasterDestroy(m_pCharset);        
        m_pCharset = NULL;        
    }

    API_PLTerminate();
	
	if(m_pPLEventHandler)
	{
		m_pPLEventHandler->Destroy();
		NTL_DELETE(m_pPLEventHandler);
	}

	API_CoreTerminate();

	// Close the event System
	RWS::CEventHandler::UnRegisterStreamChunkHandlers();
	RWS::CEventHandler::Close();

    CNtlApplication::Destroy();

    NTL_RETURNVOID();
}

RwBool CModelToolApplication::AttachPlugin()
{
    NTL_FUNCTION(__FUNCTION__);

    if( !RpWorldPluginAttach() )
        NTL_RETURN(FALSE);

    if( !RpCollisionPluginAttach() )
        NTL_RETURN(FALSE);

    if( !RtAnimInitialize() )
        NTL_RETURN(FALSE);

    if( !RpHAnimPluginAttach() )
        NTL_RETURN(FALSE);

    if( !RpSkinPluginAttach() )
        NTL_RETURN(FALSE);

    if ( !RpToonPluginAttach() )
        NTL_RETURN(FALSE);

    if( !RpUserDataPluginAttach() )
        NTL_RETURN(FALSE);

    if( !RpIdPluginAttach() )
        NTL_RETURN(FALSE);

    if( !RpMatFXPluginAttach() )
        NTL_RETURN(FALSE);

    if (!RpUVAnimPluginAttach())
        NTL_RETURN(FALSE);

    if(!RpPTankPluginAttach())
        NTL_RETURN(FALSE);

    if (!RpPrtStdPluginAttach())
        NTL_RETURN(FALSE);

    if (!RpPrtAdvPluginAttach())
        NTL_RETURN(FALSE);

    if (!RpNtlAtomicPluginAttach())
        NTL_RETURN(FALSE);

    if (!NtlMatExtPluginAttach())
        NTL_RETURN(FALSE);

    if( !RpNtlWorldAttach() )
        NTL_RETURN(FALSE);

    if( !RpNtlWorldMaterialPluginAttach() )
        NTL_RETURN(FALSE);

    /* 
    * Attach Normal Maps plug-in...
    */
    if( !RpNormMapPluginAttach() )
    {
        return FALSE;
    }


    NTL_RETURN(TRUE);
}

RwBool CModelToolApplication::Resize(RwUInt32 iWidth, RwUInt32 iHeight, RwBool zBuffer)
{
    NTL_FUNCTION("CDboCharacterApplication::Resize" );

    CNtlApplication::Resize(iWidth, iHeight, zBuffer,FALSE);

    if(m_pCamera != NULL)
    {
        if (m_pCamera->GetCamera())
        {
            if (iWidth == 0 || iHeight == 0)
            {
            }
            else
            {
                RwRect rt;
                rt.x = 0;
                rt.y = 0;
                rt.w = iWidth;
                rt.h = iHeight;
				m_pCamera->SetCameraSize(&rt);                
            }
            NTL_RETURN(TRUE);
        }
        else
        {
            NTL_RETURN(FALSE);
        }
    }

    NTL_RETURN(TRUE);
}

void CModelToolApplication::DisplayInfo()
{
    // Clump 占쏙옙占쏙옙 표占쏙옙
    GetSafeInstance(CClumpPane)->DisplayInfo(m_pCharset);

    RwChar caption[256] = {0,};

    // FPS
    if(m_bFrameFix)
    {
        RsSprintf(caption, RWSTRING("FPS : 30.0"));
    }
    else
    {
        RsSprintf(caption, RWSTRING("FPS : %4.2f"), GetFps());
    }
    RsCharsetPrint(m_pCharset, caption, 0, 0, rsPRINTPOSTOPRIGHT); 

    // 占쏙옙占쏙옙 占쌨모리몌옙 占쏙옙占싼댐옙.    
    DDSCAPS2      ddsCaps2; 
    DWORD         dwTotal; 
    DWORD         dwFree;
    HRESULT       hr; 

    ZeroMemory(&ddsCaps2, sizeof(ddsCaps2));

    ddsCaps2.dwCaps = DDSCAPS_VIDEOMEMORY | DDSCAPS_LOCALVIDMEM; 
    hr = m_lpDD->GetAvailableVidMem(&ddsCaps2, &dwTotal, &dwFree); 
    if (FAILED(hr))
        return;

    float fTotalVideoMem = (float)dwTotal / (1024.0f * 1024.0f);
    float fUseVideoMem = (float)(dwTotal - dwFree) / (1024.0f * 1024.0f);

    // 占시쏙옙占쏙옙 占쌨모리몌옙 占쏙옙占싼댐옙.
    MEMORYSTATUSEX MemStatus;
    MemStatus.dwLength=sizeof(MemStatus);
    GlobalMemoryStatusEx(&MemStatus);

    float fTotalLocalMem = (float)(MemStatus.ullTotalPhys / (1024.0f * 1024.0f));
    float fUseLocalMem = (float)(MemStatus.ullAvailPhys / (1024.0f * 1024.0f));

    RsSprintf(caption, RWSTRING("VIDEO MEM : %.2f/%.0f"), fUseVideoMem, fTotalVideoMem);
    RsCharsetPrint(m_pCharset, caption, 0 , 1, rsPRINTPOSTOPRIGHT);
    RsSprintf(caption, RWSTRING("LOCAL MEM : %.2f/%.0f"), fUseLocalMem, fTotalLocalMem);
    RsCharsetPrint(m_pCharset, caption, 0, 2, rsPRINTPOSTOPRIGHT);

    // 카메라와 현재 모델 위치(0,0,0)과의 거리를 표시한다.
    if(m_pCamera)
    {
        RwFrame* pFrame = RwCameraGetFrame(CNtlPLGlobal::m_RwCamera);
        RwV3d vPosCamera = *RwMatrixGetPos(RwFrameGetMatrix(pFrame));
        RwV3d vDist = vPosCamera - m_vStagePos;
        RwReal fDist = RwV3dLength(&vDist);
        RsSprintf(caption, RWSTRING("Camera Distance : %.2f"), fDist);
        RsCharsetPrint(m_pCharset, caption, 0, 1, rsPRINTPOSBOTTOMLEFT);
    }    
}

RwBool CModelToolApplication::Update(RwReal fTime, RwReal fElapsedTime)
{
    NTL_FUNCTION(__FUNCTION__);

    // Frame 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
    static RwReal fTimeFrameFix = 0.0f;

    if(m_bFrameFix)
    {
        fTimeFrameFix += fElapsedTime;

        if(fTimeFrameFix < (1.0f / FRAME_FIX_FPS))
        {
            return FALSE;
        }
        else
        {
            fElapsedTime += fTimeFrameFix;
            fTimeFrameFix = 0.0f;
        }
    }

	// input process
	API_CoreUpdate(fElapsedTime);

	// World Update
	if(m_pWorldEntity)
	{
		RwReal fHeight = 0.0f;
		RwV3d vPos = m_vStagePos;
		GetSceneManager()->GetWorldHeight(&vPos, fHeight, NULL);
		vPos.y = fHeight;
		m_pWorldEntity->SetPlayerPosition(vPos);

		// the ground is not at 0 in every world: under it the terrain is not drawn
		UpdateStageHeight(fHeight);
	}


	if (RwCameraClear(m_pCamera->GetCamera(), &m_BackgroundColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE))
	{
		if(m_pCamera)
			m_pCamera->Update(fElapsedTime);

		//Ready to Render Scene
		if(RwCameraBeginUpdate(m_pCamera->GetCamera()))
		{
			if(m_pVisualManager)
			{
				m_pVisualManager->Update(fElapsedTime);
				m_pVisualManager->Render();            
			}

			if(m_eAppMode == MT_MODE_OBJECT)
			{
				if(m_pObject)
				{
					m_pObject->Update(fElapsedTime);                

					m_pObject->UpdateFadeSystem();

					// Atomic BB 
					GetSafeInstance(CClumpPane)->Render();

					// Render BBox
					if(m_bViewBBox)
					{
						m_pObject->RenderBBox();
					}

					if(m_bViewWire)
					{
						m_pObject->RenderWireFrame();
					}

					GetSafeInstance(CNaviMeshPane)->Render();
				}            
			}       
			else if(m_eAppMode == MT_MODE_ITEM)
			{
				// Atomic BB 
				GetSafeInstance(CClumpPane)->Render();
			}
			else if(m_eAppMode == MT_MODE_PC || m_eAppMode == MT_MODE_MOB || m_eAppMode == MT_MODE_NPC || m_eAppMode == MT_MODE_VEHICLE)
			{

				if(m_pCharacter)
				{
					// SlowTime Effect占쏙옙 占쏙옙占쌔쇽옙 Time占쏙옙 占쏙옙占쏙옙占싼댐옙.
					RwReal fWeightElapsed = fElapsedTime;

					if(m_pCharacter->GetFlags() & NTL_PLEFLAG_WEIGHT_ELAPSED_TIME)
					{
						fWeightElapsed = m_pCharacter->GetWeightElapsedTime() * fElapsedTime;
					}

					m_pCharacter->Update(fWeightElapsed);
					m_pCharacter->Render();

					// Wireframe 표占쏙옙
					if(m_bViewWire)
					{
						m_pCharacter->RenderWireFrame();
					}

					// Hierarchy 표占쏙옙
					if(m_bViewHierarchy)
					{
						m_pCharacter->RenderHierarchy();            
					}

					// 캐占쏙옙占쏙옙 BBox 표占쏙옙
					if(m_bViewBBox)
					{
						m_pCharacter->RenderAnimBBox();
					}

					// Atomic BB 
					GetSafeInstance(CClumpPane)->Render();

					if(m_eAppMode == MT_MODE_PC)
					{
						// Face Camera 占쏙옙占쏙옙占쏙옙
						m_faceCamera.Render(m_pCamera->GetCamera(), m_v2FaceCameraPos, m_v2FaceCameraSize);
					}                

					m_pCharacter->DisplayInfo(m_pCharset);                
				}
			}

			// Render Complete     
			RwCameraEndUpdate(m_pCamera->GetCamera());
		}  

		// Camera Filter Update    
		m_pCamera->UpdateBlurFilter();
		m_pCamera->UpdateMotionBlur(fElapsedTime);

		if(m_pCamera->MainCameraBeginUpdate(fElapsedTime))
		{
			// 占쏙옙占쏙옙 효占쏙옙占쏙옙 占싫먹댐옙 占쏙옙占쏙옙 占쏙옙占썩에占쏙옙 占쌓몌옙占쏙옙.

			// ȭ�鿡 ���� ǥ��        
			DisplayInfo();

			m_pCamera->MainCameraEndUpdate();
		}

		m_pCamera->CameraShowRaster(GetHWnd(), 0);
	}


    // Face Camera Render
    if(m_eAppMode == MT_MODE_PC)
    {
        if(m_pCharacter && m_pCharacter->GetProperty())
        {
            // Face Camera Update
            m_faceCamera.RenderTexture(m_pCharacter);
        }
    }

    // 占쌍니몌옙占싱쇽옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트
    GetSafeInstance(CAnimPlayPane)->Update();    

    NTL_RETURN(TRUE);
}

LRESULT CModelToolApplication::WndProc(HWND window, UINT message, WPARAM wParam, LPARAM lParam)
{
    switch(message)
    {
    case WM_KEYDOWN:
        if(wParam == VK_SPACE)
        {
            GetSafeInstance(CAnimPlayPane)->ChangeAnimPlay();
            //m_pMovie->Restart();
        }         
        CInputHandler::GetInstance()->KeyDownHandler((unsigned int)wParam,  GET_KEY_REPEAT(lParam));        
        break;
    case WM_KEYUP:
        CInputHandler::GetInstance()->KeyUpHandler((unsigned int)wParam,  GET_KEY_REPEAT(lParam));
        break;
    case WM_LBUTTONDOWN:
        SetCapture(window);
        CInputHandler::GetInstance()->MouseDownHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_LBTN, false ); 
        m_dwPrevLMouseDownTime = timeGetTime();
        break;
    case WM_LBUTTONUP:
        CInputHandler::GetInstance()->MouseUpHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_LBTN, timeGetTime() - m_dwPrevLMouseDownTime);
        ReleaseCapture();
        break;
    case WM_RBUTTONDOWN:
        SetCapture(window);
        CInputHandler::GetInstance()->MouseDownHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_RBTN, false); 
        m_dwPrevRMouseDownTime = timeGetTime();
        break;
    case WM_RBUTTONUP:
        CInputHandler::GetInstance()->MouseUpHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_RBTN, timeGetTime() - m_dwPrevRMouseDownTime);
        ReleaseCapture();
        break;
    case WM_LBUTTONDBLCLK:
        CInputHandler::GetInstance()->MouseDownHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_LBTN, true); 
        break;
    case WM_RBUTTONDBLCLK:
        CInputHandler::GetInstance()->MouseDownHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_RBTN, true); 
        break;
    case WM_MBUTTONDOWN:
        SetCapture(window);
        CInputHandler::GetInstance()->MouseDownHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_MBTN, false);         
        m_dwPrevRMouseDownTime = timeGetTime();
        break;
    case WM_MBUTTONUP:
        CInputHandler::GetInstance()->MouseUpHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam), (char)MOUSE_MBTN, timeGetTime() - m_dwPrevRMouseDownTime);
        ReleaseCapture();
        break;
    case WM_MOUSEWHEEL:
        CInputHandler::GetInstance()->MouseWheelHandler(LOWORD(wParam), HIWORD(wParam), GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam));
        break;
    case WM_MOUSEMOVE:
        CInputHandler::GetInstance()->MouseMoveHandler((unsigned int)wParam, GET_X_LPARAM(lParam), GET_Y_LPARAM(lParam));
        break;   

    default:
        break;
    }

    // Bone Edit占쏙옙 占쏙옙占쏙옙 占싸븝옙
    MSG msg;
    msg.hwnd = window;
    msg.message = message;
    msg.lParam = lParam;
    msg.wParam = wParam;

    GetSafeInstance(CBoneEditPane)->PreTranslateMessage(&msg);

    return TRUE;
}

RwV3d CModelToolApplication::ToStage(const RwV3d& vPos)
{
    // turned the way the models face, from their foot
    RwMatrix matRotate;
    RwMatrixRotate(&matRotate, &CNtlPLGlobal::m_vYAxisV3, m_fStageAngle, rwCOMBINEREPLACE);

    RwV3d vStage;
    RwV3dTransformVector(&vStage, &vPos, &matRotate);
    vStage.x += m_vStagePos.x;
    vStage.y += m_vStagePos.y;
    vStage.z += m_vStagePos.z;
    return vStage;
}

void CModelToolApplication::SetToonInk(RwReal fThickness, RwRGBA color)
{
    m_fInkThickness = fThickness;
    m_clrInk = color;
    m_bInkChanged = TRUE;

    // the clumps opened in the clump pane share one ink, every character has its own
    CMTClump::SetToonThickness(fThickness);
    CMTClump::SetToonInkColor(color);

    if(m_pCharacter)
    {
        m_pCharacter->SetInkThickness(fThickness);
        m_pCharacter->SetInkColor(color.red, color.green, color.blue);
    }
}

RwMatrix CModelToolApplication::GetStageMatrix(const RwV3d& vOffset)
{
    RwMatrix mat;
    RwMatrixRotate(&mat, &CNtlPLGlobal::m_vYAxisV3, m_fStageAngle, rwCOMBINEREPLACE);

    RwV3d vPos = ToStage(vOffset);
    RwMatrixTranslate(&mat, &vPos, rwCOMBINEPOSTCONCAT);
    return mat;
}

void CModelToolApplication::UpdateStageHeight(RwReal fHeight)
{
    // the fields come in over the first frames: the height settles then
    if(fabs(fHeight - m_vStagePos.y) < 0.01f)
        return;

    const RwReal fDelta = fHeight - m_vStagePos.y;
    m_vStagePos.y = fHeight;

    // the models on screen go up or down with the ground
    if(m_pCharacter)
    {
        RwV3d vPos = m_pCharacter->GetPosition();
        vPos.y += fDelta;
        m_pCharacter->SetPosition(&vPos);
    }

    if(m_pObject)
    {
        RwV3d vPos = m_pObject->GetPosition();
        vPos.y += fDelta;
        m_pObject->SetPosition(&vPos);
    }

    if(m_pItem && m_eAppMode == MT_MODE_ITEM)
    {
        RwMatrix mat = GetStageMatrix(m_pItem->GetSubWeaponOffset());
        m_pItem->SetMatrix(mat);
    }

    if(m_pCamera)
        m_pCamera->SetStage(m_vStagePos, m_fStageAngle);
}

RwBool CModelToolApplication::CreateWorld()
{
	// set texture folder path
	_getcwd(dGET_WORLD_PARAM()->CurWorkingFolderName, 256);
	strcpy(dGET_WORLD_PARAM()->CurDefaultTexPath, dGET_WORLD_PARAM()->CurWorkingFolderName);
	strcat(dGET_WORLD_PARAM()->CurDefaultTexPath, "\\texture\\ntlwe\\");

	// set mesh folder path	
	strcpy(dGET_WORLD_PARAM()->WorldProjectFolderName, dGET_WORLD_PARAM()->CurWorkingFolderName);
	strcat(dGET_WORLD_PARAM()->WorldProjectFolderName, "\\world\\dbo_select_character\\");
	_chdir(dGET_WORLD_PARAM()->WorldProjectFolderName);


	// create a global world param
	if(FILE* pFile = fopen("#######.gwp", "rb"))
	{
		LoadFileWorldState(dGET_WORLD_PARAM(), pFile);
		fclose(pFile);

		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION))
		{
		}
		else
		{
			char acTemp[256];
			sprintf_s(acTemp, 256, "unsupported version : world(%s), tool(%s)", dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION);
			::AfxMessageBox(acTemp, MB_OK);
		}
	}

	_chdir(dGET_WORLD_PARAM()->CurWorkingFolderName);

	m_pWorldEntity = static_cast<CNtlPLWorldEntity*>(GetSceneManager()->CreateEntity(PLENTITY_WORLD, "NtlWorld"));	
	if(!m_pWorldEntity)
		return FALSE;

    RwV3d vWorldPos = m_vStagePos;
	m_pWorldEntity->CreateWorld(vWorldPos);
	
	//m_pWorld = m_pWorldEntity->GetWorld();	
	GetSceneManager()->GetFog()->Switch();

	return TRUE;	
}

void CModelToolApplication::SetEditChar(CMTCharacter* pCharacter)
{
    if(m_pCharacter && m_pCharacter != pCharacter)
    {
        m_pCharacter->SetVisible(FALSE);
    }

    if(pCharacter)
    {
        pCharacter->SetVisible(TRUE);
        if(m_pObject)
        {
            m_pObject->SetVisible(FALSE);
        }

        if(m_pItem)
        {
            m_pItem->SetVisible(FALSE);
        }
    }

    m_pCharacter = pCharacter;

    // where the client shows the avatar, facing the camera the same way
    if(pCharacter)
    {
        pCharacter->SetPosition(&m_vStagePos);
        pCharacter->SetAngleY(m_fStageAngle);

        if(m_bInkChanged)
        {
            pCharacter->SetInkThickness(m_fInkThickness);
            pCharacter->SetInkColor(m_clrInk.red, m_clrInk.green, m_clrInk.blue);
        }
    }

    switch(m_eAppMode)
    {
    case MT_MODE_CLUMP:
        if(pCharacter)
        {
            GetSafeInstance(CMaterialPane)->SetClump(pCharacter->GetClumpInfo());
        }
        else
        {
            GetSafeInstance(CMaterialPane)->SetClump(NULL);
        }

        GetSafeInstance(CTreePCPane)->SetModel(NULL);        
        GetSafeInstance(CTreeMobPane)->SetModel(NULL);
        GetSafeInstance(CTreeNPCPane)->SetModel(NULL);
        GetSafeInstance(CAnimSetPane)->SetModel(NULL);
        GetSafeInstance(CBoneEditPane)->SetModel(NULL);
        GetSafeInstance(CBBoxPane)->SetModel(NULL);
        GetSafeInstance(CAnimPlayPane)->SetAnimData(NULL, NULL);
        GetSafeInstance(CPropertyPane)->SetEvent(NULL, NULL);
        GetSafeInstance(CTreeObjectPane)->SetObject(NULL);
        GetSafeInstance(CTreeItemPane)->SetItem(NULL);
        GetSafeInstance(CLinkEffectPane)->SetCharacter(NULL);
        GetSafeInstance(CItemViewPane)->SetCharacter(NULL);
        GetSafeInstance(CNaviMeshPane)->SetObject(NULL);
        break;
    case MT_MODE_VEHICLE:
        GetSafeInstance(CVehicleViewPane)->SetVehicle(pCharacter);
    case MT_MODE_PC:
    case MT_MODE_MOB:
    case MT_MODE_NPC:    
        if(pCharacter)
        {
            GetSafeInstance(CClumpPane)->SetClump(pCharacter->GetClumpInfo());
            GetSafeInstance(CMaterialPane)->SetClump(pCharacter->GetClumpInfo());            
        }
        else
        {
            GetSafeInstance(CClumpPane)->SetClump(NULL);
            GetSafeInstance(CMaterialPane)->SetClump(NULL);            
        }
        GetSafeInstance(CAnimSetPane)->SetModel(pCharacter);
        GetSafeInstance(CBoneEditPane)->SetModel(pCharacter);
        GetSafeInstance(CBBoxPane)->SetModel(pCharacter);    
        GetSafeInstance(CPropertyPane)->SetEvent(NULL);
        GetSafeInstance(CPropertyPane)->SetCharacter(pCharacter);
        GetSafeInstance(CTreeObjectPane)->SetObject(NULL);
        GetSafeInstance(CTreeItemPane)->SetItem(NULL);
        GetSafeInstance(CLinkEffectPane)->SetCharacter(pCharacter);
        GetSafeInstance(CItemViewPane)->SetCharacter(pCharacter);
        GetSafeInstance(CNaviMeshPane)->SetObject(NULL);
        break;    
    }

    // Camera Distance
    if(pCharacter)
    {
        UpdateCameraDistance(pCharacter->GetClumpInfo());


        // Face Camera Update
        if(pCharacter->GetProperty())
        {
            UpdateFaceCamera(pCharacter->GetProperty()->GetFaceCameraPos(),
                pCharacter->GetProperty()->GetFaceCameraLookAt());
        }
    }
}

void CModelToolApplication::SetEditObject(CMTObject* pObject)
{

    if(m_pObject && m_pObject != pObject)
    {
        m_pObject->SetVisible(FALSE);
    }

    if(pObject)
    {
        pObject->SetVisible(TRUE);

        if(m_pCharacter)
        {
            m_pCharacter->SetVisible(FALSE);
        }

        if(m_pItem)
        {
            m_pItem->SetVisible(FALSE);
        }
    }

    m_pObject = pObject;

    if(pObject)
    {
        pObject->SetPosition(&m_vStagePos);
        pObject->SetRotate(0.0f, m_fStageAngle, 0.0f);
    }

    switch(m_eAppMode)
    {
    case MT_MODE_OBJECT:
        if(pObject)
        {
            GetSafeInstance(CClumpPane)->SetClump(pObject->GetClumpInfo());
            GetSafeInstance(CMaterialPane)->SetClump(pObject->GetClumpInfo());            
        }
        else
        {
            GetSafeInstance(CClumpPane)->SetClump(NULL);
            GetSafeInstance(CMaterialPane)->SetClump(NULL);
        }

        GetSafeInstance(CTreePCPane)->SetModel(NULL);        
        GetSafeInstance(CTreeMobPane)->SetModel(NULL);
        GetSafeInstance(CTreeItemPane)->SetItem(NULL);
        GetSafeInstance(CAnimSetPane)->SetModel(pObject);
        GetSafeInstance(CBoneEditPane)->SetModel(NULL);
        GetSafeInstance(CBBoxPane)->SetModel(NULL);
        GetSafeInstance(CAnimPlayPane)->SetAnimData(NULL, NULL);
        GetSafeInstance(CPropertyPane)->SetEvent(NULL);
		GetSafeInstance(CPropertyPane)->SetObject(pObject);
        GetSafeInstance(CLinkEffectPane)->SetObject(pObject);
        GetSafeInstance(CItemViewPane)->SetCharacter(NULL);
        GetSafeInstance(CNaviMeshPane)->SetObject(pObject);

        break;
    }

    // Camera Distance
    if(pObject)
    {
        UpdateCameraDistance(pObject->GetClumpInfo());
    }
}

void CModelToolApplication::SetEditItem(CMTItem* pItem)
{
    if(m_pItem && m_pItem != pItem)
    {
        m_pItem->SetVisible(FALSE);      
    }

    m_pItem = pItem;

    switch(m_eAppMode)
    {
    case MT_MODE_ITEM:
        if(pItem)
        {
            // an item shown alone stands at its attach offset from the stage
            RwMatrix mat = GetStageMatrix(pItem->GetSubWeaponOffset());
            pItem->SetMatrix(mat);

            GetSafeInstance(CClumpPane)->SetClump(pItem->GetClumpInfo());
            GetSafeInstance(CMaterialPane)->SetClump(pItem->GetClumpInfo());
        }
        else
        {
            GetSafeInstance(CClumpPane)->SetClump(NULL);
            GetSafeInstance(CMaterialPane)->SetClump(NULL);
        }

        GetSafeInstance(CTreePCPane)->SetModel(NULL);        
        GetSafeInstance(CTreeMobPane)->SetModel(NULL);
        GetSafeInstance(CTreeObjectPane)->SetObject(NULL);
        GetSafeInstance(CAnimSetPane)->SetModel(pItem);
        GetSafeInstance(CBoneEditPane)->SetModel(NULL);
        GetSafeInstance(CBBoxPane)->SetModel(NULL);
        GetSafeInstance(CAnimPlayPane)->SetAnimData(NULL, NULL);
        GetSafeInstance(CPropertyPane)->SetEvent(NULL);
        GetSafeInstance(CPropertyPane)->SetItem(pItem);
        GetSafeInstance(CLinkEffectPane)->SetItem(pItem);
        GetSafeInstance(CItemViewPane)->SetCharacter(NULL);
        GetSafeInstance(CNaviMeshPane)->SetObject(NULL);
        break;
    }

    if(pItem)
    {
        if(m_pCharacter)
        {
            m_pCharacter->SetVisible(FALSE);
            m_pCharacter = NULL;
        }

        if(m_pObject)
        {
            m_pObject->SetVisible(FALSE);
            m_pObject = NULL;
        }

        pItem->SetVisible(TRUE);        
    }


    // Camera Distance
    if(pItem)
    {
        UpdateCameraDistance(pItem->GetClumpInfo());
    }    
}

void CModelToolApplication::SetDataChanged()
{
    switch(m_eAppMode)
    {
    case MT_MODE_PC:
        if(!m_pCharacter)
            return;
        GetSafeInstance(CTreePCPane)->OnDataChanged();        
        break;
	case MT_MODE_NPC:
		if(!m_pCharacter)
			return;
		GetSafeInstance(CTreeNPCPane)->OnDataChanged();
		break;
    case MT_MODE_MOB:
        if(!m_pCharacter)
            return;
        GetSafeInstance(CTreeMobPane)->OnDataChanged();
        break;
    case MT_MODE_ITEM:
        if(!m_pItem)
            return;
        GetSafeInstance(CTreeItemPane)->OnDataChanged();
        break;
    case MT_MODE_OBJECT:
        if(!m_pObject)
            return;
        GetSafeInstance(CTreeObjectPane)->OnDataChanged();
        break;
    case MT_MODE_VEHICLE:
        if(!m_pCharacter) return;
        GetSafeInstance(CTreeVehiclePane)->OnDataChanged();
        break;
    }
}

int CModelToolApplication::MouseMoveHandler(uintptr_t uiMouseData)
{
    SMouseData *pData = (SMouseData *)uiMouseData;
    if(pData->uiFlags & MK_RBUTTON)
    {
        if(m_eAppMode == MT_MODE_PC || m_eAppMode == MT_MODE_NPC || m_eAppMode == MT_MODE_MOB || m_eAppMode == MT_MODE_VEHICLE)
        {
			if(!m_pCharacter)
				return TRUE;

            RwReal fOffset = 5.0f;
            if(pData->iPosX > m_vOldMousePos.x) 
            {
                RwReal fAngleY = m_pCharacter->GetAngleY();
                fAngleY += fOffset;
                m_pCharacter->SetAngleY(fAngleY);
            }
            else if(pData->iPosX < m_vOldMousePos.x)
            {
                RwReal fAngleY = m_pCharacter->GetAngleY();
                fAngleY -= fOffset;
                m_pCharacter->SetAngleY(fAngleY);

            }

            m_vOldMousePos.x = (RwReal)pData->iPosX;
            m_vOldMousePos.y = (RwReal)pData->iPosY;
        }
		else if(m_eAppMode == MT_MODE_OBJECT)
		{
			if(!m_pObject)
				return TRUE;

			RwV3d vRot = *m_pObject->GetRotate();
			if(pData->iPosX > m_vOldMousePos.x)
			{
				vRot.y += 8.0f;
				m_pObject->SetRotate(vRot.x, vRot.y, vRot.z);
			}
			else if(pData->iPosX < m_vOldMousePos.x)
			{
				vRot.y -= 8.0f;
				m_pObject->SetRotate(vRot.x, vRot.y, vRot.z);
			}
			m_vOldMousePos.x = (RwReal)pData->iPosX;
			m_vOldMousePos.y = (RwReal)pData->iPosY;
		}
    }
    return TRUE;
}

int CModelToolApplication::MouseDownHandler(uintptr_t uiMouseData) 
{
	return TRUE;
}	

int CModelToolApplication::MouseUpHandler(uintptr_t uiMouseData) 
{
	return TRUE;
}

static RpAtomic *SilhouetteOnAtomicCallBack(RpAtomic *atomic, void *data __RWUNUSED__)
{
    RpToonGeo* toonGeo = RpToonGeometryGetToonGeo(RpAtomicGetGeometry(atomic));
    if(toonGeo)
    {
        RpToonAtomicEnable(atomic);
    }

    return atomic;
}

static RpAtomic *SilhouetteAtomicSetRenderCallBack(RpAtomic *atomic, void *data)
{
    RpAtomicCallBackRender renderCallback = (RpAtomicCallBackRender)data;

    RpAtomicSetRenderCallBack(atomic, renderCallback);

    return atomic;
}

static RpClump *SilhouetteOnClumpCallBack(RpClump *clump, void *data __RWUNUSED__)
{
    RpClumpForAllAtomics(clump, SilhouetteOnAtomicCallBack, NULL);

    return clump;
}

static RpClump *SilhouetteClumpSetRenderCallBack(RpClump *clump, void *data)
{
    RpClumpForAllAtomics(clump, SilhouetteAtomicSetRenderCallBack, data);

    return clump;
}

void CModelToolApplication::SetToonView(RwBool bView)
{
    if(m_bViewToon == bView || !CNtlPLGlobal::m_pRpWorld)
        return;

    m_bViewToon = bView;

    switch(m_eAppMode)
    {
    case MT_MODE_PC:                
    case MT_MODE_MOB:
    case MT_MODE_NPC:
    case MT_MODE_VEHICLE:
        if(m_pCharacter)
        {
            m_pCharacter->GetClumpInfo()->SetViewEdge(bView);
        }
        break;
    case MT_MODE_OBJECT:
        break;
    case MT_MODE_CLUMP:
        break;
    }
}

void CModelToolApplication::SetTexturePath() 
{
    ZeroMemory(m_strTexturePath, sizeof(m_strTexturePath));

    strcat_s(m_strTexturePath, ".\\Texture\\Character\\;");
    strcat_s(m_strTexturePath, ".\\Texture\\Object\\;");
    strcat_s(m_strTexturePath, ".\\Texture\\Item\\;");
    strcat_s(m_strTexturePath, ".\\tool\\ToolShareData\\NaviTexture\\;");

}

char* CModelToolApplication::GetTexturePath() 
{
    ::SetCurrentDirectoryA(m_chCurrentPath);

    return m_strTexturePath;
}

void CModelToolApplication::UpdateCameraDistance(CMTClump* pMTClump)
{
    if(!pMTClump || !m_pCamera)
        return;

    RwReal fDistance = __max(pMTClump->GetMaxWidthHeight() * 2.0f, 2.5f);
    m_pCamera->SetDistance(fDistance);    
}

void CModelToolApplication::UpdateFaceCamera(const RwV3d& vPos, const RwV3d& vLookAt)
{
    m_faceCamera.SetCameraPosition(&vPos, &vLookAt);

}

// File loader callback.
//GFile* GFxLoader_FileOpenCallback(const char* ppathOrUrl)
//{
//    return new GSysFile(ppathOrUrl);
//}




void CModelToolApplication::SetItemGrade( ENtlPLItemGrade eGrade ) 
{
    if(m_eAppMode == MT_MODE_ITEM)
    {
        if(m_pItem)
        {
            m_pItem->SetUpgradeEffect(eGrade);
        }
    }
    else if(m_eAppMode == MT_MODE_PC)
    {
        if(m_pCharacter)
        {
            m_pCharacter->SetItemGradeEffect(eGrade);
        }
    }
}
void CModelToolApplication::SetEnableGlowFilter( RwBool bEnable ) 
{
    if(!m_pCamera)
        return;

    if(bEnable)
    {   
        m_pCamera->SetPostEffectFilters(POST_EFFECT_FILTER_HDR);
    }
    else
    {
        m_pCamera->SetPostEffectFilters(POST_EFFECT_FILTER_NONE);
        
    }
}

RwBool CModelToolApplication::GetEnableGlowFilter() 
{
    if(!m_pCamera)
        return FALSE;

    RwInt8 byCameraFilter = m_pCamera->GetPostEffectFilters();
    if(byCameraFilter == POST_EFFECT_FILTER_HDR)
    {
        return TRUE;
    }
    else
    {
        return FALSE;
    }
}

void CModelToolApplication::SetEnableBlurFilter( RwBool bEnable ) 
{
    if(!m_pCamera)
        return;

    m_pCamera->SetEnableBlur(bEnable);
}

RwBool CModelToolApplication::GetEnableBlurFilter() 
{
    if(!m_pCamera)
        return FALSE;

    return m_pCamera->GetEnableBlur();   
}

void CModelToolApplication::SetEnableFrameFix( RwBool bEnable ) 
{
    m_bFrameFix = bEnable;
}

RwBool CModelToolApplication::GetEnableFrameFix() 
{
    return m_bFrameFix;
}

void CModelToolApplication::SetWorldView( RwBool bView ) 
{
	m_bViewWorld = bView;

	// 占쏙옙占쏙옙占쏙옙 占쏙옙카占싱몌옙 占쏙옙占쏙옙 占쏙옙占쌔댐옙.
	CNtlPLGlobal::m_bWorldTerrainVisible = bView;
	CNtlPLGlobal::m_bWorldSkyVisible = bView;
}

