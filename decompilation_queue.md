# Decompilation queue

The nonmatching functions of every version of the game, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`version`: the build that the function is compared with; in `GWRE01` the queue takes the units marked NonMatching or Equivalent, in the other versions every unit that the version doesn't link from source yet (see `docs/versions.md`).
A function queued in several versions is one source: a pick takes all of its rows.
`function` `(unit)`: every function of the unit matches in that version but the unit isn't linked (kind `data`: check its data and section sizes, then link it), or its source doesn't compile there (kind `nocompile`).
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked); `missing` is a function of the original that our object doesn't have.
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

416 rows: 416 open, 0 improved, 0 stuck, 0 data-blocked (GWRE01 0, GWRJ01 90, WR0925KUS 247, GWRP01 79).

| version | unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR0925KUS | MSL_C.PPCEABI.bare.H/printf | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | dolphin/dsp/dsp | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | dolphin/dsp/dsp_task | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | dolphin/dvd/dvdlow | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | dolphin/gx/GXPixel | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | dolphin/mtx/mtx44 | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | dolphin/os/OSInterrupt | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/creverb | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/hw_dolphin | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/hw_volconv | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/s_data | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/seq | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/snd3d | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/snd_init | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/snd_midictrl | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/synth | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | musyx/synthmacros | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | ptclObj | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | quickView | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrBreakable | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrCredits | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrGhost | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrLoader | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| GWRJ01 | wrMain | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrMusic | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrParticle | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrRace | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrReward | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrRiderCpu | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrRiderReward | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrSetCourse | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| WR0925KUS | wrWater | (unit) | 0 | data |  |  | 0x0 | 0 |  | open |  | new in the queue | every function matches: check its data and section sizes, then link it (docs/versions.md) |
| GWRP01 | dolphin/card/CARDBios | gap_03_8011C784_text | 0 | missing |  |  | 0x4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D3224 | 0 | missing |  |  | 0x4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D84C4 | 0 | missing |  |  | 0x4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D84C8 | 0 | missing |  |  | 0x4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D84CC | 0 | missing |  |  | 0x4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D84DC | 0 | missing |  |  | 0x4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D84E0 | 0 | missing |  |  | 0x4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/vec | PSVECSquareMag | 6 | struct | 1 |  | 0x18 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | ExitRumbleFeatureMenu | 1 | struct | 1 |  | 0x40 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSAlarm | OSSetAlarm | 1 | struct | 1 |  | 0x68 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrResult | ResultStateEnd | 1 | struct | 1 |  | 0x68 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXISetExiCallback | 1 | struct | 1 |  | 0x7C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDUnlockedHandler | 1 | struct | 1 |  | 0x80 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/dvdfs | DVDSeekAsyncPrio | 1 | struct | 1 |  | 0x98 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrTutorial | FreeTutorial | 1 | struct | 1 |  | 0x98 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | getCardData | 1 | struct | 1 |  | 0xA0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | getCardData | 1 | struct | 1 |  | 0xA0 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | setCardData | 1 | struct | 1 |  | 0xA0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | setCardData | 1 | struct | 1 |  | 0xA0 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRace | DefaultStateEnd | 1 | struct | 1 |  | 0xA8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | CopyFromSRAMToARAM | 1 | struct | 1 |  | 0xAC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | GoToRumbleFeatureMenu | 1 | struct | 1 |  | 0xAC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | PADSetSamplingRate | 1 | struct | 1 |  | 0xB0 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | InitMenuJetSki | 1 | struct | 1 |  | 0xBC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | ClearCardSaveFileBuffers | 1 | struct | 1 |  | 0xC0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | ClearCardSaveFileBuffers | 1 | struct | 1 |  | 0xC0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrReset | QuitRaceToMenu | 1 | struct | 1 |  | 0xC4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | ExitAudioSettingsMenu | 1 | struct | 1 |  | 0xD0 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | CourseSelectUpdate | 1 | struct | 1 |  | 0xDC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | CourseSelectUpdate | 1 | struct | 1 |  | 0xDC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIDma | 1 | struct | 1 |  | 0xEC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | MTHPMain | LoadTPHMovie | 1 | struct | 1 |  | 0xF0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrCamera | BuildCameraViewAndProjMtx | 1 | struct | 1 |  | 0xF0 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | SetExiInterruptMask | 1 | struct | 1 |  | 0xF4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSAlarm | OSCancelAlarm | 1 | struct | 1 |  | 0x11C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrResult | SaveGhostScreenUpdate | 1 | struct | 1 |  | 0x138 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | GoToAudioSettingsMenu | 1 | struct | 1 |  | 0x14C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrResult | ResultStateDraw | 1 | struct | 1 |  | 0x18C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrPause | DrawPauseMenu | 1 | struct | 1 |  | 0x198 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrResult | StuntResultsScreenInit | 1 | struct | 1 |  | 0x19C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | InitCourseMenu | 1 | struct | 1 |  | 0x1A4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSReset | OSResetSystem | 1 | struct | 1 |  | 0x1BC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | GoToCourseSelectMenu | 1 | struct | 1 |  | 0x1E0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSUartExi | WriteUARTN | 27 | struct | 1 |  | 0x200 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrTutorial | DrawTutorialMenu | 1 | struct | 1 |  | 0x248 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIImm | 1 | struct | 1 |  | 0x25C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrWeather | UpdateSunVisibility | 1 | struct | 1 |  | 0x26C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | InitCardSaveFile | 1 | struct | 1 |  | 0x2E4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | InitCardSaveFile | 1 | struct | 1 |  | 0x2E4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrStatus | DrawStuntModeRaceHUD | 1 | struct | 1 |  | 0x300 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrStatus | DrawRaceHUD | 1 | struct | 1 |  | 0x334 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrTutorial | InitTutorial | 1 | struct | 1 |  | 0x350 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | waveBG | WaveBGUpdateProgressiveScanPrompt | 1 | struct | 1 |  | 0x360 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrFreeRoam | DrawFreeRoamCompass | 1 | struct | 1 |  | 0x39C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrStatus | DrawStartLights | 1 | struct | 1 |  | 0x3B4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrResult | DrawRaceResultsScreen | 1 | struct | 1 |  | 0x3D0 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | CreateNewSaveInSlot | 1 | struct | 1 |  | 0x420 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | CreateNewSaveInSlot | 1 | struct | 1 |  | 0x420 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteUntintedCenteredX | 1 | struct | 1 |  | 0x430 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/vi/vi | VIInit | 1 | struct | 1 |  | 0x438 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteTintedCenteredX | 1 | struct | 1 |  | 0x43C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteScaledCenteredX | 1 | struct | 1 |  | 0x454 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrTutorial | UpdateRaceTutorial | 1 | struct | 1 |  | 0x45C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrRainDroplets | DrawRainDropletDistortion | 1 | struct | 1 |  | 0x474 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteResized | 1 | struct | 1 |  | 0x48C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteResizedCentered | 1 | struct | 1 |  | 0x4FC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteTinted | 1 | struct | 1 |  | 0x4FC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | CourseSelectFreeRoamUpdate | 1 | struct | 1 |  | 0x514 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | CourseSelectStuntModeUpdate | 1 | struct | 1 |  | 0x514 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | CourseSelectChampionshipUpdate | 1 | struct | 1 |  | 0x528 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteWithBlendMode | 1 | struct | 1 |  | 0x53C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteScaledCentered | 1 | struct | 1 |  | 0x558 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteScaledCenteredTinted | 1 | struct | 1 |  | 0x564 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteUntinted | 1 | struct | 1 |  | 0x564 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | dataToStr | 1 | struct | 1 |  | 0x5D8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | dataToStr | 1 | struct | 1 |  | 0x5D8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrFreeRoam | DrawFreeRoamMap | 1 | struct | 1 |  | 0x644 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | image | DrawSpriteDuotone | 1 | struct | 1 |  | 0x654 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | strToData | 1 | struct | 1 |  | 0x6E4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | strToData | 1 | struct | 1 |  | 0x6E4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrGroundTracks | DrawJetSkiGroundTracks | 1 | struct | 1 |  | 0x750 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrViewport | InitWindowViewportsAndScissors | 1 | struct | 1 |  | 0x774 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 1 | struct | 1 |  | 0xA0C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | waveBG | WaveBGDrawVariantB | 1 | struct | 1 |  | 0xD60 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | MemCardUpdate | 1 | struct | 1 |  | 0x1060 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | waveBG | WaveBGDrawVariantA | 1 | struct | 1 |  | 0x1244 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | musyx/chorus_fx | gap_03_80143948_text | 0 | missing |  |  | 0x8 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIGetState | 4 | struct | 2 |  | 0x18 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | LoadPlayer1JsrtplusVariants | 2 | struct | 2 |  | 0x78 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIDetach | 2 | struct | 2 |  | 0xBC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | FreeCharacterSelectRiderDataMaybe | 2 | struct | 2 |  | 0xBC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/dvdfs | DVDReadAsyncPrio | 2 | struct | 2 |  | 0xC0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | MTXLightPerspective | 2 | struct | 2 |  | 0xCC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | FreeJsrtplusAllCharacters | 2 | struct | 2 |  | 0xEC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/dvdfs | DVDReadPrio | 2 | struct | 2 |  | 0x118 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXISelect | 2 | struct | 2 |  | 0x12C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/dvdfs | entryToPath | 2 | struct | 2 |  | 0x160 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrViewport | SetupWindowViewportAndCamera | 2 | struct | 2 |  | 0x184 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | C_MTXLookAt | 2 | struct | 2 |  | 0x18C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | InitCourseMenu | 2 | struct | 2 |  | 0x1A4 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | MemCardInit | 2 | struct | 2 |  | 0x1C0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrTutorial | Setup2DUIRendering | 2 | struct | 2 |  | 0x1C8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | AudioSettingsDraw | 2 | struct | 2 |  | 0x1E4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawFreeRoamCourseSelect | 2 | struct | 2 |  | 0x210 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrOpening | OpeningStateDraw | 2 | struct | 2 |  | 0x258 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawMultiplayerStuntModeCourseSelect | 2 | struct | 2 |  | 0x2A4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | MainMenuGameModeSelectUpdate | 2 | struct | 2 |  | 0x380 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawCourseIcons | 2 | struct | 2 |  | 0x398 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrStatus | DrawMultiplayerHUDs | 2 | struct | 2 |  | 0x3F4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | RumbleFeatureDraw | 2 | struct | 2 |  | 0x40C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | CourseSelectMultiplayerUpdate | 2 | struct | 2 |  | 0x58C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrWeather | DrawSunLensFlare | 2 | struct | 2 |  | 0x5A8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrhudmap | DrawMiniMap | 2 | struct | 2 |  | 0x6BC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | waveBG | WaveBGUpdateTitleScreen | 2 | struct | 2 |  | 0x754 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | encryptData | 2 | struct | 2 |  | 0x844 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | encryptData | 2 | struct | 2 |  | 0x844 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | MemCardUpdate | 2 | struct | 2 |  | 0x1060 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D84B8 | 0 | missing |  |  | 0xC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | fn_800D84D0 | 0 | missing |  |  | 0xC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/vec | PSVECNormalize | 3 | struct | 3 |  | 0x44 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | MTXRotRad | 3 | struct | 3 |  | 0x70 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawExhibitionCourseSelectWeatherFadeIn | 3 | struct | 3 |  | 0x114 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawFreeRoamCourseSelectWeatherFadeIn | 3 | struct | 3 |  | 0x12C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrAnimal | InitAndLoadAnimals | 3 | struct | 3 |  | 0x138 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawStuntModeCourseSelectWeatherFadeIn | 3 | struct | 3 |  | 0x150 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | SaveConfirmPopupDraw | 3 | struct | 3 |  | 0x1B0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | waveDraw | ClearEFBRightStripToBlack_OCH | 3 | struct | 3 |  | 0x1F8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSAlarm | InsertAlarm | 3 | struct | 3 |  | 0x250 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawStuntModeCourseSelect | 3 | struct | 3 |  | 0x288 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | MainMenuApplySubmenuSelection | 3 | struct | 3 |  | 0x2B4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | RecordsMenuDraw | 3 | struct | 3 |  | 0x348 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | InitWaterRadialGradientTex | 3 | struct | 3 |  | 0x440 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | DrawDiscErrorScreen | 3 | struct | 3 |  | 0x440 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawChampionshipCourseIcons | 3 | struct | 3 |  | 0x480 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | UpdateMenuJetSki | 3 | struct | 3 |  | 0x574 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | UpdateWaterRadialGradientTexIncremental | 3 | struct | 3 |  | 0x5B8 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawWeatherSelectorFadeIn | 3 | struct | 3 |  | 0x61C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawWeatherSelectorFadeOut | 3 | struct | 3 |  | 0x648 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | CourseSelectTimeAttackUpdate | 3 | struct | 3 |  | 0x7FC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | MultiplayerCharacterSelectUpdate | 3 | struct | 3 |  | 0x9B0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/dvd | fn_80113B34 | 0 | missing |  |  | 0x10 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/gx/GXTransform | GXClearGPMetric | 0 | missing |  |  | 0x10 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | CopyARAMToSRAM | 4 | struct | 4 |  | 0xBC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | PSMTXInverse | 4 | struct | 4 |  | 0xF8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawExhibitionCourseSelectWeatherFadeOut | 4 | struct | 4 |  | 0x138 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | InitDiscErrorMsgTextures | 4 | struct | 4 |  | 0x14C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawFreeRoamCourseSelectWeatherFadeOut | 4 | struct | 4 |  | 0x150 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrAnimal | AllocateAnimalMatrixMemory | 4 | struct | 4 |  | 0x160 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | InitWaterHeightmapTextures | 4 | struct | 4 |  | 0x170 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawStuntModeCourseSelectWeatherFadeOut | 4 | struct | 4 |  | 0x174 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | MainMenuGameModeListDraw | 4 | struct | 4 |  | 0x23C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | RecordsDrawCourseList | 4 | struct | 4 |  | 0x290 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | RumbleFeatureUpdate | 4 | struct | 4 |  | 0x2D8 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrBreakable | ApplyImpactVelocityToFragmentsMaybe | 4 | struct | 4 |  | 0x33C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawChampionshipCourseIcons | 4 | struct | 4 |  | 0x480 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawWeatherSelector | 4 | struct | 4 |  | 0x5C4 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawChampionshipDayWeatherTable | 4 | struct | 4 |  | 0x960 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 4 | struct | 4 |  | 0xA14 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 4 | struct | 4 |  | 0xA3C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | AudioSettingsUpdate | 4 | struct | 4 |  | 0xA84 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrReset | CheckResetRequest | 5 | struct | 5 |  | 0xF8 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIDeselect | 5 | struct | 5 |  | 0x110 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrCourseCull | InitCourseCulling | 5 | struct | 5 |  | 0x1BC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | GoToMainMenu | 35 | struct | 5 |  | 0x1EC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | __VIInit | 5 | struct | 5 |  | 0x1F8 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawCourseIcons | 5 | struct | 5 |  | 0x398 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrCourse | SpriteInit | 5 | struct | 5 |  | 0x4A0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrCourse | SpriteInit | 5 | struct | 5 |  | 0x4A0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawWeatherSelectorFadeIn | 5 | struct | 5 |  | 0x61C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | waveDraw | WavePatch_ComputeRefractionTexCoordsAndTangents | 16 | struct | 5 |  | 0x9D4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/vec | PSVECScale | 7 | struct | 6 |  | 0x1C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDBios | __CARDPutControlBlock | 6 | struct | 6 |  | 0x64 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDPutControlBlock | 6 | struct | 6 |  | 0x64 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrAnimal | VerifyQuickViewScene | 6 | struct | 6 |  | 0xB8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | CopyFileFragmentFromDVDToSRAM | 6 | struct | 6 |  | 0xCC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/dvdfs | DVDPrepareStreamAsync | 6 | struct | 6 |  | 0xEC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | LoadJsrtplusVariant0AllCharacters | 6 | struct | 6 |  | 0xF0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/fstload | __fstLoad | 6 | struct | 6 |  | 0x168 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrCredits | CreditsStateInit | 6 | struct | 6 |  | 0x178 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | InitJetSkiMemory | 6 | struct | 6 |  | 0x198 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | MainMenuApplySubmenuSelection | 6 | struct | 6 |  | 0x2B4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawWeatherSelectorFadeOut | 6 | struct | 6 |  | 0x648 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | RecordsDrawStuntScores | 6 | struct | 6 |  | 0x6E8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | WaveRaceHWInit | 6 | struct | 6 |  | 0x70C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | PADControlAllMotors | 24 | struct | 7 |  | 0xB8 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADControlAllMotors | 24 | struct | 7 |  | 0xB8 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIInit | 24 | struct | 7 |  | 0x114 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDBios | __CARDWritePage | 7 | struct | 7 |  | 0x11C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDWritePage | 7 | struct | 7 |  | 0x11C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrAnimal | InitAnimalsFromAnimalBuoys | 7 | struct | 7 |  | 0x198 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | __SITransfer | 12 | struct | 7 |  | 0x20C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | __SITransfer | 12 | struct | 7 |  | 0x20C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | CopyJsrgeousToARAM | 7 | struct | 7 |  | 0x290 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | AudioSettingsDrawValues | 7 | struct | 7 |  | 0x5F8 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | CreateCardSaveFile | 9 | struct | 7 |  | 0x704 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | MainMenuSubmenuDraw | 7 | struct | 7 |  | 0x798 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | MemCardDraw | 7 | struct | 7 |  | 0x868 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSResetSW | fn_8010BB70 | 0 | missing |  |  | 0x20 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDMount | CARDProbe | 8 | struct | 8 |  | 0x38 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDMount | CARDProbe | 8 | struct | 8 |  | 0x38 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | BeginSaveSlotSelect | 20 | struct | 8 |  | 0x78 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | SIInit | 8 | struct | 8 |  | 0x94 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | SIInit | 8 | struct | 8 |  | 0x94 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDBios | __CARDExtHandler | 8 | struct | 8 |  | 0xD8 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDExtHandler | 8 | struct | 8 |  | 0xD8 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIUnlock | 8 | struct | 8 |  | 0xDC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXILock | 8 | struct | 8 |  | 0xF4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDBios | __CARDReadSegment | 8 | struct | 8 |  | 0x134 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDReadSegment | 8 | struct | 8 |  | 0x134 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | LoadMenuJetSkiModel | 8 | struct | 8 |  | 0x134 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSReboot | __OSReboot | 11 | struct | 8 |  | 0x1CC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXISync | 9 | struct | 8 |  | 0x208 | 0 |  | open |  | new in the queue |  |
| GWRP01 | MTHPMain | MTHPAdvanceFrameAndDecode | 11 | struct | 8 |  | 0x244 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawChampionshipMenuCourseSelect | 8 | struct | 8 |  | 0x324 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | fn_80118FA8 | 0 | missing |  |  | 0x24 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | MTXScale | 9 | struct | 9 |  | 0x28 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | LoadFileAsync | 9 | struct | 9 |  | 0x10C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | LoadAnimalsAllHeaderAsync | 9 | struct | 9 |  | 0x110 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | LoadFileAsyncIntoPrivateHeap | 9 | struct | 9 |  | 0x114 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | LoadFileHeaderAsyncIntoPrivateHeap | 9 | struct | 9 |  | 0x114 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | VIFlush | 16 | struct | 9 |  | 0x11C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | InitJetSkiModelsMultiOrReward | 9 | struct | 9 |  | 0x254 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | RecordsMenuUpdate | 9 | struct | 9 |  | 0x348 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | DrawWeatherSelector | 9 | struct | 9 |  | 0x5C4 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | CharacterSelectUpdate | 9 | struct | 9 |  | 0xD14 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | MTXTrans | 11 | struct | 10 |  | 0x34 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | getTiming | 11 | struct | 11 |  | 0x90 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDBios | __CARDEraseSector | 25 | struct | 11 |  | 0xE0 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDEraseSector | 25 | struct | 11 |  | 0xE0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/__start | __start | 11 | struct | 11 |  | 0x114 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | DrawSaveMenuScreen | 11 | struct | 11 |  | 0x318 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/vi/vi | VIFlush | 16 | struct | 12 |  | 0x11C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | DrawJetSkisAllWindows | 40 | struct | 12 |  | 0x378 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | UpdateJetSkiLodsAndViewMatrices | 12 | struct | 12 |  | 0x9F4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDStart | 28 | struct | 13 |  | 0x1B4 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | ReadJetSkiSkinARAM | 13 | struct | 13 |  | 0x1D8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OS | OSInit | 17 | struct | 13 |  | 0x300 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | main | 13 | struct | 13 |  | 0x600 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | fn_8011D344 | 0 | missing |  |  | 0x38 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | CARDInit | 14 | struct | 14 |  | 0x9C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDBios | __CARDStart | 29 | struct | 14 |  | 0x1B4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | __VIRetraceHandler | 26 | struct | 14 |  | 0x228 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSLink | fn_8010B0DC | 0 | missing |  |  | 0x3C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010C5EC | 0 | missing |  |  | 0x3C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010E254 | 0 | missing |  |  | 0x3C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSLink | MEMIntrruptHandler | 0 | missing |  |  | 0x44 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | fn_80117B78 | 0 | missing |  |  | 0x44 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | UpdateSaveSlotSelect | 17 | struct | 17 |  | 0x68C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | MemCardDraw | 19 | struct | 17 |  | 0x844 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | PADControlMotor | 30 | struct | 18 |  | 0xA4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADControlMotor | 30 | struct | 18 |  | 0xA4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawChampionshipDayWeatherTable | 18 | struct | 18 |  | 0x960 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | DrawCloseCamRiderTranslucentDeferred | 20 | struct | 19 |  | 0x84 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | __CARDGetControlBlock | 26 | struct | 19 |  | 0xB8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 19 | struct | 19 |  | 0xA14 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXTIntrruptHandler | 36 | struct | 20 |  | 0xC8 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | DrawMenuJetSki | 20 | struct | 20 |  | 0x39C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 20 | struct | 20 |  | 0xA3C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | MTXMultVecSR | 0 | missing |  |  | 0x54 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | PSMTXMultVec | 0 | missing |  |  | 0x54 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | fn_80119A5C | 0 | missing |  |  | 0x54 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDMount | CARDMountAsync | 21 | struct | 21 |  | 0x1A0 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDMount | CARDMountAsync | 21 | struct | 21 |  | 0x1A0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSAlarm | DecrementerExceptionCallback | 22 | struct | 22 |  | 0x230 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrCourse | InitCourseNST | 22 | struct | 22 |  | 0xF98 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrCourse | InitCourseNST | 22 | struct | 22 |  | 0xF98 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADSetSamplingRate | 27 | struct | 23 |  | 0xEC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | RecordsDrawTimeAttack | 23 | struct | 23 |  | 0xB90 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | fn_80117B18 | 0 | missing |  |  | 0x60 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | fn_801199FC | 0 | missing |  |  | 0x60 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | TCIntrruptHandler | 30 | struct | 25 |  | 0x218 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | fn_801179D4 | 0 | missing |  |  | 0x68 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIIntrruptHandler | 36 | struct | 26 |  | 0xC8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDBios | CARDFreeBlocks | 26 | struct | 26 |  | 0x150 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDBios | CARDFreeBlocks | 26 | struct | 26 |  | 0x150 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | AddCourseLightMapTevStage | 52 | struct | 26 |  | 0x25C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/gx/GXAttr | GXSetVtxDesc | 26 | struct | 26 |  | 0x360 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/dvd/dvdfs | DVDConvertPathToEntrynum | 61 | struct | 27 |  | 0x2F4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | DrawChampionshipMenuCourseSelect | 28 | struct | 28 |  | 0x2CC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | __PADDisableRecalibration | 0 | missing |  |  | 0x7C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010EDC8 | 0 | missing |  |  | 0x7C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMemCard | MemCardInit | 31 | struct | 31 |  | 0x1B4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/vec | VECMag | 34 | struct | 32 |  | 0x3C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIProbeEx | 33 | struct | 32 |  | 0xB4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSRtc | fn_8010C49C | 0 | missing |  |  | 0x84 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | fn_800B0AB4 | 0 | missing |  |  | 0x88 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | SetupJetSkiLighting | 35 | struct | 34 |  | 0x2D4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | VIGetTvFormat | 35 | struct | 35 |  | 0x7C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | PSMTXMultVecArray | 0 | missing |  |  | 0x8C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | ExitPasswordMenu | 35 | struct | 35 |  | 0x1BC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | SITransfer | 96 | struct | 37 |  | 0x16C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | SITransfer | 96 | struct | 37 |  | 0x16C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | ClearEFBRightStripToBlack_OCH | 42 | struct | 37 |  | 0x1C4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010E8D0 | 0 | missing |  |  | 0x98 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | fn_80117A3C | 0 | missing |  |  | 0x98 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADOriginCallback | 44 | struct | 38 |  | 0xC4 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRace | RaceStateInit | 38 | struct | 38 |  | 0x470 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | PADInit | 53 | struct | 39 |  | 0x204 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | PADOriginCallback | 46 | struct | 40 |  | 0xC4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/mtx/mtx | fn_8010F630 | 0 | missing |  |  | 0xA8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSRtc | fn_8010C520 | 0 | missing |  |  | 0xAC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | MainMenuGameModeListDraw | 95 | struct | 46 |  | 0x2AC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | MainMenuSubmenuUpdate | 51 | struct | 46 |  | 0x378 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | InitWaterRendering | 47 | struct | 47 |  | 0x6BC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | fn_80116290 | 0 | missing |  |  | 0xC0 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | fn_80118100 | 0 | missing |  |  | 0xC0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMain | SystemAndGraphicsInit | 48 | struct | 48 |  | 0x3B0 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRaceLogic | UpdatePlayerStuntModeProgress | 97 | struct | 48 |  | 0x15EC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | SetupWaterSurfaceDraw | 48 | struct | 48 |  | 0x1B04 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010F0A4 | 0 | missing |  |  | 0xC4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | CourseSelectChampionshipUpdate | 50 | struct | 50 |  | 0x470 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSLink | __OSInitMemoryProtection | 0 | missing |  |  | 0xCC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010E968 | 0 | missing |  |  | 0xCC | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010D478 | 0 | missing |  |  | 0xD0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/card/CARDMount | CARDProbeEx | 88 | struct | 52 |  | 0x17C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010EFD0 | 0 | missing |  |  | 0xD4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADInit | 81 | struct | 53 |  | 0x214 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRace | RaceStateDraw | 53 | struct | 53 |  | 0x4D0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | fn_80116350 | 0 | missing |  |  | 0xD8 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | fn_801181C0 | 0 | missing |  |  | 0xD8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | PickWeatherVariantPerCourse | 104 | struct | 56 |  | 0x270 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010CC14 | 0 | missing |  |  | 0xE4 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRaceLogic | InitRaceProgressAndScores | 44 | struct | 57 |  | 0xC20 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010D0A4 | 0 | missing |  |  | 0xF0 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRace | DefaultStateDraw | 60 | struct | 60 |  | 0x2D8 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | UpdateWaterTexGenMatrices | 60 | struct | 60 |  | 0x338 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010EA34 | 0 | missing |  |  | 0xF4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADReset | 78 | struct | 61 |  | 0x100 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | fn_80116984 | 0 | missing |  |  | 0x100 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDMount | CARDProbeEx | 99 | struct | 65 |  | 0x19C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | PADReset | 84 | struct | 66 |  | 0xFC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADRecalibrate | 84 | struct | 67 |  | 0x104 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIAttach | 68 | struct | 67 |  | 0x10C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OS | ClearArena | 0 | missing |  |  | 0x10C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010CCF8 | 0 | missing |  |  | 0x10C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRace | LoadCourseFilesAndRaceAssets | 158 | struct | 70 |  | 0x474 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 99 | struct | 72 |  | 0x4E8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | OnReset | 87 | struct | 75 |  | 0x190 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | OnReset | 87 | struct | 76 |  | 0x194 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | fn_80116754 | 0 | missing |  |  | 0x134 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | fn_801185C4 | 0 | missing |  |  | 0x134 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010DB9C | 0 | missing |  |  | 0x13C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010F7BC | 0 | missing |  |  | 0x13C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | CourseSelectMultiplayerUpdate | 153 | struct | 79 |  | 0x588 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010D320 | 0 | missing |  |  | 0x158 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrPad | CopyPadsToPlayerInputs | 173 | struct | 89 |  | 0x264 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | initJetDolphin | 93 | struct | 90 |  | 0x298 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIProbe | 99 | struct | 91 |  | 0x80 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | __EXIProbe | 0 | missing |  |  | 0x174 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/card/CARDMount | DoMount | 95 | struct | 93 |  | 0x450 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | waveDraw | WavePatch_ComputeWaterReflectionTexCoords | 118 | struct | 95 |  | 0x4BC | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMainMenu | fn_8009A9B4 | 0 | missing |  |  | 0x180 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrMainMenu | CourseSelectTimeAttackUpdate | 109 | struct | 109 |  | 0x800 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | SIGetType | 0 | missing |  |  | 0x1C4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | SIGetType | 0 | missing |  |  | 0x1C4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/vi/vi | VIConfigure | 96 | struct | 113 |  | 0x690 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRaceLogic | UpdatePlayerRaceProgress | 122 | struct | 118 |  | 0x1718 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/exi/EXIBios | EXIGetID | 183 | struct | 131 |  | 0x37C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrRace | InitRaceSessionAndPlayers | 107 | struct | 135 |  | 0x44C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | DrawJetSkis | 163 | struct | 139 |  | 0x350 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrPad | fn_8008C53C | 0 | missing |  |  | 0x234 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrjetskidraw | fn_800FB58C | 0 | missing |  |  | 0x238 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrMemCard | VerifyAndRepairCardSaveFile | 177 | struct | 158 |  | 0xD4C | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrEffects | UpdateJetSkiWaterEffects | 292 | struct | 164 |  | 0x538 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | GetTypeCallback | 0 | missing |  |  | 0x298 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | GetTypeCallback | 0 | missing |  |  | 0x298 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/os/OSResetSW | fn_8010B8CC | 0 | missing |  |  | 0x2A4 | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | VIInit | 291 | struct | 180 |  | 0x478 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | PADRead | 279 | struct | 183 |  | 0x3B4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | SIInterruptHandler | 0 | missing |  |  | 0x2F0 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/si/SIBios | fn_8010C628 | 0 | missing |  |  | 0x2FC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | fn_8010E290 | 0 | missing |  |  | 0x2FC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | PADRead | 280 | struct | 197 |  | 0x3AC | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/vi/vi | VIConfigure | 313 | struct | 197 |  | 0x79C | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/pad/Pad | fn_80116428 | 0 | missing |  |  | 0x32C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/pad/Pad | fn_80118298 | 0 | missing |  |  | 0x32C | 0 |  | open |  | new in the queue |  |
| GWRP01 | dolphin/si/SIBios | SIInterruptHandler | 0 | missing |  |  | 0x344 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrResult | ResultStateUpdate | 386 | struct | 384 |  | 0xAA8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrSaveData | ResetGameDataToDefaults | 518 | struct | 425 |  | 0xCE8 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | wrResult | ResultStateInit | 572 | struct | 550 |  | 0x6C4 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | dolphin/gx/GXTransform | GXSetGPMetric | 0 | missing |  |  | 0x898 | 0 |  | open |  | new in the queue |  |
| WR0925KUS | TRK_MINNOW_DOLPHIN/__exception | pad_00_800034EC_init | 0 | missing |  |  | 0x1F34 | 0 |  | open |  | new in the queue |  |
| GWRJ01 | wrCollision | CheckCollisionWithBreakables | 105 | regs |  | equiv | 0x980 | 0 |  | open |  | new in the queue |  |
| GWRP01 | waveBG | WaveBGInit | 115 | regs |  | equiv | 0xF40 | 0 |  | open |  | new in the queue |  |
