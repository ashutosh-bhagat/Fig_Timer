import ctypes
from ctypes import wintypes

# Constants
WINBIO_TYPE_FINGERPRINT = 0x00000008
WINBIO_POOL_SYSTEM = 1
WINBIO_FLAG_DEFAULT = 0
WINBIO_DB_DEFAULT = ctypes.c_void_p()
HRESULT = ctypes.c_long

# Load the DLL
winbio = ctypes.windll.winbio

# Types
WINBIO_SESSION_HANDLE = ctypes.c_uint64
WINBIO_UNIT_ID = ctypes.c_uint32
BOOLEAN = ctypes.c_ubyte

# Structures
class WINBIO_IDENTITY(ctypes.Structure):
    _fields_ = [("Value", ctypes.c_byte * 78)]

def verify_fingerprint():
    session_handle = WINBIO_SESSION_HANDLE()
    unit_id = WINBIO_UNIT_ID()
    identity = WINBIO_IDENTITY()
    subfactor = ctypes.c_ubyte()

    # Open biometric session
    hr = winbio.WinBioOpenSession(
        WINBIO_TYPE_FINGERPRINT,
        WINBIO_POOL_SYSTEM,
        WINBIO_FLAG_DEFAULT,
        None,
        0,
        WINBIO_DB_DEFAULT,
        ctypes.byref(session_handle)
    )

    if hr != 0:
        return False, f"WinBioOpenSession failed: 0x{hr:08X}"

    print("[Scan your fingerprint...]")
    hr = winbio.WinBioIdentify(
        session_handle,
        ctypes.byref(unit_id),
        ctypes.byref(identity),
        ctypes.byref(subfactor)
    )

    # Close session
    winbio.WinBioCloseSession(session_handle)

    if hr != 0:
        return False, f"WinBioIdentify failed: 0x{hr:08X}"

    return True, "Fingerprint matched!"
