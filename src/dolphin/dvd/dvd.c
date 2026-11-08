#include <dolphin.h>
#include <dolphin/dvd.h>
#include <string.h>

#include "__dvd.h"
#include "__os.h"

typedef void (*DVDLowCallback)(unsigned long);

#include "Dolphin/hw_regs.h"
#include "Dolphin/os.h"
#include <stddef.h>
#include <string.h>

// forward declarations for local functions, as needed:
static void cbForCancelSync(s32 result, DVDCommandBlock* block);
static void cbForStateBusy(u32 p1);
static void cbForStateCheckID1(u32 p1);
static void cbForStateCheckID2(u32 p1);
static void cbForStateCheckID2a(u32 p1);
static void cbForStateCheckID3(u32 p1);
static void cbForStateCoverClosed(u32 p1);
static void cbForStateMotorStopped(u32 p1);
static void cbForStateReadingFST(u32 p1);
static void cbForStateGettingError(u32 p1);
static void cbForStateGoToRetry(u32 p1);
static void cbForUnrecoveredError(u32 p1);
static void cbForUnrecoveredErrorRetry(u32 p1);
static void cbForCancelStreamSync(s32 result, DVDCommandBlock* block);
static void defaultOptionalCommandChecker(DVDCommandBlock* block, DVDLowCallback cb);
static void stateBusy(DVDCommandBlock*);
static void stateCheckID2(DVDCommandBlock*);
static void stateCheckID2a(DVDCommandBlock*);
static void stateCheckID3(DVDCommandBlock*);
static void stateCoverClosed();
static void stateCoverClosed_CMD(DVDCommandBlock*);
static void stateGettingError();
static void stateGoToRetry();
static void stateMotorStopped();
static void stateReady();
static void stateTimeout();

static void cbForStopStreamAtEndSync(long result, struct DVDCommandBlock *block);
static void cbForGetStreamErrorStatusSync(long result, struct DVDCommandBlock *block);
static void cbForGetStreamPlayAddrSync(long result, struct DVDCommandBlock *block);
static void cbForGetStreamStartAddrSync(long result, struct DVDCommandBlock *block);
static void cbForGetStreamLengthSync(long result, struct DVDCommandBlock *block);
static void cbForChangeDiskSync();
static void cbForInquirySync(long result, struct DVDCommandBlock *block);
static void cbForCancelAllSync();

// Functions from other files.

typedef void (*stateFunc)(DVDCommandBlock* block);
stateFunc LastState;

static u8 tmpBuffer[0x80] ATTRIBUTE_ALIGN(32);
static DVDCommandBlock* executing;
static DVDDiskID* currID;
static OSBootInfo* bootInfo;
static BOOL autoInvalidation        = TRUE;
static volatile BOOL PauseFlag      = FALSE;
static volatile BOOL PausingFlag    = FALSE;
static volatile BOOL AutoFinishing  = FALSE;
static volatile BOOL FatalErrorFlag = FALSE;
static volatile u32 CurrCommand;
static volatile u32 Canceling = FALSE;
static DVDCBCallback CancelCallback;
static volatile u32 ResumeFromHere = 0;
static volatile u32 CancelLastError;
static volatile u32 LastError;
static volatile s32 NumInternalRetry = 0;
static volatile BOOL ResetRequired;
static volatile BOOL FirstTimeInBootrom = FALSE;

static DVDCommandBlock DummyCommandBlock;
static OSAlarm ResetAlarm;

static BOOL DVDInitialized = FALSE;
static int CancelAllSyncComplete;

void DVDInit()
{
    if (DVDInitialized) {
        return;
    }

    OSInitAlarm();
    DVDInitialized = TRUE;
    __DVDFSInit();
    __DVDClearWaitingQueue();
    __DVDInitWA();
    bootInfo = (OSBootInfo*)OSPhysicalToCached(0x0000);
    currID   = &(bootInfo->DVDDiskID);
    __OSSetInterruptHandler(__OS_INTERRUPT_PI_DI, __DVDInterruptHandler);
    __OSUnmaskInterrupts(OS_INTERRUPTMASK_PI_DI);
    OSInitThreadQueue(&__DVDThreadQueue);
    __DIRegs[0]       = 42;
    __DIRegs[1] = 0;
    if (bootInfo->magic == 0xE5207C22) {
        OSReport("app booted via JTAG\n");
        OSReport("load fst\n");
        __fstLoad();
    } else if (bootInfo->magic == 0xD15EA5E) {
        OSReport("app booted from bootrom\n");
    } else {
        FirstTimeInBootrom = TRUE;
        OSReport("bootrom\n");
    }
}

static void stateReadingFST()
{
    LastState = (stateFunc)stateReadingFST;

    DVDLowRead(bootInfo->FSTLocation, OSRoundUp32B(((u32*)tmpBuffer)[2]), ((u32*)tmpBuffer)[1], cbForStateReadingFST);
}

static void cbForStateReadingFST(u32 p1)
{
    DVDCommandBlock* cmdBlock;
    if (p1 == 0x10) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
    } else if ((p1 & 1) != 0) {
        NumInternalRetry = 0;
        cmdBlock         = executing;
        executing        = &DummyCommandBlock;
        cmdBlock->state  = DVD_STATE_END;
        if (cmdBlock->callback) {
            (cmdBlock->callback)(0, cmdBlock);
        }
        stateReady();
    } else {
        stateGettingError();
    }
}

static void cbForStateError(u32 intType)
{
    DVDCommandBlock* finished;

    if (intType == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    FatalErrorFlag = TRUE;
    finished       = executing;
    executing      = &DummyCommandBlock;
    if (finished->callback) {
        (finished->callback)(-1, finished);
    }

    if (Canceling) {
        Canceling = FALSE;
        if (CancelCallback)
            (CancelCallback)(0, finished);
    }

    stateReady();
}

static void stateError(u32 error)
{
    __DVDStoreErrorCode(error);
    DVDLowStopMotor(cbForStateError);
}

static void stateTimeout()
{
    __DVDStoreErrorCode(0x1234568);
    DVDReset();
    cbForStateError(0);
}

static void stateGettingError()
{
    DVDLowRequestError(cbForStateGettingError);
}

static u32 CategorizeError(u32 error)
{
    if (error == 0x20400) {
        LastError = error;
        return 1;
    }

    error &= 0xffffff;

    if ((error == 0x62800) || (error == 0x23a00) || (error == 0xb5a01)) {
        return 0;
    }

    ++NumInternalRetry;
    if (NumInternalRetry == 2) {
        if (error == LastError) {
            LastError = error;
            return 1;
        } else {
            LastError = error;
            return 2;
        }
    } else {
        LastError = error;

        if ((error == 0x31100) || (executing->command == 5)) {
            return 2;
        } else {
            return 3;
        }
    }
}

static BOOL CheckCancel(u32 resume)
{
    DVDCommandBlock* finished;

    if (Canceling) {
        ResumeFromHere = resume;
        Canceling      = FALSE;

        finished  = executing;
        executing = &DummyCommandBlock;

        finished->state = DVD_STATE_CANCELED;
        if (finished->callback)
            (*finished->callback)(-3, finished);
        if (CancelCallback)
            (CancelCallback)(0, finished);
        stateReady();
        return TRUE;
    }
    return FALSE;
}

static void cbForStateGettingError(u32 intType)
{
    u32 error;
    u32 status;
    u32 errorCategory;
    u32 resume;

    if (intType == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if (intType & 2) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateError(0x1234567);
        return;
    }

    error  = __DIRegs[8];
    status = error & 0xff000000;

    errorCategory = CategorizeError(error);

    if (errorCategory == 1) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateError(error);
        return;
    }

    if ((errorCategory == 2) || (errorCategory == 3)) {
        resume = 0;
    } else {
        if (status == 0x01000000)
            resume = 4;
        else if (status == 0x02000000)
            resume = 6;
        else if (status == 0x03000000)
            resume = 3;
        else
            resume = 5;
    }

    if (CheckCancel(resume))
        return;

    if (errorCategory == 2) {
        __DVDStoreErrorCode(error);
        stateGoToRetry();
        return;
    }

    if (errorCategory == 3) {
        if ((error & 0x00ffffff) == 0x00031100) {
            DVDLowSeek(executing->offset, cbForUnrecoveredError);
        } else {
            LastState(executing);
        }
        return;
    }

    if (status == 0x01000000) {
        executing->state = DVD_STATE_COVER_OPEN;
        stateMotorStopped();
        return;
    } else if (status == 0x02000000) {
        executing->state = DVD_STATE_COVER_CLOSED;
        stateCoverClosed();
        return;
    } else if (status == 0x03000000) {
        executing->state = DVD_STATE_NO_DISK;
        stateMotorStopped();
        return;
    } else {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateError(0x1234567);
        return;
    }
}

static void cbForUnrecoveredError(u32 p1)
{
    if (p1 == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if (p1 & 1) {
        stateGoToRetry();
        return;
    }

    DVDLowRequestError(cbForUnrecoveredErrorRetry);
}

#pragma dont_inline on

static void cbForUnrecoveredErrorRetry(u32 p1)
{
    if (p1 == 0x10) {
        executing->state = DVD_STATE_FATAL_ERROR;
        __DVDStoreErrorCode(0x1234568);
        DVDReset();
        cbForStateError(0);
        return;
    }

    executing->state = DVD_STATE_FATAL_ERROR;

    if ((p1 & 2) != 0) {
        __DVDStoreErrorCode(0x1234567);
        DVDLowStopMotor(cbForStateError);
        return;
    }

    __DVDStoreErrorCode(__DIRegs[8]);
    DVDLowStopMotor(cbForStateError);
}

#pragma dont_inline reset

void stateGoToRetry()
{
    DVDLowStopMotor(cbForStateGoToRetry);
}

void cbForStateGoToRetry(u32 p1)
{
    if (p1 == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if (p1 & 2) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateError(0x1234567);
        return;
    }

    NumInternalRetry = 0;

    if ((CurrCommand == 4) || (CurrCommand == 5) || (CurrCommand == 13) || (CurrCommand == 15)) {
        ResetRequired = TRUE;
    }

    if (!CheckCancel(2)) {
        executing->state = DVD_STATE_RETRY;
        stateMotorStopped();
    }
}

static void stateCheckID()
{
    switch (CurrCommand) {
    case 3:
    {
        if (memcmp(tmpBuffer, executing->id, 0x1C) != FALSE) {
            DVDLowStopMotor(cbForStateCheckID1);
        } else {
            memcpy(currID, tmpBuffer, sizeof(DVDDiskID));
            executing->state = DVD_STATE_BUSY;
            DCInvalidateRange(tmpBuffer, sizeof(DVDBB2));
            LastState = stateCheckID2;
            stateCheckID2(executing);
        }
        break;
    }
    default:
    {
        if (memcmp(tmpBuffer, currID, sizeof(DVDDiskID)) != 0) {
            DVDLowStopMotor(cbForStateCheckID1);
        } else {
            LastState = stateCheckID3;
            stateCheckID3(executing);
        }
        break;
    }
    }
}

static void stateCheckID3(DVDCommandBlock* cmdBlock)
{
    DVDLowAudioBufferConfig(currID->streaming, 10, cbForStateCheckID3);
}

static void stateCheckID2(DVDCommandBlock* block)
{
    DVDLowRead(tmpBuffer, OSRoundUp32B(sizeof(DVDBB2)), 0x420, cbForStateCheckID2);
}

static void cbForStateCheckID1(u32 p1)
{
    if (p1 == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if (p1 & 2) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateError(0x1234567);
        return;
    }

    NumInternalRetry = 0;

    if (!CheckCancel(1)) {
        executing->state = DVD_STATE_WRONG_DISK;
        stateMotorStopped();
    }
}

static void cbForStateCheckID2(u32 p1)
{
    if (p1 == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if (p1 & 1) {
        NumInternalRetry = 0;
        stateReadingFST();

    } else {
        stateGettingError();
    }
}

static void cbForStateCheckID3(u32 p1)
{
    if (p1 == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if (p1 & 1) {
        NumInternalRetry = 0;

        if (!CheckCancel(0)) {
            executing->state = DVD_STATE_BUSY;
            stateBusy(executing);
        }

    } else {
        stateGettingError();
    }
}

static void AlarmHandler(OSAlarm* alarm, OSContext* context)
{
    DVDReset();
    DCInvalidateRange(tmpBuffer, sizeof(DVDDiskID));
    LastState = stateCoverClosed_CMD;
    stateCoverClosed_CMD(executing);
}

static void stateCoverClosed()
{
    DVDCommandBlock* cmdBlock;
    switch (CurrCommand) {
    case 4:
    case 5:
    case 13:
    case 15:
    {
        __DVDClearWaitingQueue();
        cmdBlock  = executing;
        executing = &DummyCommandBlock;
        if (cmdBlock->callback) {
            (cmdBlock->callback)(-4, cmdBlock);
        }
        stateReady();
        break;
    }
    default:
    {
        DVDReset();
        OSCreateAlarm(&ResetAlarm);
        OSSetAlarm(&ResetAlarm, OSMillisecondsToTicks(1150), AlarmHandler);
        break;
    }
    }
}

static void stateCoverClosed_CMD(DVDCommandBlock* cmdBlock)
{
    DVDLowReadDiskID((DVDDiskID*)tmpBuffer, cbForStateCoverClosed);
}

static void cbForStateCoverClosed(u32 p1)
{
    if (p1 == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if (p1 & 1) {
        NumInternalRetry = 0;
        stateCheckID();
    } else {
        stateGettingError();
    }
}

static void stateMotorStopped()
{
    DVDLowWaitCoverClose(cbForStateMotorStopped);
}

static void cbForStateMotorStopped(u32 p1)
{
    __DIRegs[1] = 0;
    executing->state          = DVD_STATE_COVER_CLOSED;
    stateCoverClosed();
}

static void stateReady()
{
    DVDCommandBlock* finished;

    if (!__DVDCheckWaitingQueue()) {
        executing = NULL;
        return;
    }

    if (PauseFlag) {
        PausingFlag = TRUE;
        executing   = NULL;
        return;
    }

    executing = __DVDPopWaitingQueue();

    if (FatalErrorFlag) {
        executing->state = DVD_STATE_FATAL_ERROR;
        finished         = executing;
        executing        = &DummyCommandBlock;
        if (finished->callback) {
            (finished->callback)(-1, finished);
        }
        stateReady();
        return;
    }

    CurrCommand = executing->command;

    if (ResumeFromHere) {
        switch (ResumeFromHere) {
        case 1:
        {
            executing->state = DVD_STATE_WRONG_DISK;
            stateMotorStopped();
            break;
        }
        case 2:
        {
            executing->state = DVD_STATE_RETRY;
            stateMotorStopped();
            break;
        }
        case 3:
        {
            executing->state = DVD_STATE_NO_DISK;
            stateMotorStopped();
            break;
        }
        case 7:
        {
            executing->state = DVD_STATE_MOTOR_STOPPED;
            stateMotorStopped();
            break;
        }
        case 4:
        {
            executing->state = DVD_STATE_COVER_OPEN;
            stateMotorStopped();
            break;
        }
        case 6:
        {
            executing->state = DVD_STATE_COVER_CLOSED;
            stateCoverClosed();
            break;
        }
        case 5:
        {
            executing->state = DVD_STATE_FATAL_ERROR;
            stateError(CancelLastError);
            break;
        }
        }

        ResumeFromHere = 0;

    } else {
        executing->state = DVD_STATE_BUSY;
        stateBusy(executing);
    }
}

// idk why this file insists on doing this in the opposite order
#define DVDMIN(a, b) (((a) > (b)) ? (b) : (a))

static void stateBusy(DVDCommandBlock* block)
{
    DVDCommandBlock* finished;
    LastState = stateBusy;
    switch (block->command) {
    case 5:
    {
        __DIRegs[1] = __DIRegs[1];
        block->currTransferSize   = sizeof(DVDDiskID);
        DVDLowReadDiskID(block->addr, cbForStateBusy);
        break;
    }
    case 1:
    case 4:
    {
        __DIRegs[1] = __DIRegs[1];
        block->currTransferSize   = DVDMIN(block->length - block->transferredSize, 0x80000);
        DVDLowRead((void*)((u8*)block->addr + block->transferredSize), block->currTransferSize, block->offset + block->transferredSize,
                   cbForStateBusy);
        break;
    }
    case 2:
    {
        __DIRegs[1] = __DIRegs[1];
        DVDLowSeek(block->offset, cbForStateBusy);
        break;
    }
    case 3:
    {
        DVDLowStopMotor(cbForStateBusy);
        break;
    }
    case 15:
    {
        DVDLowStopMotor(cbForStateBusy);
        break;
    }
    case 6:
    {
        __DIRegs[1] = __DIRegs[1];
        if (AutoFinishing) {
            executing->currTransferSize = 0;
            DVDLowRequestAudioStatus(0, cbForStateBusy);
        } else {
            executing->currTransferSize = 1;
            DVDLowAudioStream(0, block->length, block->offset, cbForStateBusy);
        }
        break;
    }
    case 7:
    {
        __DIRegs[1] = __DIRegs[1];
        DVDLowAudioStream(0x10000, 0, 0, cbForStateBusy);
        break;
    }
    case 8:
    {
        __DIRegs[1] = __DIRegs[1];
        AutoFinishing             = TRUE;
        DVDLowAudioStream(0, 0, 0, cbForStateBusy);
        break;
    }
    case 9:
    {
        __DIRegs[1] = __DIRegs[1];
        DVDLowRequestAudioStatus(0, cbForStateBusy);
        break;
    }
    case 10:
    {
        __DIRegs[1] = __DIRegs[1];
        DVDLowRequestAudioStatus(0x10000, cbForStateBusy);
        break;
    }
    case 11:
    {
        __DIRegs[1] = __DIRegs[1];
        DVDLowRequestAudioStatus(0x20000, cbForStateBusy);
        break;
    }
    case 12:
    {
        __DIRegs[1] = __DIRegs[1];
        DVDLowRequestAudioStatus(0x30000, cbForStateBusy);
        break;
    }
    case 13:
    {
        __DIRegs[1] = __DIRegs[1];
        DVDLowAudioBufferConfig(block->offset, block->length, cbForStateBusy);
        break;
    }
    case 14:
    {
        __DIRegs[1] = __DIRegs[1];
        block->currTransferSize   = sizeof(DVDDriveInfo);
        DVDLowInquiry(block->addr, cbForStateBusy);
        break;
    }
    }
}

static void cbForStateBusy(u32 p1)
{
    DVDCommandBlock* finished;

    if (p1 == 16) {
        executing->state = DVD_STATE_FATAL_ERROR;
        stateTimeout();
        return;
    }

    if ((CurrCommand == 3) || (CurrCommand == 15)) {
        if (p1 & 2) {
            executing->state = DVD_STATE_FATAL_ERROR;
            stateError(0x1234567);
            return;
        }

        NumInternalRetry = 0;

        if (CurrCommand == 15) {
            ResetRequired = TRUE;
        }

        if (CheckCancel(7)) {
            return;
        }

        executing->state = DVD_STATE_MOTOR_STOPPED;
        stateMotorStopped();
        return;
    }

    if ((CurrCommand == 1) || (CurrCommand == 4) || (CurrCommand == 5) || (CurrCommand == 14)) {
        executing->transferredSize += executing->currTransferSize - __DIRegs[6];
    }

    if (p1 & 8) {
        Canceling = FALSE;
        finished  = executing;
        executing = &DummyCommandBlock;

        finished->state = DVD_STATE_CANCELED;
        if (finished->callback) {
            (*finished->callback)(-3, finished);
        }
        if (CancelCallback) {
            (CancelCallback)(0, finished);
        }
        stateReady();

        return;
    }

    if (p1 & 1) {
        NumInternalRetry = 0;

        if (CheckCancel(0))
            return;

        if ((CurrCommand == 1) || (CurrCommand == 4) || (CurrCommand == 5) || (CurrCommand == 14)) {
            if (executing->transferredSize != executing->length) {
                stateBusy(executing);
                return;
            }

            finished  = executing;
            executing = &DummyCommandBlock;

            finished->state = DVD_STATE_END;
            if (finished->callback) {
                (finished->callback)((s32)finished->transferredSize, finished);
            }
            stateReady();
        } else if ((CurrCommand == 9) || (CurrCommand == 10) || (CurrCommand == 11) || (CurrCommand == 12)) {
            s32 result;

            if ((CurrCommand == 11) || (CurrCommand == 10)) {
                result = (s32)(__DIRegs[8] << 2);
            } else {
                result = (s32)__DIRegs[8];
            }
            finished  = executing;
            executing = &DummyCommandBlock;

            finished->state = DVD_STATE_END;
            if (finished->callback) {
                (finished->callback)(result, finished);
            }
            stateReady();
        } else if (CurrCommand == 6) {
            if (executing->currTransferSize == 0) {
                if (__DIRegs[8] & 1) {
                    finished  = executing;
                    executing = &DummyCommandBlock;

                    finished->state = DVD_STATE_IGNORED;
                    if (finished->callback) {
                        (finished->callback)(-2, finished);
                    }
                    stateReady();
                } else {
                    AutoFinishing               = FALSE;
                    executing->currTransferSize = 1;
                    DVDLowAudioStream(0, executing->length, executing->offset, cbForStateBusy);
                }
            } else {
                finished  = executing;
                executing = &DummyCommandBlock;

                finished->state = DVD_STATE_END;
                if (finished->callback) {
                    (finished->callback)(0, finished);
                }
                stateReady();
            }
        } else {
            finished  = executing;
            executing = &DummyCommandBlock;

            finished->state = DVD_STATE_END;
            if (finished->callback) {
                (finished->callback)(0, finished);
            }
            stateReady();
        }

    } else {
        if (CurrCommand == 14) {
            executing->state = DVD_STATE_FATAL_ERROR;
            stateError(0x01234567);
            return;
        }

        if ((CurrCommand == 1 || CurrCommand == 4 || CurrCommand == 5 || CurrCommand == 14)
            && (executing->transferredSize == executing->length)) {

            if (CheckCancel(0)) {
                return;
            }
            finished  = executing;
            executing = &DummyCommandBlock;

            finished->state = DVD_STATE_END;
            if (finished->callback) {
                (finished->callback)((s32)finished->transferredSize, finished);
            }
            stateReady();
            return;
        }

        stateGettingError();
    }
}

static BOOL issueCommand(s32 prio, DVDCommandBlock* block)
{
    BOOL enabled;
    BOOL result;

    if (autoInvalidation && (block->command == 1 || block->command == 4 || block->command == 5 || block->command == 14)) {
        DCInvalidateRange(block->addr, block->length);
    }

    enabled = OSDisableInterrupts();

    block->state = DVD_STATE_WAITING;
    result       = __DVDPushWaitingQueue(prio, block);

    if ((executing == NULL) && (PauseFlag == FALSE)) {
        stateReady();
    }

    OSRestoreInterrupts(enabled);

    return result;
}

BOOL DVDReadAbsAsyncPrio(DVDCommandBlock* block, void* addr, s32 length, s32 offset, DVDCBCallback callback, s32 prio)
{
    BOOL idle;
    block->command         = 1;
    block->addr            = addr;
    block->length          = length;
    block->offset          = offset;
    block->transferredSize = 0;
    block->callback        = callback;

    idle = issueCommand(prio, block);
    return idle;
}

int DVDSeekAbsAsyncPrio(struct DVDCommandBlock * block, long offset, void (* callback)(long, struct DVDCommandBlock *), long prio) {
    int idle;

    ASSERTMSGLINE(0x7AA, block, "DVDSeekAbs(): null pointer is specified to command block address.");
    ASSERTMSGLINE(0x7AC, !(offset & (4-1)), "DVDSeekAbs(): offset must be a multiple of 4.");
    block->command = DVD_COMMAND_SEEK;
    block->offset = offset;
    block->callback = callback;
    idle = issueCommand(prio, block);
    ASSERTMSGLINE(0x7B3, idle, "DVDSeekAbs(): command block is used for processing previous request.");
    return idle;
}

BOOL DVDReadAbsAsyncForBS(DVDCommandBlock* block, void* addr, s32 length, s32 offset, DVDCBCallback callback)
{
    BOOL idle;
    block->command         = 4;
    block->addr            = addr;
    block->length          = length;
    block->offset          = offset;
    block->transferredSize = 0;
    block->callback        = callback;

    idle = issueCommand(2, block);
    return idle;
}

BOOL DVDReadDiskID(DVDCommandBlock* block, DVDDiskID* diskID, DVDCBCallback callback)
{
    BOOL idle;
    block->command = 5;
    block->addr    = diskID;
    block->length  = sizeof(DVDDiskID);

    block->offset          = 0;
    block->transferredSize = 0;
    block->callback        = callback;

    idle = issueCommand(2, block);
    return idle;
}

BOOL DVDPrepareStreamAbsAsync(DVDCommandBlock* block, u32 length, u32 offset, DVDCBCallback callback)
{
    BOOL idle;
    block->command  = 6;
    block->length   = length;
    block->offset   = offset;
    block->callback = callback;

    idle = issueCommand(1, block);
    return idle;
}

BOOL DVDCancelStreamAsync(DVDCommandBlock* block, DVDCBCallback callback)
{
    BOOL idle;
    block->command  = 7;
    block->callback = callback;
    idle            = issueCommand(1, block);
    return idle;
}

long DVDCancelStream(DVDCommandBlock* block)
{
    BOOL result;
    s32 state;
    BOOL enabled;
    s32 retVal;

    result = DVDCancelStreamAsync(block, cbForCancelStreamSync);

    if (result == FALSE) {
        return -1;
    }

    enabled = OSDisableInterrupts();

    while (TRUE) {
        state = ((volatile DVDCommandBlock*)block)->state;

        if (state == DVD_STATE_END || state == DVD_STATE_FATAL_ERROR || state == DVD_STATE_CANCELED) {
            retVal = (s32)block->transferredSize;
            break;
        }

        OSSleepThread(&__DVDThreadQueue);
    }

    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForCancelStreamSync(s32 result, DVDCommandBlock* block)
{
    block->transferredSize = (u32)result;
    OSWakeupThread(&__DVDThreadQueue);
}

int DVDStopStreamAtEndAsync(struct DVDCommandBlock * block, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    block->command = DVD_COMMAND_STOP_STREAM_AT_END;
    block->callback = callback;
    idle = issueCommand(1, block);
    return idle;
}

long DVDStopStreamAtEnd(struct DVDCommandBlock * block) {
    int result;
    long state;
    int enabled;
    long retVal;

    result = DVDStopStreamAtEndAsync(block, cbForStopStreamAtEndSync);
    if (result == 0) {
        return -1;
    }
    enabled = OSDisableInterrupts();

    while(1) {
        state = ((volatile DVDCommandBlock*)block)->state;
        if (state == 0 || state == -1 || state == 10) {
            retVal = (s32)block->transferredSize;
            break;
        }
        OSSleepThread(&__DVDThreadQueue);
    }
    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForStopStreamAtEndSync(long result, struct DVDCommandBlock *block) {
    block->transferredSize = (u32)result;
    OSWakeupThread(&__DVDThreadQueue);
}

int DVDGetStreamErrorStatusAsync(struct DVDCommandBlock * block, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    block->command = DVD_COMMAND_REQUEST_AUDIO_ERROR;
    block->callback = callback;
    idle = issueCommand(1, block);
    return idle;
}

long DVDGetStreamErrorStatus(struct DVDCommandBlock * block) {
    int result;
    long state;
    int enabled;
    long retVal;

    result = DVDGetStreamErrorStatusAsync(block, cbForGetStreamErrorStatusSync);
    if (result == 0) {
        return -1;
    }
    enabled = OSDisableInterrupts();

    while(1) {
        state = ((volatile DVDCommandBlock*)block)->state;
        if (state == 0 || state == -1 || state == 10) {
            retVal = (s32)block->transferredSize;
            break;
        }
        OSSleepThread(&__DVDThreadQueue);
    }
    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForGetStreamErrorStatusSync(long result, struct DVDCommandBlock *block) {
    block->transferredSize = (u32)result;
    OSWakeupThread(&__DVDThreadQueue);
}

int DVDGetStreamPlayAddrAsync(struct DVDCommandBlock * block, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    block->command = DVD_COMMAND_REQUEST_PLAY_ADDR;
    block->callback = callback;
    idle = issueCommand(1, block);
    return idle;
}

long DVDGetStreamPlayAddr(struct DVDCommandBlock * block) {
    int result;
    long state;
    int enabled;
    long retVal;

    result = DVDGetStreamPlayAddrAsync(block, cbForGetStreamPlayAddrSync);
    if (result == 0) {
        return -1;
    }
    enabled = OSDisableInterrupts();

    while(1) {
        state = ((volatile DVDCommandBlock*)block)->state;
        if (state == 0 || state == -1 || state == 10) {
            retVal = (s32)block->transferredSize;
            break;
        }
        OSSleepThread(&__DVDThreadQueue);
    }
    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForGetStreamPlayAddrSync(long result, struct DVDCommandBlock *block) {
    block->transferredSize = (u32)result;
    OSWakeupThread(&__DVDThreadQueue);
}

int DVDGetStreamStartAddrAsync(struct DVDCommandBlock * block, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    block->command = DVD_COMMAND_REQUEST_START_ADDR;
    block->callback = callback;
    idle = issueCommand(1, block);
    return idle;
}

long DVDGetStreamStartAddr(struct DVDCommandBlock * block) {
    int result;
    long state;
    int enabled;
    long retVal;

    result = DVDGetStreamStartAddrAsync(block, cbForGetStreamStartAddrSync);
    if (result == 0) {
        return -1;
    }
    enabled = OSDisableInterrupts();

    while(1) {
        state = ((volatile DVDCommandBlock*)block)->state;
        if (state == 0 || state == -1 || state == 10) {
            retVal = (s32)block->transferredSize;
            break;
        }
        OSSleepThread(&__DVDThreadQueue);
    }
    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForGetStreamStartAddrSync(long result, struct DVDCommandBlock *block) {
    block->transferredSize = (u32)result;
    OSWakeupThread(&__DVDThreadQueue);
}

int DVDGetStreamLengthAsync(struct DVDCommandBlock * block, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    block->command = DVD_COMMAND_REQUEST_LENGTH;
    block->callback = callback;
    idle = issueCommand(1, block);
    return idle;
}

long DVDGetStreamLength(struct DVDCommandBlock * block) {
    int result;
    long state;
    int enabled;
    long retVal;

    result = DVDGetStreamLengthAsync(block, cbForGetStreamLengthSync);
    if (result == 0) {
        return -1;
    }
    enabled = OSDisableInterrupts();

    while(1) {
        state = ((volatile DVDCommandBlock*)block)->state;
        if (state == 0 || state == -1 || state == 10) {
            retVal = (s32)block->transferredSize;
            break;
        }
        OSSleepThread(&__DVDThreadQueue);
    }
    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForGetStreamLengthSync(long result, struct DVDCommandBlock *block) {
    block->transferredSize = (u32)result;
    OSWakeupThread(&__DVDThreadQueue);
}

void __DVDAudioBufferConfig(struct DVDCommandBlock * block, unsigned long enable, unsigned long size, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    block->command = DVD_COMMAND_AUDIO_BUFFER_CONFIG;
    block->offset = enable;
    block->length = size;
    block->callback = callback;
    idle = issueCommand(2, block);
}

int DVDChangeDiskAsyncForBS(struct DVDCommandBlock * block, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    ASSERTMSGLINE(0xA1F, block, "DVDChangeDiskAsyncForBS(): null pointer is specified to command block address.");
    block->command = DVD_COMMAND_BS_CHANGE_DISK;
    block->callback = callback;
    idle = issueCommand(2, block);
    ASSERTMSGLINE(0xA25, idle, "DVDChangeDiskAsyncForBS(): command block is used for processing previous request.");
    return idle;
}

int DVDChangeDiskAsync(struct DVDCommandBlock * block, struct DVDDiskID * id, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    ASSERTMSGLINE(0xA3A, block, "DVDChangeDisk(): null pointer is specified to command block address.");
    ASSERTMSGLINE(0xA3B, id, "DVDChangeDisk(): null pointer is specified to id address.");
    block->command = DVD_COMMAND_CHANGE_DISK;
    block->id = id;
    block->callback = callback;
    DCInvalidateRange(bootInfo->FSTLocation, bootInfo->FSTMaxLength);
    idle = issueCommand(2, block);
    ASSERTMSGLINE(0xA44, idle, "DVDChangeDisk(): command block is used for processing previous request.");
    return idle;
}

long DVDChangeDisk(struct DVDCommandBlock * block, struct DVDDiskID * id) {
    int result;
    long state;
    int enabled;
    long retVal;

    result = DVDChangeDiskAsync(block, id, cbForChangeDiskSync);
    if (result == 0) {
        return -1;
    }
    enabled = OSDisableInterrupts();
    while(1) {
        state = block->state;
        if (state == DVD_STATE_END) {
            retVal = 0;
            break;
        } else if (state == DVD_STATE_FATAL_ERROR) {
            retVal = -1;
            break;
        }
        OSSleepThread(&__DVDThreadQueue);
    }
    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForChangeDiskSync() {
    OSWakeupThread(&__DVDThreadQueue);
}

int DVDInquiryAsync(struct DVDCommandBlock * block, struct DVDDriveInfo * info, void (* callback)(long, struct DVDCommandBlock *)) {
    int idle;

    ASSERTMSGLINE(0xA94, block, "DVDInquiry(): Null address was specified for block");
    ASSERTMSGLINE(0xA95, info, "DVDInquiry(): Null address was specified for info");
    ASSERTMSGLINE(0xA97, !OFFSET(info, 32), "DVDInquiry(): Address for info is not 32 bytes aligned");

    block->command = 0xE;
    block->addr = info;
    block->length = 0x20;
    block->transferredSize = 0;
    block->callback = callback;
    idle = issueCommand(2, block);
    return idle;
}

long DVDInquiry(struct DVDCommandBlock * block, struct DVDDriveInfo * info) {
    int result;
    long state;
    int enabled;
    long retVal;

    result = DVDInquiryAsync(block, info, cbForInquirySync);
    if (result == 0) {
        return -1;
    }
    enabled = OSDisableInterrupts();
    while(1) {
        state = ((volatile DVDCommandBlock*)block)->state;
        if (state == 0 || state == -1 || state == 10) {
            retVal = (s32)block->transferredSize;
            break;
        }
        OSSleepThread(&__DVDThreadQueue);
    }
    OSRestoreInterrupts(enabled);
    return retVal;
}

static void cbForInquirySync(long result, struct DVDCommandBlock *block) {
    block->transferredSize = (u32)result;
    OSWakeupThread(&__DVDThreadQueue);
}

void DVDReset()
{
    DVDLowReset();
    __DIRegs[0]       = 42;
    __DIRegs[1] = __DIRegs[1];
    ResetRequired             = FALSE;
    ResumeFromHere            = 0;
}

int DVDResetRequired() {
    return ResetRequired;
}

s32 DVDGetCommandBlockStatus(const DVDCommandBlock* block)
{
    int interrupts = OSDisableInterrupts();
    int result;
    if (block->state == DVD_STATE_COVER_CLOSED) {
        result = DVD_STATE_BUSY;
    } else {
        result = block->state;
    }
    OSRestoreInterrupts(interrupts);
    return result;
}

s32 DVDGetDriveStatus()
{
    int interrupts = OSDisableInterrupts();
    int result;
    if (FatalErrorFlag != FALSE) {
        result = DVD_STATE_FATAL_ERROR;
    } else {
        if (PausingFlag != FALSE) {
            result = DVD_STATE_PAUSING;
        } else {
            if (executing == NULL) {
                result = DVD_STATE_END;
            } else if (executing == &DummyCommandBlock) {
                result = DVD_STATE_END;
            } else {
                result = DVDGetCommandBlockStatus((struct DVDCommandBlock*)executing);
            }
        }
    }
    OSRestoreInterrupts(interrupts);
    return result;
}

int DVDSetAutoInvalidation(int newValue)
{
    int oldVal       = autoInvalidation;
    autoInvalidation = newValue;
    return oldVal;
}

void DVDPause()
{
    BOOL enabled;
    enabled   = OSDisableInterrupts();
    PauseFlag = TRUE;
    if (executing == NULL) {
        PausingFlag = TRUE;
    }
    OSRestoreInterrupts(enabled);
}

void DVDResume()
{
    BOOL enabled;
    enabled   = OSDisableInterrupts();
    PauseFlag = FALSE;
    if (PausingFlag) {
        PausingFlag = FALSE;
        stateReady();
    }
    OSRestoreInterrupts(enabled);
}

BOOL DVDCancelAsync(DVDCommandBlock* block, DVDCBCallback callback)
{
    BOOL enabled;
    DVDLowCallback old;

    enabled = OSDisableInterrupts();

    switch (block->state) {
    case DVD_STATE_FATAL_ERROR:
    case DVD_STATE_END:
    case DVD_STATE_CANCELED:
    {
        if (callback)
            (*callback)(0, block);
        break;
    }
    case DVD_STATE_BUSY:
    {
        if (Canceling) {
            OSRestoreInterrupts(enabled);
            return FALSE;
        }

        Canceling      = TRUE;
        CancelCallback = callback;
        if (block->command == 4 || block->command == 1) {
            DVDLowBreak();
        }
        break;
    }
    case DVD_STATE_WAITING:
    {
        __DVDDequeueWaitingQueue(block);
        block->state = DVD_STATE_CANCELED;
        if (block->callback)
            (block->callback)(-3, block);
        if (callback)
            (*callback)(0, block);
        break;
    }
    case DVD_STATE_COVER_CLOSED:
    {
        switch (block->command) {
        case 5:
        case 4:
        case 13:
        case 15:
        {
            if (callback)
                (*callback)(0, block);
            break;
        }
        default:
        {
            if (Canceling) {
                OSRestoreInterrupts(enabled);
                return FALSE;
            }
            Canceling      = TRUE;
            CancelCallback = callback;
            break;
        }
        }
        break;
    }
    case DVD_STATE_NO_DISK:
    case DVD_STATE_COVER_OPEN:
    case DVD_STATE_WRONG_DISK:
    case DVD_STATE_MOTOR_STOPPED:
    case DVD_STATE_RETRY:
    {
        old = DVDLowClearCallback();
        if (old != cbForStateMotorStopped) {
            OSRestoreInterrupts(enabled);
            return FALSE;
        }

        if (block->state == DVD_STATE_NO_DISK)
            ResumeFromHere = 3;
        if (block->state == DVD_STATE_COVER_OPEN)
            ResumeFromHere = 4;
        if (block->state == DVD_STATE_WRONG_DISK)
            ResumeFromHere = 1;
        if (block->state == DVD_STATE_RETRY)
            ResumeFromHere = 2;
        if (block->state == DVD_STATE_MOTOR_STOPPED)
            ResumeFromHere = 7;

        block->state = DVD_STATE_CANCELED;
        if (block->callback) {
            (block->callback)(-3, block);
        }
        if (callback) {
            (callback)(0, block);
        }
        stateReady();
        break;
    }
    }

    OSRestoreInterrupts(enabled);
    return TRUE;
}

s32 DVDCancel(DVDCommandBlock* block)
{
    BOOL result;
    s32 state;
    u32 command;
    BOOL enabled;

    result = DVDCancelAsync(block, cbForCancelSync);

    if (result == FALSE) {
        return -1;
    }

    enabled = OSDisableInterrupts();

    for (;;) {
        state = ((volatile DVDCommandBlock*)block)->state;

        if ((state == 0) || (state == -1) || (state == 10)) {
            break;
        }

        if (state == 3) {
            command = ((volatile DVDCommandBlock*)block)->command;

            if ((command == 4) || (command == 5) || (command == 13) || (command == 15)) {
                break;
            }
        }

        OSSleepThread(&__DVDThreadQueue);
    }

    OSRestoreInterrupts(enabled);
    return 0;
}

static void cbForCancelSync(s32 result, DVDCommandBlock* block)
{
    OSWakeupThread(&__DVDThreadQueue);
}

BOOL DVDCancelAllAsync(DVDCBCallback callback)
{
    BOOL enabled;
    DVDCommandBlock* p;
    BOOL retVal;

    enabled = OSDisableInterrupts();
    DVDPause();

    while ((p = __DVDPopWaitingQueue()) != 0) {
        DVDCancelAsync(p, NULL);
    }

    if (executing)
        retVal = DVDCancelAsync(executing, callback);
    else {
        retVal = TRUE;
        if (callback)
            (*callback)(0, NULL);
    }

    DVDResume();
    OSRestoreInterrupts(enabled);
    return retVal;
}

long DVDCancelAll() {
    int result;
    int enabled;

    enabled = OSDisableInterrupts();
    CancelAllSyncComplete = 0;
    result = DVDCancelAllAsync(cbForCancelAllSync);
    if (result == 0) {
        OSRestoreInterrupts(enabled);
        return -1;
    }
    while(1) {
        if (CancelAllSyncComplete == 0) {
            OSSleepThread(&__DVDThreadQueue);
        } else {
            break;
        }
    }
    OSRestoreInterrupts(enabled);
    return 0;
}

static void cbForCancelAllSync() {
    CancelAllSyncComplete = 1;
    OSWakeupThread(&__DVDThreadQueue);
}

DVDDiskID* DVDGetCurrentDiskID()
{
    return (DVDDiskID*)OSPhysicalToCached(0);
}

BOOL DVDCheckDisk()
{
    BOOL enabled;
    s32 result;
    s32 state;
    u32 coverReg;

    enabled = OSDisableInterrupts();

    if (FatalErrorFlag) {
        state = DVD_STATE_FATAL_ERROR;
    } else if (PausingFlag) {
        state = DVD_STATE_PAUSING;
    } else {
        if (executing == NULL) {
            state = DVD_STATE_END;
        } else if (executing == &DummyCommandBlock) {
            state = DVD_STATE_END;
        } else {
            state = executing->state;
        }
    }

    switch (state) {
    case DVD_STATE_BUSY:
    case DVD_STATE_IGNORED:
    case DVD_STATE_CANCELED:
    case DVD_STATE_WAITING:
    {
        result = TRUE;
        break;
    }
    case DVD_STATE_FATAL_ERROR:
    case DVD_STATE_RETRY:
    case DVD_STATE_MOTOR_STOPPED:
    case DVD_STATE_COVER_CLOSED:
    case DVD_STATE_NO_DISK:
    case DVD_STATE_COVER_OPEN:
    case DVD_STATE_WRONG_DISK:
    {
        result = FALSE;
        break;
    }
    case DVD_STATE_END:
    case DVD_STATE_PAUSING:
    {
        coverReg = __DIRegs[1];
        if (((coverReg >> 2) & 1) || (coverReg & 1)) {
            result = FALSE;
        } else {
            result = TRUE;
        }
        break;
    }
    }

    OSRestoreInterrupts(enabled);

    return result;
}

void __DVDPrepareResetAsync(DVDCBCallback callback)
{
    BOOL enabled;

    enabled = OSDisableInterrupts();

    __DVDClearWaitingQueue();

    if (Canceling) {
        CancelCallback = callback;
    } else {
        if (executing) {
            executing->callback = NULL;
        }

        DVDCancelAllAsync(callback);
    }

    OSRestoreInterrupts(enabled);
}
