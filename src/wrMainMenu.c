#include <dolphin.h>
#include <wr/image.h>
#include <wr/sprite.h>
#include <wr/waveBG.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMemCard.h>
#include <wr/wrjetskidraw.h>
#include <wr/MTHPMain.h>

// The front-end menus: the main menu, character select and customize, the multiplayer menus, course select, the
// audio settings, the records, the options, the memory card, rumble and password screens.

void PasswordEntryInit(void);
void PasswordEntryDraw(void);

extern OSHeapHandle MainHeap;

extern s32 NextMenu;
extern Sprite* CurrentMenuSpritePtr;
extern s16 RestoreJsrgeousPalettesOnMemCardExitMaybe;
extern s32 BackMenu;

void fn_8009C78C(void) {
}

void SetNextMenu(s32 menu, s32 unused) {
    NextMenu = menu;
}

void ExitMainMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void ExitCharacterSelectMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    StopTHPVideoAndFree();
    FreeCharacterSelectRiderDataMaybe();
    OSCheckHeap(MainHeap);
}

void ExitCharacterCustomizeMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    FreeCharacterSelectRiderDataMaybe();
    OSCheckHeap(MainHeap);
}

void ExitMultiplayerPlayerCountMenuMaybe(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void fn_800B2898(void) {
}

void ExitOptionsMenu(void) {
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void UnusedOptionsDrawMaybe(void) {
    WaveBGDraw();
    Setup2DRenderState();
    CurrentMenuSpritePtr->descriptor = CurrentMenuSpritePtr->texNumDescriptors - 3;
    DrawSpriteUntinted(CurrentMenuSpritePtr, 20.0f, 50.0f);
}

void GoToMemoryCardMenu(void) {
    MemCardInit();
    LoadJsrtplusVariant0AllCharacters();
    BackMenu = 0;
    RestoreJsrgeousPalettesOnMemCardExitMaybe = 0;
}

void ExitMemoryCardMenu(void) {
    MemCardEnd();
    FreeJsrtplusAllCharacters(RestoreJsrgeousPalettesOnMemCardExitMaybe);
}

void MemoryCardDraw(void) {
    WaveBGDraw();
    MemCardDraw();
}

void ExitRumbleFeatureMenu(void) {
    SaveConfirmPopupFree();
    if (CurrentMenuSpritePtr != NULL) {
        FreeSprite(&CurrentMenuSpritePtr, -1);
    }
    OSCheckHeap(MainHeap);
}

void GoToPasswordMenu(void) {
    PasswordEntryInit();
    BackMenu = 0;
}

void PasswordDraw(void) {
    WaveBGDraw();
    PasswordEntryDraw();
}
