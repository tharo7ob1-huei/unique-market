"""
UNIQUE MARKET — نسخة ملف واحد (جاهزة للتشغيل على Pydroid 3 أو أي بايثون 3.10+)
=============================================================================

طريقة التشغيل:
  1) عدّل القيم الأربع في القسم التالي (التوكن وآي دي المالك — وأيضاً ★3 و★4
     لو بدك ميزة فحص حسابات تيليجرام).
  2) اضغط تشغيل (Run).

كل بيانات المتجر تُحفظ في مجلد data بجانب هذا الملف (قاعدة SQLite).
"""

# ═══════════════════════════════════════════════════════════════════
#  ✏️  عدّل هنا فقط — السطور الأربعة اللي عليهم ★
# ═══════════════════════════════════════════════════════════════════
BOT_TOKEN_HERE = "9118735916:AAFErnQb50imbVflCmotp2OAJQ19vlOpMIM"        # ★1  التوكن من @BotFather بين علامتي التنصيص ""
OWNER_ID_HERE = 8360410137          # ★2  رقمك في تيليجرام (أرقام فقط، بدون تنصيص)

TELEGRAM_API_ID_HERE = 0   # ★3  اختياري: API_ID من my.telegram.org (أرقام)
TELEGRAM_API_HASH_HERE = ""  # ★4  اختياري: API_HASH بجانب ★3 (بين "")

# ★3 و ★4 لازمين فقط لميزة «فحص حسابات تيليجرام».
# تقدر تتركهم فاضيين وتضبطهم من داخل البوت:
#   لوحة الإدارة ← 🕵️ حسابات تيليجرام ← ⚙️ ضبط API_ID / API_HASH
# ═══════════════════════════════════════════════════════════════════

_INLINE_BOT_TOKEN = BOT_TOKEN_HERE
_INLINE_OWNER_ID = OWNER_ID_HERE
_INLINE_TG_API_ID = TELEGRAM_API_ID_HERE
_INLINE_TG_API_HASH = TELEGRAM_API_HASH_HERE


# ======================================================================
#  الوحدة: app/const.py
# ======================================================================
"""ثوابت المشروع."""

# صلاحيات لوحة الإدارة
PERMS: dict[str, str] = {
    "stats": "📊 الإحصائيات",
    "users": "👥 المستخدمون",
    "admins": "🛡 المديرون",
    "broadcast": "📢 الإذاعة",
    "catalog": "🗂 الأقسام والمنتجات",
    "buttons": "🔘 الأزرار",
    "orders": "🧾 الطلبات والمبيعات",
    "recharges": "💳 طلبات الشحن",
    "payments": "🏦 وسائل الدفع",
    "welcome": "🎁 رسالة الترحيب",
    "channels": "📡 قنوات الاشتراك",
    "apis": "🔌 واجهات API",
    "ledger": "💰 السجل المالي",
    "settings": "🧰 الإعدادات",
    "audit": "🗒 سجل التدقيق",
}

ALL_PERMS = list(PERMS.keys())

# أنواع إجراءات الأزرار
BUTTON_ACTIONS = {
    "section": "فتح قسم",
    "wallet": "المحفظة",
    "recharge": "شحن الرصيد",
    "support": "الدعم الفني",
    "stats": "الإحصائيات",
    "url": "رابط خارجي",
}

# أنواع أقسام المتجر
SECTION_ACTIONS = {
    "products": "منتجات",
    "numbers": "بيع أرقام",
    "recharge": "شحن الرصيد",
    "support": "الدعم الفني",
    "stats": "الإحصائيات",
}

# أنماط التسليم
STOCK_MODES = {
    "items": "عناصر مخزون (سطر لكل عنصر)",
    "text": "نص/رابط ثابت",
    "file": "ملف/صورة/فيديو",
}


# ======================================================================
#  الوحدة: config.py
# ======================================================================
"""
إعدادات المشروع - UNIQUE MARKET
عدّل القيم هنا أو ضعها في ملف .env بجانب main.py
"""
# ╔═══════════════════════════════════════════════════════════════════════╗
# ║        ✏️✏️   عدّل السطرين اللي عليهم ★  تحت — وبس هدول  ✏️✏️         ║
# ║                                                                       ║
# ║   ★1  BOT_TOKEN_HERE = التوكن من @BotFather (بين علامتي التنصيص "")   ║
# ║   ★2  OWNER_ID_HERE  = آي دي حسابك من @userinfobot (أرقام فقط)        ║
# ║                                                                       ║
# ║   الشكل بس:  BOT_TOKEN_HERE = "123456789:AAHxxxxxxxxxxxxxxxxxxxxx"    ║
# ║              OWNER_ID_HERE  = 123456789                               ║
# ╚═══════════════════════════════════════════════════════════════════════╝

BOT_TOKEN_HERE = _INLINE_BOT_TOKEN
OWNER_ID_HERE = _INLINE_OWNER_ID

# ★3 و ★4 (اختياريان) — لفحص حسابات تيليجرام عبر Telethon.
# تقدر تتركهم فاضيين وتضبطهم من لوحة الإدارة ← «🕵️ حسابات تيليجرام».
TELEGRAM_API_ID_HERE = _INLINE_TG_API_ID
TELEGRAM_API_HASH_HERE = _INLINE_TG_API_HASH

import json
import os
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = Path(os.getenv("DATA_DIR") or (BASE_DIR / "data"))

# ملف يُحفظ فيه التوكن والآي دي تلقائياً بعد إدخالهما أول مرة
CREDENTIALS_FILE = Path(os.getenv("CREDENTIALS_FILE") or (BASE_DIR / "bot_config.json"))

# --- تحميل ملف .env إن وجد (اختياري) ---
try:
    from dotenv import load_dotenv

    load_dotenv(BASE_DIR / ".env")
except Exception:
    pass


def _credential_from_file(name: str) -> str:
    """قراءة قيمة محفوظة سابقاً (بعد إدخالها من داخل البوت)."""
    try:
        if CREDENTIALS_FILE.exists():
            data = json.loads(CREDENTIALS_FILE.read_text(encoding="utf-8") or "{}")
            return str(data.get(name) or "").strip()
    except Exception:
        pass
    return ""


def token_is_valid(token: str) -> bool:
    """توكن BotFather يبدو هكذا: 123456789:AA... (35 حرفاً بعد النقطتين)."""
    return bool(re.fullmatch(r"\d{6,12}:[A-Za-z0-9_-]{30,45}", (token or "").strip()))


def _read_credentials() -> dict:
    """قراءة كل ما حُفظ في bot_config.json (دون رمي أخطاء)."""
    try:
        if CREDENTIALS_FILE.exists():
            data = json.loads(CREDENTIALS_FILE.read_text(encoding="utf-8") or "{}")
            return data if isinstance(data, dict) else {}
    except Exception:  # noqa: BLE001
        pass
    return {}


def save_credentials(token: str, owner_id: int) -> bool:
    """حفظ التوكن والآي دي حتى لا يُطلبا في كل تشغيل (دون مسح الإعدادات الأخرى)."""
    try:
        data = _read_credentials()
        data["BOT_TOKEN"] = token.strip()
        data["OWNER_ID"] = int(owner_id)
        CREDENTIALS_FILE.write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        try:
            os.chmod(str(CREDENTIALS_FILE), 0o600)
        except Exception:
            pass
        return True
    except Exception as exc:  # noqa: BLE001
        print(f"⚠️ تعذّر حفظ بيانات الدخول: {type(exc).__name__}: {exc}")
        return False


def save_extra(name: str, value) -> bool:
    """
    حفظ إعداد إضافي في bot_config.json دون المساس بالتوكن أو الآي دي
    (يُستخدم مثلاً لحفظ API_ID/API_HASH الخاص بـ Telethon من داخل البوت).
    """
    try:
        data = _read_credentials()
        data[str(name)] = value
        CREDENTIALS_FILE.write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        try:
            os.chmod(str(CREDENTIALS_FILE), 0o600)
        except Exception:
            pass
        return True
    except Exception:  # noqa: BLE001
        return False


def _int(name: str, default: int = 0) -> int:
    try:
        return int(str(os.getenv(name, "") or default).strip())
    except (ValueError, TypeError):
        return default


def _float(name: str, default: float) -> float:
    try:
        return float(str(os.getenv(name, "") or default).strip())
    except (ValueError, TypeError):
        return default


# ============ الإعدادات الأساسية ============

# توكن البوت من @BotFather — ترتيب البحث:
#   1) BOT_TOKEN_HERE في أعلى هذا الملف (★1)
#   2) متغير البيئة / ملف .env   3) ملف bot_config.json (يُحفظ بعد الإدخال)
BOT_TOKEN: str = (
    str(BOT_TOKEN_HERE or "").strip()
    or os.getenv("BOT_TOKEN")
    or _credential_from_file("BOT_TOKEN")
    or ""
).strip()

# آي دي المالك (رقمك في تيليجرام) - من @userinfobot
OWNER_ID: int = (
    int(OWNER_ID_HERE or 0)
    or _int("OWNER_ID", 0)
    or int(_credential_from_file("OWNER_ID") or 0)
)

# مسار قاعدة البيانات
DB_PATH: str = os.getenv("DB_PATH") or str(DATA_DIR / "unique_market.db")

# ============ Telethon — فحص حسابات تيليجرام ============
# ترتيب البحث عن API_ID / API_HASH:
#   1) ★3 / ★4 في أعلى هذا الملف   2) متغيرات البيئة   3) bot_config.json
TELEGRAM_API_ID: int = (
    int(globals().get("_INLINE_TG_API_ID", 0) or 0)
    or int(TELEGRAM_API_ID_HERE or 0)
    or _int("TELEGRAM_API_ID", 0)
    or int(_credential_from_file("TELEGRAM_API_ID") or 0)
)
TELEGRAM_API_HASH: str = (
    str(globals().get("_INLINE_TG_API_HASH", "") or "").strip()
    or str(TELEGRAM_API_HASH_HERE or "").strip()
    or (os.getenv("TELEGRAM_API_HASH") or "").strip()
    or _credential_from_file("TELEGRAM_API_HASH")
)

# فحص الحسابات تلقائياً عند إضافة عناصر مخزون تشبه بيانات تيليجرام
TG_AUTO_CHECK: bool = (
    str(_credential_from_file("TG_AUTO_CHECK")
        or os.getenv("TG_AUTO_CHECK") or "1").strip().lower()
    in ("1", "true", "yes", "on")
)
# تصدير جلسة StringSession بعد نجاح الدخول (تُسلَّم للمشتري مع الرقم)
TG_SAVE_SESSION: bool = (os.getenv("TG_SAVE_SESSION") or "1") == "1"
# مهلة فحص العنصر الواحد (ثانية)
TG_CHECK_TIMEOUT: int = _int("TG_CHECK_TIMEOUT", 45)
# وقفة بين عنصر وآخر (ثانية) — تفادي حظر تيليجرام
TG_CHECK_PAUSE: float = _float("TG_CHECK_PAUSE", 1.2)
# أقصى عدد عناصر تُفحص في المرة الواحدة
TG_CHECK_LIMIT: int = _int("TG_CHECK_LIMIT", 50)

# مفتاح تشفير مفاتيح API.
# لا يوجد مفتاح افتراضي ثابت: إن لم تضبط SECRET_KEY سيُنشأ ملف مفتاح عشوائي
# داخل data/secret.key بصلاحيات 600 ويُستخدم بدلاً منه.
SECRET_KEY: str = (os.getenv("SECRET_KEY") or "").strip()

# اسم العملة الداخلية
CURRENCY: str = os.getenv("CURRENCY") or "USDT"

# اللغة الافتراضية: ar أو en
DEFAULT_LANG: str = (os.getenv("DEFAULT_LANG") or "ar").strip().lower()

# تأخير بين رسائل الإذاعة (ثانية) لتجنب الحظر
BROADCAST_DELAY: float = _float("BROADCAST_DELAY", 0.07)

# اسم المتجر
STORE_NAME: str = os.getenv("STORE_NAME") or "UNIQUE MARKET"

# هل يتم التحقق من الاشتراك الإجباري تلقائياً عند /start
AUTO_CHECK_SUB: bool = (os.getenv("AUTO_CHECK_SUB") or "1") == "1"

LOG_LEVEL: str = os.getenv("LOG_LEVEL") or "INFO"

# ============ حدود المبالغ (كل المبالغ داخلية = أجزاء من المئة) ============
MIN_AMOUNT_CENTS: int = _int("MIN_AMOUNT_CENTS", 100)              # 1.00
MAX_AMOUNT_CENTS: int = _int("MAX_AMOUNT_CENTS", 200_000_000)      # 2,000,000.00
AMOUNT_DECIMALS: int = 2

# ============ CAPTCHA ============
CAPTCHA_TTL: int = _int("CAPTCHA_TTL", 300)          # صلاحية السؤال (ثانية)
CAPTCHA_TRIES: int = _int("CAPTCHA_TRIES", 3)        # محاولات قبل التجميد
CAPTCHA_COOLDOWN: int = _int("CAPTCHA_COOLDOWN", 120)  # تجميد بعد استنفاد المحاولات

# ============ الاشتراك الإجباري ============
FORCE_SUB_RECHECK: int = _int("FORCE_SUB_RECHECK", 1800)  # إعادة فحص كل 30 دقيقة

# ============ تكاملات API ============
API_TIMEOUT: int = _int("API_TIMEOUT", 20)
API_RETRIES: int = _int("API_RETRIES", 2)       # عدد إعادات المحاولة
API_BACKOFF: float = _float("API_BACKOFF", 1.5)  # مضاعف الانتظار بين المحاولات

# ============ النسخ الاحتياطي ============
DB_BACKUP_KEEP: int = _int("DB_BACKUP_KEEP", 10)


# ======================================================================
#  وكيل الإعدادات (يجعل config.X يعمل داخل الملف الواحد)
# ======================================================================
class _ConfigProxy:
    def __getattr__(self, name):
        try:
            return globals()[name]
        except KeyError:
            raise AttributeError(name)

    def __setattr__(self, name, value):
        globals()[name] = value


config = _ConfigProxy()


# ======================================================================
#  الوحدة: app/security.py
# ======================================================================
"""
تشفير مفاتيح API: تشفير موثّق (Fernet = AES-128-CBC + HMAC-SHA256).

- يستخدم مكتبة cryptography إن كانت مثبّتة.
- وإذا لم تكن متوفرة (مثل بعض نسخ Pydroid) يستخدم تنفيذاً داخلياً متوافقاً
  100% مع صيغة Fernet القياسية (تم اختباره مقابل مكتبة cryptography).
- لا يوجد مفتاح افتراضي ثابت: المفتاح من متغير البيئة SECRET_KEY،
  وإلا يُنشأ مفتاح عشوائي مرة واحدة في data/secret.key.
- يقرأ المفاتيح القديمة بصيغة enc:v1: ويرقّيها تلقائياً إلى enc:v2:.
"""

import base64
import hashlib
import hmac
import os
import re
import struct
import time
from pathlib import Path
from typing import Optional


_PREFIX_V2 = "enc:v2:"
_PREFIX_V1 = "enc:v1:"

# ---------------------------------------------------------------------------
#  إدارة المفتاح
# ---------------------------------------------------------------------------


def _load_or_create_key() -> bytes:
    """يعيد مفتاح Fernet (32 بايت) من SECRET_KEY أو من ملف محلي آمن."""
    raw = (SECRET_KEY or "").strip()
    if raw:
        return _normalize_key(raw)

    key_file = Path(DATA_DIR) / "secret.key"
    try:
        if key_file.exists():
            content = key_file.read_text(encoding="utf-8").strip()
            if content:
                return _normalize_key(content)
        key_file.parent.mkdir(parents=True, exist_ok=True)
        new_key = base64.urlsafe_b64encode(os.urandom(32))
        fd = os.open(str(key_file), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "wb") as fh:
            fh.write(new_key)
        try:
            os.chmod(str(key_file), 0o600)
        except Exception:
            pass
        print(
            "⚠️  SECRET_KEY غير مضبوط — أُنشئ مفتاح محلي في data/secret.key.\n"
            "    لحماية أفضل: ضع SECRET_KEY في ملف .env (سلسلة عشوائية طويلة).\n"
            "    مهم: إذا فقدت هذا الملف لن يمكن قراءة مفاتيح API المخزّنة."
        )
        return _normalize_key(new_key.decode("ascii"))
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(f"تعذّر تجهيز مفتاح التشفير: {type(exc).__name__}") from exc


def _normalize_key(raw: str) -> bytes:
    """
    يقبل:
      - مفتاح Fernet الجاهز (44 حرف base64) — يُستخدم كما هو.
      - أي نص آخر — يُشتق منه مفتاح 32 بايت عبر SHA-256.
    """
    raw = raw.strip()
    try:
        decoded = base64.urlsafe_b64decode(raw.encode("ascii"))
        if len(decoded) == 32:
            return decoded
    except Exception:
        pass
    return hashlib.sha256(raw.encode("utf-8")).digest()


_KEY: bytes = _load_or_create_key()


# ---------------------------------------------------------------------------
#  تنفيذ Fernet القياسي (احتياطي بدون أي مكتبة خارجية)
# ---------------------------------------------------------------------------

_SBOX = [
    0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
    0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0, 0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0,
    0xb7, 0xfd, 0x93, 0x26, 0x36, 0x3f, 0xf7, 0xcc, 0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15,
    0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a, 0x07, 0x12, 0x80, 0xe2, 0xeb, 0x27, 0xb2, 0x75,
    0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0, 0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84,
    0x53, 0xd1, 0x00, 0xed, 0x20, 0xfc, 0xb1, 0x5b, 0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf,
    0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85, 0x45, 0xf9, 0x02, 0x7f, 0x50, 0x3c, 0x9f, 0xa8,
    0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5, 0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2,
    0xcd, 0x0c, 0x13, 0xec, 0x5f, 0x97, 0x44, 0x17, 0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73,
    0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88, 0x46, 0xee, 0xb8, 0x14, 0xde, 0x5e, 0x0b, 0xdb,
    0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c, 0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79,
    0xe7, 0xc8, 0x37, 0x6d, 0x8d, 0xd5, 0x4e, 0xa9, 0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08,
    0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6, 0xe8, 0xdd, 0x74, 0x1f, 0x4b, 0xbd, 0x8b, 0x8a,
    0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e, 0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e,
    0xe1, 0xf8, 0x98, 0x11, 0x69, 0xd9, 0x8e, 0x94, 0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf,
    0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68, 0x41, 0x99, 0x2d, 0x0f, 0xb0, 0x54, 0xbb, 0x16,
]
_INV_SBOX = [0] * 256
for _i, _v in enumerate(_SBOX):
    _INV_SBOX[_v] = _i

_RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]


def _xtime(a: int) -> int:
    a <<= 1
    if a & 0x100:
        a = (a ^ 0x1B) & 0xFF
    return a


def _mul(a: int, b: int) -> int:
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        a = _xtime(a)
        b >>= 1
    return result


def _expand_key(key: bytes) -> list:
    if len(key) != 16:
        raise ValueError("AES-128 key must be 16 bytes")
    words = [list(key[i * 4:i * 4 + 4]) for i in range(4)]
    for i in range(4, 44):
        temp = list(words[i - 1])
        if i % 4 == 0:
            temp = temp[1:] + temp[:1]
            temp = [_SBOX[b] for b in temp]
            temp[0] ^= _RCON[i // 4 - 1]
        words.append([words[i - 4][j] ^ temp[j] for j in range(4)])
    return [sum(words[r * 4:r * 4 + 4], []) for r in range(11)]


def _add_round_key(state, rk):
    return [[state[r][c] ^ rk[r + 4 * c] for c in range(4)] for r in range(4)]


def _sub_bytes(state, box):
    return [[box[state[r][c]] for c in range(4)] for r in range(4)]


def _shift_rows(state, inverse=False):
    out = [[0] * 4 for _ in range(4)]
    for r in range(4):
        for c in range(4):
            shift = (c - r) % 4 if inverse else (c + r) % 4
            out[r][c] = state[r][shift]
    return out


def _mix_columns(state, inverse=False):
    m = ((14, 11, 13, 9), (9, 14, 11, 13), (13, 9, 14, 11), (11, 13, 9, 14)) if inverse \
        else ((2, 3, 1, 1), (1, 2, 3, 1), (1, 1, 2, 3), (3, 1, 1, 2))
    out = [[0] * 4 for _ in range(4)]
    for c in range(4):
        col = [state[r][c] for r in range(4)]
        for r in range(4):
            out[r][c] = (_mul(col[0], m[r][0]) ^ _mul(col[1], m[r][1]) ^
                         _mul(col[2], m[r][2]) ^ _mul(col[3], m[r][3]))
    return out


def _aes_encrypt_block(block: bytes, rks: list) -> bytes:
    state = [[block[r + 4 * c] for c in range(4)] for r in range(4)]
    state = _add_round_key(state, rks[0])
    for rnd in range(1, 10):
        state = _sub_bytes(state, _SBOX)
        state = _shift_rows(state)
        state = _mix_columns(state)
        state = _add_round_key(state, rks[rnd])
    state = _sub_bytes(state, _SBOX)
    state = _shift_rows(state)
    state = _add_round_key(state, rks[10])
    return bytes(state[r][c] for c in range(4) for r in range(4))


def _aes_decrypt_block(block: bytes, rks: list) -> bytes:
    state = [[block[r + 4 * c] for c in range(4)] for r in range(4)]
    state = _add_round_key(state, rks[10])
    for rnd in range(9, 0, -1):
        state = _shift_rows(state, inverse=True)
        state = _sub_bytes(state, _INV_SBOX)
        state = _add_round_key(state, rks[rnd])
        state = _mix_columns(state, inverse=True)
    state = _shift_rows(state, inverse=True)
    state = _sub_bytes(state, _INV_SBOX)
    state = _add_round_key(state, rks[0])
    return bytes(state[r][c] for c in range(4) for r in range(4))


def _pkcs7_pad(data: bytes) -> bytes:
    pad = 16 - (len(data) % 16)
    return data + bytes([pad]) * pad


def _pkcs7_unpad(data: bytes) -> bytes:
    if not data or len(data) % 16:
        raise ValueError("bad padding")
    pad = data[-1]
    if pad < 1 or pad > 16 or data[-pad:] != bytes([pad]) * pad:
        raise ValueError("bad padding")
    return data[:-pad]


def _cbc_encrypt(key: bytes, iv: bytes, data: bytes) -> bytes:
    rks = _expand_key(key)
    data = _pkcs7_pad(data)
    prev, out = iv, b""
    for i in range(0, len(data), 16):
        block = bytes(a ^ b for a, b in zip(data[i:i + 16], prev))
        prev = _aes_encrypt_block(block, rks)
        out += prev
    return out


def _cbc_decrypt(key: bytes, iv: bytes, data: bytes) -> bytes:
    rks = _expand_key(key)
    prev, out = iv, b""
    for i in range(0, len(data), 16):
        block = data[i:i + 16]
        dec = _aes_decrypt_block(block, rks)
        out += bytes(a ^ b for a, b in zip(dec, prev))
        prev = block
    return _pkcs7_unpad(out)


def _fernet_encrypt(plain: bytes, key: bytes) -> str:
    sign_key, enc_key = key[:16], key[16:]
    iv = os.urandom(16)
    cipher = _cbc_encrypt(enc_key, iv, plain)
    stamp = struct.pack(">Q", int(time.time()))
    body = b"\x80" + stamp + iv + cipher
    tag = hmac.new(sign_key, body, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(body + tag).decode("ascii")


def _fernet_decrypt(token: str, key: bytes) -> bytes:
    sign_key, enc_key = key[:16], key[16:]
    raw = base64.urlsafe_b64decode(token.encode("ascii"))
    if len(raw) < 1 + 8 + 16 + 32:
        raise ValueError("token too short")
    body, tag = raw[:-32], raw[-32:]
    expected = hmac.new(sign_key, body, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        raise ValueError("bad signature")
    iv = body[9:25]
    cipher = body[25:]
    return _cbc_decrypt(enc_key, iv, cipher)


# استخدام cryptography إن توفّرت (أسرع)، وإلا التنفيذ الداخلي المتوافق
try:  # pragma: no cover - يعتمد على البيئة
    from cryptography.fernet import Fernet as _Fernet
    from cryptography.fernet import InvalidToken as _InvalidToken

    _IMPL = "cryptography"

    def _v2_encrypt(plain: str) -> str:
        return _Fernet(base64.urlsafe_b64encode(_KEY)).encrypt(plain.encode("utf-8")).decode("ascii")

    def _v2_decrypt(token: str) -> str:
        return _Fernet(base64.urlsafe_b64encode(_KEY)).decrypt(token.encode("ascii")).decode("utf-8")

except Exception:  # noqa: BLE001
    _IMPL = "builtin-fernet"

    def _v2_encrypt(plain: str) -> str:
        return _fernet_encrypt(plain.encode("utf-8"), _KEY)

    def _v2_decrypt(token: str) -> str:
        return _fernet_decrypt(token, _KEY).decode("utf-8")


# ---------------------------------------------------------------------------
#  الواجهة العامة
# ---------------------------------------------------------------------------


def encrypt(plain: Optional[str]) -> Optional[str]:
    """تشفير نص حسّاس. None/"" يُعاد كما هو."""
    if plain is None or plain == "":
        return plain
    return _PREFIX_V2 + _v2_encrypt(str(plain))


def decrypt(token: Optional[str]) -> Optional[str]:
    """فك التشفير، مع دعم الصيغة القديمة enc:v1: والنص غير المشفّر."""
    if not token:
        return token
    token = str(token)
    if token.startswith(_PREFIX_V2):
        try:
            return _v2_decrypt(token[len(_PREFIX_V2):])
        except Exception:
            return ""
    if token.startswith(_PREFIX_V1):
        return _decrypt_v1(token[len(_PREFIX_V1):])
    return token  # نص قديم غير مشفّر


def _decrypt_v1(payload: str) -> str:
    """فك تشفير الصيغة القديمة (stream) للترقية فقط."""
    try:
        raw = base64.urlsafe_b64decode(payload.encode("ascii"))
        nonce, ct = raw[:8], raw[8:]
        key = hashlib.sha256((SECRET_KEY or "legacy").encode("utf-8")).digest()
        out, counter = b"", 0
        while len(out) < len(ct):
            out += hashlib.sha256(key + nonce + counter.to_bytes(4, "big")).digest()
            counter += 1
        return bytes(a ^ b for a, b in zip(ct, out[:len(ct)])).decode("utf-8")
    except Exception:
        return ""


def needs_upgrade(token: Optional[str]) -> bool:
    if not token:
        return False
    token = str(token)
    return not token.startswith(_PREFIX_V2)


def migrate(token: Optional[str]) -> Optional[str]:
    """يرقّي أي قيمة قديمة إلى صيغة enc:v2: (يُستخدم عند القراءة/الكتابة)."""
    if not token:
        return token
    plain = decrypt(token)
    if plain == "" and needs_upgrade(token):
        return token  # تعذّر الفك — لا نخسر القيمة القديمة
    return encrypt(plain)


def mask(secret: Optional[str], keep: int = 4) -> str:
    """إخفاء المفتاح للعرض: يظهر آخر 4 أحرف فقط."""
    if not secret:
        return "—"
    s = str(secret)
    if len(s) <= keep:
        return "*" * len(s)
    return "*" * (len(s) - keep) + s[-keep:]


_SECRET_PATTERNS = [
    re.compile(r"(Bearer\s+)[A-Za-z0-9._\-]{6,}", re.I),
    re.compile(r"(api[_-]?key[\"'=:\s]+)[A-Za-z0-9._\-]{6,}", re.I),
    re.compile(r"(token[\"'=:\s]+)[A-Za-z0-9._\-]{6,}", re.I),
    re.compile(r"([?&](?:key|token|api_key|apikey|access_token)=)[^&\s]+", re.I),
]


def sanitize(text: Optional[str], limit: int = 300) -> str:
    """تنظيف أي نص خطأ قبل تسجيله أو عرضه: إخفاء المفاتيح والرموز."""
    if not text:
        return ""
    out = str(text)
    for pattern in _SECRET_PATTERNS:
        out = pattern.sub(lambda m: m.group(1) + "***", out)
    out = re.sub(r"https?://[^\s\"']+", lambda m: _strip_query(m.group(0)), out)
    return out[:limit]


def _strip_query(url: str) -> str:
    return url.split("?", 1)[0]


def crypto_info() -> dict:
    """معلومات تشخيصية تظهر في لوحة الإدارة (بدون كشف المفتاح)."""
    return {
        "impl": _IMPL,
        "key_fingerprint": hashlib.sha256(_KEY).hexdigest()[:8],
        "key_source": "env" if SECRET_KEY else "data/secret.key",
    }


# ======================================================================
#  الوحدة: app/db.py
# ======================================================================
"""
طبقة قاعدة البيانات - SQLite
كل الوصول للقاعدة يمر من هنا، مع قفل (lock) واحد لتفادي تعارض العمليات.

إصدار المخطط: 2
- معاملات ذرّية (BEGIN IMMEDIATE) + دعم الاستدعاء المتداخل.
- أرقام مرجعية فريدة لكل حركة مالية (transactions.ref).
- مفاتيح منع التكرار (idempotency) للشراء والموافقات.
- نسخة احتياطية تلقائية قبل أي ترقية للمخطط.
"""

import asyncio
import json
import os
import shutil
import sqlite3
import threading
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Optional


SCHEMA_VERSION = 3

# ============================ المخطط ============================

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    tg_id          INTEGER NOT NULL UNIQUE,
    username       TEXT,
    first_name     TEXT,
    lang           TEXT NOT NULL DEFAULT 'ar',
    is_verified    INTEGER NOT NULL DEFAULT 0,
    verified_at    TEXT,
    last_sub_check TEXT,
    captcha_code   TEXT,
    is_banned      INTEGER NOT NULL DEFAULT 0,
    ban_reason     TEXT,
    created_at     TEXT,
    last_seen      TEXT
);

CREATE TABLE IF NOT EXISTS admins (
    tg_id       INTEGER PRIMARY KEY,
    role        TEXT NOT NULL DEFAULT 'manager',
    perms       TEXT NOT NULL DEFAULT '[]',
    added_by    INTEGER,
    created_at  TEXT
);

CREATE TABLE IF NOT EXISTS wallets (
    user_id     INTEGER PRIMARY KEY,
    balance     INTEGER NOT NULL DEFAULT 0,
    updated_at  TEXT,
    CHECK (balance >= 0)
);

CREATE TABLE IF NOT EXISTS transactions (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    ref           TEXT,
    idem          TEXT,
    user_id       INTEGER NOT NULL,
    delta         INTEGER NOT NULL,
    balance_after INTEGER NOT NULL,
    type          TEXT NOT NULL,
    ref_type      TEXT,
    ref_id        INTEGER,
    note          TEXT,
    created_at    TEXT
);

CREATE TABLE IF NOT EXISTS settings (
    key   TEXT PRIMARY KEY,
    value TEXT
);

CREATE TABLE IF NOT EXISTS sections (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    code        TEXT NOT NULL UNIQUE,
    title_ar    TEXT NOT NULL,
    title_en    TEXT NOT NULL,
    emoji       TEXT DEFAULT '',
    custom_emoji TEXT,
    action      TEXT NOT NULL DEFAULT 'products',
    sort        INTEGER NOT NULL DEFAULT 100,
    is_active   INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS buttons (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    title_ar     TEXT NOT NULL,
    title_en     TEXT NOT NULL,
    emoji        TEXT DEFAULT '',
    custom_emoji TEXT,
    action       TEXT NOT NULL DEFAULT 'section',
    payload      TEXT,
    row          INTEGER NOT NULL DEFAULT 0,
    sort         INTEGER NOT NULL DEFAULT 100,
    is_active    INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS products (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    section_id    INTEGER NOT NULL,
    title         TEXT NOT NULL,
    title_en      TEXT,
    description   TEXT,
    desc_en       TEXT,
    price         INTEGER NOT NULL,
    stock_mode    TEXT NOT NULL DEFAULT 'text',
    stock         INTEGER NOT NULL DEFAULT -1,
    delivery_text TEXT,
    file_id       TEXT,
    file_type     TEXT,
    api_id        INTEGER,
    is_active     INTEGER NOT NULL DEFAULT 1,
    sort          INTEGER NOT NULL DEFAULT 100,
    created_at    TEXT
);

CREATE TABLE IF NOT EXISTS product_stock (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id  INTEGER NOT NULL,
    payload     TEXT NOT NULL,
    order_id    INTEGER,
    created_at  TEXT,
    reserved_at TEXT
);

CREATE TABLE IF NOT EXISTS orders (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    ref           TEXT,
    idem          TEXT,
    user_id       INTEGER NOT NULL,
    product_id    INTEGER NOT NULL,
    section_id    INTEGER,
    title         TEXT,
    unit_price    INTEGER NOT NULL,
    total         INTEGER NOT NULL,
    status        TEXT NOT NULL DEFAULT 'pending',
    delivered     TEXT,
    stock_item_id INTEGER,
    fail_reason   TEXT,
    api_state     TEXT,
    created_at    TEXT,
    delivered_at  TEXT
);

CREATE TABLE IF NOT EXISTS recharge_requests (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    ref          TEXT,
    user_id      INTEGER NOT NULL,
    method_id    INTEGER,
    method_title TEXT,
    amount       INTEGER NOT NULL,
    proof        TEXT,
    proof_type   TEXT,
    status       TEXT NOT NULL DEFAULT 'pending',
    admin_id     INTEGER,
    note         TEXT,
    tx_ref       TEXT,
    created_at   TEXT,
    decided_at   TEXT
);

CREATE TABLE IF NOT EXISTS payment_methods (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT NOT NULL,
    title_en   TEXT,
    details    TEXT,
    details_en TEXT,
    emoji      TEXT DEFAULT '',
    min_amount INTEGER NOT NULL DEFAULT 100,
    max_amount INTEGER NOT NULL DEFAULT 100000000,
    is_active  INTEGER NOT NULL DEFAULT 1,
    sort       INTEGER NOT NULL DEFAULT 100
);

CREATE TABLE IF NOT EXISTS number_requests (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    ref        TEXT,
    user_id    INTEGER NOT NULL,
    phone      TEXT NOT NULL,
    extra      TEXT,
    price      INTEGER,
    status     TEXT NOT NULL DEFAULT 'pending',
    admin_id   INTEGER,
    note       TEXT,
    tx_ref     TEXT,
    created_at TEXT,
    decided_at TEXT
);

CREATE TABLE IF NOT EXISTS force_channels (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    chat_id     TEXT NOT NULL,
    title       TEXT,
    invite_link TEXT,
    sort        INTEGER NOT NULL DEFAULT 100,
    is_active   INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS api_integrations (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL,
    base_url    TEXT,
    api_key     TEXT,
    headers     TEXT,
    is_active   INTEGER NOT NULL DEFAULT 1,
    last_status TEXT,
    last_error  TEXT,
    created_at  TEXT
);

CREATE TABLE IF NOT EXISTS api_calls (
    order_id   INTEGER PRIMARY KEY,
    status     TEXT,
    item       TEXT,
    error      TEXT,
    attempts   INTEGER NOT NULL DEFAULT 0,
    created_at TEXT,
    updated_at TEXT
);

CREATE TABLE IF NOT EXISTS captchas (
    tg_id       INTEGER PRIMARY KEY,
    token       TEXT NOT NULL,
    answer_hash TEXT NOT NULL,
    options     TEXT NOT NULL,
    expires_at  REAL NOT NULL,
    tries       INTEGER NOT NULL DEFAULT 0,
    blocked_until REAL NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS purchase_intents (
    token      TEXT PRIMARY KEY,
    user_id    INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    used       INTEGER NOT NULL DEFAULT 0,
    created_at TEXT,
    expires_at REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS admin_log (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    admin_id   INTEGER,
    action     TEXT,
    details    TEXT,
    created_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_tx_user ON transactions(user_id);
CREATE INDEX IF NOT EXISTS idx_orders_user ON orders(user_id);
CREATE INDEX IF NOT EXISTS idx_stock_product ON product_stock(product_id, order_id);
CREATE INDEX IF NOT EXISTS idx_recharge_status ON recharge_requests(status);
"""

# تُنشأ بعد الترقية (لأن الجداول القديمة لا تحتوي هذه الأعمدة قبل ALTER)
UNIQUE_INDEXES = (
    "CREATE UNIQUE INDEX IF NOT EXISTS ux_tx_ref ON transactions(ref)",
    "CREATE UNIQUE INDEX IF NOT EXISTS ux_tx_idem ON transactions(idem)",
    "CREATE UNIQUE INDEX IF NOT EXISTS ux_orders_ref ON orders(ref)",
    "CREATE UNIQUE INDEX IF NOT EXISTS ux_orders_idem ON orders(idem)",
    "CREATE UNIQUE INDEX IF NOT EXISTS ux_recharge_ref ON recharge_requests(ref)",
    "CREATE UNIQUE INDEX IF NOT EXISTS ux_number_ref ON number_requests(ref)",
)

DEFAULT_SETTINGS = {
    "store_name": "UNIQUE MARKET",
    "currency": "USDT",
    "maintenance": "0",
    "maintenance_text_ar": (
        "🛠 <b>المتجر تحت الصيانة</b>\n\n"
        "نعمل حالياً على تحديث المتجر، سنعود خلال وقت قصير.\n"
        "شكراً لتفهمك 🌹"
    ),
    "maintenance_text_en": (
        "🛠 <b>Store under maintenance</b>\n\n"
        "We are updating the store, we'll be back shortly.\n"
        "Thanks for your patience 🌹"
    ),
    "support_username": "",
    "updates_channel": "",
    "welcome_type": "text",
    "welcome_text": (
        "🛍 <b>مرحباً بك في UNIQUE MARKET</b>\n\n"
        "متجرك الموثوق للخدمات الرقمية:\n"
        "• Steam App Services\n"
        "• Discord App Services\n"
        "• حسابات تيليجرام\n"
        "• إيميلات موثوقة\n\n"
        "اختر من القائمة بالأسفل 👇"
    ),
    "welcome_text_en": (
        "🛍 <b>Welcome to UNIQUE MARKET</b>\n\n"
        "Your trusted digital services store:\n"
        "• Steam App Services\n"
        "• Discord App Services\n"
        "• Telegram Accounts\n"
        "• Trusted Emails\n\n"
        "Choose from the menu below 👇"
    ),
    "welcome_file_id": "",
    "welcome_caption": "",
    "welcome_caption_en": "",
    "captcha_enabled": "1",
    "force_sub_enabled": "1",
    "public_stats": "1",
    "min_recharge": "100",
}


def now_str() -> str:
    """الوقت الحالي بصيغة نصية."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def new_ref(prefix: str = "TX") -> str:
    """رقم مرجعي فريد لكل عملية: TX-20260101-4F3A9C21."""
    stamp = datetime.now().strftime("%Y%m%d")
    return f"{prefix}-{stamp}-{uuid.uuid4().hex[:8].upper()}"


# ============================ الكلاس ============================


class Database:
    def __init__(self, path: str = DB_PATH, auto_migrate: bool = True):
        self.path = path
        Path(os.path.dirname(os.path.abspath(path)) or ".").mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._local = threading.local()
        self.conn = sqlite3.connect(path, check_same_thread=False, isolation_level=None)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.execute("PRAGMA synchronous=NORMAL")
        self.conn.execute("PRAGMA busy_timeout=8000")
        self.conn.execute("PRAGMA foreign_keys=ON")
        self.init_schema()
        if auto_migrate:
            self.migrate()

    # ---------- تهيئة ----------
    def init_schema(self) -> None:
        with self._lock:
            fresh = self.conn.execute(
                "SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name='users'"
            ).fetchone()[0] == 0
            self.conn.executescript(SCHEMA)
            if fresh:
                for stmt in UNIQUE_INDEXES:
                    self.conn.execute(stmt)
                self.conn.execute(f"PRAGMA user_version={SCHEMA_VERSION}")
            for key, value in DEFAULT_SETTINGS.items():
                self.conn.execute(
                    "INSERT OR IGNORE INTO settings(key, value) VALUES(?, ?)", (key, value)
                )
            self._seed()

    def _seed(self) -> None:
        """بيانات البداية: الأقسام والأزرار (تُنشأ مرة واحدة فقط)."""
        has_sections = self.conn.execute("SELECT COUNT(*) c FROM sections").fetchone()["c"]
        if not has_sections:
            sections = [
                ("steam", "خدمات ستيم", "Steam App Services", "🎮", "products", 10),
                ("discord", "خدمات ديسكورد", "Discord App Services", "💬", "products", 20),
                ("numbers", "حسابات تيليجرام", "Telegram Accounts", "📱", "products", 30),
                ("emails", "شراء إيميلات", "Buy Emails", "📧", "products", 40),
            ]
            for code, ar, en, emoji, action, sort in sections:
                self.conn.execute(
                    "INSERT OR IGNORE INTO sections(code, title_ar, title_en, emoji, action, sort)"
                    " VALUES(?,?,?,?,?,?)",
                    (code, ar, en, emoji, action, sort),
                )

        has_buttons = self.conn.execute("SELECT COUNT(*) c FROM buttons").fetchone()["c"]
        if not has_buttons:
            buttons = [
                ("خدمات ستيم", "Steam App Services", "🎮", "section", "steam", 10),
                ("خدمات ديسكورد", "Discord App Services", "💬", "section", "discord", 20),
                ("حسابات تيليجرام", "Telegram Accounts", "📱", "section", "numbers", 30),
                ("شراء إيميلات", "Buy Emails", "📧", "section", "emails", 40),
                ("المحفظة", "My Wallet", "💰", "wallet", None, 50),
                ("شحن الرصيد", "Recharge Balance", "💳", "recharge", None, 60),
                ("الدعم الفني", "Technical Support", "🆘", "support", None, 70),
                ("إحصائيات البوت", "Bot Statistics", "📊", "stats", None, 80),
            ]
            for ar, en, emoji, action, payload, sort in buttons:
                self.conn.execute(
                    "INSERT INTO buttons(title_ar, title_en, emoji, action, payload, sort)"
                    " VALUES(?,?,?,?,?,?)",
                    (ar, en, emoji, action, payload, sort),
                )

    # ---------- الترقية والنسخ الاحتياطي ----------
    def _columns(self, table: str) -> set:
        return {r["name"] for r in self.conn.execute(f"PRAGMA table_info({table})").fetchall()}

    def backup(self, reason: str = "migration") -> Optional[str]:
        """نسخة احتياطية من ملف القاعدة قبل أي تغيير على المخطط."""
        try:
            src = Path(self.path)
            if not src.exists() or src.stat().st_size == 0:
                return None
            folder = src.parent / "backups"
            folder.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            dst = folder / f"{src.stem}_{reason}_{stamp}.db"
            with self._lock:
                self.conn.execute("PRAGMA wal_checkpoint(FULL)")
                shutil.copy2(src, dst)
            backups = sorted(folder.glob(f"{src.stem}_*.db"), key=lambda p: p.stat().st_mtime)
            if DB_BACKUP_KEEP > 0:
                for old in backups[:-DB_BACKUP_KEEP]:
                    try:
                        old.unlink()
                    except Exception:
                        pass
            return str(dst)
        except Exception as exc:  # noqa: BLE001
            print(f"⚠️ تعذّر إنشاء نسخة احتياطية: {type(exc).__name__}")
            return None

    def migrate(self) -> None:
        """ترقية المخطط مع الحفاظ على البيانات (آمنة ومتكررة)."""
        with self._lock:
            current = int(self.conn.execute("PRAGMA user_version").fetchone()[0] or 0)
            if current >= SCHEMA_VERSION:
                return
            self.backup(f"v{current}")

            additions = {
                "users": {
                    "verified_at": "TEXT",
                    "last_sub_check": "TEXT",
                },
                "transactions": {
                    "ref": "TEXT",
                    "idem": "TEXT",
                },
                "orders": {
                    "ref": "TEXT",
                    "idem": "TEXT",
                    "stock_item_id": "INTEGER",
                    "fail_reason": "TEXT",
                    "api_state": "TEXT",
                },
                "products": {"title_en": "TEXT", "desc_en": "TEXT"},
                "payment_methods": {"title_en": "TEXT", "details_en": "TEXT"},
                "product_stock": {"reserved_at": "TEXT"},
                "recharge_requests": {"ref": "TEXT", "tx_ref": "TEXT"},
                "number_requests": {"ref": "TEXT", "tx_ref": "TEXT"},
            }
            for table, cols in additions.items():
                existing = self._columns(table)
                for col, decl in cols.items():
                    if col not in existing:
                        self.conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} {decl}")

            # تعبئة الأرقام المرجعية الناقصة (قبل إنشاء الفهارس الفريدة)
            for table in ("transactions", "orders", "recharge_requests", "number_requests"):
                rows = self.conn.execute(
                    f"SELECT id FROM {table} WHERE ref IS NULL OR ref = ''"
                ).fetchall()
                for row in rows:
                    prefix = {"transactions": "TX", "orders": "ORD",
                              "recharge_requests": "RC", "number_requests": "NUM"}[table]
                    self.conn.execute(
                        f"UPDATE {table} SET ref=? WHERE id=?", (new_ref(prefix), row["id"])
                    )

            # ---- v3: تحويل قسم «بيع الأرقام» إلى «حسابات تيليجرام» تُشترى من المخزون ----
            self._upgrade_v3()

            for stmt in UNIQUE_INDEXES:
                try:
                    self.conn.execute(stmt)
                except sqlite3.Error as exc:
                    print(f"⚠️ فهرس: {exc}")

            self.conn.execute(f"PRAGMA user_version={SCHEMA_VERSION}")
            print(f"✅ تمت ترقية قاعدة البيانات إلى الإصدار {SCHEMA_VERSION}")

    def _upgrade_v3(self) -> None:
        """
        v3: عكس مسار الحسابات — بدل أن يبيع المستخدم رقمه للمتجر،
        صار المدير يعبّئ المخزون والمستخدم يشتري.
        """
        try:
            self.conn.execute("UPDATE sections SET action='products' WHERE action='numbers'")
            self.conn.execute(
                "UPDATE sections SET title_ar=?, title_en=?, emoji=?"
                " WHERE code='numbers' AND title_ar LIKE '%أرقام%'",
                ("حسابات تيليجرام", "Telegram Accounts", "📱"),
            )
            self.conn.execute(
                "UPDATE buttons SET title_ar=?, title_en=?"
                " WHERE action='section' AND payload='numbers' AND title_ar LIKE '%أرقام%'",
                ("حسابات تيليجرام", "Telegram Accounts"),
            )
            self.conn.execute(
                "UPDATE settings SET value=REPLACE(value, 'أرقام تيليجرام', 'حسابات تيليجرام')"
                " WHERE key='welcome_text'"
            )
        except sqlite3.Error as exc:
            print(f"⚠️ v3: {type(exc).__name__}")

    # ---------- دوال متزامنة داخلية ----------
    def _fetch(self, sql: str, args: tuple = ()) -> list:
        with self._lock:
            return [dict(r) for r in self.conn.execute(sql, args).fetchall()]

    def _fetchone(self, sql: str, args: tuple = ()) -> Optional[dict]:
        with self._lock:
            row = self.conn.execute(sql, args).fetchone()
            return dict(row) if row else None

    def _execute(self, sql: str, args: tuple = ()) -> int:
        with self._lock:
            cur = self.conn.execute(sql, args)
            return cur.lastrowid or 0

    def _execute_count(self, sql: str, args: tuple = ()) -> int:
        with self._lock:
            cur = self.conn.execute(sql, args)
            return int(cur.rowcount or 0)

    def _executemany(self, sql: str, seq: list) -> None:
        with self._lock:
            self.conn.executemany(sql, seq)

    def _tx(self, fn: Callable[[sqlite3.Cursor], Any]) -> Any:
        with self._lock:
            depth = getattr(self._local, "depth", 0)
            if depth:
                # معاملة متداخلة: ننفّذ داخل نفس المعاملة دون BEGIN جديد
                cur = getattr(self._local, "cursor", None)
                return fn(cur)
            cur = self.conn.cursor()
            cur.execute("BEGIN IMMEDIATE")
            self._local.depth = 1
            self._local.cursor = cur
            try:
                result = fn(cur)
                self.conn.commit()
                return result
            except Exception:
                self.conn.rollback()
                raise
            finally:
                self._local.depth = 0
                self._local.cursor = None

    # ---------- واجهة غير متزامنة ----------
    async def fetch(self, sql: str, args: tuple = ()) -> list:
        return await asyncio.to_thread(self._fetch, sql, args)

    async def fetchone(self, sql: str, args: tuple = ()) -> Optional[dict]:
        return await asyncio.to_thread(self._fetchone, sql, args)

    async def execute(self, sql: str, args: tuple = ()) -> int:
        return await asyncio.to_thread(self._execute, sql, args)

    async def execute_count(self, sql: str, args: tuple = ()) -> int:
        """ينفّذ التحديث ويعيد عدد الصفوف المتأثرة (لاستخدامه في التحقق الحقيقي)."""
        return await asyncio.to_thread(self._execute_count, sql, args)

    async def executemany(self, sql: str, seq: list) -> None:
        await asyncio.to_thread(self._executemany, sql, seq)

    async def scalar(self, sql: str, args: tuple = (), default: Any = 0) -> Any:
        row = await self.fetchone(sql, args)
        if not row:
            return default
        return list(row.values())[0]

    async def tx(self, fn: Callable[[sqlite3.Cursor], Any]) -> Any:
        return await asyncio.to_thread(self._tx, fn)

    def tx_sync(self, fn: Callable[[sqlite3.Cursor], Any]) -> Any:
        return self._tx(fn)

    # ---------- الإعدادات ----------
    async def settings(self) -> dict:
        rows = await self.fetch("SELECT key, value FROM settings")
        return {r["key"]: r["value"] for r in rows}

    async def get_setting(self, key: str, default: str = "") -> str:
        row = await self.fetchone("SELECT value FROM settings WHERE key=?", (key,))
        return row["value"] if row and row["value"] is not None else default

    async def set_setting(self, key: str, value: str) -> None:
        await self.execute(
            "INSERT INTO settings(key, value) VALUES(?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, str(value)),
        )

    # ---------- المستخدمون ----------
    async def get_or_create_user(self, tg_id: int, username: str, first_name: str) -> dict:
        def _do(cur: sqlite3.Cursor):
            cur.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,))
            row = cur.fetchone()
            if row:
                cur.execute(
                    "UPDATE users SET username=?, first_name=?, last_seen=? WHERE tg_id=?",
                    (username, first_name, now_str(), tg_id),
                )
            else:
                cur.execute(
                    "INSERT INTO users(tg_id, username, first_name, created_at, last_seen)"
                    " VALUES(?,?,?,?,?)",
                    (tg_id, username, first_name, now_str(), now_str()),
                )
                uid = cur.lastrowid
                cur.execute(
                    "INSERT OR IGNORE INTO wallets(user_id, balance, updated_at) VALUES(?,0,?)",
                    (uid, now_str()),
                )
            cur.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,))
            return dict(cur.fetchone())

        return await self.tx(_do)

    async def get_user(self, tg_id: int) -> Optional[dict]:
        return await self.fetchone("SELECT * FROM users WHERE tg_id=?", (tg_id,))

    async def set_verified(self, tg_id: int, value: bool = True) -> None:
        await self.execute(
            "UPDATE users SET is_verified=?, verified_at=?, last_sub_check=? WHERE tg_id=?",
            (1 if value else 0, now_str() if value else None, now_str(), tg_id),
        )

    # ---------- المدراء ----------
    async def get_admin(self, tg_id: int) -> Optional[dict]:
        row = await self.fetchone("SELECT * FROM admins WHERE tg_id=?", (tg_id,))
        if row:
            try:
                row["perms"] = json.loads(row["perms"] or "[]")
            except Exception:
                row["perms"] = []
        return row

    async def list_admins(self) -> list:
        return await self.fetch("SELECT * FROM admins ORDER BY role='owner' DESC, created_at")

    async def add_admin(self, tg_id: int, perms: list, added_by: int, role: str = "manager") -> None:
        await self.execute(
            "INSERT INTO admins(tg_id, role, perms, added_by, created_at) VALUES(?,?,?,?,?) "
            "ON CONFLICT(tg_id) DO UPDATE SET perms=excluded.perms, role=excluded.role",
            (tg_id, role, json.dumps(perms), added_by, now_str()),
        )

    async def remove_admin(self, tg_id: int) -> None:
        await self.execute("DELETE FROM admins WHERE tg_id=? AND role!='owner'", (tg_id,))

    async def set_admin_perms(self, tg_id: int, perms: list) -> None:
        await self.execute("UPDATE admins SET perms=? WHERE tg_id=?", (json.dumps(perms), tg_id))

    async def is_owner(self, tg_id: int) -> bool:
        row = await self.fetchone("SELECT role FROM admins WHERE tg_id=?", (tg_id,))
        return bool(row and row.get("role") == "owner")

    # ---------- سجل التدقيق ----------
    async def audit(self, admin_id: int, action: str, details: str = "") -> None:
        await self.execute(
            "INSERT INTO admin_log(admin_id, action, details, created_at) VALUES(?,?,?,?)",
            (admin_id, action, str(details)[:1500], now_str()),
        )


# نسخة واحدة عامة يستوردها كل المشروع
db = Database()


# ======================================================================
#  الوحدة: app/utils.py
# ======================================================================
"""أدوات مساعدة عامة."""

import re
from html.parser import HTMLParser
from typing import Optional, Tuple

from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, Message


# ---------- المبالغ (تُخزَّن كأجزاء من المئة: 5.00 = 500) ----------

_AMOUNT_RE = re.compile(r"^\d{1,9}(?:[.,٫]\d{1,2})?$")
_ALLOWED_SEPARATORS = {",": ".", "٫": ".", "٬": "."}
_ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def fmt_amount(cents: int, currency: Optional[str] = None) -> str:
    try:
        cents = int(cents)
    except (TypeError, ValueError):
        cents = 0
    whole, frac = divmod(abs(cents), 100)
    body = f"{whole}.{frac:02d}"
    if cents < 0:
        body = "-" + body
    return f"{body} {currency}" if currency else body


def parse_amount(
    text: Optional[str],
    min_cents: int = 1,
    max_cents: int = 200_000_000,
    allow_zero: bool = False,
) -> Optional[int]:
    """
    تحويل نص إلى أجزاء من المئة بشكل صارم.

    يرفض:
      - النص الفارغ.
      - أي حرف أو رمز غير الأرقام والفاصلة العشرية (بما فيها الإشارة السالبة).
      - المبالغ السالبة (لا تُحوَّل إلى موجبة أبداً).
      - أكثر من منزلتين عشريتين.
      - القيم الأقل من الحد الأدنى أو الأكبر من الحد الأعلى.

    يقبل الأرقام العربية والفاصلة العربية.
    """
    if text is None:
        return None
    raw = str(text).strip().translate(_ARABIC_DIGITS)
    if not raw:
        return None

    for sep, repl in _ALLOWED_SEPARATORS.items():
        raw = raw.replace(sep, repl)

    # إزالة المسافات الداخلية فقط (1 000 ← 1000) وليس أي شيء آخر
    raw = raw.replace(" ", "")

    if raw.startswith(("+", "-")) or "e" in raw.lower():
        return None
    if raw.count(".") > 1:
        return None
    if not _AMOUNT_RE.fullmatch(raw):
        return None

    whole, _, frac = raw.partition(".")
    if len(frac) > 2:
        return None

    cents = int(whole) * 100 + int((frac + "00")[:2] or 0)
    if cents == 0 and not allow_zero:
        return None
    if min_cents is not None and cents < int(min_cents):
        return None
    if max_cents is not None and cents > int(max_cents):
        return None
    return cents


def parse_amount_reason(text: Optional[str], min_cents: int = 1,
                        max_cents: int = 200_000_000) -> Tuple[Optional[int], str]:
    """مثل parse_amount لكن يعيد سبب الرفض لعرض رسالة مناسبة."""
    if text is None or not str(text).strip():
        return None, "empty"
    value = parse_amount(text, min_cents=0, max_cents=None, allow_zero=True)
    if value is None:
        return None, "invalid"
    if value == 0:
        return None, "zero"
    if value < int(min_cents):
        return None, "low"
    if value > int(max_cents):
        return None, "high"
    return value, "ok"


def short(text: Optional[str], limit: int = 40) -> str:
    if not text:
        return "—"
    text = str(text)
    return text if len(text) <= limit else text[: limit - 1] + "…"


# ---------- التحقق من HTML المسموح في تيليجرام ----------
_ALLOWED_TAGS = {
    "b", "strong", "i", "em", "u", "ins", "s", "strike", "del",
    "code", "pre", "a", "blockquote", "span", "tg-emoji", "tg-spoiler",
}
_VOID_TAGS: set = set()


class _HTMLValidator(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list = []
        self.error: Optional[str] = None

    def handle_starttag(self, tag, attrs):
        if self.error:
            return
        tag = tag.lower()
        if tag not in _ALLOWED_TAGS:
            self.error = f"tag:{tag}"
            return
        if tag == "tg-emoji":
            keys = dict(attrs)
            if not keys.get("emoji-id"):
                self.error = "tg-emoji:missing-id"
                return
        if tag == "a" and not dict(attrs).get("href"):
            self.error = "a:missing-href"
            return
        if tag not in _VOID_TAGS:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.error:
            return
        tag = tag.lower()
        if not self.stack or self.stack[-1] != tag:
            self.error = f"close:{tag}"
            return
        self.stack.pop()

    def handle_data(self, data):
        if self.error:
            return
        if data.count("<") or data.count(">"):
            self.error = "raw-angle-brackets"


def validate_html(text: Optional[str]) -> Optional[str]:
    """يعيد None إذا كان النص صالحاً، أو رمز الخطأ."""
    if not text:
        return None
    parser = _HTMLValidator()
    try:
        parser.feed(str(text))
        parser.close()
    except Exception:
        return "parse"
    if parser.error:
        return parser.error
    if parser.stack:
        return f"unclosed:{parser.stack[-1]}"
    return None


def tg_emoji(emoji_id: Optional[str], fallback: str = "✨") -> str:
    """إيموجي مميز داخل النصوص (تيليجرام لا يسمح به داخل نص الأزرار)."""
    emoji_id = (emoji_id or "").strip()
    if not emoji_id:
        return fallback
    if not emoji_id.isdigit():
        return fallback
    return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'


# ---------- عرض الرسائل ----------
async def render(cq: CallbackQuery, text: str, kb: Optional[InlineKeyboardMarkup] = None) -> None:
    """تعديل رسالة الكولباك، مع بديل آمن إذا كانت رسالة وسائط."""
    msg: Optional[Message] = cq.message
    if msg is None:
        return
    is_media = bool(getattr(msg, "photo", None) or getattr(msg, "video", None)
                    or getattr(msg, "document", None) or getattr(msg, "animation", None)
                    or getattr(msg, "audio", None))
    try:
        if is_media:
            await msg.delete()
            await msg.answer(text, reply_markup=kb, disable_web_page_preview=True)
        else:
            await msg.edit_text(text, reply_markup=kb, disable_web_page_preview=True)
    except TelegramBadRequest as exc:
        err = str(exc).lower()
        if "message is not modified" in err:
            return
        try:
            await msg.answer(text, reply_markup=kb, disable_web_page_preview=True)
        except Exception:
            pass
    except Exception:
        pass


async def answer_alert(cq: CallbackQuery, text: str, show: bool = True) -> None:
    try:
        await cq.answer(text, show_alert=show)
    except Exception:
        pass


# ---------- الصلاحيات ----------
async def is_admin(tg_id: int) -> bool:
    return await db.get_admin(tg_id) is not None


async def is_owner(tg_id: int) -> bool:
    return await db.is_owner(tg_id)


async def admin_perms(tg_id: int) -> list:
    row = await db.get_admin(tg_id)
    if not row:
        return []
    if row.get("role") == "owner":
        return list(ALL_PERMS)
    return [p for p in (row.get("perms") or []) if p in ALL_PERMS]


async def has_perm(tg_id: int, perm: str) -> bool:
    """التحقق الحقيقي من الصلاحية (المالك يملك كل الصلاحيات، والمدير ما مُنح له فقط)."""
    row = await db.get_admin(tg_id)
    if not row:
        return False
    if row.get("role") == "owner":
        return True
    if perm == "owner":
        return False
    return perm in (row.get("perms") or [])


async def require_perm(cq: CallbackQuery, perm: str) -> bool:
    user = cq.from_user
    if not user:
        return False
    if await has_perm(user.id, perm):
        return True
    await answer_alert(cq, "⛔ لا تملك صلاحية لهذا الإجراء.")
    return False


# ---------- إرسال آمن ----------
async def safe_send(bot, chat_id: int, text: str, **kwargs) -> bool:
    try:
        await bot.send_message(chat_id, text, **kwargs)
        return True
    except Exception:
        return False


def esc(text: Optional[str]) -> str:
    if text is None:
        return ""
    return (str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


async def ack(cq: CallbackQuery, text: str = "") -> None:
    """الإجابة على الكولباك بأمان (بدون أخطاء الإجابة المزدوجة)."""
    try:
        if text:
            await cq.answer(text)
        else:
            await cq.answer()
    except Exception:
        pass


def last_int(data: str, default: int = 0) -> int:
    """استخراج آخر رقم من بيانات الكولباك (بديل آمن عن التقسيم المباشر)."""
    for part in reversed((data or "").split(":")):
        if part.isdigit():
            return int(part)
    return default


# ======================================================================
#  الوحدة: app/style.py
# ======================================================================
"""
طبقة الستايل (Style layer) — تنسيق موحّد لكل رسائل المتجر.

لا تعتمد على أي مكتبة خارجية: كل الدوال تُرجع نصوص HTML جاهزة
لمحرّك تيليجرام (parse_mode=HTML)، فتعمل على Pydroid وعلى أي سيرفر
بدون تثبيت شيء.

المزايا:
  - بطاقات بإطار موحّد (st_card) بدل النصوص المبعثرة.
  - أشرطة تقدّم (st_bar) لعدّاد المخزون ونسبة الإنجاز.
  - شارات وحالات (st_badge / st_status).
  - تنسيق مبالغ موحّد (st_money) بفواصل آلاف.
  - دعم كامل للغتين: كل دالة تقبل lang ("ar"/"en") ولا تُخرج أي حرف عربي
    في الوضع الإنجليزي.
  - كل الدوال آمنة ضد حقن HTML وتُنظّف القيم المدخلة.
"""

from typing import Any, Iterable, Optional, Sequence

STYLE_VERSION = "2.2"

# عرض خط الفاصل (عدد الأحرف) — يُستخدم كقيمة افتراضية
LINE_WIDTH = 14
_LINE_CHAR = "━"
_BAR_FULL = "▰"
_BAR_EMPTY = "▱"


def st_l(lang: str, ar: str, en: str) -> str:
    """اختيار النص حسب اللغة (إنجليزي افتراضي إن لم تكن عربية)."""
    return en if str(lang or "").strip().lower().startswith("en") else ar


# ============================ أدوات أساسية ============================
def st_esc(value: Any) -> str:
    """تهريب HTML حتى لا يكسر نص المستخدم تنسيق الرسالة."""
    if value is None:
        return ""
    return (str(value).replace("&", "&amp;")
                     .replace("<", "&lt;")
                     .replace(">", "&gt;"))


def st_text(value: Any, limit: Optional[int] = None) -> str:
    """نص مهروب مع تقييد الطول الاختياري."""
    out = st_esc(value).strip()
    if limit and len(out) > limit:
        out = out[: max(1, limit - 1)].rstrip() + "…"
    return out


def st_divider(width: int = LINE_WIDTH, emoji: str = "✦") -> str:
    """خط فاصل: ✦━━━━━━━━━━━━━━✦"""
    body = _LINE_CHAR * max(3, int(width))
    return f"{emoji}{body}{emoji}" if emoji else body


# ============================ عناوين وشارات ============================
def st_title(emoji: str, text: str) -> str:
    """عنوان سطر واحد: 💰 <b>محفظتك</b>"""
    emoji = (emoji or "").strip()
    return f"{emoji} <b>{st_text(text)}</b>".strip()


def st_header(text: str, emoji: str = "✦", sub: str = "", width: int = LINE_WIDTH) -> str:
    """
    ترويسة بطاقة كاملة:

    ✦━━━━━━━━━━━━━━✦
       💰 <b>محفظتك</b>
    ✦━━━━━━━━━━━━━━✦
    """
    lines = [st_divider(width, emoji), f"  {st_text(text)}"]
    if sub:
        lines.append(f"  <i>{st_text(sub)}</i>")
    lines.append(st_divider(width, emoji))
    return "\n".join(lines)


def st_badge(text: str, emoji: str = "") -> str:
    """شارة صغيرة: 「💎 مميز」"""
    emoji = (emoji or "").strip()
    body = f"{emoji} {st_text(text)}".strip()
    return f"「{body}」"


def st_tag(text: str, emoji: str = "•") -> str:
    """وسم بسيط: • نص"""
    emoji = (emoji or "").strip()
    return f"{emoji} {st_text(text)}".strip()


# ============================ أسطر معلومات ============================
def st_kv(label: str, value: Any, emoji: str = "▫️", bold: bool = False) -> str:
    """سطر معلومات: ▫️ السعر: <b>12.50 USDT</b>"""
    val = f"<b>{value}</b>" if bold else st_esc(value)
    emoji = (emoji or "").strip()
    head = f"{emoji} " if emoji else ""
    return f"{head}{st_esc(label)}: {val}"


def st_status(ok: bool, text: str) -> str:
    """سطر حالة: ✅ مفعّل / ⛔ موقوف"""
    return f"{'✅' if ok else '⛔'} {st_text(text)}"


def st_note(text: str, emoji: str = "💡") -> str:
    """ملاحظة أسفل البطاقة: 💡 <i>نص</i>"""
    emoji = (emoji or "").strip()
    return f"{emoji} <i>{st_text(text)}</i>".strip()


# ============================ أشرطة ومبالغ ============================
def st_bar(value: Any, total: Any, width: int = 10,
           full: str = _BAR_FULL, empty: str = _BAR_EMPTY) -> str:
    """
    شريط تقدّم نصّي:
        st_bar(3, 10)  →  ▰▰▰▱▱▱▱▱▱▱
    total <= 0 تعني "غير محدود" فتُعرض كل الخانات ممتلئة.
    """
    width = max(3, int(width))
    try:
        value = int(value)
        total = int(total)
    except (TypeError, ValueError):
        return full * width
    if total <= 0:
        return full * width
    ratio = 0.0 if value <= 0 else min(1.0, value / float(total))
    filled = int(round(ratio * width))
    if value > 0 and filled == 0:
        filled = 1
    return full * filled + empty * (width - filled)


def st_pct(value: Any, total: Any) -> int:
    """النسبة المئوية (0-100) بحساب آمن."""
    try:
        value = int(value)
        total = int(total)
    except (TypeError, ValueError):
        return 100
    if total <= 0:
        return 100
    if value <= 0:
        return 0
    return int(min(100, round(value * 100.0 / total)))


def st_money(cents: Any, cur: str = "") -> str:
    """
    تنسيق مبلغ مخزّن كأجزاء من المئة:
        st_money(123456, "USDT")  →  "1,234.56 USDT"
    """
    try:
        cents = int(cents)
    except (TypeError, ValueError):
        cents = 0
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    body = f"{sign}{whole:,}.{frac:02d}"
    return f"{body} {cur}".strip() if cur else body


def st_stock(left: Any, sold: Any = None, lang: str = "ar") -> str:
    """سطر المخزون: 📦 المتوفر: ▰▰▰▱▱▱ 3/10"""
    try:
        left_i = int(left)
    except (TypeError, ValueError):
        left_i = 0
    label = st_l(lang, "المتوفر", "Stock")
    if left_i < 0:
        return f"📦 {label}: {_BAR_FULL * 10} ∞"
    if sold is None:
        return f"📦 {label}: {left_i}" if left_i >= 0 else f"📦 {label}: ∞"
    try:
        sold_i = int(sold or 0)
    except (TypeError, ValueError):
        sold_i = 0
    total = left_i + sold_i
    total = max(total, left_i)
    bar = st_bar(left_i, total) if total else st_bar(0, 0)
    return f"📦 {label}: {bar} {left_i}/{total}" if total else f"📦 {label}: {bar} {left_i}"


# ============================ بطاقات جاهزة ============================
def st_card(title: str, rows: Iterable[str], emoji: str = "✦",
            footer: Optional[str] = None, width: int = LINE_WIDTH) -> str:
    """بطاقة كاملة: ترويسة + أسطر + فاصل + تذييل اختياري."""
    parts = [st_header(title, emoji=emoji, width=width)]
    body = [r for r in rows if r]
    if body:
        parts.extend(body)
    if footer:
        parts.append(st_divider(width, emoji))
        parts.append(footer)
    return "\n".join(parts)


def st_wallet(balance_cents: Any, cur: str, lang: str = "ar", holder: str = "",
              hint: str = "", active: bool = True) -> str:
    """بطاقة المحفظة."""
    rows = [st_kv(st_l(lang, "الرصيد الحالي", "Current balance"),
                  st_money(balance_cents, cur), "💰", bold=True)]
    if holder:
        rows.append(st_kv(st_l(lang, "صاحب الحساب", "Account holder"), holder, "👤"))
    rows.append(st_status(active, st_l(lang, "الحساب نشط", "Account active")
                          if active else st_l(lang, "الحساب موقوف", "Account disabled")))
    footer = st_note(hint, "💡") if hint else None
    return st_card(st_l(lang, "محفظتك", "Your Wallet"), rows, emoji="💳", footer=footer)


def st_product(title: str, price_cents: Any, cur: str, stock_left: Any,
               sold: Any = None, desc: str = "", note: str = "",
               lang: str = "ar") -> str:
    """بطاقة المنتج داخل المتجر."""
    rows = []
    if desc:
        rows.append(f"📝 {st_text(desc, 400)}")
    rows.append(st_kv(st_l(lang, "السعر", "Price"), st_money(price_cents, cur), "💵",
                      bold=True))
    rows.append(st_stock(stock_left, sold, lang))
    footer = st_note(note, "🛡") if note else None
    return st_card(title, rows, emoji="📦", footer=footer)


def st_receipt(order_id: Any, title: str, price_cents: Any, cur: str,
               ref: str = "", extra: Optional[Sequence[str]] = None,
               lang: str = "ar") -> str:
    """إيصال طلب بعد الشراء."""
    rows = [
        st_kv(st_l(lang, "رقم الطلب", "Order ID"), f"#{order_id}", "🧾"),
        st_kv(st_l(lang, "المنتج", "Product"), title, "📦"),
        st_kv(st_l(lang, "المبلغ المدفوع", "Amount paid"),
              st_money(price_cents, cur), "💸", bold=True),
    ]
    if ref:
        rows.append(st_kv(st_l(lang, "المرجع", "Reference"), ref, "🔖"))
    if extra:
        rows.extend([e for e in extra if e])
    return st_card(st_l(lang, "تم الشراء بنجاح", "Purchase complete"), rows, emoji="✅",
                   footer=st_note(st_l(lang,
                                       "احتفظ برقم الطلب للمتابعة مع الدعم.",
                                       "Keep the order ID for support."), "📌"))


def st_tx_line(sign: str, amount_cents: Any, cur: str, kind: str, date: str) -> str:
    """سطر معاملة في السجل."""
    arrow = "🟢" if str(sign).strip() == "+" else "🔴"
    return (f"{arrow} {sign}{st_money(amount_cents, cur)} • {st_text(kind)}\n"
            f"     <i>{st_text(date)}</i>")


def st_admin_report(checked: int, valid: int, dead: int, skipped: int = 0,
                    lang: str = "ar") -> str:
    """تقرير فحص حسابات تيليجرام."""
    rows = [
        st_kv(st_l(lang, "المفحوص", "Checked"), checked, "🔎"),
        st_kv(st_l(lang, "سليم", "Valid"), valid, "✅"),
        st_kv(st_l(lang, "تالف/محذوف", "Dead / removed"), dead, "⛔"),
    ]
    if skipped:
        rows.append(st_kv(st_l(lang, "لم يُفحص", "Not checked"), skipped, "⏭"))
    pct = st_pct(valid, checked) if checked else 100
    rows.append(f"📊 {st_bar(valid, checked)} {pct}%")
    return st_card(st_l(lang, "نتيجة فحص الحسابات", "Account check result"),
                   rows, emoji="🕵️")


# ======================================================================
#  الوحدة: app/texts.py
# ======================================================================
"""نصوص الواجهة باللغتين العربية والإنجليزية."""

from typing import Any

TEXTS: dict[str, tuple[str, str]] = {
    # ---------- عام ----------
    "choose": ("اختر من القائمة 👇", "Choose from the menu 👇"),
    "main_menu": ("🏠 <b>القائمة الرئيسية</b>", "🏠 <b>Main Menu</b>"),
    "back": ("⬅️ رجوع", "⬅️ Back"),
    "cancel": ("❌ إلغاء", "❌ Cancel"),
    "confirm": ("✅ تأكيد", "✅ Confirm"),
    "error": ("⚠️ حدث خطأ، حاول مرة أخرى.", "⚠️ Something went wrong, try again."),
    "banned": (
        "🚫 تم حظرك من استخدام البوت.\nالسبب: {reason}",
        "🚫 You have been banned from using this bot.\nReason: {reason}",
    ),
    "no_perm": ("⛔ لا تملك الصلاحية لهذا الإجراء.", "⛔ You don't have permission for this action."),
    "cancelled": ("تم الإلغاء.", "Cancelled."),
    "saved": ("✅ تم الحفظ.", "✅ Saved."),
    "invalid_number": ("⚠️ رقم غير صالح، أرسل رقماً صحيحاً.", "⚠️ Invalid number, send a valid one."),
    "not_found": ("⚠️ غير موجود.", "⚠️ Not found."),
    "empty": ("لا توجد بيانات حالياً.", "No data yet."),
    "lang_changed": ("✅ تم تغيير اللغة.", "✅ Language changed."),

    # ---------- البداية والتحقق ----------
    "captcha_title": (
        "🤖 <b>تحقق سريع</b>\n\nاختر الجواب الصحيح للسؤال التالي:",
        "🤖 <b>Quick check</b>\n\nSelect the correct answer:",
    ),
    "captcha_question": ("كم يساوي: <b>{q}</b> ؟", "What is <b>{q}</b> ?"),
    "captcha_wrong": ("❌ إجابة خاطئة، حاول مرة أخرى.", "❌ Wrong answer, try again."),
    "captcha_passed": ("✅ تم التحقق من أنك إنسان.", "✅ Human verification passed."),
    "must_sub": (
        "📢 <b>الاشتراك الإجباري</b>\n\n"
        "للوصول إلى البوت يجب عليك الاشتراك في القنوات التالية أولاً:",
        "📢 <b>Required channels</b>\n\n"
        "To use this bot you must join the following channels first:",
    ),
    "subscribe_btn": ("➕ اشترك", "➕ Join"),
    "check_btn": ("🔄 تحقق من الاشتراك", "🔄 Check subscription"),
    "not_subscribed": ("❌ لم تشترك في جميع القنوات بعد.", "❌ You haven't joined all channels yet."),
    "sub_ok": ("✅ تم التحقق، أهلاً بك!", "✅ Verified, welcome!"),
    "no_channels": ("لا توجد قنوات مطلوبة.", "No required channels."),
    "verify_first": ("⚠️ أكمل التحقق أولاً.", "⚠️ Please complete verification first."),
    "maintenance": ("🛠 المتجر تحت الصيانة حالياً، نعود قريباً.", "🛠 Store is under maintenance, back soon."),
    "banned_short": ("🚫 أنت محظور.", "🚫 You are banned."),

    # ---------- المحفظة ----------
    "wallet_title": ("💰 <b>محفظتك</b>", "💰 <b>Your Wallet</b>"),
    "wallet_balance": ("الرصيد الحالي: <b>{balance} {cur}</b>", "Current balance: <b>{balance} {cur}</b>"),
    "wallet_tx_btn": ("📜 سجل المعاملات", "📜 Transactions history"),
    "tx_title": ("📜 <b>سجل المعاملات</b>", "📜 <b>Transactions</b>"),
    "tx_line": ("{sign}{amount} {cur} • {type}\n<i>{date}</i>", "{sign}{amount} {cur} • {type}\n<i>{date}</i>"),
    "tx_deposit": ("إيداع", "Deposit"),
    "tx_purchase": ("شراء", "Purchase"),
    "tx_refund": ("استرداد", "Refund"),
    "tx_sale": ("بيع", "Sale"),
    "tx_adjust": ("تعديل إداري", "Admin adjustment"),
    "no_tx": ("لا توجد معاملات بعد.", "No transactions yet."),

    # ---------- الشحن ----------
    "recharge_title": ("💳 <b>شحن الرصيد</b>", "💳 <b>Recharge Balance</b>"),
    "recharge_choose": ("اختر وسيلة الدفع:", "Choose a payment method:"),
    "no_methods": ("⚠️ لا توجد وسائل دفع متاحة حالياً، تواصل مع الدعم.", "⚠️ No payment methods available, contact support."),
    "recharge_amount": (
        "أرسل المبلغ الذي تريد شحنه (الحد الأدنى {min} والحد الأعلى {max} {cur}).",
        "Send the amount to recharge (min {min}, max {max} {cur}).",
    ),
    "recharge_proof": (
        "أرسل الآن <b>إثبات الدفع</b> (صورة أو ملف أو نص العملية).",
        "Now send the <b>payment proof</b> (photo, file or transaction text).",
    ),
    "recharge_sent": (
        "✅ تم إرسال طلب الشحن رقم <b>#{rid}</b> للإدارة.\n"
        "سيتم إشعارك بعد المراجعة.",
        "✅ Recharge request <b>#{rid}</b> sent to admin.\nYou'll be notified after review.",
    ),
    "recharge_approved": (
        "✅ تم قبول طلب الشحن <b>#{rid}</b> وإضافة <b>{amount} {cur}</b> لرصيدك.",
        "✅ Recharge <b>#{rid}</b> approved, <b>{amount} {cur}</b> added to your balance.",
    ),
    "recharge_rejected": (
        "❌ تم رفض طلب الشحن <b>#{rid}</b>.\nالسبب: {note}",
        "❌ Recharge <b>#{rid}</b> rejected.\nReason: {note}",
    ),

    # ---------- المتجر ----------
    "section_title": ("{emoji} <b>{title}</b>", "{emoji} <b>{title}</b>"),
    "no_products": ("لا توجد منتجات في هذا القسم حالياً.", "No products in this section yet."),
    "product_title": ("📦 <b>{title}</b>", "📦 <b>{title}</b>"),
    "product_body": (
        "{desc}\n\n💵 السعر: <b>{price} {cur}</b>\n📦 المتوفر: <b>{stock}</b>",
        "{desc}\n\n💵 Price: <b>{price} {cur}</b>\n📦 In stock: <b>{stock}</b>",
    ),
    "unlimited": ("غير محدود", "Unlimited"),
    "out_of_stock": ("❌ نفد المخزون", "❌ Out of stock"),
    "buy_btn": ("🛒 شراء", "🛒 Buy"),
    "confirm_buy": (
        "هل تريد شراء <b>{title}</b> مقابل <b>{price} {cur}</b>؟\nرصيدك: <b>{balance} {cur}</b>",
        "Buy <b>{title}</b> for <b>{price} {cur}</b>?\nYour balance: <b>{balance} {cur}</b>",
    ),
    "low_balance": (
        "⚠️ رصيدك غير كافٍ.\nالمطلوب: <b>{price} {cur}</b>\nرصيدك: <b>{balance} {cur}</b>",
        "⚠️ Insufficient balance.\nRequired: <b>{price} {cur}</b>\nYours: <b>{balance} {cur}</b>",
    ),
    "purchased": (
        "✅ تم الشراء بنجاح!\nرقم الطلب: <b>#{oid}</b>\nالمنتج: <b>{title}</b>\nالمبلغ: <b>{price} {cur}</b>",
        "✅ Purchase successful!\nOrder: <b>#{oid}</b>\nProduct: <b>{title}</b>\nAmount: <b>{price} {cur}</b>",
    ),
    "delivery": ("🎁 <b>تسليمك:</b>\n\n{payload}", "🎁 <b>Your delivery:</b>\n\n{payload}"),
    "delivery_failed": (
        "⚠️ تعذّر التسليم، تم إرجاع المبلغ لرصيدك.",
        "⚠️ Delivery failed, amount refunded to your balance.",
    ),

    # ---------- بيع الأرقام ----------
    "numbers_title": ("📱 <b>بيع أرقام تيليجرام</b>", "📱 <b>Sell Telegram Numbers</b>"),
    "numbers_intro": (
        "أرسل رقم الهاتف بصيغة دولية (مثال: +1234567890).\n"
        "سيتم مراجعة الطلب من الإدارة وتحديد السعر ثم إضافة المبلغ لرصيدك.",
        "Send the phone number in international format (e.g. +1234567890).\n"
        "Admin will review it, set the price and credit your balance.",
    ),
    "numbers_extra": ("أرسل أي ملاحظات إضافية عن الرقم (أو أرسل - للتخطي).", "Send extra notes about the number (or - to skip)."),
    "numbers_sent": ("✅ تم إرسال طلب البيع رقم <b>#{rid}</b> للإدارة.", "✅ Sell request <b>#{rid}</b> sent to admin."),
    "numbers_approved": (
        "✅ تم قبول بيع الرقم <b>{phone}</b> وإضافة <b>{amount} {cur}</b> لرصيدك.",
        "✅ Sale of <b>{phone}</b> accepted, <b>{amount} {cur}</b> added to your balance.",
    ),
    "numbers_rejected": ("❌ تم رفض بيع الرقم <b>{phone}</b>.\nالسبب: {note}", "❌ Sale of <b>{phone}</b> rejected.\nReason: {note}"),
    "invalid_phone": ("⚠️ صيغة الرقم غير صحيحة.", "⚠️ Invalid phone format."),

    # ---------- الدعم والإحصائيات ----------
    "support_title": ("🆘 <b>الدعم الفني</b>", "🆘 <b>Technical Support</b>"),
    "support_body": (
        "للتواصل مع الدعم الفني: @{user}",
        "Contact support: @{user}",
    ),
    "support_missing": ("لم يتم تعيين حساب الدعم بعد، حاول لاحقاً.", "Support account not set yet."),
    "stats_title": ("📊 <b>إحصائيات البوت</b>", "📊 <b>Bot Statistics</b>"),
    "stats_body": (
        "👥 المستخدمون: <b>{users}</b>\n📦 المنتجات: <b>{products}</b>\n🧾 الطلبات: <b>{orders}</b>",
        "👥 Users: <b>{users}</b>\n📦 Products: <b>{products}</b>\n🧾 Orders: <b>{orders}</b>",
    ),
    # ---------- رسائل الإصلاحات الجديدة ----------
    "captcha_blocked": (
        "⏳ محاولات كثيرة. انتظر {sec} ثانية ثم أعد المحاولة.",
        "⏳ Too many attempts. Wait {sec} seconds and try again.",
    ),
    "captcha_expired": (
        "⌛ انتهت صلاحية السؤال، تم توليد سؤال جديد.",
        "⌛ The question expired, a new one was generated.",
    ),
    "amount_empty": ("⚠️ أرسل المبلغ أولاً.", "⚠️ Send the amount first."),
    "amount_invalid": (
        "⚠️ مبلغ غير صالح. أرسل أرقاماً فقط، بدون حروف أو إشارة سالبة.",
        "⚠️ Invalid amount. Digits only, no letters or minus sign.",
    ),
    "amount_decimals": (
        "⚠️ يُسمح بمنزلتين عشريتين فقط (مثال: 5.50).",
        "⚠️ Only two decimal places are allowed (e.g. 5.50).",
    ),
    "amount_zero": ("⚠️ المبلغ يجب أن يكون أكبر من صفر.", "⚠️ Amount must be greater than zero."),
    "amount_low": ("⚠️ المبلغ أقل من الحد الأدنى ({min} {cur}).", "⚠️ Amount is below the minimum ({min} {cur})."),
    "amount_high": ("⚠️ المبلغ أكبر من الحد الأعلى ({max} {cur}).", "⚠️ Amount exceeds the maximum ({max} {cur})."),
    "recharge_duplicate": (
        "⚠️ لديك طلب شحن معلّق بنفس المبلغ، انتظر مراجعته قبل إرسال طلب جديد.",
        "⚠️ You already have a pending recharge with the same amount. Wait for review.",
    ),
    "phone_taken": (
        "⚠️ هذا الرقم مُرسل مسبقاً وقيد المراجعة.",
        "⚠️ This number was already submitted and is under review.",
    ),
    "already_processed": (
        "ℹ️ تمت معالجة هذا الطلب مسبقاً.",
        "ℹ️ This request was already processed.",
    ),
    "service_unavailable": (
        "⚠️ هذه الخدمة تحتاج تكامل API غير مُفعّل حالياً، وتم إرجاع المبلغ لرصيدك.",
        "⚠️ This product needs an API integration that is not configured. Your payment was refunded.",
    ),
    "refunded_ok": (
        "↩️ تم إرجاع المبلغ <b>{amount} {cur}</b> لرصيدك.",
        "↩️ <b>{amount} {cur}</b> was refunded to your balance.",
    ),
    "order_ref_line": ("🧾 رقم مرجعي: <code>{ref}</code>", "🧾 Reference: <code>{ref}</code>"),
    "delivery_saved": (
        "✅ تم تسليم طلبك وتأكيده.",
        "✅ Your order was delivered and confirmed.",
    ),
    "buy_already": (
        "ℹ️ هذا الطلب تم تنفيذه بالفعل (رقم #{oid}) — لم يُخصم أي مبلغ إضافي.",
        "ℹ️ This order was already processed (#{oid}) — no extra charge.",
    ),
    "clicked_twice": ("ℹ️ اضغطت مرتين — تم تجاهل الضغطة الثانية.", "ℹ️ Double click ignored."),

    "unknown_cmd": ("أرسل /start للبدء.", "Send /start to begin."),

    # ---------- إضافات (تعريب كامل) ----------
    "recharge_btn": ("💳 شحن الرصيد", "💳 Recharge Balance"),
    "home_btn": ("🏠 القائمة الرئيسية", "🏠 Main Menu"),
    "refresh_btn": ("🔄 تحديث الرصيد", "🔄 Refresh balance"),
    "admin_panel_btn": ("🛡 لوحة الإدارة", "🛡 Admin Panel"),
    "balance_line": ("💰 الرصيد الحالي: <b>{amount} {cur}</b>", "💰 Current balance: <b>{amount} {cur}</b>"),
    "balance_zero_hint": (
        "ℹ️ رصيدك صفر — استخدم زر شحن الرصيد بالأعلى لإضافة رصيد قبل الشراء.",
        "ℹ️ Your balance is 0 — use the Recharge button above to add credit before buying.",
    ),
    "welcome_default": (
        "🛍 <b>مرحباً بك في UNIQUE MARKET</b>\n\n"
        "متجرك الموثوق للخدمات الرقمية.\n\n"
        "اختر من القائمة بالأسفل 👇",
        "🛍 <b>Welcome to UNIQUE MARKET</b>\n\n"
        "Your trusted digital services store.\n\n"
        "Choose from the menu below 👇",
    ),
    "product_generic": ("منتج #{pid}", "Item #{pid}"),
    "method_generic": ("وسيلة دفع #{mid}", "Payment method #{mid}"),
    "section_generic": ("قسم #{sid}", "Section #{sid}"),
    "no_accounts": (
        "لا توجد حسابات متوفرة حالياً — تم بيع جميع الكميات، عد قريباً.",
        "No accounts available right now — all stock sold out, check back soon.",
    ),
    "support_contact_btn": ("💬 مراسلة الدعم", "💬 Contact support"),
    "support_channel_btn": ("📣 قناة التحديثات", "📣 Updates channel"),
    "stats_admin_block": (
        "\n\n<b>— إدارة —</b>\n"
        "👥 المستخدمون: <b>{users}</b> (محظور {banned} • محقّق {verified})\n"
        "📦 المنتجات: <b>{products}</b> (مفعّل {active_products})\n"
        "🧾 الطلبات: <b>{orders_total}</b> (مسلّم {delivered} • معلّق {pending} • مسترد {refunded})\n"
        "💵 المبيعات (مسلّمة): <b>{sales}</b>\n"
        "↩️ المسترد: <b>{refunded_amount}</b>\n"
        "📈 صافي الإيراد: <b>{net}</b>\n"
        "💳 إيداعات الشحن: <b>{deposits}</b> (ليست ربحاً)\n"
        "💰 أرصدة المستخدمين: <b>{balances}</b>\n"
        "🧮 عدد الحركات المالية: <b>{tx_count}</b>\n"
        "⏳ معلّق: شحن {pending_recharges}",
        "\n\n<b>— Admin —</b>\n"
        "👥 Users: <b>{users}</b> (banned {banned} • verified {verified})\n"
        "📦 Products: <b>{products}</b> (active {active_products})\n"
        "🧾 Orders: <b>{orders_total}</b> (delivered {delivered} • pending {pending} • refunded {refunded})\n"
        "💵 Sales (delivered): <b>{sales}</b>\n"
        "↩️ Refunded: <b>{refunded_amount}</b>\n"
        "📈 Net revenue: <b>{net}</b>\n"
        "💳 Recharge deposits: <b>{deposits}</b> (not profit)\n"
        "💰 Users balances: <b>{balances}</b>\n"
        "🧮 Transactions count: <b>{tx_count}</b>\n"
        "⏳ Pending: recharges {pending_recharges}",
    ),
}


def t(lang: str, key: str, **kw: Any) -> str:
    """جلب نص مترجم."""
    pair = TEXTS.get(key)
    if not pair:
        return key
    text = pair[1] if lang == "en" else pair[0]
    if kw:
        try:
            return text.format(**kw)
        except (KeyError, IndexError):
            return text
    return text


# ======================================================================
#  الوحدة: app/keyboards.py
# ======================================================================
"""بناء لوحات المفاتيح (ديناميكية من قاعدة البيانات)."""

from typing import Iterable, Optional

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo  # noqa: F401
from aiogram.utils.keyboard import InlineKeyboardBuilder



def _val(row, key: str) -> str:
    """قراءة آمنة لعمود من صف sqlite3.Row أو dict."""
    try:
        v = row[key]
    except (KeyError, IndexError, TypeError):
        v = ""
    return str(v or "").strip()


def pick(lang: str, row, ar: str = "title_ar", en: str = "title_en",
         fallback: str = "") -> str:
    """
    يختار النص حسب اللغة.

    قاعدة صارمة: في الوضع الإنجليزي لا يُعاد أبداً نص عربي — إذا لم يكن
    الحقل الإنجليزي معبّأ نستخدم `fallback` أو نصاً إنجليزياً عامّاً.
    """
    ar_v = _val(row, ar)
    en_v = _val(row, en)
    if lang == "en":
        return en_v or fallback or "•"
    return ar_v or en_v or fallback or "•"


def with_emoji(emoji: Optional[str], title: str) -> str:
    emoji = (emoji or "").strip()
    return f"{emoji} {title}".strip() if emoji else title


async def main_menu_kb(lang: str, is_admin: bool = False) -> InlineKeyboardMarkup:
    """القائمة الرئيسية: تُبنى من جدول buttons (قابلة للتعديل من لوحة الإدارة)."""
    rows = await db.fetch("SELECT * FROM buttons WHERE is_active=1 ORDER BY row ASC, sort ASC, id ASC")
    builder = InlineKeyboardBuilder()

    # تجميع حسب رقم الصف
    groups: dict[int, list] = {}
    for b in rows:
        groups.setdefault(int(b["row"] or 0), []).append(b)

    for row_no in sorted(groups.keys()):
        items = groups[row_no]
        buttons = []
        for b in items:
            if lang == "en":
                title = pick(lang, b, fallback=f"Item {b['id']}")
            else:
                title = pick(lang, b)
            if lang == "en" and not _val(b, "title_en"):
                title = (b["action"] or "item").replace("_", " ").title()
            buttons.append(InlineKeyboardButton(
                text=with_emoji(b["emoji"], title[:60]),
                callback_data=f"btn:{b['id']}",
            ))
        if len(buttons) == 1:
            builder.row(buttons[0])
        else:
            # حد تيليجرام: عمودان في الصف الواحد كحد أقصى للقراءة المريحة
            for i in range(0, len(buttons), 2):
                builder.row(*buttons[i:i + 2])

    if is_admin:
        builder.row(InlineKeyboardButton(
            text=t(lang, "admin_panel_btn"), callback_data="adm"))

    builder.row(InlineKeyboardButton(
        text="🌐 English" if lang == "ar" else "🌐 Arabic",
        callback_data="lang:en" if lang == "ar" else "lang:ar",
    ))
    return builder.as_markup()


def back_kb(callback: str = "menu", label: Optional[str] = None,
            lang: str = "ar") -> InlineKeyboardMarkup:
    label = label or t(lang, "back")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=label, callback_data=callback))
    return kb.as_markup()


def cancel_kb(callback: str = "menu", label: Optional[str] = None,
              lang: str = "ar") -> InlineKeyboardMarkup:
    label = label or t(lang, "cancel")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=label, callback_data=callback))
    return kb.as_markup()


def captcha_kb(token: str, options: Iterable[str]) -> InlineKeyboardMarkup:
    """
    أزرار CAPTCHA: كل زر يحمل التوكن العشوائي + رقم الخيار،
    ولا يحمل الجواب نفسه (لا يمكن تجاوزه بإرسال Callback يدوي).
    """
    kb = InlineKeyboardBuilder()
    buttons = [
        InlineKeyboardButton(text=str(value), callback_data=f"cap:{token}:{index}")
        for index, value in enumerate(options)
    ]
    for i in range(0, len(buttons), 2):
        kb.row(*buttons[i:i + 2])
    return kb.as_markup()


def confirm_kb(ok_cb: str, no_cb: str = "menu", ok_text: Optional[str] = None,
               no_text: Optional[str] = None, lang: str = "ar") -> InlineKeyboardMarkup:
    ok_text = ok_text or t(lang, "confirm")
    no_text = no_text or t(lang, "cancel")
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text=ok_text, callback_data=ok_cb),
        InlineKeyboardButton(text=no_text, callback_data=no_cb),
    )
    return kb.as_markup()


def list_kb(items: list[tuple[str, str]], back: str = "menu", per_row: int = 2,
            back_text: Optional[str] = None, lang: str = "ar") -> InlineKeyboardMarkup:
    back_text = back_text or t(lang, "back")
    kb = InlineKeyboardBuilder()
    buttons = [InlineKeyboardButton(text=txt[:60], callback_data=cb) for txt, cb in items]
    for i in range(0, len(buttons), per_row):
        kb.row(*buttons[i:i + per_row])
    kb.row(InlineKeyboardButton(text=back_text, callback_data=back))
    return kb.as_markup()


def pager_kb(rows: list[tuple[str, str]], page: int, has_next: bool, prefix: str,
             back: str = "adm", back_text: Optional[str] = None,
             lang: str = "ar") -> InlineKeyboardMarkup:
    back_text = back_text or t(lang, "back")
    kb = InlineKeyboardBuilder()
    buttons = [InlineKeyboardButton(text=txt[:60], callback_data=cb) for txt, cb in rows]
    for i in range(0, len(buttons), 2):
        kb.row(*buttons[i:i + 2])
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"{prefix}:{page - 1}"))
    nav.append(InlineKeyboardButton(text=f"• {page + 1} •", callback_data="noop"))
    if has_next:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"{prefix}:{page + 1}"))
    kb.row(*nav)
    kb.row(InlineKeyboardButton(text=back_text, callback_data=back))
    return kb.as_markup()


# ======================================================================
#  الوحدة: app/states.py
# ======================================================================
"""حالات النماذج (FSM)."""

from aiogram.fsm.state import State, StatesGroup


# ---------- المستخدم ----------
class RechargeForm(StatesGroup):
    amount = State()
    proof = State()


class SellNumberForm(StatesGroup):
    phone = State()
    extra = State()


# ---------- الإدارة: الأقسام ----------
class SectionForm(StatesGroup):
    title_ar = State()
    title_en = State()
    emoji = State()
    sort = State()


# ---------- الإدارة: المنتجات ----------
class ProductForm(StatesGroup):
    title = State()
    desc = State()
    price = State()
    stock = State()
    payload = State()
    items = State()
    file = State()


# ---------- الإدارة: الأزرار ----------
class ButtonForm(StatesGroup):
    title_ar = State()
    title_en = State()
    emoji = State()
    cemoji = State()
    sort = State()
    payload = State()


# ---------- الإدارة: الترحيب ----------
class WelcomeForm(StatesGroup):
    text = State()
    caption = State()
    media = State()


# ---------- الإدارة: القنوات ----------
class ChannelForm(StatesGroup):
    chat = State()


# ---------- الإدارة: وسائل الدفع ----------
class PaymentForm(StatesGroup):
    title = State()
    details = State()
    minmax = State()


# ---------- الإدارة: واجهات API ----------
class ApiForm(StatesGroup):
    name = State()
    url = State()
    key = State()
    key_edit = State()
    headers = State()


# ---------- الإدارة: المستخدمون ----------
class UserForm(StatesGroup):
    search = State()
    balance = State()
    ban_reason = State()


# ---------- الإدارة: الإذاعة ----------
class BroadcastForm(StatesGroup):
    content = State()


# ---------- الإدارة: الإعدادات ----------
class SettingForm(StatesGroup):
    value = State()


# ---------- الإدارة: إضافة مدير ----------
class AdminForm(StatesGroup):
    tg_id = State()


# ---------- الإدارة: سعر طلب بيع رقم ----------
class NumberPriceForm(StatesGroup):
    price = State()


# ---------- الإدارة: سبب الرفض ----------
class ReasonForm(StatesGroup):
    reason = State()


class ButtonRowForm(StatesGroup):
    row = State()


# ---------- الإدارة: فحص حسابات تيليجرام (Telethon) ----------
class TelethonForm(StatesGroup):
    api_id = State()
    api_hash = State()
    line = State()


# ======================================================================
#  الوحدة: app/runtime.py
# ======================================================================
"""حالة وقت التشغيل المشتركة (ذاكرة فقط، تُفقد عند إعادة التشغيل)."""

# مراجع رسائل الإذاعة المعلّقة: {admin_id: (chat_id, message_id)}
BROADCAST_CACHE: dict = {}


# ======================================================================
#  الوحدة: app/services/wallet.py
# ======================================================================
"""خدمة المحفظة: كل حركة مالية تُسجَّل في سجل غير قابل للتعديل (Ledger)."""

import sqlite3
import uuid
from typing import Optional, Tuple



async def get_balance(user_id: int) -> int:
    row = await db.fetchone("SELECT balance FROM wallets WHERE user_id=?", (user_id,))
    return int(row["balance"]) if row else 0


async def change_balance(
    user_id: int,
    delta: int,
    tx_type: str,
    ref_type: Optional[str] = None,
    ref_id: Optional[int] = None,
    note: Optional[str] = None,
    idem: Optional[str] = None,
    ref: Optional[str] = None,
) -> Tuple[bool, int]:
    """
    تعديل الرصيد بشكل ذرّي (atomic).

    يعيد (نجاح؟, الرصيد الجديد أو الحالي عند الفشل).
    - يمنع الرصيد السالب نهائياً.
    - يدعم مفتاح منع تكرار (idem): إعادة نفس العملية لا تُغيّر الرصيد مرة ثانية.
    - يسجّل رقم مرجعي فريد لكل حركة.
    """
    delta = int(delta)
    if delta == 0:
        return False, await get_balance(user_id)

    tx_ref = ref or new_ref("TX")

    def _do(cur: sqlite3.Cursor):
        if idem:
            cur.execute("SELECT balance_after FROM transactions WHERE idem=?", (idem,))
            done = cur.fetchone()
            if done:
                return True, int(done["balance_after"]), "duplicate"

        cur.execute("SELECT balance FROM wallets WHERE user_id=?", (user_id,))
        row = cur.fetchone()
        if row is None:
            cur.execute(
                "INSERT INTO wallets(user_id, balance, updated_at) VALUES(?,?,?)",
                (user_id, 0, now_str()),
            )
            balance = 0
        else:
            balance = int(row["balance"])

        new_balance = balance + delta
        if new_balance < 0:
            return False, balance, "insufficient"

        cur.execute(
            "UPDATE wallets SET balance=?, updated_at=? WHERE user_id=?",
            (new_balance, now_str(), user_id),
        )
        cur.execute(
            "INSERT INTO transactions(ref, idem, user_id, delta, balance_after, type, ref_type,"
            " ref_id, note, created_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
            (tx_ref, idem, user_id, delta, new_balance, tx_type, ref_type, ref_id,
             note, now_str()),
        )
        return True, new_balance, "ok"

    ok, balance, _reason = await db.tx(_do)
    return ok, balance


async def credit(user_id: int, amount: int, tx_type: str, **kwargs) -> Tuple[bool, int]:
    """إضافة رصيد (المبلغ موجب دائماً)."""
    if int(amount) <= 0:
        return False, await get_balance(user_id)
    return await change_balance(user_id, abs(int(amount)), tx_type, **kwargs)


async def debit(user_id: int, amount: int, tx_type: str, **kwargs) -> Tuple[bool, int]:
    """خصم رصيد (المبلغ موجب، ويُرفض إن لم يكفِ الرصيد)."""
    if int(amount) <= 0:
        return False, await get_balance(user_id)
    return await change_balance(user_id, -abs(int(amount)), tx_type, **kwargs)


async def list_transactions(user_id: int, limit: int = 10, offset: int = 0) -> list:
    return await db.fetch(
        "SELECT * FROM transactions WHERE user_id=? ORDER BY id DESC LIMIT ? OFFSET ?",
        (user_id, limit, offset),
    )


async def count_transactions(user_id: int) -> int:
    return int(await db.scalar("SELECT COUNT(*) FROM transactions WHERE user_id=?", (user_id,)))


def make_idem(prefix: str) -> str:
    """مفتاح منع تكرار جاهز للاستخدام في العمليات الحسّاسة."""
    return f"{prefix}:{uuid.uuid4().hex}"


# ======================================================================
#  الوحدة: app/services/shop.py
# ======================================================================
"""خدمة المتجر: الشراء الذرّي، الحجز، التسليم، الاسترداد، المخزون."""

import sqlite3
from typing import Optional


# حالات الطلب:
#   pending    ← أُنشئ وتم الخصم، في انتظار التسليم
#   delivered  ← تم التسليم فعلياً (بعد نجاح الإرسال)
#   refunded   ← أُعيد المبلغ (فشل تسليم أو استرداد إداري)
OPEN_STATUSES = ("pending", "paid")


async def stock_left(product: dict) -> int:
    """الكمية المتاحة: -1 تعني غير محدود."""
    mode = product.get("stock_mode")
    if mode == "items":
        return int(await db.scalar(
            "SELECT COUNT(*) FROM product_stock WHERE product_id=? AND order_id IS NULL",
            (product["id"],),
        ))
    return int(product.get("stock", -1))


async def purchase(user_id: int, product_id: int, idem: Optional[str] = None) -> dict:
    """
    تنفيذ عملية شراء ذرّية بالكامل:
      - منع التكرار (نفس idem لا يُنشئ طلباً ثانياً).
      - التحقق من التوفّر.
      - حجز عنصر المخزون (لا يُباع لمستخدم آخر).
      - خصم الرصيد + قيد في السجل برقم مرجعي.
      - إنشاء الطلب بحالة pending (لا يُعتبر مبيعاً قبل التسليم).
    """
    def _do(cur: sqlite3.Cursor) -> dict:
        if idem:
            cur.execute("SELECT * FROM orders WHERE idem=?", (idem,))
            existing = cur.fetchone()
            if existing:
                return {
                    "ok": True,
                    "duplicate": True,
                    "order_id": existing["id"],
                    "status": existing["status"],
                    "title": existing["title"],
                    "price": int(existing["total"]),
                }

        cur.execute("SELECT * FROM products WHERE id=? AND is_active=1", (product_id,))
        p = cur.fetchone()
        if not p:
            return {"ok": False, "error": "unavailable"}
        p = dict(p)

        price = int(p["price"])
        if price <= 0:
            return {"ok": False, "error": "invalid_price"}

        # --- المخزون والحجز ---
        payload = None
        stock_row_id = None
        if p["stock_mode"] == "items":
            cur.execute(
                "SELECT id, payload FROM product_stock WHERE product_id=? AND order_id IS NULL"
                " ORDER BY id LIMIT 1",
                (product_id,),
            )
            item = cur.fetchone()
            if not item:
                return {"ok": False, "error": "out_of_stock"}
            stock_row_id = item["id"]
            payload = item["payload"]
        elif p["stock_mode"] == "file":
            if not p.get("file_id"):
                return {"ok": False, "error": "not_configured"}
            payload = p.get("delivery_text")
        else:
            if int(p["stock"]) == 0:
                return {"ok": False, "error": "out_of_stock"}
            payload = p.get("delivery_text")

        if not payload and not p.get("file_id") and not p.get("api_id"):
            return {"ok": False, "error": "not_configured"}

        # --- الرصيد ---
        cur.execute("SELECT balance FROM wallets WHERE user_id=?", (user_id,))
        w = cur.fetchone()
        if w is None:
            cur.execute(
                "INSERT INTO wallets(user_id, balance, updated_at) VALUES(?,?,?)",
                (user_id, 0, now_str()),
            )
            balance = 0
        else:
            balance = int(w["balance"])

        if balance < price:
            return {"ok": False, "error": "low_balance", "balance": balance, "price": price}

        new_balance = balance - price
        cur.execute(
            "UPDATE wallets SET balance=?, updated_at=? WHERE user_id=?",
            (new_balance, now_str(), user_id),
        )

        order_ref = new_ref("ORD")
        cur.execute(
            "INSERT INTO orders(ref, idem, user_id, product_id, section_id, title, unit_price,"
            " total, status, stock_item_id, created_at)"
            " VALUES(?,?,?,?,?,?,?,?,?,?,?)",
            (order_ref, idem, user_id, product_id, p["section_id"], p["title"], price, price,
             "pending", stock_row_id, now_str()),
        )
        order_id = cur.lastrowid

        cur.execute(
            "INSERT INTO transactions(ref, idem, user_id, delta, balance_after, type, ref_type,"
            " ref_id, note, created_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
            (new_ref("TX"), (f"purchase:{idem}" if idem else None), user_id, -price,
             new_balance, "purchase", "order", order_id, p["title"], now_str()),
        )

        if stock_row_id is not None:
            cur.execute(
                "UPDATE product_stock SET order_id=?, reserved_at=? WHERE id=? AND order_id IS NULL",
                (order_id, now_str(), stock_row_id),
            )
        elif p["stock_mode"] != "items" and int(p["stock"]) > 0:
            cur.execute(
                "UPDATE products SET stock=CASE WHEN stock>0 THEN stock-1 ELSE stock END WHERE id=?",
                (product_id,),
            )

        return {
            "ok": True,
            "order_id": order_id,
            "order_ref": order_ref,
            "title": p["title"],
            "price": price,
            "balance": new_balance,
            "payload": payload,
            "file_id": p.get("file_id"),
            "file_type": p.get("file_type"),
            "api_id": p.get("api_id"),
            "section_code": None,
        }

    return await db.tx(_do)


async def mark_delivered(order_id: int, payload: Optional[str] = None) -> bool:
    """
    تسجيل التسليم — يعيد True فقط إذا تم تحديث الطلب فعلياً في القاعدة.
    يمنع تسجيل التسليم نفسه مرتين (لا يُحدَّث طلب بحالة delivered/refunded).
    """
    updated = await db.execute_count(
        "UPDATE orders SET status='delivered', delivered=?, delivered_at=?"
        " WHERE id=? AND status IN ('pending','paid')",
        ((payload or "")[:4000], now_str(), int(order_id)),
    )
    return updated == 1


async def fail_delivery(order_id: int, reason: str = "", admin_id: int = 0) -> dict:
    """
    فشل التسليم: إعادة المبلغ كاملاً مرة واحدة + إرجاع عنصر المخزون للبيع.
    يعيد: {ok, refunded:bool, amount, user_id, title, error}
    """
    def _do(cur: sqlite3.Cursor) -> dict:
        cur.execute("SELECT * FROM orders WHERE id=?", (order_id,))
        row = cur.fetchone()
        if not row:
            return {"ok": False, "error": "not_found"}
        o = dict(row)

        if o["status"] == "refunded":
            return {"ok": False, "error": "already_refunded", "user_id": o["user_id"]}

        # قفل الطلب: من pending/paid إلى refunded فقط
        cur.execute(
            "UPDATE orders SET status='refunded', fail_reason=? WHERE id=? AND status IN ('pending','paid')",
            ((reason or "")[:500], order_id),
        )
        if cur.rowcount != 1:
            return {"ok": False, "error": "already_refunded", "user_id": o["user_id"]}

        # إرجاع عنصر المخزون (إن وُجد) للبيع مرة أخرى
        cur.execute(
            "UPDATE product_stock SET order_id=NULL, reserved_at=NULL WHERE order_id=?",
            (order_id,),
        )

        amount = int(o["total"])
        cur.execute("SELECT balance FROM wallets WHERE user_id=?", (o["user_id"],))
        w = cur.fetchone()
        if w is None:
            cur.execute(
                "INSERT INTO wallets(user_id, balance, updated_at) VALUES(?,?,?)",
                (o["user_id"], 0, now_str()),
            )
            balance = 0
        else:
            balance = int(w["balance"])

        new_balance = balance + amount
        cur.execute(
            "UPDATE wallets SET balance=?, updated_at=? WHERE user_id=?",
            (new_balance, now_str(), o["user_id"]),
        )
        cur.execute(
            "INSERT INTO transactions(ref, idem, user_id, delta, balance_after, type, ref_type,"
            " ref_id, note, created_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
            (new_ref("TX"), f"refund:order:{order_id}", o["user_id"], amount, new_balance,
             "refund", "order", order_id, reason or "استرداد طلب", now_str()),
        )
        return {
            "ok": True,
            "user_id": o["user_id"],
            "amount": amount,
            "title": o["title"],
            "balance": new_balance,
            "admin_id": admin_id,
        }

    return await db.tx(_do)


async def refund_order(order_id: int, admin_id: int = 0, reason: str = "") -> dict:
    """
    استرداد إداري للطلب (مرة واحدة فقط، مع إرجاع المخزون).
    يسمح باسترداد الطلبات المسلّمة أيضاً (بخلاف فشل التسليم التلقائي).
    """
    def _do(cur: sqlite3.Cursor) -> dict:
        cur.execute("SELECT * FROM orders WHERE id=?", (order_id,))
        row = cur.fetchone()
        if not row:
            return {"ok": False, "error": "not_found"}
        o = dict(row)
        if o["status"] == "refunded":
            return {"ok": False, "error": "already_refunded", "user_id": o["user_id"]}

        cur.execute(
            "UPDATE orders SET status='refunded', fail_reason=? WHERE id=?"
            " AND status IN ('pending','paid','delivered')",
            ((reason or "استرداد إداري")[:500], order_id),
        )
        if cur.rowcount != 1:
            return {"ok": False, "error": "already_refunded", "user_id": o["user_id"]}

        cur.execute("UPDATE product_stock SET order_id=NULL, reserved_at=NULL WHERE order_id=?",
                    (order_id,))

        amount = int(o["total"])
        cur.execute("SELECT balance FROM wallets WHERE user_id=?", (o["user_id"],))
        w = cur.fetchone()
        if w is None:
            cur.execute("INSERT INTO wallets(user_id, balance, updated_at) VALUES(?,?,?)",
                        (o["user_id"], 0, now_str()))
            balance = 0
        else:
            balance = int(w["balance"])

        new_balance = balance + amount
        cur.execute("UPDATE wallets SET balance=?, updated_at=? WHERE user_id=?",
                    (new_balance, now_str(), o["user_id"]))
        cur.execute(
            "INSERT INTO transactions(ref, idem, user_id, delta, balance_after, type, ref_type,"
            " ref_id, note, created_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
            (new_ref("TX"), f"refund:order:{order_id}", o["user_id"], amount, new_balance,
             "refund", "order", order_id, reason or "استرداد إداري", now_str()),
        )
        return {"ok": True, "user_id": o["user_id"], "amount": amount,
                "title": o["title"], "balance": new_balance, "admin_id": admin_id}

    return await db.tx(_do)


async def add_stock_items(product_id: int, items: list) -> int:
    now = now_str()
    clean = [str(it).strip() for it in items if str(it).strip()]
    if not clean:
        return 0
    await db.executemany(
        "INSERT INTO product_stock(product_id, payload, order_id, created_at) VALUES(?,?,NULL,?)",
        [(product_id, it, now) for it in clean],
    )
    return len(clean)


async def list_stock_items(product_id: int, only_available: bool = False) -> list:
    sql = "SELECT * FROM product_stock WHERE product_id=?"
    if only_available:
        sql += " AND order_id IS NULL"
    sql += " ORDER BY id"
    return await db.fetch(sql, (product_id,))


async def delete_stock_item(item_id: int) -> bool:
    """حذف عنصر مخزون غير مباع فقط."""
    return await db.execute_count(
        "DELETE FROM product_stock WHERE id=? AND order_id IS NULL", (item_id,)
    ) == 1


async def count_stock(product_id: int) -> dict:
    available = int(await db.scalar(
        "SELECT COUNT(*) FROM product_stock WHERE product_id=? AND order_id IS NULL",
        (product_id,),
    ))
    sold = int(await db.scalar(
        "SELECT COUNT(*) FROM product_stock WHERE product_id=? AND order_id IS NOT NULL",
        (product_id,),
    ))
    return {"available": available, "sold": sold}


# ======================================================================
#  الوحدة: app/services/api_client.py
# ======================================================================
"""عميل تكامل خارجي عام (بدون تكاملات وهمية).

كل تكامل يُعرَّف من لوحة الإدارة: base_url + api_key + headers.
عند شراء منتج مرتبط بتكامل، يُرسَل طلب POST بصيغة JSON:

    {"product_id": 1, "section": "emails", "user_id": 55, "order_id": 120}

والاستجابة المتوقعة:

    {"ok": true, "item": "المحتوى الذي سيُسلَّم للمستخدم"}

أي استجابة مختلفة تُعتبر فشلاً، ويُسترد المبلغ تلقائياً.

حماية إضافية:
  - رفض العناوين المحلية/الداخلية (SSRF) قبل إرسال أي طلب.
  - إعادة المحاولة عند انقطاع الشبكة أو 5xx (مع تراجع تدريجي).
  - مفتاح منع تكرار لكل طلب (X-Idempotency-Key) + تسجيل في api_calls
    حتى لا يُنفَّذ الطلب الخارجي مرتين لنفس الطلب.
  - أي خطأ يُسجَّل بدون مفاتيح (تُنقّى الرسائل).
"""

import asyncio
import ipaddress
import json
import socket
from typing import Optional
from urllib.parse import urlparse

import aiohttp


ALLOWED_SCHEMES = ("http", "https")
ALLOWED_PORTS = {80, 443, 8080, 8443}
_RETRY_STATUS = {429, 500, 502, 503, 504}


class UrlError(ValueError):
    """رابط غير مسموح."""


def validate_url(url: str, check_dns: bool = True) -> str:
    """
    التحقق من الرابط ومنع الوصول للشبكات الداخلية.
    يرفع UrlError برسالة قصيرة عند الرفض.
    """
    url = (url or "").strip()
    if not url:
        raise UrlError("empty")
    parsed = urlparse(url)
    if parsed.scheme not in ALLOWED_SCHEMES:
        raise UrlError("scheme")
    host = parsed.hostname
    if not host:
        raise UrlError("host")
    try:
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
    except ValueError:
        raise UrlError("port") from None
    if port not in ALLOWED_PORTS:
        raise UrlError("port")
    if host.lower() in ("localhost", "localhost.localdomain"):
        raise UrlError("local")
    if parsed.username or parsed.password:
        raise UrlError("credentials-in-url")

    # فحص العنوان الحرفي
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        ip = None
    if ip is not None and _is_blocked_ip(ip):
        raise UrlError("private")

    if check_dns and ip is None:
        try:
            infos = socket.getaddrinfo(host, port, proto=socket.IPPROTO_TCP)
        except socket.gaierror:
            raise UrlError("dns") from None
        for info in infos:
            addr = info[4][0]
            try:
                if _is_blocked_ip(ipaddress.ip_address(addr)):
                    raise UrlError("private")
            except ValueError:
                raise UrlError("dns") from None
    return url


def _is_blocked_ip(ip) -> bool:
    return bool(
        ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
        or ip.is_multicast or ip.is_unspecified
    )


async def get_integration(api_id: int) -> Optional[dict]:
    return await db.fetchone("SELECT * FROM api_integrations WHERE id=? AND is_active=1", (api_id,))


def _headers(api: dict) -> dict:
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    try:
        extra = json.loads(api.get("headers") or "{}")
        if isinstance(extra, dict):
            headers.update({str(k): str(v) for k, v in extra.items()})
    except Exception:
        pass
    key = decrypt(api.get("api_key"))
    if key:
        headers.setdefault("Authorization", f"Bearer {key}")
        headers.setdefault("X-API-KEY", key)
    return headers


async def _record(order_id: Optional[int], status: str, item: Optional[str],
                  error: Optional[str], attempts: int) -> None:
    if not order_id:
        return
    try:
        await db.execute(
            "INSERT INTO api_calls(order_id, status, item, error, attempts, created_at, updated_at)"
            " VALUES(?,?,?,?,?,?,?)"
            " ON CONFLICT(order_id) DO UPDATE SET status=excluded.status, item=excluded.item,"
            " error=excluded.error, attempts=excluded.attempts, updated_at=excluded.updated_at",
            (order_id, status, item, error, attempts, now_str(), now_str()),
        )
    except Exception:
        pass


async def previous_call(order_id: int) -> Optional[dict]:
    return await db.fetchone("SELECT * FROM api_calls WHERE order_id=?", (order_id,))


async def call_integration(
    api: dict,
    payload: dict,
    timeout: int = 20,
    retries: int = 2,
    backoff: float = 1.5,
    order_id: Optional[int] = None,
) -> dict:
    """
    تنفيذ الطلب الخارجي بأمان.
    يعيد {"ok": bool, "item": str} أو {"ok": False, "error": code}.
    """
    # منع تنفيذ نفس الاستدعاء مرتين لنفس الطلب (قبل أي اتصال)
    if order_id:
        prev = await previous_call(order_id)
        if prev and prev.get("status") == "ok":
            return {"ok": True, "item": prev.get("item") or "", "cached": True}

    raw_url = (api.get("base_url") or "").strip()
    try:
        url = validate_url(raw_url)
    except UrlError as exc:
        await _record(order_id, "error", None, f"url:{exc}", 0)
        await _update_status(api, "error", f"url:{exc}")
        return {"ok": False, "error": f"url:{exc}", "detail": "invalid_url"}

    headers = _headers(api)
    if order_id:
        headers["X-Idempotency-Key"] = f"order-{order_id}"

    attempts = 0
    result = {"ok": False, "error": "unknown"}
    last_error = ""

    while attempts <= max(0, int(retries)):
        attempts += 1
        try:
            client_timeout = aiohttp.ClientTimeout(total=timeout)
            async with aiohttp.ClientSession(timeout=client_timeout) as session:
                async with session.post(url, json=payload, headers=headers,
                                        allow_redirects=False) as resp:
                    body = await resp.text()
                    status = resp.status
            if status != 200:
                last_error = f"HTTP {status}: {sanitize(body, 200)}"
                result = {"ok": False, "error": last_error}
                if status in _RETRY_STATUS and attempts <= retries:
                    await asyncio.sleep(backoff * attempts)
                    continue
                break
            try:
                data = json.loads(body)
            except Exception:
                result = {"ok": False, "error": "invalid_json"}
                break
            if isinstance(data, dict) and data.get("ok") and data.get("item"):
                result = {"ok": True, "item": str(data["item"])}
                break
            result = {"ok": False, "error": "unexpected_response"}
            break
        except asyncio.TimeoutError:
            last_error = "timeout"
            result = {"ok": False, "error": "timeout"}
        except aiohttp.ClientError as exc:
            last_error = f"{type(exc).__name__}"[:60]
            result = {"ok": False, "error": last_error}
        except Exception as exc:  # noqa: BLE001
            last_error = sanitize(f"{type(exc).__name__}: {exc}", 150)
            result = {"ok": False, "error": last_error}
        if attempts <= retries:
            await asyncio.sleep(backoff * attempts)

    await _record(order_id, "ok" if result.get("ok") else "error",
                  result.get("item"), None if result.get("ok") else result.get("error"), attempts)
    await _update_status(api, "ok" if result.get("ok") else "error",
                         None if result.get("ok") else result.get("error"))
    result["attempts"] = attempts
    return result


async def _update_status(api: dict, status: str, error: Optional[str]) -> None:
    try:
        await db.execute(
            "UPDATE api_integrations SET last_status=?, last_error=? WHERE id=?",
            (status, sanitize(error, 250) if error else None, api.get("id")),
        )
    except Exception:
        pass


async def ping_integration(api: dict) -> dict:
    """اختبار اتصال بسيط (GET على العنوان) مع نفس حماية الشبكة الداخلية."""
    raw_url = (api.get("base_url") or "").strip()
    try:
        url = validate_url(raw_url)
    except UrlError as exc:
        return {"ok": False, "error": f"url:{exc}"}
    headers = _headers(api)
    try:
        client_timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=client_timeout) as session:
            async with session.get(url, headers=headers, allow_redirects=False) as resp:
                return {"ok": resp.status < 500, "status": resp.status}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": sanitize(f"{type(exc).__name__}: {exc}", 200)}


# ======================================================================
#  الوحدة: app/services/gate.py
# ======================================================================
"""منطق التحقق: CAPTCHA آمن + الاشتراك الإجباري."""

import hashlib
import json
import random
import secrets
import time
from typing import List, Optional, Tuple




# ============================ CAPTCHA ============================
def new_captcha() -> Tuple[str, str, List[str]]:
    """يعيد (نص السؤال, الجواب الصحيح, الخيارات)."""
    op = random.choice(["+", "-", "×"])
    if op == "+":
        a, b = random.randint(2, 25), random.randint(2, 25)
        answer = a + b
    elif op == "-":
        a, b = random.randint(10, 40), random.randint(1, 10)
        if a < b:
            a, b = b, a
        answer = a - b
    else:
        a, b = random.randint(2, 9), random.randint(2, 9)
        answer = a * b

    question = f"{a} {op} {b}"
    options = {str(answer)}
    while len(options) < 4:
        wrong = answer + random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        if wrong >= 0 and str(wrong) != str(answer):
            options.add(str(wrong))
    opts = list(options)
    random.shuffle(opts)
    return question, str(answer), opts


def _hash(token: str, answer: str) -> str:
    return hashlib.sha256(f"{token}:{answer}".encode("utf-8")).hexdigest()


async def issue_captcha(tg_id: int) -> Tuple[str, List[str], str]:
    """
    ينشئ سؤالاً جديداً ويحفظ الجواب مشفّراً (hash) مع صلاحية زمنية.
    يعيد (السؤال, الخيارات, التوكن).
    """
    question, answer, options = new_captcha()
    token = secrets.token_hex(8)
    await db.execute(
        "INSERT INTO captchas(tg_id, token, answer_hash, options, expires_at, tries, blocked_until)"
        " VALUES(?,?,?,?,?,0,0)"
        " ON CONFLICT(tg_id) DO UPDATE SET token=excluded.token,"
        " answer_hash=excluded.answer_hash, options=excluded.options,"
        " expires_at=excluded.expires_at, tries=0",
        (tg_id, token, _hash(token, answer), json.dumps(options),
         time.time() + int(CAPTCHA_TTL)),
    )
    return question, options, token


async def blocked_for(tg_id: int) -> int:
    """عدد الثواني المتبقية في التجميد (0 إذا لم يكن مجمّداً)."""
    row = await db.fetchone("SELECT blocked_until FROM captchas WHERE tg_id=?", (tg_id,))
    if not row:
        return 0
    left = float(row.get("blocked_until") or 0) - time.time()
    return max(0, int(left))


async def verify_captcha(tg_id: int, token: str, index: int) -> str:
    """
    التحقق من إجابة CAPTCHA.
    النتائج: ok | wrong | expired | blocked | missing
    - لا يمكن تجاوز التحقق بإرسال Callback يدوي: التوكن عشوائي والجواب مخزّن كـ hash
      ويُستهلك مرة واحدة فقط.
    """
    left = await blocked_for(tg_id)
    if left:
        return "blocked"

    row = await db.fetchone("SELECT * FROM captchas WHERE tg_id=?", (tg_id,))
    if not row:
        return "missing"
    if (row.get("token") or "") != (token or ""):
        await _bump_tries(tg_id, row)
        return "wrong"
    if float(row.get("expires_at") or 0) < time.time():
        await db.execute("DELETE FROM captchas WHERE tg_id=?", (tg_id,))
        return "expired"

    try:
        options = json.loads(row.get("options") or "[]")
        chosen = str(options[int(index)])
    except (ValueError, TypeError, IndexError, KeyError):
        await _bump_tries(tg_id, row)
        return "wrong"

    if _hash(row["token"], chosen) != row.get("answer_hash"):
        await _bump_tries(tg_id, row)
        return "wrong"

    await db.execute("DELETE FROM captchas WHERE tg_id=?", (tg_id,))
    return "ok"


async def _bump_tries(tg_id: int, row: dict) -> None:
    tries = int(row.get("tries") or 0) + 1
    if tries >= int(CAPTCHA_TRIES):
        await db.execute(
            "UPDATE captchas SET tries=?, blocked_until=? WHERE tg_id=?",
            (tries, time.time() + int(CAPTCHA_COOLDOWN), tg_id),
        )
    else:
        await db.execute("UPDATE captchas SET tries=? WHERE tg_id=?", (tries, tg_id))


# ============================ الاشتراك الإجباري ============================
async def active_channels() -> list:
    return await db.fetch("SELECT * FROM force_channels WHERE is_active=1 ORDER BY sort, id")


async def check_channels(bot, user_id: int) -> Tuple[bool, list]:
    """
    يعيد (هل مشترك في الكل؟, القنوات الناقصة).
    إذا تعذّر الفحص تماماً (البوت ليس مديراً) يُعتبر المستخدم مشتركاً (fail-open)
    حتى لا يُغلق البوت على الجميع، مع تسجيل الخطأ في الطرفية.
    """
    channels = await active_channels()
    if not channels:
        return True, []

    missing = []
    errors = 0
    for ch in channels:
        chat_id = str(ch["chat_id"]).strip()
        try:
            member = await bot.get_chat_member(chat_id=chat_id, user_id=user_id)
            status = getattr(member, "status", "")
            status = getattr(status, "value", status)
            if status in ("left", "kicked"):
                missing.append(ch)
            elif status == "restricted" and not getattr(member, "is_member", False):
                missing.append(ch)
        except Exception as exc:  # noqa: BLE001
            errors += 1
            print(f"[force-sub] تعذّر فحص {chat_id}: {type(exc).__name__}: {exc}")

    if errors == len(channels):
        return True, []
    return len(missing) == 0, missing


async def needs_subscription_recheck(user: dict) -> bool:
    """هل حان وقت إعادة فحص الاشتراك؟ (توفيراً لاستدعاءات تيليجرام)."""
    if not user or not user.get("is_verified"):
        return False
    from datetime import datetime

    last = user.get("last_sub_check")
    if not last:
        return True
    try:
        delta = datetime.now() - datetime.strptime(last, "%Y-%m-%d %H:%M:%S")
        return delta.total_seconds() >= int(FORCE_SUB_RECHECK)
    except Exception:
        return True


# ======================================================================
#  الوحدة: app/services/tg_accounts.py
# ======================================================================
"""
فحص حسابات تيليجرام عبر Telethon — قبل ما تنباع للمشتري.

الوظائف:
  - التحقق من صلاحية الحساب: يسجّل الدخول فعلياً ويعيد بياناته.
  - كشف الحسابات التالفة/المحظورة/المنتهية وحذفها من المخزون تلقائياً.
  - تصدير جلسة StringSession بعد نجاح الدخول، فيصير العنصر الذي يُسلَّم
    للمشتري جاهزاً للاستخدام:  phone|session
  - يقبل أكثر من صيغة سطر:
        +9665xxxxxxx|12345            (رقم + كود الدخول)
        +9665xxxxxxx|12345|كلمة-التحقق  (رقم + كود + كلمة مرور 2FA)
        +9665xxxxxxx|session:1BVtsOK…   (رقم + جلسة جاهزة)
        session:1BVtsOK…                (جلسة فقط)
        1BVtsOK…                        (جلسة فقط، تُكتشف تلقائياً)

المكتبة اختيارية: إن لم تكن Telethon مثبّتة أو لم تُضبط API_ID/API_HASH
يبقى المتجر شغّالاً طبيعياً، وتُبلَّغ الإدارة بالسبب بدل تعطّل البوت.
"""

import asyncio
import re
from typing import Any, Callable, Iterable, Optional, Sequence


try:  # المكتبة اختيارية — البوت يعمل بدونها
    from telethon import TelegramClient
    from telethon.sessions import StringSession

    TELETHON_AVAILABLE = True
    TELETHON_ERROR = ""
except Exception as exc:  # noqa: BLE001
    TelegramClient = None  # type: ignore[assignment]
    StringSession = None  # type: ignore[assignment]
    TELETHON_AVAILABLE = False
    TELETHON_ERROR = f"{type(exc).__name__}"


# ============================ حالات الفحص ============================
STATUS_LABELS: dict[str, tuple[str, str]] = {
    "valid": ("سليم ويعمل ✅", "Valid and alive ✅"),
    "session_valid": ("الجلسة سليمة ✅", "Session is valid ✅"),
    "no_lib": ("مكتبة Telethon غير مثبّتة", "Telethon is not installed"),
    "no_creds": ("API_ID / API_HASH غير مضبوطين", "API_ID / API_HASH are not set"),
    "bad_api": ("بيانات API غير صحيحة", "Invalid API credentials"),
    "bad_phone": ("رقم غير صالح", "Invalid phone number"),
    "need_code": ("يحتاج كود الدخول", "Login code required"),
    "need_password": ("يحتاج كلمة مرور التحقق (2FA)", "Two-step password required"),
    "bad_code": ("كود الدخول خاطئ", "Wrong login code"),
    "expired_code": ("كود الدخول منتهي", "Login code expired"),
    "bad_password": ("كلمة مرور 2FA خاطئة", "Wrong 2FA password"),
    "banned": ("محظور من تيليجرام ⛔", "Banned on Telegram ⛔"),
    "deactivated": ("حساب محذوف/معطّل ⛔", "Deactivated account ⛔"),
    "not_registered": ("الرقم غير مسجّل على تيليجرام", "Number not on Telegram"),
    "session_dead": ("الجلسة منتهية ⛔", "Session expired ⛔"),
    "flood": ("ضغط كبير من تيليجرام، أعد المحاولة بعد قليل", "Flood wait, retry later"),
    "timeout": ("انتهت مهلة الاتصال", "Connection timeout"),
    "error": ("خطأ غير متوقع", "Unexpected error"),
    "empty": ("سطر فارغ", "Empty line"),
}

# الحالات التي تعني "هذا الحساب ميّت — لا يجوز بيعه"
DEAD_STATUSES = {"banned", "deactivated", "session_dead", "not_registered",
                 "bad_phone", "bad_code", "expired_code", "bad_password"}

# حالات توقف الدفعة كلها (لا معنى لمحاولة بقية العناصر)
STOP_STATUSES = {"no_lib", "no_creds", "bad_api"}

OK_STATUSES = {"valid", "session_valid"}

_SEP = re.compile(r"\s*[|;,؛،]\s*")
_PHONE_RE = re.compile(r"\d{6,15}")
_SESSION_RE = re.compile(r"1[A-Za-z0-9_\-+/=]{30,}")
_LINE_HINT = re.compile(r"^\+?[0-9][0-9\s\-()]{5,22}\s*[|;,]\s*\S+")


# ============================ أدوات ============================
def available() -> bool:
    """هل يمكن الفحص الآن؟ (Telethon مثبّت + بيانات API مضبوطة)."""
    return TELETHON_AVAILABLE and bool(api_credentials()[0] and api_credentials()[1])


def installed() -> bool:
    return TELETHON_AVAILABLE


def api_credentials() -> tuple[int, str]:
    """قراءة API_ID/API_HASH في كل مرة (تسمح بضبطها من داخل البوت)."""
    try:
        api_id = int(getattr(config, "TELEGRAM_API_ID", 0) or 0)
    except (TypeError, ValueError):
        api_id = 0
    api_hash = str(getattr(config, "TELEGRAM_API_HASH", "") or "").strip()
    return api_id, api_hash


def creds_ready() -> bool:
    api_id, api_hash = api_credentials()
    return bool(api_id and api_hash)


def auto_check() -> bool:
    return bool(getattr(config, "TG_AUTO_CHECK", True))


def save_api_credentials(api_id: Any, api_hash: Any) -> bool:
    """حفظ بيانات API في bot_config.json + تفعيلها فوراً بدون إعادة تشغيل."""
    try:
        api_id_i = int(str(api_id).strip())
    except (TypeError, ValueError):
        return False
    api_hash_s = str(api_hash or "").strip()
    if api_id_i <= 0 or len(api_hash_s) < 20:
        return False
    ok = True
    try:
        ok = config.save_extra("TELEGRAM_API_ID", api_id_i) and ok
        ok = config.save_extra("TELEGRAM_API_HASH", api_hash_s) and ok
    except Exception:  # noqa: BLE001
        ok = False
    try:  # تفعيل فوري في نفس العملية
        config.TELEGRAM_API_ID = api_id_i
        config.TELEGRAM_API_HASH = api_hash_s
    except Exception:  # noqa: BLE001
        pass
    return ok


def set_auto_check(enabled: Any) -> bool:
    """تشغيل/إيقاف الفحص التلقائي عند إضافة المخزون (يُحفظ ويُطبّق فوراً)."""
    flag = bool(enabled)
    ok = True
    try:
        ok = config.save_extra("TG_AUTO_CHECK", "1" if flag else "0")
    except Exception:  # noqa: BLE001
        ok = False
    try:
        config.TG_AUTO_CHECK = flag
    except Exception:  # noqa: BLE001
        pass
    return ok


def status_text(lang: str = "ar") -> str:
    """وصف سريع لحالة إعداد الفحص."""
    if not TELETHON_AVAILABLE:
        return "❌ Telethon غير مثبّت" if lang != "en" else "❌ Telethon not installed"
    if not creds_ready():
        return "⚠️ API_ID/API_HASH ناقص" if lang != "en" else "⚠️ API_ID/API_HASH missing"
    return "✅ جاهز" if lang != "en" else "✅ Ready"


def normalize_phone(raw: Any) -> str:
    """تنظيف الرقم: يبقي الأرقام فقط ويسبقه بعلامة +."""
    digits = "".join(ch for ch in str(raw or "") if ch.isdigit())
    return f"+{digits}" if digits else ""


def looks_like(line: Any) -> bool:
    """
    هل السطر يشبه بيانات حساب تيليجرام؟ (رقم|شيء أو جلسة)
    يُستخدم لتشغيل الفحص تلقائياً على المخزون الذي يحتاجه فقط.
    """
    raw = str(line or "").strip()
    if not raw:
        return False
    if _LINE_HINT.search(raw):
        return True
    return bool(_SESSION_RE.search(raw))


def parse_line(line: Any) -> dict:
    """
    تحليل سطر المخزون إلى حقول مفهومة.

    يعيد: {"raw", "phone", "code", "password", "session"}
    """
    raw = str(line or "").strip()
    out = {"raw": raw, "phone": "", "code": "", "password": "", "session": ""}
    if not raw:
        return out

    parts = [p.strip() for p in _SEP.split(raw) if p.strip()]
    rest: list[str] = []
    for token in parts:
        low = token.lower()
        if low.startswith("session:") or low.startswith("session="):
            out["session"] = token.split(":", 1)[-1].split("=", 1)[-1].strip()
            continue
        if _SESSION_RE.fullmatch(token) and len(token) > 30:
            out["session"] = token
            continue
        rest.append(token)

    if not out["session"]:
        # جلسة ملتصقة بدون فاصل: "1BVtsOK..." كسطر واحد
        if _SESSION_RE.fullmatch(raw) and len(raw) > 30:
            out["session"] = raw
            return out

    for token in rest:
        digits = "".join(ch for ch in token if ch.isdigit())
        is_phone = (
            not out["phone"]
            and 8 <= len(digits) <= 15
            and (token.strip().startswith("+") or len(digits) >= 10)
        )
        if is_phone:
            out["phone"] = normalize_phone(token)
        elif not out["code"]:
            out["code"] = token
        elif not out["password"]:
            out["password"] = token

    return out


def deliverable(result: dict) -> str:
    """الشكل الذي يُسلَّم للمشتري: phone|session إن توفّرت جلسة، وإلا السطر كما هو."""
    session = str(result.get("session") or "").strip()
    phone = str(result.get("phone") or "").strip()
    if session and phone:
        return f"{phone}|session:{session}"
    if session:
        return f"session:{session}"
    return str(result.get("raw") or "").strip()


def status_label(status: str, lang: str = "ar") -> str:
    pair = STATUS_LABELS.get(status)
    if not pair:
        return status
    return pair[1] if lang == "en" else pair[0]


# ============================ الفحص ============================
def _result(raw: str, parsed: Optional[dict] = None) -> dict:
    parsed = parsed or parse_line(raw)
    return {
        "raw": raw,
        "ok": False,
        "status": "",
        "phone": parsed.get("phone", ""),
        "uid": 0,
        "name": "",
        "username": "",
        "premium": False,
        "session": "",
        "note": "",
    }


def _fill_me(result: dict, me) -> dict:
    """تعبئة بيانات الحساب من كائن Telethon."""
    if me is None:
        return result
    try:
        result["uid"] = int(getattr(me, "id", 0) or 0)
    except (TypeError, ValueError):
        result["uid"] = 0
    name = " ".join(
        p for p in (getattr(me, "first_name", "") or "", getattr(me, "last_name", "") or "") if p
    ).strip()
    result["name"] = name or (getattr(me, "username", "") or "")
    result["username"] = getattr(me, "username", "") or ""
    result["premium"] = bool(getattr(me, "premium", False))
    phone = getattr(me, "phone", "") or ""
    if phone:
        result["phone"] = normalize_phone(phone)
    return result


def _finish(result: dict, status: str, me=None, session: str = "", note: str = "") -> dict:
    result["status"] = status
    result["ok"] = status in OK_STATUSES
    if me is not None:
        _fill_me(result, me)
    if session:
        result["session"] = session
    if note:
        result["note"] = note
    return result


_ERROR_MAP = {
    "ApiIdInvalidError": "bad_api",
    "ApiIdPublishedFloodError": "bad_api",
    "PhoneNumberInvalidError": "bad_phone",
    "PhoneNumberBannedError": "banned",
    "PhoneNumberUnoccupiedError": "not_registered",
    "PhoneCodeInvalidError": "bad_code",
    "PhoneCodeEmptyError": "bad_code",
    "PhoneCodeHashEmptyError": "bad_code",
    "PhoneCodeExpiredError": "expired_code",
    "PasswordHashInvalidError": "bad_password",
    "SessionPasswordNeededError": "need_password",
    "AuthKeyUnregisteredError": "session_dead",
    "UserDeactivatedBanError": "banned",
    "UserDeactivatedError": "deactivated",
    "AuthRestartError": "error",
    "FloodWaitError": "flood",
}


def _map_exception(result: dict, exc: BaseException) -> dict:
    name = type(exc).__name__
    status = _ERROR_MAP.get(name, "error")
    note = ""
    if status == "flood":
        seconds = getattr(exc, "seconds", 0) or 0
        note = f"wait {seconds}s" if seconds else ""
    elif status == "error":
        note = name
    return _finish(result, status, note=note)


def _make_client(session_string: str, api_id: int, api_hash: str):
    return TelegramClient(
        StringSession(session_string or None),
        api_id,
        api_hash,
        device_model="UNIQUE MARKET",
        system_version="1.0",
        app_version="1.0",
        connection_retries=2,
        retry_delay=1,
        timeout=15,
    )


async def _login(parsed: dict, api_id: int, api_hash: str) -> dict:
    """تسجيل الدخول الفعلي (جلسة جاهزة أو رقم + كود)."""
    result = _result(parsed.get("raw", ""), parsed)
    client = None
    try:
        if parsed.get("session"):
            client = _make_client(parsed["session"], api_id, api_hash)
            await client.connect()
            if not await client.is_user_authorized():
                return _finish(result, "session_dead")
            me = await client.get_me()
            if me is None:
                return _finish(result, "session_dead")
            return _finish(result, "session_valid", me=me,
                           session=parsed["session"])

        phone = parsed.get("phone") or ""
        code = parsed.get("code") or ""
        password = parsed.get("password") or ""
        if not phone:
            return _finish(result, "bad_phone")
        if not code:
            return _finish(result, "need_code")

        client = _make_client("", api_id, api_hash)
        await client.connect()
        sent = await client.send_code_request(phone)
        code_hash = getattr(sent, "phone_code_hash", None)
        try:
            await client.sign_in(phone=phone, code=code, phone_code_hash=code_hash)
        except Exception as exc:  # noqa: BLE001
            if type(exc).__name__ != "SessionPasswordNeededError":
                raise
            if not password:
                return _finish(result, "need_password")
            await client.sign_in(password=password)

        me = await client.get_me()
        if me is None:
            return _finish(result, "session_dead")
        session = ""
        if bool(getattr(config, "TG_SAVE_SESSION", True)):
            try:
                session = str(client.session.save() or "")
            except Exception:  # noqa: BLE001
                session = ""
        return _finish(result, "valid", me=me, session=session)
    except BaseException as exc:  # noqa: BLE001 - نترجم كل أخطاء Telethon لرسالة مفهومة
        return _map_exception(result, exc)
    finally:
        if client is not None:
            try:
                await client.disconnect()
            except Exception:  # noqa: BLE001
                pass


async def check_line(line: Any, timeout: int = 0) -> dict:
    """فحص سطر واحد وإرجاع نتيجة موحّدة."""
    raw = str(line or "").strip()
    parsed = parse_line(raw)
    result = _result(raw, parsed)

    if not raw:
        return _finish(result, "empty")
    if not TELETHON_AVAILABLE:
        return _finish(result, "no_lib", note=TELETHON_ERROR)
    api_id, api_hash = api_credentials()
    if not api_id or not api_hash:
        return _finish(result, "no_creds")
    if not parsed.get("session") and not parsed.get("phone"):
        return _finish(result, "bad_phone")

    limit = int(timeout or getattr(config, "TG_CHECK_TIMEOUT", 45) or 45)
    try:
        return await asyncio.wait_for(_login(parsed, api_id, api_hash), timeout=limit)
    except asyncio.TimeoutError:
        return _finish(result, "timeout")
    except Exception as exc:  # noqa: BLE001
        return _map_exception(result, exc)


async def check_many(
    lines: Sequence[str],
    timeout: int = 0,
    progress: Optional[Callable] = None,
) -> list[dict]:
    """فحص مجموعة أسطر بالتسلسل مع وقفة قصيرة بينها (تفادي الحظر)."""
    pause = float(getattr(config, "TG_CHECK_PAUSE", 1.2) or 0)
    results: list[dict] = []
    total = len(lines)
    for idx, line in enumerate(lines, 1):
        res = await check_line(line, timeout=timeout)
        results.append(res)
        if progress is not None:
            try:
                maybe = progress(idx, total, res)
                if asyncio.iscoroutine(maybe):
                    await maybe
            except Exception:  # noqa: BLE001
                pass
        if res.get("status") in STOP_STATUSES:
            break
        if pause and idx < total:
            await asyncio.sleep(pause)
    return results


# ============================ ربط المخزون ============================
async def verify_pending(
    product_id: int,
    payloads: Optional[Iterable[str]] = None,
    limit: int = 0,
    progress: Optional[Callable] = None,
) -> dict:
    """
    فحص عناصر المخزون غير المبيعة لمنتج:
      - يحذف العناصر الميتة (محظورة/منتهية/خاطئة) حتى لا تُباع للمشتري.
      - يحدّث العنصر السليم إلى phone|session عند نجاح التصدير.
    """
    rows = await db.fetch(
        "SELECT id, payload FROM product_stock WHERE product_id=? AND order_id IS NULL"
        " ORDER BY id",
        (product_id,),
    )
    if payloads is not None:
        wanted = {str(p).strip() for p in payloads if str(p).strip()}
        if wanted:
            rows = [r for r in rows if str(r["payload"] or "").strip() in wanted]

    rows = [r for r in rows if looks_like(r["payload"])]
    cap = int(limit or getattr(config, "TG_CHECK_LIMIT", 50) or 0)
    if cap > 0:
        rows = rows[:cap]

    results: list[dict] = []
    deleted = kept = upgraded = 0
    for idx, row in enumerate(rows, 1):
        res = await check_line(str(row["payload"] or ""))
        res["row_id"] = int(row["id"])
        results.append(res)

        if res.get("status") in DEAD_STATUSES:
            await db.execute(
                "DELETE FROM product_stock WHERE id=? AND order_id IS NULL", (int(row["id"]),)
            )
            res["deleted"] = True
            deleted += 1
        else:
            kept += 1
            if res.get("ok") and res.get("session"):
                new_payload = deliverable(res)
                if new_payload and new_payload != str(row["payload"] or "").strip():
                    await db.execute(
                        "UPDATE product_stock SET payload=? WHERE id=? AND order_id IS NULL",
                        (new_payload, int(row["id"])),
                    )
                    res["upgraded"] = True
                    upgraded += 1

        if progress is not None:
            try:
                maybe = progress(idx, len(rows), res)
                if asyncio.iscoroutine(maybe):
                    await maybe
            except Exception:  # noqa: BLE001
                pass

        if res.get("status") in STOP_STATUSES:
            break
        if float(getattr(config, "TG_CHECK_PAUSE", 1.2) or 0) and idx < len(rows):
            await asyncio.sleep(float(getattr(config, "TG_CHECK_PAUSE", 1.2) or 0))

    return {
        "checked": len(results),
        "total": len(rows),
        "deleted": deleted,
        "kept": kept,
        "upgraded": upgraded,
        "results": results,
        "skipped": max(0, len(rows) - len(results)),
    }


def format_result(res: dict, lang: str = "ar") -> str:
    """تقرير سطر واحد عن نتيجة فحص."""
    lines = [f"{'✅' if res.get('ok') else '⛔'} {status_label(res.get('status', ''), lang)}"]
    if res.get("phone"):
        lines.append(f"📱 {res['phone']}")
    if res.get("name"):
        lines.append(f"👤 {res['name']}")
    if res.get("uid"):
        lines.append(f"🆔 {res['uid']}")
    if res.get("username"):
        lines.append(f"🔗 @{res['username']}")
    if res.get("premium"):
        lines.append("💎 Premium")
    if res.get("session"):
        lines.append("🔑 " + ("جلسة جاهزة للتسليم" if lang != "en" else "Session ready"))
    if res.get("note"):
        lines.append(f"ℹ️ {res['note']}")
    return "\n".join(lines)


# ======================================================================
#  الوحدة: app/services/stats.py
# ======================================================================
"""إحصائيات دقيقة: فصل المبيعات عن الإيداعات وعن الأرباح وعن المسترد."""



async def public_stats() -> dict:
    return {
        "users": int(await db.scalar("SELECT COUNT(*) FROM users")),
        "products": int(await db.scalar("SELECT COUNT(*) FROM products WHERE is_active=1")),
        "orders": int(await db.scalar("SELECT COUNT(*) FROM orders WHERE status='delivered'")),
    }


async def admin_stats() -> dict:
    """
    المفاهيم مفصولة بوضوح:
      - المبيعات (sales): مجموع الطلبات المسلَّمة فقط.
      - المسترد (refunded): مجموع الطلبات المستردة.
      - صافي الإيراد (net_revenue) = المبيعات − المسترد.
      - الإيداعات (deposits): أموال دخلت المحفظة من الشحن (ليست أرباحاً).
      - أرصدة المستخدمين (liabilities): ما هو مستحق لهم في المحافظ.
      - أرباح البيع بالأرقام (numbers_paid) منفصلة.
    """
    users = int(await db.scalar("SELECT COUNT(*) FROM users"))
    banned = int(await db.scalar("SELECT COUNT(*) FROM users WHERE is_banned=1"))
    verified = int(await db.scalar("SELECT COUNT(*) FROM users WHERE is_verified=1"))
    products = int(await db.scalar("SELECT COUNT(*) FROM products"))
    active_products = int(await db.scalar("SELECT COUNT(*) FROM products WHERE is_active=1"))
    orders_total = int(await db.scalar("SELECT COUNT(*) FROM orders"))
    orders_delivered = int(await db.scalar("SELECT COUNT(*) FROM orders WHERE status='delivered'"))
    orders_pending = int(await db.scalar("SELECT COUNT(*) FROM orders WHERE status='pending'"))
    orders_refunded = int(await db.scalar("SELECT COUNT(*) FROM orders WHERE status='refunded'"))

    sales = int(await db.scalar(
        "SELECT COALESCE(SUM(total),0) FROM orders WHERE status='delivered'"))
    refunded = int(await db.scalar(
        "SELECT COALESCE(SUM(total),0) FROM orders WHERE status='refunded'"))
    net_revenue = sales - refunded

    deposits = int(await db.scalar(
        "SELECT COALESCE(SUM(delta),0) FROM transactions WHERE type='deposit'"))
    numbers_paid = int(await db.scalar(
        "SELECT COALESCE(SUM(delta),0) FROM transactions WHERE type='sale'"))
    adjustments = int(await db.scalar(
        "SELECT COALESCE(SUM(delta),0) FROM transactions WHERE type='adjust'"))

    balances = int(await db.scalar("SELECT COALESCE(SUM(balance),0) FROM wallets"))
    pending_r = int(await db.scalar("SELECT COUNT(*) FROM recharge_requests WHERE status='pending'"))
    pending_n = int(await db.scalar("SELECT COUNT(*) FROM number_requests WHERE status='pending'"))
    tsx = int(await db.scalar("SELECT COUNT(*) FROM transactions"))

    return {
        "users": users,
        "banned": banned,
        "verified": verified,
        "products": products,
        "active_products": active_products,
        "orders_total": orders_total,
        "orders_delivered": orders_delivered,
        "orders_pending": orders_pending,
        "orders_refunded": orders_refunded,
        "sales": sales,
        "refunded": refunded,
        "net_revenue": net_revenue,
        "deposits": deposits,
        "numbers_paid": numbers_paid,
        "adjustments": adjustments,
        "balances": balances,
        "pending_recharges": pending_r,
        "pending_numbers": pending_n,
        "transactions": tsx,
    }


async def ledger_page(limit: int = 12, offset: int = 0) -> list:
    return await db.fetch(
        "SELECT t.*, us.tg_id AS ut FROM transactions t"
        " LEFT JOIN users us ON us.id=t.user_id"
        " ORDER BY t.id DESC LIMIT ? OFFSET ?", (limit, offset))


async def ledger_count() -> int:
    return int(await db.scalar("SELECT COUNT(*) FROM transactions"))


# ======================================================================
#  الوحدة: app/middlewares.py
# ======================================================================
"""Middlewares: تسجيل المستخدم، الحظر، الصيانة، بوابة التحقق، حماية من السبام."""

import time
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject


# مسارات مسموحة قبل إكمال التحقق
_ALLOWED_CALLBACKS = ("cap:", "chk", "lang:")
_ALLOWED_COMMANDS = ("/start", "/help", "/id", "/lang")


class AccessMiddleware(BaseMiddleware):
    def __init__(self) -> None:
        self._last: Dict[tuple, tuple] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        user = data.get("event_from_user")
        if user is None or getattr(user, "is_bot", False):
            return None

        u = await db.get_or_create_user(user.id, user.username or "", user.first_name or "")
        lang = (u.get("lang") or "ar").lower()
        settings = await db.settings()

        data["u"] = u
        data["lang"] = lang
        data["settings"] = settings
        data["cur"] = settings.get("currency") or "USDT"
        is_adm = await is_admin(user.id)
        data["is_adm"] = is_adm

        # ---------- الحظر ----------
        if u.get("is_banned"):
            reason = u.get("ban_reason") or "—"
            text = t(lang, "banned", reason=reason)
            if isinstance(event, CallbackQuery):
                await event.answer(text, show_alert=True)
            elif isinstance(event, Message):
                await event.answer(text)
            return None

        # ---------- الصيانة (المدراء مستثنون دائماً) ----------
        if settings.get("maintenance") == "1" and not is_adm:
            text = settings.get(f"maintenance_text_{lang}") or t(lang, "maintenance")
            if isinstance(event, CallbackQuery):
                await event.answer(t(lang, "maintenance"), show_alert=True)
            elif isinstance(event, Message):
                await event.answer(text)
            return None

        # ---------- حماية بسيطة من السبام (نفس الزر فقط) ----------
        now = time.time()
        if isinstance(event, CallbackQuery):
            sig = (user.id, event.data or "")
            last_t, last_n = self._last.get(sig, (0.0, 0))
            if now - last_t < 1.0:
                last_n += 1
            else:
                last_n = 1
            self._last[sig] = (now, last_n)
            if len(self._last) > 5000:
                self._last.clear()
            if last_n > 6:
                try:
                    await event.answer()
                except Exception:
                    pass
                return None

        # ---------- إعادة فحص الاشتراك الإجباري (عند الحاجة فقط) ----------
        if (
            not is_adm
            and settings.get("force_sub_enabled", "1") == "1"
            and u.get("is_verified")
            and await needs_subscription_recheck(u)
        ):
            ok, missing = await check_channels(event.bot, user.id)
            if not ok:
                await db.set_verified(user.id, False)
                if isinstance(event, CallbackQuery):
                    try:
                        await event.answer(t(lang, "not_subscribed"), show_alert=True)
                    except Exception:
                        pass
                elif isinstance(event, Message):
                    try:
                        await event.answer(t(lang, "not_subscribed"))
                    except Exception:
                        pass
                return None
            await db.execute(
                "UPDATE users SET last_sub_check=? WHERE tg_id=?",
                (time.strftime("%Y-%m-%d %H:%M:%S"), user.id),
            )

        # ---------- بوابة التحقق ----------
        captcha_on = settings.get("captcha_enabled", "1") == "1"
        if captcha_on and not u.get("is_verified") and not is_adm:
            allowed = False
            if isinstance(event, CallbackQuery) and event.data:
                allowed = event.data.startswith(_ALLOWED_CALLBACKS)
            elif isinstance(event, Message) and event.text:
                allowed = event.text.startswith(_ALLOWED_COMMANDS)

            if not allowed:
                blocked = await blocked_for(user.id)
                if blocked:
                    text = t(lang, "captcha_blocked", sec=blocked)
                    if isinstance(event, CallbackQuery):
                        try:
                            await event.answer(text, show_alert=True)
                        except Exception:
                            pass
                    else:
                        try:
                            await event.answer(text)
                        except Exception:
                            pass
                    return None

                question, options, token = await issue_captcha(user.id)
                text = t(lang, "captcha_title") + "\n\n" + t(lang, "captcha_question", q=question)
                markup = captcha_kb(token, options)
                if isinstance(event, CallbackQuery):
                    try:
                        await event.answer(t(lang, "verify_first"), show_alert=True)
                        await event.message.answer(text, reply_markup=markup)
                    except Exception:
                        pass
                else:
                    try:
                        await event.answer(text, reply_markup=markup)
                    except Exception:
                        pass
                return None

        return await handler(event, data)


# ======================================================================
#  الوحدة: app/handlers/menu.py
# ======================================================================
"""الواجهة الرئيسية وتوجيه الأزرار الديناميكية."""

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message


router_menu = Router(name="menu")


async def send_home(bot, chat_id: int, lang: str, is_adm: bool, settings: dict) -> None:
    """إرسال الواجهة الرئيسية حسب إعدادات رسالة الترحيب."""
    wtype = (settings.get("welcome_type") or "text").lower()
    if lang == "en":
        # في الوضع الإنجليزي لا نعرض نصاً عربياً أبداً: نستخدم حقل EN ثم النص الافتراضي
        text = (settings.get("welcome_text_en") or "").strip() or t(lang, "welcome_default")
        caption = (settings.get("welcome_caption_en") or "").strip() or text
    else:
        text = (settings.get("welcome_text") or "").strip() or t(lang, "welcome_default")
        caption = (settings.get("welcome_caption") or "").strip() or text
    file_id = (settings.get("welcome_file_id") or "").strip()
    kb = await main_menu_kb(lang, is_adm)

    try:
        if wtype == "photo" and file_id:
            await bot.send_photo(chat_id, file_id, caption=caption, reply_markup=kb)
            return
        if wtype == "video" and file_id:
            await bot.send_video(chat_id, file_id, caption=caption, reply_markup=kb)
            return
    except Exception:
        pass  # إذا فشلت الوسائط نرجع للنص

    try:
        await bot.send_message(chat_id, text, reply_markup=kb, disable_web_page_preview=True)
    except Exception:
        pass


@router_menu.message(Command("menu"))
async def cmd_menu(message: Message, lang: str, settings: dict, is_adm: bool) -> None:
    await send_home(message.bot, message.chat.id, lang, is_adm, settings)


@router_menu.callback_query(F.data == "menu")
async def on_menu(cq: CallbackQuery, lang: str, settings: dict, is_adm: bool, state: FSMContext) -> None:
    await state.clear()
    await cq.answer()
    try:
        await cq.message.delete()
    except Exception:
        pass
    await send_home(cq.bot, cq.message.chat.id, lang, is_adm, settings)


@router_menu.callback_query(F.data == "noop")
async def on_noop(cq: CallbackQuery) -> None:
    await cq.answer()


@router_menu.callback_query(F.data.startswith("btn:"))
async def on_button(cq: CallbackQuery, u: dict, lang: str, settings: dict, is_adm: bool, state: FSMContext) -> None:
    await state.clear()
    try:
        btn_id = int((cq.data or "").split(":", 1)[1])
    except (ValueError, IndexError):
        await cq.answer("⚠️", show_alert=False)
        return

    b = await db.fetchone("SELECT * FROM buttons WHERE id=? AND is_active=1", (btn_id,))
    if not b:
        await cq.answer(t(lang, "not_found"), show_alert=True)
        return

    action = b["action"]
    payload = b["payload"]

    # استيراد متأخر لتفادي الدوران

    if action in ("section", "numbers", "accounts"):
        await open_section(cq, u, lang, settings, payload or "")
    elif action == "wallet":
        await open_wallet(cq, u, lang, settings)
    elif action == "recharge":
        await open_recharge(cq, u, lang, settings)
    elif action == "support":
        await open_support(cq, lang, settings)
    elif action == "stats":
        await open_stats(cq, lang, settings)
    elif action == "url":
        await cq.answer(f"🔗 {payload}" if payload else "⚠️", show_alert=True)
    else:
        await cq.answer(t(lang, "not_found"), show_alert=True)


# ======================================================================
#  الوحدة: app/handlers/gate.py
# ======================================================================
"""البوابة: /start، CAPTCHA، الاشتراك الإجباري، تغيير اللغة."""

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_gate = Router(name="gate")


# ============================ /start ============================
@router_gate.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext, u: dict, lang: str,
                    settings: dict, is_adm: bool) -> None:
    await state.clear()

    # الأدمن يتجاوز كل التحققات
    if is_adm:
        await db.set_verified(u["tg_id"], True)
        await send_home(message.bot, message.chat.id, lang, is_adm, settings)
        return

    captcha_on = settings.get("captcha_enabled", "1") == "1"
    if captcha_on and not u.get("is_verified"):
        await _send_captcha(message, u, lang)
        return

    if not u.get("is_verified"):
        if await _passes_channels(message, u, lang, settings):
            await db.set_verified(u["tg_id"], True)

    await send_home(message.bot, message.chat.id, lang, is_adm, settings)


# ============================ CAPTCHA ============================
async def _send_captcha(message: Message, u: dict, lang: str) -> None:
    left = await blocked_for(u["tg_id"])
    if left:
        await message.answer(t(lang, "captcha_blocked", sec=left))
        return

    question, options, token = await issue_captcha(u["tg_id"])
    text = t(lang, "captcha_title") + "\n\n" + t(lang, "captcha_question", q=question)
    await message.answer(text, reply_markup=captcha_kb(token, options))


@router_gate.callback_query(F.data.startswith("cap:"))
async def on_captcha(cq: CallbackQuery, u: dict, lang: str, settings: dict,
                     is_adm: bool) -> None:
    parts = (cq.data or "").split(":")
    if len(parts) != 3:
        await cq.answer(t(lang, "captcha_wrong"), show_alert=True)
        return
    _, token, index = parts
    result = await verify_captcha(u["tg_id"], token, index)

    if result == "blocked":
        left = await blocked_for(u["tg_id"])
        await cq.answer(t(lang, "captcha_blocked", sec=left), show_alert=True)
        return
    if result in ("wrong", "missing"):
        await cq.answer(t(lang, "captcha_wrong"), show_alert=True)
        fresh = await db.get_user(u["tg_id"])
        if fresh and not await blocked_for(u["tg_id"]):
            await _send_captcha(cq.message, fresh, lang)
        return
    if result == "expired":
        await cq.answer(t(lang, "captcha_expired"), show_alert=True)
        fresh = await db.get_user(u["tg_id"])
        if fresh:
            await _send_captcha(cq.message, fresh, lang)
        return

    # نجاح
    try:
        await cq.message.delete()
    except Exception:
        pass
    await cq.answer(t(lang, "captcha_passed"))

    if await _passes_channels(cq, u, lang, settings):
        await db.set_verified(u["tg_id"], True)
        await send_home(cq.bot, cq.message.chat.id, lang, is_adm, settings)


# ============================ الاشتراك الإجباري ============================
async def _passes_channels(event, u: dict, lang: str, settings: dict) -> bool:
    """إن نجح يعيد True، وإلا يرسل رسالة القنوات ويعيد False."""
    if settings.get("force_sub_enabled", "1") != "1":
        return True

    channels = await active_channels()
    if not channels:
        return True

    ok, missing = await check_channels(event.bot, u["tg_id"])
    if ok:
        return True

    kb = InlineKeyboardBuilder()
    for ch in missing or channels:
        chat_id = str(ch["chat_id"])
        link = ch.get("invite_link") or ""
        if not link:
            if chat_id.startswith("@"):
                link = f"https://t.me/{chat_id[1:]}"
            elif chat_id.startswith("-100"):
                link = ""
            else:
                link = ""
        if link:
            kb.row(InlineKeyboardButton(text=f"➕ {ch.get('title') or chat_id}", url=link))
    kb.row(InlineKeyboardButton(text=t(lang, "check_btn"), callback_data="chk"))

    target = event if isinstance(event, Message) else event.message
    try:
        await target.answer(t(lang, "must_sub"), reply_markup=kb.as_markup(),
                            disable_web_page_preview=True)
    except Exception:
        pass
    return False


@router_gate.callback_query(F.data == "chk")
async def on_check_sub(cq: CallbackQuery, u: dict, lang: str, settings: dict,
                       is_adm: bool) -> None:
    if settings.get("force_sub_enabled", "1") != "1":
        await db.set_verified(u["tg_id"], True)
        await cq.answer(t(lang, "sub_ok"))
        return

    ok, missing = await check_channels(cq.bot, u["tg_id"])
    if not ok:
        await cq.answer(t(lang, "not_subscribed"), show_alert=True)
        return

    await db.set_verified(u["tg_id"], True)
    await cq.answer(t(lang, "sub_ok"))
    try:
        await cq.message.delete()
    except Exception:
        pass
    await send_home(cq.bot, cq.message.chat.id, lang, is_adm, settings)


# ============================ اللغة ============================
@router_gate.callback_query(F.data.startswith("lang:"))
async def on_lang(cq: CallbackQuery, u: dict, settings: dict, is_adm: bool) -> None:
    new_lang = (cq.data or "lang:ar").split(":", 1)[1]
    if new_lang not in ("ar", "en"):
        new_lang = "ar"
    await db.execute("UPDATE users SET lang=? WHERE tg_id=?", (new_lang, u["tg_id"]))
    await cq.answer(t(new_lang, "lang_changed"))
    try:
        await cq.message.delete()
    except Exception:
        pass
    await send_home(cq.bot, cq.message.chat.id, new_lang, is_adm, settings)


# ============================ أوامر مساعدة ============================
@router_gate.message(Command("id"))
async def cmd_id(message: Message) -> None:
    await message.answer(
        f"🆔 <b>ID:</b> <code>{message.from_user.id}</code>\n"
        f"👤 <b>Username:</b> @{message.from_user.username or '—'}"
    )


@router_gate.message(Command("help"))
async def cmd_help(message: Message, lang: str) -> None:
    if lang == "en":
        text = (
            "🛍 <b>UNIQUE MARKET</b>\n\n"
            "/start — main menu\n"
            "/id — show your Telegram ID\n"
            "/help — this message"
        )
    else:
        text = (
            "🛍 <b>UNIQUE MARKET</b>\n\n"
            "/start — القائمة الرئيسية\n"
            "/id — عرض آي دي حسابك\n"
            "/help — هذه الرسالة"
        )
    await message.answer(text)


# ======================================================================
#  الوحدة: app/handlers/shop.py
# ======================================================================
"""قسم المتجر: الأقسام، المنتجات، الشراء والتسليم."""

import time
import uuid

from aiogram import F, Router
from aiogram.types import CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_shop = Router(name="shop")

PAGE_SIZE = 8
INTENT_TTL = 300  # صلاحية زر التأكيد (ثانية)


# ============================ الأقسام ============================
async def open_section(cq: CallbackQuery, u: dict, lang: str, settings: dict, code: str) -> None:
    section = await db.fetchone("SELECT * FROM sections WHERE code=? AND is_active=1", (code,))
    if not section:
        await cq.answer(t(lang, "not_found"), show_alert=True)
        return
    await open_section_row(cq, u, lang, settings, section)


async def open_section_row(cq: CallbackQuery, u: dict, lang: str, settings: dict,
                           section: dict, page: int = 0) -> None:
    action = section.get("action") or "products"

    if action == "numbers":
        # قديم: كان "بيع أرقام" — الآن قسم حسابات يُشترى منه مثل أي منتج
        action = "products"
    if action == "recharge":
        await open_recharge(cq, u, lang, settings)
        return
    if action == "support":
        await open_support(cq, lang, settings)
        return
    if action == "stats":
        await open_stats(cq, lang, settings)
        return

    title = pick(lang, section, "title_ar", "title_en", t(lang, "section_generic", sid=section["id"]))
    header = t(lang, "section_title", emoji=section.get("emoji") or "🗂", title=esc(title))

    total = int(await db.scalar(
        "SELECT COUNT(*) FROM products WHERE section_id=? AND is_active=1", (section["id"],)
    ))
    products = await db.fetch(
        "SELECT * FROM products WHERE section_id=? AND is_active=1 ORDER BY sort, id LIMIT ? OFFSET ?",
        (section["id"], PAGE_SIZE, page * PAGE_SIZE),
    )

    if not products:
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))
        await render(cq, f"{header}\n\n{t(lang, 'no_products')}", kb.as_markup())
        return

    kb = InlineKeyboardBuilder()
    for p in products:
        left = await stock_left(p)
        price = fmt_amount(p["price"], settings.get("currency") or "USDT")
        mark = "✅" if left != 0 else "❌"
        p_title = pick(lang, p, "title", "title_en", t(lang, "product_generic", pid=p["id"]))
        kb.row(InlineKeyboardButton(
            text=f"{mark} {p_title[:30]} — {price}"[:60],
            callback_data=f"prod:{p['id']}",
        ))

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"secl:{section['id']}:{page - 1}"))
    if (page + 1) * PAGE_SIZE < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"secl:{section['id']}:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))

    await render(cq, header, kb.as_markup())


@router_shop.callback_query(F.data.startswith("secl:"))
async def on_section_page(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    try:
        _, sid, page = (cq.data or "").split(":")
        sid, page = int(sid), int(page)
    except (ValueError, IndexError):
        await cq.answer("⚠️")
        return
    section = await db.fetchone("SELECT * FROM sections WHERE id=? AND is_active=1", (sid,))
    if not section:
        await cq.answer(t(lang, "not_found"), show_alert=True)
        return
    await open_section_row(cq, u, lang, settings, section, page=page)


# ============================ المنتج ============================
@router_shop.callback_query(F.data.startswith("prod:"))
async def on_product(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    try:
        pid = int((cq.data or "").split(":", 1)[1])
    except (ValueError, IndexError):
        await cq.answer("⚠️")
        return
    p = await db.fetchone("SELECT * FROM products WHERE id=? AND is_active=1", (pid,))
    if not p:
        await cq.answer(t(lang, "not_found"), show_alert=True)
        return

    cur = settings.get("currency") or "USDT"
    left = await stock_left(p)
    stock_txt = t(lang, "unlimited") if left < 0 else str(left)
    p_title = pick(lang, p, "title", "title_en", t(lang, "product_generic", pid=p["id"]))
    p_desc = pick(lang, p, "description", "desc_en", "—")
    sold = 0
    if (p["stock_mode"] or "") == "items":
        sold = int(await db.scalar(
            "SELECT COUNT(*) FROM product_stock WHERE product_id=? AND order_id IS NOT NULL",
            (pid,)) or 0)
    # بطاقة المنتج بالتنسيق الموحّد (ستايل)
    text = st_product(
        p_title, p["price"], cur, left,
        sold=sold if (p["stock_mode"] or "") == "items" else None,
        desc=p_desc, lang=lang,
        note=stock_txt if left == 0 else "",
    )

    kb = InlineKeyboardBuilder()
    if left != 0:
        kb.row(InlineKeyboardButton(text=t(lang, "buy_btn"), callback_data=f"buy:{pid}"))
    else:
        kb.row(InlineKeyboardButton(text=t(lang, "out_of_stock"), callback_data="noop"))
    section = await db.fetchone("SELECT * FROM sections WHERE id=?", (p["section_id"],))
    kb.row(InlineKeyboardButton(
        text=t(lang, "back"),
        callback_data=f"sec:{section['code']}" if section else "menu",
    ))
    await render(cq, text, kb.as_markup())


@router_shop.callback_query(F.data.startswith("buy:"))
async def on_buy(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    try:
        pid = int((cq.data or "").split(":", 1)[1])
    except (ValueError, IndexError):
        await cq.answer("⚠️")
        return
    p = await db.fetchone("SELECT * FROM products WHERE id=? AND is_active=1", (pid,))
    if not p:
        await cq.answer(t(lang, "not_found"), show_alert=True)
        return

    # توكن تأكيد يُستهلك مرة واحدة (يمنع الشراء المزدوج عند الضغط المتكرر)
    token = uuid.uuid4().hex
    await db.execute(
        "INSERT INTO purchase_intents(token, user_id, product_id, used, created_at, expires_at)"
        " VALUES(?,?,?,0,?,?)",
        (token, u["id"], pid, now_str(), time.time() + INTENT_TTL),
    )

    cur = settings.get("currency") or "USDT"
    balance = await get_balance(u["id"])
    p_title = pick(lang, p, "title", "title_en", t(lang, "product_generic", pid=p["id"]))
    text = t(lang, "confirm_buy", title=esc(p_title),
             price=fmt_amount(p["price"], cur), balance=fmt_amount(balance, cur))

    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text=t(lang, "confirm"), callback_data=f"buyok:{token}"),
        InlineKeyboardButton(text=t(lang, "cancel"), callback_data=f"prod:{pid}"),
    )
    await render(cq, text, kb.as_markup())


@router_shop.callback_query(F.data.startswith("buyok:"))
async def on_buy_confirm(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    token = (cq.data or "").split(":", 1)[1] if ":" in (cq.data or "") else ""
    cur = settings.get("currency") or "USDT"

    intent = await db.fetchone("SELECT * FROM purchase_intents WHERE token=?", (token,))
    if not intent or int(intent["user_id"]) != int(u["id"]) or float(intent["expires_at"]) < time.time():
        await cq.answer(t(lang, "error"), show_alert=True)
        return

    if int(intent.get("used") or 0):
        existing = await db.fetchone("SELECT * FROM orders WHERE idem=?", (token,))
        if existing:
            await cq.answer(t(lang, "buy_already", oid=existing["id"]), show_alert=True)
        else:
            await cq.answer(t(lang, "clicked_twice"), show_alert=True)
        return

    # استهلاك التوكن ذرّياً: الضغطة الثانية لا تمر
    claimed = await db.execute_count(
        "UPDATE purchase_intents SET used=1 WHERE token=? AND used=0", (token,)
    )
    if claimed != 1:
        await cq.answer(t(lang, "clicked_twice"), show_alert=True)
        return

    pid = int(intent["product_id"])
    result = await purchase(u["id"], pid, idem=token)

    if result.get("duplicate"):
        await cq.answer(t(lang, "buy_already", oid=result.get("order_id", 0)), show_alert=True)
        return

    if not result.get("ok"):
        err = result.get("error")
        if err == "low_balance":
            text = t(lang, "low_balance",
                     price=fmt_amount(result.get("price", 0), cur),
                     balance=fmt_amount(result.get("balance", 0), cur))
            kb = InlineKeyboardBuilder()
            kb.row(InlineKeyboardButton(text=t(lang, "recharge_btn"),
                                        callback_data="recharge"))
            kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))
            await render(cq, text, kb.as_markup())
        elif err == "out_of_stock":
            await cq.answer(t(lang, "out_of_stock"), show_alert=True)
        elif err == "not_configured":
            await cq.answer(t(lang, "service_unavailable"), show_alert=True)
        else:
            await cq.answer(t(lang, "not_found"), show_alert=True)
        return

    order_id = int(result["order_id"])
    title = result["title"]
    price = int(result["price"])
    payload = result.get("payload")
    file_id = result.get("file_id")
    file_type = result.get("file_type")
    api_id = result.get("api_id")

    # ---- تكامل API خارجي (إن وُجد) ----
    if api_id:
        api = await get_integration(int(api_id))
        if not api:
            await _abort(cq, lang, order_id, "missing_integration")
            await cq.message.answer(t(lang, "service_unavailable"))
            return
        resp = await call_integration(
            api,
            {"product_id": pid, "user_id": u["tg_id"], "order_id": order_id,
             "section": "products", "title": title},
            order_id=order_id,
        )
        if not resp.get("ok"):
            await _abort(cq, lang, order_id, f"api:{resp.get('error')}")
            await db.execute("UPDATE orders SET api_state='failed' WHERE id=?", (order_id,))
            await cq.message.answer(t(lang, "service_unavailable"))
            return
        payload = resp.get("item")
        file_id = None
        await db.execute("UPDATE orders SET api_state='ok' WHERE id=?", (order_id,))

    # ---- التسليم: لا نسجّل "تم" قبل نجاح الإرسال فعلياً ----
    delivered_ok = True
    try:
        if file_id:
            await _send_file(cq.bot, cq.message.chat.id, file_id, file_type, title)
        elif payload:
            await cq.message.answer(t(lang, "delivery", payload=esc(payload)))
        else:
            delivered_ok = False
    except Exception:
        delivered_ok = False

    if delivered_ok:
        marked = await mark_delivered(order_id, payload)
        if marked:
            await render(
                cq,
                st_receipt(order_id, title, price, cur,
                           ref=result.get("order_ref") or "", lang=lang) + "\n" +
                t(lang, "purchased", oid=order_id, title=esc(title),
                  price=fmt_amount(price, cur)) + "\n" +
                t(lang, "order_ref_line", ref=esc(result.get("order_ref") or "")),
                InlineKeyboardBuilder().row(
                    InlineKeyboardButton(text=t(lang, "back"), callback_data="menu")
                ).as_markup(),
            )
        else:
            # الطلب لم يُحدَّث (سبق استرداده) — لا نُوهم المستخدم بنجاح
            await cq.message.answer(t(lang, "error"))
        return

    res = await _abort(cq, lang, order_id, "send_failed")
    refunded = fmt_amount(res.get("amount", price))
    await cq.message.answer(
        t(lang, "delivery_failed") + "\n" + t(lang, "refunded_ok", amount=refunded, cur=cur)
    )


async def _abort(cq: CallbackQuery, lang: str, order_id: int, reason: str) -> dict:
    """إلغاء الطلب: إرجاع المبلغ + إرجاع المخزون (مرة واحدة فقط)."""
    return await fail_delivery(order_id, reason)


async def _send_file(bot, chat_id: int, file_id: str, file_type: str, title: str) -> None:
    ftype = (file_type or "document").lower()
    if ftype == "photo":
        await bot.send_photo(chat_id, file_id, caption=f"🎁 {title}")
    elif ftype == "video":
        await bot.send_video(chat_id, file_id, caption=f"🎁 {title}")
    elif ftype == "audio":
        await bot.send_audio(chat_id, file_id, caption=f"🎁 {title}")
    elif ftype == "animation":
        await bot.send_animation(chat_id, file_id, caption=f"🎁 {title}")
    else:
        await bot.send_document(chat_id, file_id, caption=f"🎁 {title}")


# ======================================================================
#  الوحدة: app/handlers/wallet.py
# ======================================================================
"""المحفظة، سجل المعاملات، وشحن الرصيد."""

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_wallet = Router(name="wallet")

PAGE__wallet = 8


# ============================ المحفظة ============================
async def open_wallet(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    cur = settings.get("currency") or "USDT"
    balance = await get_balance(u["id"])
    # بطاقة المحفظة بالتنسيق الموحّد (ستايل) — تدعم العربية والإنجليزية
    hint = t(lang, "balance_zero_hint") if balance <= 0 else ""
    text = st_wallet(balance, cur, lang=lang, hint=hint)
    text += "\n" + st_divider(10) + "\n" + t(lang, "wallet_balance",
                                              balance=fmt_amount(balance, "").strip(), cur=cur)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=t(lang, "wallet_tx_btn"), callback_data="tx:0"))
    kb.row(InlineKeyboardButton(text=t(lang, "recharge_btn"), callback_data="recharge"))
    kb.row(InlineKeyboardButton(text=t(lang, "refresh_btn"), callback_data="wallet"))
    kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))
    await render(cq, text, kb.as_markup())


@router_wallet.callback_query(F.data.startswith("tx:"))
async def on_transactions(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    try:
        page = int((cq.data or "tx:0").split(":", 1)[1])
    except (ValueError, IndexError):
        page = 0
    page = max(0, page)
    cur = settings.get("currency") or "USDT"
    rows = await list_transactions(u["id"], PAGE__wallet, page * PAGE__wallet)
    total = await count_transactions(u["id"])

    if not rows:
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="wallet"))
        await render(cq, t(lang, "tx_title") + "\n\n" + t(lang, "no_tx"), kb.as_markup())
        return

    type_names = {
        "deposit": t(lang, "tx_deposit"), "purchase": t(lang, "tx_purchase"),
        "refund": t(lang, "tx_refund"), "sale": t(lang, "tx_sale"),
        "adjust": t(lang, "tx_adjust"),
    }
    lines = []
    for r in rows:
        sign = "+" if r["delta"] > 0 else "−"
        lines.append(
            f"{sign}{fmt_amount(abs(int(r['delta'])))} {cur} • "
            f"{type_names.get(r['type'], r['type'])}\n"
            f"<i>{str(r['created_at'] or '')[:16]}</i> • <code>{esc(r.get('ref') or '')}</code>"
        )

    kb = InlineKeyboardBuilder()
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"tx:{page - 1}"))
    if (page + 1) * PAGE__wallet < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"tx:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="wallet"))

    await render(cq, t(lang, "tx_title") + "\n\n" + "\n\n".join(lines), kb.as_markup())


@router_wallet.callback_query(F.data == "wallet")
async def on_wallet(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    await open_wallet(cq, u, lang, settings)


# ============================ شحن الرصيد ============================
@router_wallet.callback_query(F.data == "recharge")
async def on_recharge(cq: CallbackQuery, u: dict, lang: str, settings: dict,
                      state: FSMContext) -> None:
    """زر «شحن الرصيد» — كان بلا معالج فيبقى الزر يدور بلا نتيجة."""
    await ack(cq)
    await state.clear()
    await open_recharge(cq, u, lang, settings)


async def open_recharge(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    methods = await db.fetch("SELECT * FROM payment_methods WHERE is_active=1 ORDER BY sort, id")
    if not methods:
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))
        await render(cq, t(lang, "recharge_title") + "\n\n" + t(lang, "no_methods"), kb.as_markup())
        return

    cur = settings.get("currency") or "USDT"
    kb = InlineKeyboardBuilder()
    for m in methods:
        m_title = pick(lang, m, "title", "title_en", "Method #%s" % m["id"])
        kb.row(InlineKeyboardButton(
            text=f"{m.get('emoji') or '💳'} {m_title}"[:60],
            callback_data=f"rcm:{m['id']}",
        ))
    kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))

    text = (
        t(lang, "recharge_title") + "\n\n" + t(lang, "recharge_choose") +
        "\n\n" + t(lang, "balance_line",
                     amount=fmt_amount(await get_balance(u['id']), "").strip(),
                     cur=cur)
    )
    await render(cq, text, kb.as_markup())


@router_wallet.callback_query(F.data.startswith("rcm:"))
async def on_method(cq: CallbackQuery, u: dict, lang: str, settings: dict,
                    state: FSMContext) -> None:
    try:
        mid = int((cq.data or "").split(":", 1)[1])
    except (ValueError, IndexError):
        await cq.answer("⚠️")
        return
    m = await db.fetchone("SELECT * FROM payment_methods WHERE id=? AND is_active=1", (mid,))
    if not m:
        await cq.answer(t(lang, "not_found"), show_alert=True)
        return

    cur = settings.get("currency") or "USDT"
    m_title = pick(lang, m, "title", "title_en", "Method #%s" % m["id"])
    details = pick(lang, m, "details", "details_en", "—")
    await state.clear()
    await state.set_state(RechargeForm.amount)
    await state.update_data(method_id=m["id"], method_title=m_title)

    text = (
        t(lang, "recharge_title") + f"\n\n<b>{esc(m_title)}</b>\n\n"
        f"<code>{esc(details)}</code>\n\n"
        + t(lang, "recharge_amount",
            min=fmt_amount(int(m["min_amount"]), ""), max=fmt_amount(int(m["max_amount"]), ""), cur=cur)
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=t(lang, "cancel"), callback_data="cancel"))
    await render(cq, text, kb.as_markup())


@router_wallet.callback_query(F.data == "cancel")
async def on_cancel(cq: CallbackQuery, lang: str, state: FSMContext) -> None:
    await state.clear()
    await cq.answer(t(lang, "cancelled"))
    try:
        await cq.message.delete()
    except Exception:
        pass
    settings = await db.settings()
    await send_home(cq.bot, cq.message.chat.id, lang, False, settings)


@router_wallet.message(RechargeForm.amount)
async def on_amount(message: Message, u: dict, lang: str, settings: dict, state: FSMContext) -> None:
    data = await state.get_data()
    mid = data.get("method_id")
    m = await db.fetchone("SELECT * FROM payment_methods WHERE id=?", (mid,)) if mid else None
    cur = settings.get("currency") or "USDT"

    min_cents = int(m["min_amount"]) if m else max(MIN_AMOUNT_CENTS,
                                                   int(settings.get("min_recharge") or MIN_AMOUNT_CENTS))
    max_cents = int(m["max_amount"]) if m else MAX_AMOUNT_CENTS
    min_cents = max(min_cents, MIN_AMOUNT_CENTS)
    max_cents = min(max_cents, MAX_AMOUNT_CENTS) if max_cents > 0 else MAX_AMOUNT_CENTS

    amount, reason = parse_amount_reason(message.text or "", min_cents, max_cents)
    if reason != "ok":
        if reason == "empty":
            await message.answer(t(lang, "amount_empty"))
        elif reason == "low":
            await message.answer(t(lang, "amount_low",
                                   min=fmt_amount(min_cents, ""), cur=cur))
        elif reason == "high":
            await message.answer(t(lang, "amount_high",
                                   max=fmt_amount(max_cents, ""), cur=cur))
        else:
            # تحقق دقيق من عدد المنازل العشرية لعرض رسالة أوضح
            raw = str(message.text or "").strip().replace(",", ".")
            if "." in raw and len(raw.split(".", 1)[1]) > 2:
                await message.answer(t(lang, "amount_decimals"))
            else:
                await message.answer(t(lang, "amount_invalid"))
        return

    # منع تكرار الطلب المعلّق بنفس المبلغ والوسيلة
    dup = await db.fetchone(
        "SELECT id FROM recharge_requests WHERE user_id=? AND status='pending'"
        " AND amount=? AND method_id=? LIMIT 1",
        (u["id"], int(amount), mid),
    )
    if dup:
        await message.answer(t(lang, "recharge_duplicate"))
        return

    await state.update_data(amount=int(amount))
    await state.set_state(RechargeForm.proof)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=t(lang, "cancel"), callback_data="cancel"))
    await message.answer(t(lang, "recharge_proof"), reply_markup=kb.as_markup())


@router_wallet.message(RechargeForm.proof)
async def on_proof(message: Message, u: dict, lang: str, settings: dict, state: FSMContext) -> None:
    data = await state.get_data()
    amount = int(data.get("amount") or 0)
    mid = data.get("method_id")
    method_title = data.get("method_title") or "—"
    cur = settings.get("currency") or "USDT"

    if not amount:
        await state.clear()
        await message.answer(t(lang, "error"))
        return

    proof, proof_type = None, None
    if message.photo:
        proof, proof_type = message.photo[-1].file_id, "photo"
    elif message.document:
        proof, proof_type = message.document.file_id, "document"
    elif message.video:
        proof, proof_type = message.video.file_id, "video"
    elif message.text:
        proof, proof_type = message.text[:2000], "text"
    else:
        await message.answer(t(lang, "recharge_proof"))
        return

    ref = new_ref("RC")
    rid = await db.execute(
        "INSERT INTO recharge_requests(ref, user_id, method_id, method_title, amount, proof,"
        " proof_type, status, created_at) VALUES(?,?,?,?,?,?,?,?,?)",
        (ref, u["id"], mid, method_title, amount, proof, proof_type, "pending", now_str()),
    )
    await state.clear()

    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=t(lang, "home_btn"), callback_data="menu"))
    await message.answer(t(lang, "recharge_sent", rid=rid), reply_markup=kb.as_markup())

    # إشعار الإدارة
    await notify_admins(
        message.bot,
        f"💳 <b>طلب شحن جديد #{rid}</b>\n"
        f"🧾 المرجع: <code>{ref}</code>\n\n"
        f"👤 المستخدم: <code>{u['tg_id']}</code> (@{u.get('username') or '—'})\n"
        f"💵 المبلغ: <b>{fmt_amount(amount, cur)}</b>\n"
        f"🏦 الوسيلة: {esc(method_title)}\n"
        f"🕒 {now_str()}\n\n"
        f"المراجعة من لوحة الإدارة ← طلبات الشحن",
        perm="recharges",
    )


async def notify_admins(bot, text: str, perm: str = "") -> None:
    """إشعار كل المدراء (أو من يملك صلاحية معينة)."""

    admins = await db.list_admins()
    for a in admins:
        try:
            if perm and a.get("role") != "owner" and not await has_perm(a["tg_id"], perm):
                continue
            await bot.send_message(a["tg_id"], text)
        except Exception:
            continue


# ======================================================================
#  الوحدة: app/handlers/numbers.py
# ======================================================================
"""
قسم «حسابات تيليجرام» — نموذج الشراء (وليس البيع).

المنطق الجديد:
    • الإدارة تُدخل الحسابات في المخزون (كل سطر = حساب: رقم | كود | كلمة مرور).
    • المستخدم يشتري من المخزون مثل أي منتج آخر، ويُسلَّم له سطر الحساب.

لذلك لم يبقَ هنا أي مسار «أرسل رقمك ليُسعّره المدير». الملف يبقى موجوداً
لأنه مُسجَّل في main.py، ويُستخدم كواجهة مختصرة تعرض منتجات قسم الحسابات.
"""

from aiogram import F, Router
from aiogram.types import CallbackQuery


router_numbers = Router(name="numbers")

ACCOUNTS_CODE = "numbers"


async def open_numbers(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    """فتح قسم الحسابات كقائمة منتجات (شراء)."""
    await open_section(cq, u, lang, settings, ACCOUNTS_CODE)


@router_numbers.callback_query(F.data == "accounts")
async def on_accounts(cq: CallbackQuery, u: dict, lang: str, settings: dict) -> None:
    await open_numbers(cq, u, lang, settings)


# ======================================================================
#  الوحدة: app/handlers/misc.py
# ======================================================================
"""الدعم الفني، الإحصائيات، والرد الافتراضي."""

from aiogram import F, Router
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_misc = Router(name="misc")
fallback_router = Router(name="fallback")


# ============================ الدعم ============================
async def open_support(cq: CallbackQuery, lang: str, settings: dict) -> None:
    username = (settings.get("support_username") or "").strip().lstrip("@")
    channel = (settings.get("updates_channel") or "").strip()

    kb = InlineKeyboardBuilder()
    if username:
        kb.row(InlineKeyboardButton(text=t(lang, "support_contact_btn"),
                                    url=f"https://t.me/{username}"))
    if channel:
        ch = channel.lstrip("@")
        kb.row(InlineKeyboardButton(text=t(lang, "support_channel_btn"),
                                    url=f"https://t.me/{ch}"))
    kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))

    body = t(lang, "support_body", user=username) if username else t(lang, "support_missing")
    text = t(lang, "support_title") + "\n\n" + body
    await render(cq, text, kb.as_markup())


# ============================ الإحصائيات ============================
async def open_stats(cq: CallbackQuery, lang: str, settings: dict) -> None:
    public = settings.get("public_stats", "1") == "1"
    admin = await is_admin(cq.from_user.id)

    if not public and not admin:
        await cq.answer("⛔", show_alert=True)
        return

    data = await public_stats()
    body = t(lang, "stats_body", users=data["users"], products=data["products"], orders=data["orders"])

    if admin:
        cur = settings.get("currency") or "USDT"
        full = await admin_stats()
        body += t(
            lang, "stats_admin_block",
            users=full["users"], banned=full["banned"], verified=full["verified"],
            products=full["products"], active_products=full["active_products"],
            orders_total=full["orders_total"], delivered=full["orders_delivered"],
            pending=full["orders_pending"], refunded=full["orders_refunded"],
            sales=fmt_amount(full["sales"], cur),
            refunded_amount=fmt_amount(full["refunded"], cur),
            net=fmt_amount(full["net_revenue"], cur),
            deposits=fmt_amount(full["deposits"], cur),
            balances=fmt_amount(full["balances"], cur),
            tx_count=full["transactions"],
            pending_recharges=full["pending_recharges"],
        )

    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text=t(lang, "back"), callback_data="menu"))
    await render(
        cq,
        st_divider() + "\n" + t(lang, "stats_title") + "\n" + st_divider() + "\n\n" + body,
        kb.as_markup(),
    )


@router_misc.callback_query(F.data == "support")
async def on_support(cq: CallbackQuery, lang: str, settings: dict) -> None:
    await open_support(cq, lang, settings)


@router_misc.callback_query(F.data == "stats")
async def on_stats(cq: CallbackQuery, lang: str, settings: dict) -> None:
    await open_stats(cq, lang, settings)


# ============================ الرد الافتراضي ============================
@fallback_router.message()
async def on_any_message(message: Message, lang: str, settings: dict, is_adm: bool) -> None:
    await message.answer(t(lang, "unknown_cmd"))
    await send_home(message.bot, message.chat.id, lang, is_adm, settings)


@fallback_router.callback_query()
async def on_any_callback(cq: CallbackQuery, lang: str) -> None:
    """شبكة أمان: أي زر بلا معالج يفكّ التحميل بدل أن يظل يدور بلا نتيجة."""
    try:
        await cq.answer(t(lang, "not_found"), show_alert=True)
    except Exception:
        pass


# ======================================================================
#  الوحدة: app/handlers/admin/catalog.py
# ======================================================================
"""إدارة الكتالوج: الأقسام، المنتجات، المخزون، الأزرار."""

from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_catalog = Router(name="admin_catalog")

PAGE__catalog = 8


# ==================================================================
#                            الأقسام
# ==================================================================
@router_catalog.callback_query(F.data == "adm:secs")
async def on_sections(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    rows = await db.fetch("SELECT * FROM sections ORDER BY sort, id")
    kb = InlineKeyboardBuilder()
    for s in rows:
        mark = "✅" if s["is_active"] else "⏸"
        count = int(await db.scalar("SELECT COUNT(*) FROM products WHERE section_id=?", (s["id"],)))
        kb.row(InlineKeyboardButton(
            text=f"{mark} {s['emoji'] or ''} {s['title_ar']} ({count})"[:60],
            callback_data=f"adm:sec:{s['id']}",
        ))
    kb.row(InlineKeyboardButton(text="➕ قسم جديد", callback_data="adm:sec:new"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, "🗂 <b>أقسام المتجر</b>", kb.as_markup())


@router_catalog.callback_query(F.data.regexp(r"^adm:sec:\d+$"))
async def on_section_card(cq: CallbackQuery, u: dict, sid: int = 0) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    sid = sid or last_int(cq.data or "")
    s = await db.fetchone("SELECT * FROM sections WHERE id=?", (sid,))
    if not s:
        await answer_alert(cq, "⚠️ غير موجود")
        return
    await ack(cq)
    count = int(await db.scalar("SELECT COUNT(*) FROM products WHERE section_id=?", (sid,)))
    text = (
        f"🗂 <b>{esc(s['title_ar'])}</b>\n"
        f"🔤 English: {esc(s['title_en'])}\n"
        f"{s['emoji'] or '—'} | كود: <code>{s['code']}</code>\n"
        f"الوظيفة: {SECTION_ACTIONS.get(s['action'], s['action'])}\n"
        f"الترتيب: {s['sort']} | الحالة: {'✅' if s['is_active'] else '⏸'}\n"
        f"عدد المنتجات: {count}"
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="✏️ الاسم العربي", callback_data=f"adm:secf:{sid}:title_ar"),
           InlineKeyboardButton(text="✏️ English", callback_data=f"adm:secf:{sid}:title_en"))
    kb.row(InlineKeyboardButton(text="✏️ الإيموجي", callback_data=f"adm:secf:{sid}:emoji"),
           InlineKeyboardButton(text="✏️ الترتيب", callback_data=f"adm:secf:{sid}:sort"))
    kb.row(InlineKeyboardButton(text="🔀 تغيير الوظيفة", callback_data=f"adm:secact:{sid}"))
    kb.row(InlineKeyboardButton(text="⏸ تعطيل" if s["is_active"] else "▶️ تفعيل",
                                callback_data=f"adm:sectog:{sid}"))
    kb.row(InlineKeyboardButton(text="🗑 حذف القسم", callback_data=f"adm:secdel:{sid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:secs"))
    await render(cq, text, kb.as_markup())


@router_catalog.callback_query(F.data == "adm:sec:new")
async def on_section_new(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await state.set_state(SectionForm.title_ar)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:secs"))
    await render(cq, "🗂 أرسل الاسم العربي للقسم:", kb.as_markup())


@router_catalog.message(SectionForm.title_ar)
async def on_section_title_ar(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()[:120]

    # تعديل حقل موجود
    if data.get("edit_section"):
        sid = data["edit_section"]
        field = data.get("edit_field")
        if field == "sort":
            try:
                value = str(int(value))
            except ValueError:
                await message.answer("⚠️ أرسل رقماً.")
                return
        allowed = {"title_ar", "title_en", "emoji", "sort"}
        if field in allowed:
            await db.execute(f"UPDATE sections SET {field}=? WHERE id=?", (value, sid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:sec:{sid}"))
        await message.answer("✅ تم التعديل.", reply_markup=kb.as_markup())
        return

    await state.update_data(title_ar=value)
    await state.set_state(SectionForm.title_en)
    await message.answer("🔤 أرسل الاسم بالإنجليزية:")


@router_catalog.message(SectionForm.title_en)
async def on_section_title_en(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    await state.update_data(title_en=(message.text or "").strip()[:80])
    await state.set_state(SectionForm.emoji)
    await message.answer("😀 أرسل الإيموجي (أو - للتخطي):")


@router_catalog.message(SectionForm.emoji)
async def on_section_emoji(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    emoji = (message.text or "").strip()
    await state.update_data(emoji="" if emoji == "-" else emoji[:8])
    await state.set_state(SectionForm.sort)
    await message.answer("🔢 أرسل رقم الترتيب (مثال: 50):")


@router_catalog.message(SectionForm.sort)
async def on_section_sort(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    await state.clear()
    try:
        sort = int((message.text or "100").strip())
    except ValueError:
        sort = 100

    code = f"sec{int(now_str().replace('-', '').replace(':', '').replace(' ', '')[-8:])}"
    # كود فريد
    while await db.fetchone("SELECT 1 FROM sections WHERE code=?", (code,)):
        code += "1"

    sid = await db.execute(
        "INSERT INTO sections(code, title_ar, title_en, emoji, action, sort, is_active)"
        " VALUES(?,?,?,?,?,?,1)",
        (code, data.get("title_ar") or "قسم", data.get("title_en") or "Section",
         data.get("emoji") or "", "products", sort),
    )
    await db.audit(u["tg_id"], "add_section", f"{sid} {data.get('title_ar')}")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ إدارة القسم", callback_data=f"adm:sec:{sid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:secs"))
    await message.answer("✅ تم إنشاء القسم.", reply_markup=kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:secf:"))
async def on_section_field(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, sid, field = (cq.data or "").split(":")
        sid = int(sid)
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return
    await state.set_state(SectionForm.title_ar)
    await state.update_data(edit_section=sid, edit_field=field)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:sec:{sid}"))
    await render(cq, f"✏️ أرسل القيمة الجديدة للحقل <b>{field}</b>:", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:secact:"))
async def on_section_action(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    sid = int((cq.data or "").split(":")[2])
    s = await db.fetchone("SELECT * FROM sections WHERE id=?", (sid,))
    if not s:
        await answer_alert(cq, "⚠️")
        return
    keys = list(SECTION_ACTIONS.keys())
    idx = keys.index(s["action"]) if s["action"] in keys else 0
    new_action = keys[(idx + 1) % len(keys)]
    await db.execute("UPDATE sections SET action=? WHERE id=?", (new_action, sid))
    await db.audit(u["tg_id"], "section_action", f"{sid} {new_action}")
    await cq.answer(f"✅ {SECTION_ACTIONS[new_action]}")
    await on_section_card(cq, u, sid)


@router_catalog.callback_query(F.data.startswith("adm:sectog:"))
async def on_section_toggle(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    sid = int((cq.data or "").split(":")[2])
    await db.execute("UPDATE sections SET is_active = 1 - is_active WHERE id=?", (sid,))
    await cq.answer("✅")
    await on_section_card(cq, u, sid)


@router_catalog.callback_query(F.data.startswith("adm:secdel:"))
async def on_section_delete(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    sid = int((cq.data or "").split(":")[2])
    count = int(await db.scalar("SELECT COUNT(*) FROM products WHERE section_id=?", (sid,)))
    if count:
        await answer_alert(cq, f"⚠️ لا يمكن الحذف: يوجد {count} منتج داخل القسم. احذفها أولاً.", True)
        return
    await db.execute("DELETE FROM sections WHERE id=?", (sid,))
    await db.audit(u["tg_id"], "delete_section", str(sid))
    await cq.answer("🗑 تم الحذف")
    await on_sections(cq, u)


# ==================================================================
#                            المنتجات
# ==================================================================
@router_catalog.callback_query(F.data.startswith("adm:prods"))
async def on_products(cq: CallbackQuery, u: dict, page: int = -1) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    if page < 0:
        page = last_int(cq.data or "", 0)

    total = int(await db.scalar("SELECT COUNT(*) FROM products"))
    rows = await db.fetch(
        "SELECT p.*, s.title_ar AS sec FROM products p LEFT JOIN sections s ON s.id=p.section_id"
        " ORDER BY p.section_id, p.sort LIMIT ? OFFSET ?", (PAGE__catalog, page * PAGE__catalog))

    kb = InlineKeyboardBuilder()
    for p in rows:
        mark = "✅" if p["is_active"] else "⏸"
        left = await stock_left(p)
        stock_txt = "∞" if left < 0 else str(left)
        kb.row(InlineKeyboardButton(
            text=f"{mark} {p['title'][:24]} • {fmt_amount(p['price'])} • {stock_txt}"[:60],
            callback_data=f"adm:prod:{p['id']}",
        ))

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"adm:prods:{page - 1}"))
    if (page + 1) * PAGE__catalog < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"adm:prods:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text="➕ منتج جديد", callback_data="adm:prod:new"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, f"📦 <b>المنتجات</b> — إجمالي {total}\nالصفحة {page + 1}", kb.as_markup())


@router_catalog.callback_query(F.data == "adm:prod:new")
async def on_product_new(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    sections = await db.fetch("SELECT * FROM sections WHERE is_active=1 ORDER BY sort")
    if not sections:
        await render(cq, "⚠️ لا توجد أقسام، أنشئ قسماً أولاً.", None)
        return
    kb = InlineKeyboardBuilder()
    for s in sections:
        kb.row(InlineKeyboardButton(text=f"{s['emoji'] or ''} {s['title_ar']}"[:60],
                                    callback_data=f"adm:pnew:{s['id']}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:prods:0"))
    await render(cq, "📦 اختر القسم الذي سيُضاف إليه المنتج:", kb.as_markup())


@router_catalog.callback_query(F.data.regexp(r"^adm:pnew:\d+$"))
async def on_product_new_section(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    sid = int((cq.data or "").split(":")[2])
    await state.clear()
    await state.set_state(ProductForm.title)
    await state.update_data(section_id=sid, edit=None)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:prods:0"))
    await render(cq, "📦 أرسل اسم المنتج:", kb.as_markup())


@router_catalog.message(ProductForm.title)
async def on_product_title(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()[:120]
    if not value:
        await message.answer("⚠️ أرسل نصاً.")
        return

    if data.get("edit") == "title":
        pid = data.get("product_id")
        await db.execute("UPDATE products SET title=? WHERE id=?", (value, pid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer("✅ تم تعديل الاسم.", reply_markup=kb.as_markup())
        return

    if data.get("edit") == "title_en":
        pid = data.get("product_id")
        await db.execute("UPDATE products SET title_en=? WHERE id=?", (value, pid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer("✅ تم تعديل الاسم الإنجليزي.", reply_markup=kb.as_markup())
        return

    await state.update_data(title=value)
    await state.set_state(ProductForm.desc)
    await message.answer("📝 أرسل وصف المنتج (أو - للتخطي):")


@router_catalog.message(ProductForm.desc)
async def on_product_desc(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()
    if value == "-":
        value = ""

    if data.get("edit") == "desc":
        pid = data.get("product_id")
        await db.execute("UPDATE products SET description=? WHERE id=?", (value[:2000], pid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer("✅ تم تعديل الوصف.", reply_markup=kb.as_markup())
        return

    if data.get("edit") == "desc_en":
        pid = data.get("product_id")
        await db.execute("UPDATE products SET desc_en=? WHERE id=?", (value[:2000], pid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer("✅ تم تعديل الوصف الإنجليزي.", reply_markup=kb.as_markup())
        return

    await state.update_data(desc=value[:2000])
    await state.set_state(ProductForm.price)
    await message.answer("💵 أرسل السعر بالرصيد الداخلي (مثال: 2.5):")


@router_catalog.message(ProductForm.price)
async def on_product_price(message: Message, u: dict, settings: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    amount = parse_amount(message.text or "")
    if amount is None:
        await message.answer("⚠️ رقم غير صالح.")
        return
    cur = settings.get("currency") or "USDT"

    if data.get("edit") == "price":
        pid = data.get("product_id")
        await db.execute("UPDATE products SET price=? WHERE id=?", (amount, pid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer(f"✅ السعر الجديد: <b>{fmt_amount(amount, cur)}</b>",
                             reply_markup=kb.as_markup())
        return

    await state.update_data(price=amount)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="📝 نص/رابط ثابت", callback_data="adm:pnew:mode:text"))
    kb.row(InlineKeyboardButton(text="📎 ملف/صورة/فيديو", callback_data="adm:pnew:mode:file"))
    kb.row(InlineKeyboardButton(text="🗃 عناصر مخزون (سطر لكل عنصر)", callback_data="adm:pnew:mode:items"))
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:prods:0"))
    await message.answer("📦 اختر طريقة التسليم:", reply_markup=kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:pnew:mode:"))
async def on_product_mode(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    mode = (cq.data or "").split(":")[3]
    await state.update_data(stock_mode=mode)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:prods:0"))

    if mode == "text":
        await state.set_state(ProductForm.payload)
        await render(cq, "📝 أرسل النص أو الرابط الذي سيُسلَّم للمشتري:", kb.as_markup())
    elif mode == "file":
        await state.set_state(ProductForm.file)
        await render(cq, "📎 أرسل الملف/الصورة/الفيديو الذي سيُسلَّم للمشتري:", kb.as_markup())
    else:
        await state.set_state(ProductForm.items)
        await render(cq, "🗃 أرسل عناصر المخزون، <b>كل عنصر في سطر</b>:", kb.as_markup())


@router_catalog.message(ProductForm.payload)
async def on_product_payload(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()[:4000]

    if data.get("edit") == "payload":
        pid = data.get("product_id")
        await db.execute("UPDATE products SET delivery_text=? WHERE id=?", (value, pid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer("✅ تم تحديث نص التسليم.", reply_markup=kb.as_markup())
        return

    await state.update_data(payload=value)
    await state.set_state(ProductForm.stock)
    await message.answer("🔢 أرسل الكمية المتاحة (أو -1 لغير محدود):")


@router_catalog.message(ProductForm.file)
async def on_product_file(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    file_id, ftype = None, "document"
    if message.photo:
        file_id, ftype = message.photo[-1].file_id, "photo"
    elif message.video:
        file_id, ftype = message.video.file_id, "video"
    elif message.document:
        file_id, ftype = message.document.file_id, "document"
    elif message.audio:
        file_id, ftype = message.audio.file_id, "audio"
    else:
        await message.answer("⚠️ أرسل ملفاً/صورة/فيديو.")
        return

    await state.update_data(file_id=file_id, file_type=ftype)
    await state.set_state(ProductForm.stock)
    await message.answer("🔢 أرسل الكمية المتاحة (أو -1 لغير محدود):")


@router_catalog.message(ProductForm.stock)
async def on_product_stock(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    try:
        qty = int((message.text or "").strip())
    except ValueError:
        await message.answer("⚠️ أرسل رقماً صحيحاً.")
        return

    if data.get("edit") == "stock":
        pid = data.get("product_id")
        await db.execute("UPDATE products SET stock=? WHERE id=?", (qty, pid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer("✅ تم تحديث الكمية.", reply_markup=kb.as_markup())
        return

    pid = await db.execute(
        "INSERT INTO products(section_id, title, description, price, stock_mode, stock,"
        " delivery_text, file_id, file_type, is_active, sort, created_at)"
        " VALUES(?,?,?,?,?,?,?,?,?,1,100,?)",
        (data.get("section_id"), data.get("title") or "منتج", data.get("desc") or "",
         int(data.get("price") or 0), data.get("stock_mode") or "text", qty,
         data.get("payload"), data.get("file_id"), data.get("file_type"), now_str()),
    )
    await state.clear()
    await db.audit(u["tg_id"], "add_product", f"{pid} {data.get('title')}")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ إدارة المنتج", callback_data=f"adm:prod:{pid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:prods:0"))
    await message.answer("✅ تم إنشاء المنتج.", reply_markup=kb.as_markup())


@router_catalog.message(ProductForm.items)
async def on_product_items(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    raw = (message.text or "").strip()
    items = [line.strip() for line in raw.splitlines() if line.strip()]
    if not items:
        await message.answer("⚠️ أرسل عنصراً واحداً على الأقل.")
        return

    if data.get("edit") == "items":
        pid = data.get("product_id")
        added = await add_stock_items(pid, items)
        await state.clear()
        await db.audit(u["tg_id"], "add_stock", f"{pid} +{added}")
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
        await message.answer(f"✅ تمت إضافة <b>{added}</b> عنصر للمخزون.", reply_markup=kb.as_markup())
        # فحص تلقائي لحسابات تيليجرام (إن كانت العناصر تشبه بيانات تيليجرام)
        await verify_after_add(message, int(pid), items)
        return

    pid = await db.execute(
        "INSERT INTO products(section_id, title, description, price, stock_mode, stock,"
        " delivery_text, file_id, file_type, is_active, sort, created_at)"
        " VALUES(?,?,?,?,?,?,?,?,?,1,100,?)",
        (data.get("section_id"), data.get("title") or "منتج", data.get("desc") or "",
         int(data.get("price") or 0), "items", len(items), None, None, None, now_str()),
    )
    added = await add_stock_items(pid, items)
    await state.clear()
    await db.audit(u["tg_id"], "add_product", f"{pid} items={added}")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ إدارة المنتج", callback_data=f"adm:prod:{pid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:prods:0"))
    await message.answer(f"✅ تم إنشاء المنتج مع <b>{added}</b> عنصر مخزون.",
                         reply_markup=kb.as_markup())
    # فحص تلقائي لحسابات تيليجرام (إن كانت العناصر تشبه بيانات تيليجرام)
    await verify_after_add(message, int(pid), items)


@router_catalog.callback_query(F.data.regexp(r"^adm:prod:\d+$"))
async def on_product_card(cq: CallbackQuery, u: dict, settings: dict, pid: int = 0) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = pid or last_int(cq.data or "")
    p = await db.fetchone("SELECT * FROM products WHERE id=?", (pid,))
    if not p:
        await answer_alert(cq, "⚠️ غير موجود")
        return
    await ack(cq)

    cur = settings.get("currency") or "USDT"
    left = await stock_left(p)
    sold = int(await db.scalar(
        "SELECT COUNT(*) FROM product_stock WHERE product_id=? AND order_id IS NOT NULL", (pid,)))
    text = (
        f"📦 <b>{esc(p['title'])}</b>\n\n"
        f"📝 {esc(p.get('description') or '—')}\n"
        f"🇬🇧 {esc(p.get('title_en') or '—')}\n"
        f"🇬🇧 {esc(p.get('desc_en') or '—')}\n"
        f"💵 السعر: <b>{fmt_amount(p['price'], cur)}</b>\n"
        f"🗃 النمط: {STOCK_MODES.get(p['stock_mode'], p['stock_mode'])}\n"
        f"📊 المتوفر: {'∞' if left < 0 else left} | مُباع: {sold}\n"
        f"الحالة: {'✅ مفعّل' if p['is_active'] else '⏸ موقوف'}\n"
        f"🆔 <code>{pid}</code>"
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="✏️ الاسم", callback_data=f"adm:prod:et:{pid}"),
           InlineKeyboardButton(text="✏️ الوصف", callback_data=f"adm:prod:ed:{pid}"))
    kb.row(InlineKeyboardButton(text="🇬🇧 الاسم (EN)", callback_data=f"adm:prod:eet:{pid}"),
           InlineKeyboardButton(text="🇬🇧 الوصف (EN)", callback_data=f"adm:prod:eed:{pid}"))
    kb.row(InlineKeyboardButton(text="💵 السعر", callback_data=f"adm:prod:ep:{pid}"),
           InlineKeyboardButton(text="🔢 الكمية", callback_data=f"adm:prod:es:{pid}"))
    kb.row(InlineKeyboardButton(text="➕ إضافة عناصر مخزون", callback_data=f"adm:prod:ei:{pid}"))
    if (p["stock_mode"] or "") == "items":
        kb.row(InlineKeyboardButton(text="🕵️ فحص الحسابات في المخزون",
                                    callback_data=f"adm:tg:scan:{pid}"))
    kb.row(InlineKeyboardButton(text="✏️ نص التسليم", callback_data=f"adm:prod:epl:{pid}"),
           InlineKeyboardButton(text="🔌 ربط API", callback_data=f"adm:prod:api:{pid}"))
    kb.row(InlineKeyboardButton(text="⏸ إيقاف" if p["is_active"] else "▶️ تفعيل",
                                callback_data=f"adm:prod:tog:{pid}"))
    kb.row(InlineKeyboardButton(text="🗑 حذف المنتج", callback_data=f"adm:prod:del:{pid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:prods:0"))
    await render(cq, text, kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:et:"))
async def on_product_edit_title(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.title)
    await state.update_data(edit="title", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "✏️ أرسل الاسم الجديد:", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:ed:"))
async def on_product_edit_desc(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.desc)
    await state.update_data(edit="desc", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "✏️ أرسل الوصف الجديد (أو - لحذفه):", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:eet:"))
async def on_product_edit_title_en(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.title)
    await state.update_data(edit="title_en", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "🇬🇧 أرسل الاسم بالإنجليزي (يظهر للزبون في الوضع الإنجليزي):",
                 kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:eed:"))
async def on_product_edit_desc_en(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.desc)
    await state.update_data(edit="desc_en", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "🇬🇧 أرسل الوصف بالإنجليزي (أو - لحذفه):", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:ep:"))
async def on_product_edit_price(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.price)
    await state.update_data(edit="price", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "💵 أرسل السعر الجديد:", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:es:"))
async def on_product_edit_stock(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.stock)
    await state.update_data(edit="stock", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "🔢 أرسل الكمية الجديدة (-1 لغير محدود):", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:ei:"))
async def on_product_edit_items(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.items)
    await state.update_data(edit="items", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "➕ أرسل العناصر الجديدة، كل عنصر في سطر:", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:tog:"))
async def on_product_toggle(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await db.execute("UPDATE products SET is_active = 1 - is_active WHERE id=?", (pid,))
    await cq.answer("✅")
    await on_product_card(cq, u, settings, pid)


@router_catalog.callback_query(F.data.startswith("adm:prod:del:"))
async def on_product_delete(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await db.execute("DELETE FROM product_stock WHERE product_id=? AND order_id IS NULL", (pid,))
    await db.execute("DELETE FROM products WHERE id=?", (pid,))
    await db.audit(u["tg_id"], "delete_product", str(pid))
    await cq.answer("🗑 تم الحذف")
    await on_products(cq, u, 0)


# ==================================================================
#                            الأزرار
# ==================================================================
@router_catalog.callback_query(F.data == "adm:btns")
async def on_buttons(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    rows = await db.fetch("SELECT * FROM buttons ORDER BY row, sort, id")
    kb = InlineKeyboardBuilder()
    for b in rows:
        mark = "✅" if b["is_active"] else "⏸"
        kb.row(InlineKeyboardButton(
            text=f"{mark} {b['emoji'] or ''} {b['title_ar']} → {b['action']}"[:60],
            callback_data=f"adm:btn:{b['id']}",
        ))
    kb.row(InlineKeyboardButton(text="➕ زر جديد", callback_data="adm:btn:new"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(
        cq,
        "🔘 <b>أزرار القائمة الرئيسية</b>\n\n"
        "💡 ملاحظة تقنية: تيليجرام لا يسمح بتلوين أزرار الإنلاين ولا بإيموجي بريميوم داخل نص الزر. "
        "لذلك يُخزَّن الإيموجي العادي في الزر، والإيموجي المميز (custom_emoji_id) يُستخدم في نصوص الرسائل.",
        kb.as_markup(),
    )


@router_catalog.callback_query(F.data == "adm:btn:new")
async def on_button_new(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await state.set_state(ButtonForm.title_ar)
    await state.update_data(edit=None)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:btns"))
    await render(cq, "🔘 أرسل نص الزر بالعربية:", kb.as_markup())


@router_catalog.message(ButtonForm.title_ar)
async def on_button_title_ar(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()[:60]
    if not value:
        await message.answer("⚠️")
        return
    if data.get("edit") == "title_ar":
        bid = data.get("button_id")
        await db.execute("UPDATE buttons SET title_ar=? WHERE id=?", (value, bid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
        await message.answer("✅", reply_markup=kb.as_markup())
        return
    await state.update_data(title_ar=value)
    await state.set_state(ButtonForm.title_en)
    await message.answer("🔤 أرسل نص الزر بالإنجليزية:")


@router_catalog.message(ButtonForm.title_en)
async def on_button_title_en(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()[:60] or data.get("title_ar", "Button")
    if data.get("edit") == "title_en":
        bid = data.get("button_id")
        await db.execute("UPDATE buttons SET title_en=? WHERE id=?", (value, bid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
        await message.answer("✅", reply_markup=kb.as_markup())
        return
    await state.update_data(title_en=value)
    await state.set_state(ButtonForm.emoji)
    await message.answer("😀 أرسل الإيموجي (أو - للتخطي):")


@router_catalog.message(ButtonForm.emoji)
async def on_button_emoji(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    value = (message.text or "").strip()
    value = "" if value == "-" else value[:8]
    data = await state.get_data()

    if data.get("edit") == "emoji":
        bid = data.get("button_id")
        await db.execute("UPDATE buttons SET emoji=? WHERE id=?", (value, bid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
        await message.answer("✅", reply_markup=kb.as_markup())
        return

    await state.update_data(emoji=value)
    kb = InlineKeyboardBuilder()
    for key, label in BUTTON_ACTIONS.items():
        kb.row(InlineKeyboardButton(text=label, callback_data=f"adm:bnew:act:{key}"))
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:btns"))
    await message.answer("⚙️ اختر وظيفة الزر:", reply_markup=kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:bnew:act:"))
async def on_button_action(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    action = (cq.data or "").split(":")[3]
    await state.update_data(action=action)
    await ack(cq)

    if action == "section":
        sections = await db.fetch("SELECT * FROM sections ORDER BY sort")
        kb = InlineKeyboardBuilder()
        for s in sections:
            kb.row(InlineKeyboardButton(text=f"{s['emoji'] or ''} {s['title_ar']}"[:60],
                                        callback_data=f"adm:bnew:sec:{s['id']}"))
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:btns"))
        await render(cq, "🗂 اختر القسم المرتبط بالزر:", kb.as_markup())
        return

    if action == "url":
        await state.set_state(ButtonForm.payload)
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:btns"))
        await render(cq, "🔗 أرسل الرابط (https://...):", kb.as_markup())
        return

    await state.update_data(payload=None)
    await state.set_state(ButtonForm.sort)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:btns"))
    await render(cq, "🔢 أرسل رقم الترتيب (مثال: 50):", kb.as_markup())


@router_catalog.callback_query(F.data.regexp(r"^adm:bnew:sec:\d+$"))
async def on_button_section(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    sid = int((cq.data or "").split(":")[3])
    s = await db.fetchone("SELECT * FROM sections WHERE id=?", (sid,))
    if not s:
        await answer_alert(cq, "⚠️")
        return
    await state.update_data(payload=s["code"])
    await state.set_state(ButtonForm.sort)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:btns"))
    await render(cq, "🔢 أرسل رقم الترتيب (مثال: 50):", kb.as_markup())


@router_catalog.message(ButtonForm.payload)
async def on_button_payload(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()
    if data.get("edit") == "payload_action":
        bid = data.get("button_id")
        if not value.startswith(("http://", "https://", "tg://")):
            await message.answer("⚠️ الرابط يجب أن يبدأ بـ http:// أو https://")
            return
        await db.execute("UPDATE buttons SET action='url', payload=? WHERE id=?",
                         (value[:500], bid))
        await db.audit(u["tg_id"], "button_action", f"{bid} -> url")
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
        await message.answer("✅ تم ربط الزر بالرابط.", reply_markup=kb.as_markup())
        return
    if data.get("edit") == "payload":
        bid = data.get("button_id")
        await db.execute("UPDATE buttons SET payload=? WHERE id=?", (value[:500], bid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
        await message.answer("✅", reply_markup=kb.as_markup())
        return
    await state.update_data(payload=value[:500])
    await state.set_state(ButtonForm.sort)
    await message.answer("🔢 أرسل رقم الترتيب (مثال: 50):")


@router_catalog.message(ButtonForm.sort)
async def on_button_sort(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    try:
        sort = int((message.text or "100").strip())
    except ValueError:
        sort = 100

    # تعديل ترتيب زر موجود
    if data.get("edit") == "sort" and data.get("button_id"):
        bid = data.get("button_id")
        await db.execute("UPDATE buttons SET sort=? WHERE id=?", (sort, bid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
        await message.answer("✅ تم تحديث الترتيب.", reply_markup=kb.as_markup())
        return

    await state.clear()

    bid = await db.execute(
        "INSERT INTO buttons(title_ar, title_en, emoji, custom_emoji, action, payload, row, sort, is_active)"
        " VALUES(?,?,?,?,?,?,?,?,1)",
        (data.get("title_ar") or "زر", data.get("title_en") or "Button",
         data.get("emoji") or "", data.get("custom_emoji"), data.get("action") or "section",
         data.get("payload"), 0, sort),
    )
    await db.audit(u["tg_id"], "add_button", f"{bid} {data.get('title_ar')}")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ إدارة الزر", callback_data=f"adm:btn:{bid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:btns"))
    await message.answer("✅ تم إنشاء الزر.", reply_markup=kb.as_markup())


@router_catalog.callback_query(F.data.regexp(r"^adm:btn:\d+$"))
async def on_button_card(cq: CallbackQuery, u: dict, bid: int = 0) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    bid = bid or last_int(cq.data or "")
    b = await db.fetchone("SELECT * FROM buttons WHERE id=?", (bid,))
    if not b:
        await answer_alert(cq, "⚠️")
        return
    await ack(cq)
    text = (
        f"🔘 <b>{esc(b['title_ar'])}</b>\n"
        f"🔤 {esc(b['title_en'])}\n"
        f"😀 {b['emoji'] or '—'} | 🌟 {b['custom_emoji'] or '—'}\n"
        f"⚙️ الوظيفة: {BUTTON_ACTIONS.get(b['action'], b['action'])}\n"
        f"📎 البيانات: {esc(str(b['payload']) or '—')}\n"
        f"🔢 الترتيب: {b['sort']} | الصف: {b['row']}\n"
        f"الحالة: {'✅' if b['is_active'] else '⏸'}"
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="✏️ عربي", callback_data=f"adm:btnf:{bid}:title_ar"),
           InlineKeyboardButton(text="✏️ English", callback_data=f"adm:btnf:{bid}:title_en"))
    kb.row(InlineKeyboardButton(text="✏️ إيموجي", callback_data=f"adm:btnf:{bid}:emoji"),
           InlineKeyboardButton(text="✏️ ترتيب", callback_data=f"adm:btnf:{bid}:sort"))
    kb.row(InlineKeyboardButton(text="🌟 إيموجي بريميوم", callback_data=f"adm:btnf:{bid}:custom_emoji"),
           InlineKeyboardButton(text="🔢 الصف", callback_data=f"adm:btnf:{bid}:row"))
    kb.row(InlineKeyboardButton(text="🔀 تغيير الوظيفة", callback_data=f"adm:btnact:{bid}"))
    kb.row(InlineKeyboardButton(text="⬆️ أعلى", callback_data=f"adm:btnup:{bid}"),
           InlineKeyboardButton(text="⬇️ أسفل", callback_data=f"adm:btndn:{bid}"))
    kb.row(InlineKeyboardButton(text="😀 تغيير الإيموجي", callback_data=f"adm:btnf:{bid}:emoji"),
           InlineKeyboardButton(text="🗑 حذف الإيموجي", callback_data=f"adm:btnemojidel:{bid}"))
    kb.row(InlineKeyboardButton(text="⏸ إيقاف" if b["is_active"] else "▶️ تفعيل",
                                callback_data=f"adm:btntog:{bid}"))
    kb.row(InlineKeyboardButton(text="🗑 حذف", callback_data=f"adm:btndel:{bid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:btns"))
    await render(cq, text, kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:btnf:"))
async def on_button_field(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, bid, field = (cq.data or "").split(":")
        bid = int(bid)
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return

    if field in ("title_ar", "title_en", "emoji"):
        state_map = {
            "title_ar": ButtonForm.title_ar,
            "title_en": ButtonForm.title_en,
            "emoji": ButtonForm.emoji,
        }
        await state.set_state(state_map[field])
        await state.update_data(edit=field, button_id=bid)
        await ack(cq)
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:btn:{bid}"))
        await render(cq, "✏️ أرسل القيمة الجديدة:", kb.as_markup())
        return

    if field == "custom_emoji":
        await state.set_state(ButtonForm.cemoji)
        await state.update_data(button_id=bid)
        await ack(cq)
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:btn:{bid}"))
        await render(
            cq,
            "🌟 أرسل آي دي الإيموجي المميز (رقمي)، أو - للحذف.\n\n"
            "ملاحظة: تيليجرام لا يسمح بالإيموجي المميز داخل نص زر الإنلاين؛ "
            "يُستخدم في نصوص الرسائل التي يدعمها البوت.",
            kb.as_markup(),
        )
        return

    if field == "row":
        await state.set_state(ButtonRowForm.row)
        await state.update_data(button_id=bid)
        await ack(cq)
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:btn:{bid}"))
        await render(cq, "🔢 أرسل رقم الصف (الأزرار التي لها نفس الرقم تظهر جنباً إلى جنب، 0 = صف مستقل):",
                     kb.as_markup())
        return

    # sort
    await state.set_state(ButtonForm.sort)
    await state.update_data(edit="sort", button_id=bid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:btn:{bid}"))
    await render(cq, "🔢 أرسل رقم الترتيب:", kb.as_markup())


@router_catalog.message(ButtonForm.cemoji)
async def on_button_cemoji(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    bid = data.get("button_id")
    value = (message.text or "").strip()
    value = None if value in ("-", "") else value[:60]
    await db.execute("UPDATE buttons SET custom_emoji=? WHERE id=?", (value, bid))
    await state.clear()
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
    await message.answer("✅", reply_markup=kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:btnact:"))
async def on_button_action_change(cq: CallbackQuery, u: dict) -> None:
    """عرض قائمة الوظائف المتاحة لاختيار واحدة (بدل التدوير الأعمى)."""
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    bid = int((cq.data or "").split(":")[2])
    b = await db.fetchone("SELECT * FROM buttons WHERE id=?", (bid,))
    if not b:
        await answer_alert(cq, "⚠️")
        return
    await ack(cq)
    kb = InlineKeyboardBuilder()
    for key, label in BUTTON_ACTIONS.items():
        mark = "✅ " if key == b["action"] else ""
        kb.row(InlineKeyboardButton(text=f"{mark}{label}",
                                    callback_data=f"adm:btnsetact:{bid}:{key}"))
    sections = await db.fetch("SELECT code, title_ar FROM sections ORDER BY sort")
    if sections and b["action"] == "section":
        current = b.get("payload") or "—"
        kb.row(InlineKeyboardButton(text=f"🗂 القسم الحالي: {str(current)[:20]}",
                                    callback_data="noop"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
    await render(
        cq,
        "🔀 <b>اختر وظيفة الزر</b>\n\n"
        "الوظيفة تحدد ما يحدث عند الضغط. بعد اختيار «فتح قسم» سيُطلب منك اختيار القسم.",
        kb.as_markup(),
    )


@router_catalog.callback_query(F.data.startswith("adm:btnsetact:"))
async def on_button_set_action(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, bid, action = (cq.data or "").split(":")
        bid = int(bid)
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return
    if action not in BUTTON_ACTIONS:
        await answer_alert(cq, "⚠️")
        return

    if action == "section":
        await state.update_data(edit_action_button=bid)
        sections = await db.fetch("SELECT * FROM sections ORDER BY sort")
        kb = InlineKeyboardBuilder()
        for sec in sections:
            kb.row(InlineKeyboardButton(
                text=f"{sec['emoji'] or ''} {sec['title_ar']}"[:60],
                callback_data=f"adm:btnsetsec:{bid}:{sec['id']}"))
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
        await ack(cq)
        await render(cq, "🗂 اختر القسم المرتبط بالزر:", kb.as_markup())
        return

    if action == "url":
        await state.clear()
        await state.set_state(ButtonForm.payload)
        await state.update_data(edit="payload_action", button_id=bid)
        await ack(cq)
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:btn:{bid}"))
        await render(cq, "🔗 أرسل الرابط (https://...):", kb.as_markup())
        return

    await db.execute("UPDATE buttons SET action=?, payload=NULL WHERE id=?", (action, bid))
    await db.audit(u["tg_id"], "button_action", f"{bid} -> {action}")
    await cq.answer("✅ تم تغيير الوظيفة")
    await on_button_card(cq, u, bid)


@router_catalog.callback_query(F.data.startswith("adm:btnsetsec:"))
async def on_button_set_section(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, bid, sid = (cq.data or "").split(":")
        bid, sid = int(bid), int(sid)
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return
    sec = await db.fetchone("SELECT * FROM sections WHERE id=?", (sid,))
    if not sec:
        await answer_alert(cq, "⚠️")
        return
    await db.execute("UPDATE buttons SET action='section', payload=? WHERE id=?",
                     (sec["code"], bid))
    await db.audit(u["tg_id"], "button_action", f"{bid} -> section:{sec['code']}")
    await cq.answer("✅")
    await on_button_card(cq, u, bid)


@router_catalog.callback_query(F.data.startswith("adm:btnemojidel:"))
async def on_button_emoji_delete(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    bid = int((cq.data or "").split(":")[2])
    await db.execute("UPDATE buttons SET emoji='' WHERE id=?", (bid,))
    await db.audit(u["tg_id"], "button_emoji_delete", str(bid))
    await cq.answer("🗑 تم حذف الإيموجي")
    await on_button_card(cq, u, bid)


@router_catalog.callback_query(F.data.startswith("adm:btnup:"))
async def on_button_move_up(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await cq.answer("⛔ ليس لديك صلاحية.")
        return
    await _move_button(cq, u, direction=-1)


@router_catalog.callback_query(F.data.startswith("adm:btndn:"))
async def on_button_move_down(cq: CallbackQuery, u: dict) -> None:
    await _move_button(cq, u, direction=1)


async def _move_button(cq: CallbackQuery, u: dict, direction: int) -> None:
    """تحريك الزر خطوة أعلى/أسفل داخل نفس الصف بتبديل قيمة الترتيب."""
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    bid = int((cq.data or "").split(":")[2])
    current = await db.fetchone("SELECT * FROM buttons WHERE id=?", (bid,))
    if not current:
        await answer_alert(cq, "⚠️")
        return
    row = int(current.get("row") or 0)
    sort = int(current.get("sort") or 100)
    op = "<" if direction < 0 else ">"
    order = "DESC" if direction < 0 else "ASC"
    neighbour = await db.fetchone(
        f"SELECT * FROM buttons WHERE row=? AND (sort {op} ? OR (sort=? AND id {op} ?))"
        f" ORDER BY sort {order}, id {order} LIMIT 1",
        (row, sort, sort, bid),
    )
    if not neighbour:
        await cq.answer("↕️ لا يوجد زر آخر في نفس الاتجاه")
        return
    # تبادل الترتيب (وإن تساوى الترتيب نتبادل المواضع بفارق بسيط)
    n_sort = int(neighbour.get("sort") or 100)
    if n_sort == sort:
        new_cur, new_nei = sort + direction, sort - direction
    else:
        new_cur, new_nei = n_sort, sort
    await db.execute("UPDATE buttons SET sort=? WHERE id=?", (new_cur, bid))
    await db.execute("UPDATE buttons SET sort=? WHERE id=?", (new_nei, neighbour["id"]))
    await db.audit(u["tg_id"], "button_move", f"{bid} {'up' if direction < 0 else 'down'}")
    await cq.answer("✅")
    await on_button_card(cq, u, bid)


@router_catalog.callback_query(F.data.startswith("adm:btntog:"))
async def on_button_toggle(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    bid = int((cq.data or "").split(":")[2])
    await db.execute("UPDATE buttons SET is_active = 1 - is_active WHERE id=?", (bid,))
    await cq.answer("✅")
    await on_button_card(cq, u, bid)


@router_catalog.callback_query(F.data.startswith("adm:btndel:"))
async def on_button_delete(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await answer_alert(cq, "⛔")
        return
    bid = int((cq.data or "").split(":")[2])
    await db.execute("DELETE FROM buttons WHERE id=?", (bid,))
    await db.audit(u["tg_id"], "delete_button", str(bid))
    await cq.answer("🗑")
    await on_buttons(cq, u)


# ---------- تعديل نص التسليم ----------
@router_catalog.callback_query(F.data.startswith("adm:prod:epl:"))
async def on_product_edit_payload(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    await state.set_state(ProductForm.payload)
    await state.update_data(edit="payload", product_id=pid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:prod:{pid}"))
    await render(cq, "✏️ أرسل نص/رابط التسليم الجديد:", kb.as_markup())


# ---------- ربط تكامل API بالمنتج ----------
@router_catalog.callback_query(F.data.startswith("adm:prod:api:"))
async def on_product_api(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    pid = int((cq.data or "").split(":")[3])
    rows = await db.fetch("SELECT * FROM api_integrations ORDER BY id")
    kb = InlineKeyboardBuilder()
    if not rows:
        kb.row(InlineKeyboardButton(text="➕ إضافة تكامل", callback_data="adm:api:new"))
    for a in rows:
        kb.row(InlineKeyboardButton(text=f"🔌 {a['name']}"[:60],
                                    callback_data=f"adm:prod:setapi:{pid}:{a['id']}"))
    if rows:
        kb.row(InlineKeyboardButton(text="🚫 بدون تكامل", callback_data=f"adm:prod:setapi:{pid}:0"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:prod:{pid}"))
    await ack(cq)
    await render(cq, "🔌 اختر التكامل المرتبط بهذا المنتج:", kb.as_markup())


@router_catalog.callback_query(F.data.startswith("adm:prod:setapi:"))
async def on_product_setapi(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "catalog"):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, _, pid, api_id = (cq.data or "").split(":")
        pid, api_id = int(pid), int(api_id)
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return
    await db.execute("UPDATE products SET api_id=? WHERE id=?", (api_id or None, pid))
    await db.audit(u["tg_id"], "product_api", f"{pid} -> {api_id}")
    await cq.answer("✅")
    await on_product_card(cq, u, settings, pid)


@router_catalog.message(ButtonRowForm.row)
async def on_button_row(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "buttons"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    bid = data.get("button_id")
    try:
        row = int((message.text or "0").strip())
    except ValueError:
        await message.answer("⚠️ أرسل رقماً.")
        return
    await db.execute("UPDATE buttons SET row=? WHERE id=?", (row, bid))
    await state.clear()
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:btn:{bid}"))
    await message.answer("✅ تم تحديث الصف.", reply_markup=kb.as_markup())


# ======================================================================
#  الوحدة: app/handlers/admin/finance.py
# ======================================================================
"""إدارة المال: طلبات الشحن، وسائل الدفع، الطلبات والمبيعات، السجل المالي، طلبات الأرقام."""

from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_finance = Router(name="admin_finance")

PAGE__finance = 6


async def _notify(bot: Bot, tg_id: int, text: str) -> None:
    try:
        await bot.send_message(tg_id, text)
    except Exception:
        pass


# ==================================================================
#                        طلبات الشحن
# ==================================================================
@router_finance.callback_query(F.data.startswith("adm:recs"))
async def on_recharges(cq: CallbackQuery, u: dict, page: int = -1) -> None:
    if not await has_perm(u["tg_id"], "recharges"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    if page < 0:
        page = last_int(cq.data or "", 0)

    total = int(await db.scalar("SELECT COUNT(*) FROM recharge_requests WHERE status='pending'"))
    rows = await db.fetch(
        "SELECT r.*, us.tg_id AS ut, us.username AS un FROM recharge_requests r"
        " LEFT JOIN users us ON us.id=r.user_id WHERE r.status='pending'"
        " ORDER BY r.id LIMIT ? OFFSET ?", (PAGE__finance, page * PAGE__finance))

    kb = InlineKeyboardBuilder()
    for r in rows:
        kb.row(InlineKeyboardButton(
            text=f"#{r['id']} • {fmt_amount(r['amount'])} • {r.get('un') or r.get('ut')}"[:60],
            callback_data=f"adm:rec:{r['id']}",
        ))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"adm:recs:{page - 1}"))
    if (page + 1) * PAGE__finance < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"adm:recs:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))

    await render(cq, f"💳 <b>طلبات الشحن المعلقة</b> — {total}", kb.as_markup())


@router_finance.callback_query(F.data.regexp(r"^adm:rec:\d+$"))
async def on_recharge_card(cq: CallbackQuery, u: dict, settings: dict, bot: Bot) -> None:
    if not await has_perm(u["tg_id"], "recharges"):
        await answer_alert(cq, "⛔")
        return
    rid = int((cq.data or "").split(":")[2])
    r = await db.fetchone(
        "SELECT r.*, us.tg_id AS ut, us.username AS un FROM recharge_requests r"
        " LEFT JOIN users us ON us.id=r.user_id WHERE r.id=?", (rid,))
    if not r:
        await answer_alert(cq, "⚠️ غير موجود")
        return
    await ack(cq)
    cur = settings.get("currency") or "USDT"

    text = (
        f"💳 <b>طلب شحن #{rid}</b>\n\n"
        f"👤 <code>{r.get('ut')}</code> @{esc(r.get('un') or '—')}\n"
        f"💵 المبلغ: <b>{fmt_amount(r['amount'], cur)}</b>\n"
        f"🏦 الوسيلة: {esc(r.get('method_title') or '—')}\n"
        f"🕒 {r.get('created_at')}\n"
        f"الحالة: {r['status']}"
    )
    kb = InlineKeyboardBuilder()
    if r["status"] == "pending":
        kb.row(
            InlineKeyboardButton(text="✅ قبول", callback_data=f"adm:rec:ok:{rid}"),
            InlineKeyboardButton(text="❌ رفض", callback_data=f"adm:rec:no:{rid}"),
        )
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:recs:0"))
    await render(cq, text, kb.as_markup())

    # إرسال إثبات الدفع
    if r.get("proof"):
        try:
            if r.get("proof_type") == "photo":
                await cq.message.answer_photo(r["proof"], caption=f"🧾 إثبات طلب #{rid}")
            elif r.get("proof_type") == "document":
                await cq.message.answer_document(r["proof"], caption=f"🧾 إثبات طلب #{rid}")
            else:
                await cq.message.answer(f"🧾 إثبات طلب #{rid}:\n<code>{esc(r['proof'])}</code>")
        except Exception:
            pass


@router_finance.callback_query(F.data.startswith("adm:rec:ok:"))
async def on_recharge_approve(cq: CallbackQuery, u: dict, settings: dict, bot: Bot) -> None:
    if not await has_perm(u["tg_id"], "recharges"):
        await answer_alert(cq, "⛔")
        return
    rid = int((cq.data or "").split(":")[3])
    cur = settings.get("currency") or "USDT"

    # منع الإضافة المزدوجة: نغيّر الحالة أولاً بشكل ذرّي
    def _claim(cur_):
        cur_.execute("SELECT * FROM recharge_requests WHERE id=?", (rid,))
        row = cur_.fetchone()
        if not row:
            return None
        if row["status"] != "pending":
            return "already"
        cur_.execute("UPDATE recharge_requests SET status='approved', admin_id=?, decided_at=? WHERE id=?",
                     (u["tg_id"], now_str(), rid))
        return dict(row)

    claimed = await db.tx(_claim)
    if claimed is None:
        await answer_alert(cq, "⚠️ غير موجود")
        return
    if claimed == "already":
        await answer_alert(cq, "⚠️ تمت معالجة هذا الطلب مسبقاً")
        return

    ok, new_balance = await change_balance(
        claimed["user_id"], int(claimed["amount"]), "deposit", "recharge", rid,
        f"شحن رصيد #{rid}",
        idem=f"recharge:{rid}",
    )
    if not ok:
        await db.execute("UPDATE recharge_requests SET status='pending' WHERE id=?", (rid,))
        await answer_alert(cq, "⚠️ فشل التعديل")
        return

    await db.audit(u["tg_id"], "recharge_approve", f"#{rid} {claimed['amount']}")
    await cq.answer("✅ تم القبول")
    user = await db.fetchone("SELECT tg_id FROM users WHERE id=?", (claimed["user_id"],))
    if user:
        await _notify(
            bot, user["tg_id"],
            f"✅ تم قبول طلب الشحن <b>#{rid}</b>\n"
            f"أُضيف لرصيدك: <b>{fmt_amount(int(claimed['amount']), cur)}</b>\n"
            f"رصيدك الحالي: <b>{fmt_amount(new_balance, cur)}</b>",
        )
    await on_recharges(cq, u, 0)


@router_finance.callback_query(F.data.startswith("adm:rec:no:"))
async def on_recharge_reject(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "recharges"):
        await answer_alert(cq, "⛔")
        return
    rid = int((cq.data or "").split(":")[3])
    await state.set_state(ReasonForm.reason)
    await state.update_data(kind="recharge", rid=rid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:rec:{rid}"))
    await render(cq, "✍️ أرسل سبب الرفض (سيُرسَل للمستخدم):", kb.as_markup())


@router_finance.message(ReasonForm.reason)
async def on_reason(message: Message, u: dict, settings: dict, bot: Bot, state: FSMContext) -> None:
    data = await state.get_data()
    need = "recharges" if data.get("kind") == "recharge" else "orders"
    if not await has_perm(u["tg_id"], need):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    await state.clear()
    reason = (message.text or "").strip()[:300] or "رفض من الإدارة"
    cur = settings.get("currency") or "USDT"

    if data.get("kind") == "recharge":
        rid = data.get("rid")
        r = await db.fetchone("SELECT * FROM recharge_requests WHERE id=?", (rid,))
        if not r or r["status"] != "pending":
            await message.answer("⚠️ الطلب غير متاح.")
            return
        changed = await db.execute_count(
            "UPDATE recharge_requests SET status='rejected', admin_id=?, note=?, decided_at=?"
            " WHERE id=? AND status='pending'",
            (u["tg_id"], reason, now_str(), rid),
        )
        if changed != 1:
            await message.answer("⚠️ تمت معالجة هذا الطلب مسبقاً.")
            return
        await db.audit(u["tg_id"], "recharge_reject", f"#{rid}")
        user = await db.fetchone("SELECT tg_id FROM users WHERE id=?", (r["user_id"],))
        if user:
            await _notify(bot, user["tg_id"],
                          f"❌ تم رفض طلب الشحن <b>#{rid}</b>\nالسبب: {esc(reason)}")
        await message.answer("✅ تم الرفض وإبلاغ المستخدم.")

    elif data.get("kind") == "number":
        nid = data.get("nid")
        n = await db.fetchone("SELECT * FROM number_requests WHERE id=?", (nid,))
        if not n or n["status"] != "pending":
            await message.answer("⚠️ الطلب غير متاح.")
            return
        changed = await db.execute_count(
            "UPDATE number_requests SET status='rejected', admin_id=?, note=?, decided_at=?"
            " WHERE id=? AND status='pending'",
            (u["tg_id"], reason, now_str(), nid),
        )
        if changed != 1:
            await message.answer("⚠️ تمت معالجة هذا الطلب مسبقاً.")
            return
        await db.audit(u["tg_id"], "number_reject", f"#{nid}")
        user = await db.fetchone("SELECT tg_id FROM users WHERE id=?", (n["user_id"],))
        if user:
            await _notify(bot, user["tg_id"],
                          f"❌ تم رفض بيع الرقم <b>{esc(n['phone'])}</b>\nالسبب: {esc(reason)}")
        await message.answer("✅ تم الرفض وإبلاغ المستخدم.")


# ==================================================================
#                        وسائل الدفع
# ==================================================================
@router_finance.callback_query(F.data == "adm:pms")
async def on_payment_methods(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    rows = await db.fetch("SELECT * FROM payment_methods ORDER BY sort, id")
    kb = InlineKeyboardBuilder()
    for m in rows:
        mark = "✅" if m["is_active"] else "⏸"
        kb.row(InlineKeyboardButton(
            text=f"{mark} {m['emoji'] or ''} {m['title']}"[:60],
            callback_data=f"adm:pm:{m['id']}",
        ))
    kb.row(InlineKeyboardButton(text="➕ وسيلة جديدة", callback_data="adm:pm:new"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    text = ("🏦 <b>وسائل الدفع</b>\n\n"
            + ("\n".join(f"{'✅' if m['is_active'] else '⏸'} {m['title']}" for m in rows) or "لا توجد وسائل."))
    await render(cq, text, kb.as_markup())


@router_finance.callback_query(F.data == "adm:pm:new")
async def on_payment_new(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await state.set_state(PaymentForm.title)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:pms"))
    await render(cq, "🏦 أرسل اسم وسيلة الدفع (مثال: USDT TRC20):", kb.as_markup())


@router_finance.message(PaymentForm.title)
async def on_payment_title(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()[:80]
    if data.get("edit") in ("title", "title_en"):
        pmid = data.get("pm_id")
        col = "title_en" if data.get("edit") == "title_en" else "title"
        await db.execute(f"UPDATE payment_methods SET {col}=? WHERE id=?", (value, pmid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:pm:{pmid}"))
        await message.answer("✅", reply_markup=kb.as_markup())
        return
    await state.update_data(title=value)
    await state.set_state(PaymentForm.details)
    await message.answer("📋 أرسل تفاصيل الدفع (رقم المحفظة/الحساب...) — يمكن استخدام HTML:")


@router_finance.message(PaymentForm.details)
async def on_payment_details(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    value = (message.text or "").strip()[:1000]
    if data.get("edit") in ("details", "details_en"):
        pmid = data.get("pm_id")
        col = "details_en" if data.get("edit") == "details_en" else "details"
        await db.execute(f"UPDATE payment_methods SET {col}=? WHERE id=?", (value, pmid))
        await state.clear()
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:pm:{pmid}"))
        await message.answer("✅", reply_markup=kb.as_markup())
        return
    await state.update_data(details=value)
    await state.set_state(PaymentForm.minmax)
    await message.answer("🔢 أرسل الحد الأدنى والأعلى مفصولين بشرطة (مثال: 1-500):")


@router_finance.message(PaymentForm.minmax)
async def on_payment_minmax(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    raw = (message.text or "").replace(" ", "")
    try:
        lo, hi = raw.split("-")
        min_a = parse_amount(lo) or 100
        max_a = parse_amount(hi) or 100000000
    except ValueError:
        await message.answer("⚠️ الصيغة الصحيحة: 1-500")
        return
    await state.clear()
    pmid = await db.execute(
        "INSERT INTO payment_methods(title, details, emoji, min_amount, max_amount, is_active, sort)"
        " VALUES(?,?,?,?,?,1,100)",
        (data.get("title") or "وسيلة", data.get("details") or "", "💳", min_a, max_a),
    )
    await db.audit(u["tg_id"], "add_payment_method", str(pmid))
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ إدارة", callback_data=f"adm:pm:{pmid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:pms"))
    await message.answer("✅ تمت إضافة وسيلة الدفع.", reply_markup=kb.as_markup())


@router_finance.callback_query(F.data.regexp(r"^adm:pm:\d+$"))
async def on_payment_card(cq: CallbackQuery, u: dict, settings: dict, pmid: int = 0) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await answer_alert(cq, "⛔")
        return
    pmid = pmid or last_int(cq.data or "")
    m = await db.fetchone("SELECT * FROM payment_methods WHERE id=?", (pmid,))
    if not m:
        await answer_alert(cq, "⚠️")
        return
    await ack(cq)
    cur = settings.get("currency") or "USDT"
    text = (
        f"🏦 <b>{esc(m['title'])}</b>\n\n"
        f"📋 <code>{esc(m.get('details') or '—')}</code>\n"
        f"🇬🇧 <b>{esc(m.get('title_en') or '—')}</b> — <code>{esc(m.get('details_en') or '—')}</code>\n"
        f"🔻 الأدنى: {fmt_amount(m['min_amount'], cur)}\n"
        f"🔺 الأعلى: {fmt_amount(m['max_amount'], cur)}\n"
        f"الحالة: {'✅' if m['is_active'] else '⏸'}"
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="✏️ الاسم", callback_data=f"adm:pmf:{pmid}:title"),
           InlineKeyboardButton(text="✏️ التفاصيل", callback_data=f"adm:pmf:{pmid}:details"))
    kb.row(InlineKeyboardButton(text="🇬🇧 الاسم (EN)", callback_data=f"adm:pmf:{pmid}:title_en"),
           InlineKeyboardButton(text="🇬🇧 التفاصيل (EN)", callback_data=f"adm:pmf:{pmid}:details_en"))
    kb.row(InlineKeyboardButton(text="⏸ إيقاف" if m["is_active"] else "▶️ تفعيل",
                                callback_data=f"adm:pm:tog:{pmid}"))
    kb.row(InlineKeyboardButton(text="🗑 حذف", callback_data=f"adm:pm:del:{pmid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:pms"))
    await render(cq, text, kb.as_markup())


@router_finance.callback_query(F.data.startswith("adm:pmf:"))
async def on_payment_field(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, pmid, field = (cq.data or "").split(":")
        pmid = int(pmid)
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return
    if field not in ("title", "details", "title_en", "details_en"):
        await answer_alert(cq, "⚠️")
        return
    await state.update_data(edit=field, pm_id=pmid)
    await state.set_state(
        PaymentForm.title if field in ("title", "title_en") else PaymentForm.details
    )
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:pm:{pmid}"))
    await render(cq, "✏️ أرسل القيمة الجديدة:", kb.as_markup())


@router_finance.callback_query(F.data.startswith("adm:pm:tog:"))
async def on_payment_toggle(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await answer_alert(cq, "⛔")
        return
    pmid = int((cq.data or "").split(":")[3])
    await db.execute("UPDATE payment_methods SET is_active = 1 - is_active WHERE id=?", (pmid,))
    await cq.answer("✅")
    await on_payment_card(cq, u, settings, pmid)


@router_finance.callback_query(F.data.startswith("adm:pm:del:"))
async def on_payment_delete(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "payments"):
        await answer_alert(cq, "⛔")
        return
    pmid = int((cq.data or "").split(":")[3])
    await db.execute("DELETE FROM payment_methods WHERE id=?", (pmid,))
    await db.audit(u["tg_id"], "delete_payment_method", str(pmid))
    await cq.answer("🗑")
    await on_payment_methods(cq, u)


# ==================================================================
#                        الطلبات والمبيعات
# ==================================================================
@router_finance.callback_query(F.data.startswith("adm:orders"))
async def on_orders(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    try:
        page = int((cq.data or "adm:orders:0").split(":")[2])
    except (ValueError, IndexError):
        page = 0
    cur = settings.get("currency") or "USDT"
    total = int(await db.scalar("SELECT COUNT(*) FROM orders"))
    rows = await db.fetch(
        "SELECT o.*, us.tg_id AS ut FROM orders o LEFT JOIN users us ON us.id=o.user_id"
        " ORDER BY o.id DESC LIMIT ? OFFSET ?", (PAGE__finance, page * PAGE__finance))

    kb = InlineKeyboardBuilder()
    for o in rows:
        mark = {"delivered": "✅", "refunded": "↩️", "paid": "⏳"}.get(o["status"], "•")
        kb.row(InlineKeyboardButton(
            text=f"{mark} #{o['id']} {o['title'][:18]} • {fmt_amount(o['total'])}"[:60],
            callback_data=f"adm:ord:{o['id']}",
        ))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"adm:orders:{page - 1}"))
    if (page + 1) * PAGE__finance < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"adm:orders:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, f"🧾 <b>الطلبات</b> — إجمالي {total}", kb.as_markup())


@router_finance.callback_query(F.data.regexp(r"^adm:ord:\d+$"))
async def on_order_card(cq: CallbackQuery, u: dict, settings: dict, oid: int = 0) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await answer_alert(cq, "⛔")
        return
    oid = oid or last_int(cq.data or "")
    o = await db.fetchone(
        "SELECT o.*, us.tg_id AS ut, us.username AS un FROM orders o"
        " LEFT JOIN users us ON us.id=o.user_id WHERE o.id=?", (oid,))
    if not o:
        await answer_alert(cq, "⚠️")
        return
    await ack(cq)
    cur = settings.get("currency") or "USDT"
    text = (
        f"🧾 <b>الطلب #{oid}</b>\n\n"
        f"👤 <code>{o.get('ut')}</code> @{esc(o.get('un') or '—')}\n"
        f"📦 {esc(o['title'])}\n"
        f"💵 {fmt_amount(o['total'], cur)}\n"
        f"📌 الحالة: {o['status']}\n"
        f"🕒 {o.get('created_at')}"
    )
    if o.get("delivered"):
        text += f"\n\n🎁 التسليم:\n<code>{esc(str(o['delivered'])[:600])}</code>"

    kb = InlineKeyboardBuilder()
    if o["status"] != "refunded":
        kb.row(InlineKeyboardButton(text="↩️ استرداد المبلغ", callback_data=f"adm:ord:refund:{oid}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:orders:0"))
    await render(cq, text, kb.as_markup())


@router_finance.callback_query(F.data.startswith("adm:ord:refund:"))
async def on_order_refund(cq: CallbackQuery, u: dict, settings: dict, bot: Bot) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await answer_alert(cq, "⛔")
        return
    oid = int((cq.data or "").split(":")[3])
    res = await refund_order(oid, u["tg_id"], "استرداد إداري")
    if not res.get("ok"):
        await answer_alert(cq, "⚠️ " + ("تم الاسترداد مسبقاً" if res.get("error") == "already_refunded" else "فشل"))
        return
    cur = settings.get("currency") or "USDT"
    await db.audit(u["tg_id"], "refund_order", f"#{oid} {res['amount']}")
    await cq.answer("✅ تم الاسترداد")
    user = await db.fetchone("SELECT tg_id FROM users WHERE id=?", (res["user_id"],))
    if user:
        await _notify(bot, user["tg_id"],
                      f"↩️ تم استرداد مبلغ الطلب <b>#{oid}</b>\n"
                      f"المبلغ: <b>{fmt_amount(res['amount'], cur)}</b> إلى محفظتك.")
    await on_order_card(cq, u, settings, oid)


# ==================================================================
#                        السجل المالي
# ==================================================================
@router_finance.callback_query(F.data.startswith("adm:ledger"))
async def on_ledger(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "ledger"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    try:
        page = int((cq.data or "adm:ledger:0").split(":")[2])
    except (ValueError, IndexError):
        page = 0
    cur = settings.get("currency") or "USDT"
    total = int(await db.scalar("SELECT COUNT(*) FROM transactions"))
    rows = await db.fetch(
        "SELECT t.*, us.tg_id AS ut FROM transactions t LEFT JOIN users us ON us.id=t.user_id"
        " ORDER BY t.id DESC LIMIT ? OFFSET ?", (PAGE__finance * 2, page * PAGE__finance * 2))

    lines = []
    for r in rows:
        sign = "+" if r["delta"] > 0 else "−"
        lines.append(
            f"{sign}{fmt_amount(abs(int(r['delta'])), '')} | {r['type']} | <code>{r.get('ut')}</code>"
            f" | {str(r['created_at'])[:16]} | <code>{esc(r.get('ref') or '')}</code>"
        )
    kb = InlineKeyboardBuilder()
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"adm:ledger:{page - 1}"))
    if (page + 1) * PAGE__finance * 2 < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"adm:ledger:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    body = "\n".join(lines) if lines else "لا توجد حركات."
    await render(cq, f"💰 <b>السجل المالي</b> ({cur})\n\n{body}", kb.as_markup())


# ==================================================================
#                        طلبات بيع الأرقام
# ==================================================================
@router_finance.callback_query(F.data.startswith("adm:nums"))
async def on_numbers(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    try:
        page = int((cq.data or "adm:nums:0").split(":")[2])
    except (ValueError, IndexError):
        page = 0
    total = int(await db.scalar("SELECT COUNT(*) FROM number_requests WHERE status='pending'"))
    rows = await db.fetch(
        "SELECT n.*, us.tg_id AS ut FROM number_requests n LEFT JOIN users us ON us.id=n.user_id"
        " WHERE n.status='pending' ORDER BY n.id LIMIT ? OFFSET ?", (PAGE__finance, page * PAGE__finance))

    kb = InlineKeyboardBuilder()
    for r in rows:
        kb.row(InlineKeyboardButton(
            text=f"#{r['id']} • {r['phone']} • {r.get('ut')}"[:60],
            callback_data=f"adm:num:{r['id']}",
        ))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"adm:nums:{page - 1}"))
    if (page + 1) * PAGE__finance < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"adm:nums:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, f"📱 <b>طلبات بيع الأرقام</b> — {total}", kb.as_markup())


@router_finance.callback_query(F.data.regexp(r"^adm:num:\d+$"))
async def on_number_card(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await answer_alert(cq, "⛔")
        return
    nid = int((cq.data or "").split(":")[2])
    n = await db.fetchone(
        "SELECT n.*, us.tg_id AS ut, us.username AS un FROM number_requests n"
        " LEFT JOIN users us ON us.id=n.user_id WHERE n.id=?", (nid,))
    if not n:
        await answer_alert(cq, "⚠️")
        return
    await ack(cq)
    cur = settings.get("currency") or "USDT"
    text = (
        f"📱 <b>طلب بيع رقم #{nid}</b>\n\n"
        f"👤 <code>{n.get('ut')}</code> @{esc(n.get('un') or '—')}\n"
        f"☎️ <code>{esc(n['phone'])}</code>\n"
        f"📝 {esc(n.get('extra') or '—')}\n"
        f"💵 السعر المحدد: {fmt_amount(n['price'], cur) if n.get('price') else '—'}\n"
        f"📌 الحالة: {n['status']}\n"
        f"🕒 {n.get('created_at')}"
    )
    kb = InlineKeyboardBuilder()
    if n["status"] == "pending":
        kb.row(
            InlineKeyboardButton(text="✅ قبول وتحديد سعر", callback_data=f"adm:num:ok:{nid}"),
            InlineKeyboardButton(text="❌ رفض", callback_data=f"adm:num:no:{nid}"),
        )
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:nums:0"))
    await render(cq, text, kb.as_markup())


@router_finance.callback_query(F.data.startswith("adm:num:ok:"))
async def on_number_approve(cq: CallbackQuery, u: dict, settings: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await answer_alert(cq, "⛔")
        return
    nid = int((cq.data or "").split(":")[3])
    await state.set_state(NumberPriceForm.price)
    await state.update_data(nid=nid)
    await ack(cq)
    cur = settings.get("currency") or "USDT"
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:num:{nid}"))
    await render(cq, f"💵 أرسل سعر الشراء بالرصيد ({cur}):", kb.as_markup())


@router_finance.message(NumberPriceForm.price)
async def on_number_price(message: Message, u: dict, settings: dict, bot: Bot, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    nid = data.get("nid")
    await state.clear()
    price = parse_amount(message.text or "")
    if price is None:
        await message.answer("⚠️ رقم غير صالح.")
        return
    cur = settings.get("currency") or "USDT"

    def _claim(cur_):
        cur_.execute("SELECT * FROM number_requests WHERE id=?", (nid,))
        row = cur_.fetchone()
        if not row:
            return None
        if row["status"] != "pending":
            return "already"
        cur_.execute(
            "UPDATE number_requests SET status='approved', price=?, admin_id=?, decided_at=? WHERE id=?",
            (price, u["tg_id"], now_str(), nid))
        return dict(row)

    claimed = await db.tx(_claim)
    if not claimed:
        await message.answer("⚠️ غير موجود.")
        return
    if claimed == "already":
        await message.answer("⚠️ تمت المعالجة مسبقاً.")
        return

    ok, new_balance = await change_balance(
        claimed["user_id"], price, "sale", "number", nid, f"بيع رقم {claimed['phone']}",
        idem=f"number:{nid}")
    if not ok:
        await message.answer("⚠️ فشل.")
        return

    await db.audit(u["tg_id"], "number_approve", f"#{nid} {price}")
    user = await db.fetchone("SELECT tg_id FROM users WHERE id=?", (claimed["user_id"],))
    if user:
        await _notify(bot, user["tg_id"],
                      f"✅ تم قبول بيع الرقم <b>{esc(claimed['phone'])}</b>\n"
                      f"أُضيف لرصيدك: <b>{fmt_amount(price, cur)}</b>\n"
                      f"رصيدك الحالي: <b>{fmt_amount(new_balance, cur)}</b>")
    await message.answer("✅ تم القبول وإضافة الرصيد.")


@router_finance.callback_query(F.data.startswith("adm:num:no:"))
async def on_number_reject(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "orders"):
        await answer_alert(cq, "⛔")
        return
    nid = int((cq.data or "").split(":")[3])
    await state.set_state(ReasonForm.reason)
    await state.update_data(kind="number", nid=nid)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:num:{nid}"))
    await render(cq, "✍️ أرسل سبب الرفض:", kb.as_markup())


# ======================================================================
#  الوحدة: app/handlers/admin/content.py
# ======================================================================
"""إدارة المحتوى: رسالة الترحيب (نص/صورة/فيديو) وواجهات API."""

from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_content = Router(name="admin_content")


# ==================================================================
#                        رسالة الترحيب
# ==================================================================
@router_content.callback_query(F.data == "adm:wel")
async def on_welcome(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    wtype = settings.get("welcome_type", "text")
    file_id = settings.get("welcome_file_id") or ""
    text = settings.get("welcome_text") or ""
    caption = settings.get("welcome_caption") or ""

    names = {"text": "نص فقط", "photo": "صورة + نص", "video": "فيديو + نص"}
    info = (
        "🎁 <b>رسالة الترحيب</b>\n\n"
        f"النوع الحالي: <b>{names.get(wtype, wtype)}</b>\n"
        f"الوسائط: <code>{esc(file_id)[:60] or '—'}</code>\n\n"
        f"<b>النص:</b>\n<code>{esc(text)[:700]}</code>"
    )
    if caption:
        info += f"\n\n<b>التعليق (مع الوسائط):</b>\n<code>{esc(caption)[:400]}</code>"
    info += (
        "\n\n🇬🇧 <b>EN:</b>\n"
        f"<code>{esc(settings.get('welcome_text_en') or '—')[:500]}</code>"
    )

    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="📝 نص", callback_data="adm:wel:type:text"),
        InlineKeyboardButton(text="🖼 صورة", callback_data="adm:wel:type:photo"),
        InlineKeyboardButton(text="🎬 فيديو", callback_data="adm:wel:type:video"),
    )
    kb.row(InlineKeyboardButton(text="✏️ تعديل النص", callback_data="adm:wel:text"),
           InlineKeyboardButton(text="✏️ تعديل التعليق", callback_data="adm:wel:caption"))
    kb.row(InlineKeyboardButton(text="🇬🇧 النص (EN)", callback_data="adm:wel:text_en"),
           InlineKeyboardButton(text="🇬🇧 التعليق (EN)", callback_data="adm:wel:caption_en"))
    kb.row(InlineKeyboardButton(text="📤 رفع صورة/فيديو", callback_data="adm:wel:media"))
    kb.row(InlineKeyboardButton(text="🗑 حذف الوسائط", callback_data="adm:wel:clear"),
           InlineKeyboardButton(text="🗑 حذف التعليق", callback_data="adm:wel:capclear"))
    kb.row(InlineKeyboardButton(text="👁 معاينة", callback_data="adm:wel:preview"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, info, kb.as_markup())


@router_content.callback_query(F.data.startswith("adm:wel:type:"))
async def on_welcome_type(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    wtype = (cq.data or "").split(":")[3]
    if wtype not in ("text", "photo", "video"):
        await answer_alert(cq, "⚠️")
        return
    if wtype in ("photo", "video") and not (settings.get("welcome_file_id") or ""):
        await answer_alert(cq, "⚠️ ارفع الوسائط أولاً ثم اختر النوع.", True)
        return
    await db.set_setting("welcome_type", wtype)
    await db.audit(u["tg_id"], "welcome_type", wtype)
    await cq.answer("✅")
    settings = await db.settings()
    await on_welcome(cq, u, settings)


@router_content.callback_query(F.data == "adm:wel:text")
async def on_welcome_text(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(WelcomeForm.text)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:wel"))
    await render(
        cq,
        "✏️ أرسل نص رسالة الترحيب.\n\n"
        "✅ يدعم HTML: <code>&lt;b&gt;</code> <code>&lt;i&gt;</code> <code>&lt;u&gt;</code> "
        "<code>&lt;a href&gt;</code>\n"
        "✅ يدعم الإيموجي المميز: <code>&lt;tg-emoji emoji-id=\"123\"&gt;🎁&lt;/tg-emoji&gt;</code>",
        kb.as_markup(),
    )


@router_content.callback_query(F.data == "adm:wel:text_en")
async def on_welcome_text_en(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await state.set_state(WelcomeForm.text)
    await state.update_data(edit="text_en")
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:wel"))
    await render(cq, "🇬🇧 أرسل نص الترحيب بالإنجليزي (يظهر لمن يختار English):", kb.as_markup())


@router_content.callback_query(F.data == "adm:wel:caption_en")
async def on_welcome_caption_en(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await state.set_state(WelcomeForm.caption)
    await state.update_data(edit="caption_en")
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:wel"))
    await render(cq, "🇬🇧 أرسل التعليق بالإنجليزي (مع الصورة/الفيديو):", kb.as_markup())


@router_content.message(WelcomeForm.text)
async def on_welcome_text_input(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    value = message.text or ""
    err = validate_html(value)
    if err:
        await message.answer(
            "⚠️ صيغة HTML غير مقبولة عند تيليجرام: <code>" + esc(err) + "</code>\n\n"
            "الوسوم المسموحة: b, i, u, s, code, pre, a, blockquote, tg-emoji, tg-spoiler.\n"
            "تأكد من إغلاق كل وسم، وأن كل وسم tg-emoji يحتوي emoji-id."
        )
        return
    data = await state.get_data()
    key = "welcome_text_en" if data.get("edit") == "text_en" else "welcome_text"
    await state.clear()
    await db.set_setting(key, value[:4000])
    await db.audit(u["tg_id"], key, "updated")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:wel"))
    await message.answer("✅ تم حفظ نص الترحيب.", reply_markup=kb.as_markup())


@router_content.callback_query(F.data == "adm:wel:caption")
async def on_welcome_caption(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(WelcomeForm.caption)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:wel"))
    await render(cq, "✏️ أرسل التعليق الذي يظهر مع الصورة/الفيديو (يدعم HTML):", kb.as_markup())


@router_content.message(WelcomeForm.caption)
async def on_welcome_caption_input(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    value = message.text or ""
    err = validate_html(value)
    if err:
        await message.answer("⚠️ صيغة HTML غير صحيحة: <code>" + esc(err) + "</code>")
        return
    data = await state.get_data()
    key = "welcome_caption_en" if data.get("edit") == "caption_en" else "welcome_caption"
    await state.clear()
    await db.set_setting(key, value[:1000])
    await db.audit(u["tg_id"], key, "updated")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:wel"))
    await message.answer("✅ تم الحفظ.", reply_markup=kb.as_markup())


@router_content.callback_query(F.data == "adm:wel:media")
async def on_welcome_media(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(WelcomeForm.media)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:wel"))
    await render(cq, "📤 أرسل الصورة أو الفيديو الآن:", kb.as_markup())


@router_content.message(WelcomeForm.media)
async def on_welcome_media_input(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    file_id, ftype = None, None
    if message.photo:
        file_id, ftype = message.photo[-1].file_id, "photo"
    elif message.video:
        file_id, ftype = message.video.file_id, "video"
    else:
        await message.answer("⚠️ أرسل صورة أو فيديو فقط.")
        return
    await state.clear()
    await db.set_setting("welcome_file_id", file_id)
    await db.set_setting("welcome_type", ftype)
    await db.audit(u["tg_id"], "welcome_media", ftype)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="👁 معاينة", callback_data="adm:wel:preview"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:wel"))
    await message.answer("✅ تم رفع الوسائط وتعيين نوع الترحيب تلقائياً.",
                         reply_markup=kb.as_markup())


@router_content.callback_query(F.data == "adm:wel:clear")
async def on_welcome_clear(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await db.set_setting("welcome_file_id", "")
    await db.set_setting("welcome_type", "text")
    await db.audit(u["tg_id"], "welcome_clear", "")
    await cq.answer("🗑 تم حذف الوسائط")
    settings = await db.settings()
    await on_welcome(cq, u, settings)


@router_content.callback_query(F.data == "adm:wel:capclear")
async def on_welcome_caption_clear(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await db.set_setting("welcome_caption", "")
    await db.audit(u["tg_id"], "welcome_caption_clear", "")
    await cq.answer("🗑 تم حذف التعليق")
    settings = await db.settings()
    await on_welcome(cq, u, settings)


@router_content.callback_query(F.data == "adm:wel:preview")
async def on_welcome_preview(cq: CallbackQuery, u: dict, bot: Bot) -> None:
    if not await has_perm(u["tg_id"], "welcome"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    settings = await db.settings()
    wtype = settings.get("welcome_type", "text")
    text = settings.get("welcome_text") or ""
    caption = settings.get("welcome_caption") or text
    file_id = (settings.get("welcome_file_id") or "").strip()
    kb = await main_menu_kb("ar", False)

    try:
        if wtype == "photo" and file_id:
            await bot.send_photo(cq.from_user.id, file_id, caption=caption, reply_markup=kb)
        elif wtype == "video" and file_id:
            await bot.send_video(cq.from_user.id, file_id, caption=caption, reply_markup=kb)
        else:
            await bot.send_message(cq.from_user.id, text, reply_markup=kb,
                                   disable_web_page_preview=True)
    except Exception as e:  # noqa: BLE001
        await cq.message.answer(f"⚠️ تعذّر إرسال المعاينة: {esc(str(e))[:120]}")


# ==================================================================
#                        واجهات API
# ==================================================================
@router_content.callback_query(F.data == "adm:apis")
async def on_apis(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    rows = await db.fetch("SELECT * FROM api_integrations ORDER BY id")
    kb = InlineKeyboardBuilder()
    for a in rows:
        mark = "✅" if a["is_active"] else "⏸"
        kb.row(InlineKeyboardButton(text=f"{mark} {a['name']}"[:60], callback_data=f"adm:api:{a['id']}"))
    kb.row(InlineKeyboardButton(text="➕ إضافة تكامل", callback_data="adm:api:new"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))

    text = (
        "🔌 <b>واجهات API الخارجية</b>\n\n"
        "كل تكامل يُربط بمنتج، وعند الشراء يُرسل البوت طلب POST:\n"
        "<code>{\"product_id\":1,\"user_id\":2,\"order_id\":3}</code>\n"
        "والاستجابة المطلوبة: <code>{\"ok\":true,\"item\":\"...\"}</code>\n"
        "أي استجابة أخرى = فشل ← استرداد تلقائي للمبلغ."
    )
    await render(cq, text, kb.as_markup())


@router_content.callback_query(F.data == "adm:api:new")
async def on_api_new(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await state.set_state(ApiForm.name)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:apis"))
    await render(cq, "🔌 أرسل اسم التكامل (مثال: Email Provider API):", kb.as_markup())


@router_content.message(ApiForm.name)
async def on_api_name(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    await state.update_data(name=(message.text or "").strip()[:80])
    await state.set_state(ApiForm.url)
    await message.answer("🔗 أرسل رابط الـ endpoint (https://...):")


@router_content.message(ApiForm.url)
async def on_api_url(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    url = (message.text or "").strip()
    try:
        url = validate_url(url)
    except UrlError as exc:
        reason = str(exc)
        hints = {
            "scheme": "يجب أن يبدأ الرابط بـ http:// أو https://",
            "host": "الرابط لا يحتوي نطاقاً صالحاً",
            "port": "المنفذ غير مسموح (المسموح: 80, 443, 8080, 8443)",
            "local": "لا يُسمح بعناوين localhost",
            "private": "لا يُسمح بعناوين الشبكات الداخلية (SSRF)",
            "dns": "تعذّر تحليل اسم النطاق",
            "credentials-in-url": "لا تضع بيانات الدخول داخل الرابط",
            "empty": "الرابط فارغ",
        }
        await message.answer("⚠️ " + hints.get(reason, "رابط غير صالح") + f"\n<code>{esc(reason)}</code>")
        return

    if data.get("edit_api"):
        api_id = data["edit_api"]
        await db.execute("UPDATE api_integrations SET base_url=? WHERE id=?", (url[:500], api_id))
        await state.clear()
        await db.audit(u["tg_id"], "edit_api", f"{api_id} url")
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:api:{api_id}"))
        await message.answer("✅ تم تحديث الرابط.", reply_markup=kb.as_markup())
        return

    await state.update_data(base_url=url[:500])
    await state.set_state(ApiForm.key)
    await message.answer("🔑 أرسل مفتاح API (سيُخزَّن مشفّراً)، أو - للتخطي:")


@router_content.message(ApiForm.key)
async def on_api_key(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    key = (message.text or "").strip()
    if key == "-":
        key = ""
    await state.clear()

    api_id = await db.execute(
        "INSERT INTO api_integrations(name, base_url, api_key, headers, is_active, created_at)"
        " VALUES(?,?,?,?,1,?)",
        (data.get("name") or "API", data.get("base_url"), encrypt(key), "{}", db_now()),
    )
    await db.audit(u["tg_id"], "add_api", f"{api_id} {data.get('name')}")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ إدارة", callback_data=f"adm:api:{api_id}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:apis"))
    await message.answer("✅ تمت إضافة التكامل (المفتاح مشفّر).", reply_markup=kb.as_markup())


def db_now() -> str:
    return now_str()


@router_content.message(ApiForm.key_edit)
async def on_api_key_edit(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    api_id = data.get("edit_api")
    value = (message.text or "").strip()
    if value == "-":
        value = ""
    await db.execute("UPDATE api_integrations SET api_key=? WHERE id=?", (encrypt(value), api_id))
    await state.clear()
    await db.audit(u["tg_id"], "edit_api", f"{api_id} key")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:api:{api_id}"))
    await message.answer("✅ تم تحديث المفتاح (مشفَّر).", reply_markup=kb.as_markup())


@router_content.message(ApiForm.headers)
async def on_api_headers(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    import json as _json

    data = await state.get_data()
    api_id = data.get("edit_api")
    raw = (message.text or "").strip() or "{}"
    try:
        parsed = _json.loads(raw)
        if not isinstance(parsed, dict):
            raise ValueError("not a dict")
        clean = {str(k)[:60]: str(v)[:500] for k, v in parsed.items()}
    except Exception:
        await message.answer('⚠️ صيغة JSON غير صحيحة. مثال: {"X-Site": "x.com"}')
        return
    await db.execute("UPDATE api_integrations SET headers=? WHERE id=?",
                     (_json.dumps(clean, ensure_ascii=False), api_id))
    await state.clear()
    await db.audit(u["tg_id"], "edit_api", f"{api_id} headers")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=f"adm:api:{api_id}"))
    await message.answer("✅ تم تحديث الهيدرز.", reply_markup=kb.as_markup())


@router_content.callback_query(F.data.regexp(r"^adm:api:\d+$"))
async def on_api_card(cq: CallbackQuery, u: dict, api_id: int = 0) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await answer_alert(cq, "⛔")
        return
    api_id = api_id or last_int(cq.data or "")
    a = await db.fetchone("SELECT * FROM api_integrations WHERE id=?", (api_id,))
    if not a:
        await answer_alert(cq, "⚠️")
        return
    await ack(cq)
    raw_key = decrypt(a.get("api_key"))
    text = (
        f"🔌 <b>{esc(a['name'])}</b>\n\n"
        f"🔗 {esc(a.get('base_url') or '—')}\n"
        f"🔑 <code>{esc(mask(raw_key))}</code>\n"
        f"الحالة: {'✅' if a['is_active'] else '⏸'}\n"
        f"آخر نتيجة: {esc(a.get('last_status') or '—')}\n"
        f"آخر خطأ: {esc(str(a.get('last_error') or '—'))[:200]}"
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="🧪 اختبار الاتصال", callback_data=f"adm:api:test:{api_id}"))
    kb.row(InlineKeyboardButton(text="✏️ تعديل الرابط", callback_data=f"adm:apif:{api_id}:url"),
           InlineKeyboardButton(text="🔑 تعديل المفتاح", callback_data=f"adm:apif:{api_id}:key"))
    kb.row(InlineKeyboardButton(text="📋 تعديل الهيدرز (JSON)", callback_data=f"adm:apif:{api_id}:headers"))
    kb.row(InlineKeyboardButton(text="⏸ إيقاف" if a["is_active"] else "▶️ تفعيل",
                                callback_data=f"adm:api:tog:{api_id}"))
    kb.row(InlineKeyboardButton(text="🗑 حذف", callback_data=f"adm:api:del:{api_id}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:apis"))
    await render(cq, text, kb.as_markup())


@router_content.callback_query(F.data.startswith("adm:api:test:"))
async def on_api_test(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await answer_alert(cq, "⛔")
        return
    api_id = int((cq.data or "").split(":")[3])
    a = await db.fetchone("SELECT * FROM api_integrations WHERE id=?", (api_id,))
    if not a:
        await answer_alert(cq, "⚠️")
        return
    await cq.answer("⏳ جارٍ الاختبار…")
    res = await ping_integration(a)
    if res.get("ok"):
        await cq.message.answer(f"✅ الاتصال ناجح (HTTP {res.get('status')})")
    else:
        await cq.message.answer(f"❌ فشل الاتصال: {esc(str(res.get('error'))[:200])}")


@router_content.callback_query(F.data.startswith("adm:apif:"))
async def on_api_field(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, api_id, field = (cq.data or "").split(":")
        api_id = int(api_id)
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return
    if field == "key":
        await state.set_state(ApiForm.key_edit)
        await state.update_data(edit_api=api_id, edit_field="key")
        await ack(cq)
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:api:{api_id}"))
        await render(cq, "🔑 أرسل المفتاح الجديد (سيُخزَّن مشفّراً)، أو - لحذفه:",
                     kb.as_markup())
        return

    if field == "headers":
        await state.set_state(ApiForm.headers)
        await state.update_data(edit_api=api_id, edit_field="headers")
        await ack(cq)
        kb = InlineKeyboardBuilder()
        kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:api:{api_id}"))
        await render(cq, '📋 أرسل الهيدرز بصيغة JSON، مثال:\n<code>{"X-Site": "x.com"}</code>',
                     kb.as_markup())
        return

    await state.set_state(ApiForm.url)
    await state.update_data(edit_api=api_id, edit_field=field)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:api:{api_id}"))
    await render(cq, "✏️ أرسل الرابط الجديد:", kb.as_markup())


@router_content.callback_query(F.data.startswith("adm:api:tog:"))
async def on_api_toggle(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await answer_alert(cq, "⛔")
        return
    api_id = int((cq.data or "").split(":")[3])
    await db.execute("UPDATE api_integrations SET is_active = 1 - is_active WHERE id=?", (api_id,))
    await cq.answer("✅")
    await on_api_card(cq, u, api_id)


@router_content.callback_query(F.data.startswith("adm:api:del:"))
async def on_api_delete(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "apis"):
        await answer_alert(cq, "⛔")
        return
    api_id = int((cq.data or "").split(":")[3])
    await db.execute("UPDATE products SET api_id=NULL WHERE api_id=?", (api_id,))
    await db.execute("DELETE FROM api_integrations WHERE id=?", (api_id,))
    await db.audit(u["tg_id"], "delete_api", str(api_id))
    await cq.answer("🗑")
    await on_apis(cq, u)


# ======================================================================
#  الوحدة: app/handlers/admin/tgcheck.py
# ======================================================================
"""لوحة الإدارة ← 🕵️ فحص حسابات تيليجرام (Telethon)."""

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_tgcheck = Router(name="admin_tgcheck")

TG_PERM = "catalog"


# ============================ مساعدات ============================
def _tg_kb(back: str = "adm"):
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ ضبط API_ID / API_HASH", callback_data="adm:tg:api"))
    kb.row(InlineKeyboardButton(text="🔎 فحص سطر واحد", callback_data="adm:tg:one"))
    kb.row(InlineKeyboardButton(text="🗃 فحص مخزون منتج", callback_data="adm:tg:prods"))
    kb.row(InlineKeyboardButton(text="🔁 تشغيل/إيقاف الفحص التلقائي", callback_data="adm:tg:tog"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data=back))
    return kb.as_markup()


def _tg_valid_count(results) -> int:
    return sum(1 for r in (results or []) if r.get("ok"))


async def _tg_stock_count() -> int:
    try:
        return int(await db.scalar(
            "SELECT COUNT(*) FROM product_stock WHERE order_id IS NULL"
            " AND (payload LIKE '%|%' OR payload LIKE 'session:%' OR payload LIKE '1%')"
        ) or 0)
    except Exception:  # noqa: BLE001
        return 0


async def _tg_panel_text() -> str:
    api_id, api_hash = api_credentials()
    rows = [
        st_kv("حالة Telethon", status_text("ar"), "🧩"),
        st_kv("API_ID", api_id or "—", "🆔"),
        st_kv("API_HASH", ("••••" + api_hash[-4:]) if api_hash else "—", "🔑"),
        st_status(auto_check(), "الفحص التلقائي عند إضافة المخزون"),
        st_kv("عناصر تشبه حسابات", await _tg_stock_count(), "🗃"),
    ]
    footer = st_note(
        "أضف عنصر حساب بهذا الشكل:  +9665xxxxxxxx|كودالدخول|كلمة2FA "
        "— وبيتحول تلقائياً إلى جلسة جاهزة للتسليم.",
        "📌",
    )
    return st_card("فحص حسابات تيليجرام", rows, emoji="🕵️", footer=footer)


async def _tg_products_with_stock():
    return await db.fetch(
        "SELECT p.id, p.title, COUNT(s.id) AS cnt FROM products p"
        " JOIN product_stock s ON s.product_id=p.id AND s.order_id IS NULL"
        " GROUP BY p.id ORDER BY cnt DESC LIMIT 30"
    )


# ============================ البطاقة ============================
@router_tgcheck.callback_query(F.data == "adm:tg")
async def on_tg_panel(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], TG_PERM):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await ack(cq)
    await render(cq, await _tg_panel_text(), _tg_kb())


# ============================ ضبط بيانات API ============================
@router_tgcheck.callback_query(F.data == "adm:tg:api")
async def on_api(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], TG_PERM):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(TelethonForm.api_id)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:tg"))
    await render(
        cq,
        "🆔 أرسل <b>API_ID</b> (أرقام فقط).\n\n"
        "تجيبه من my.telegram.org ← API development tools.",
        kb.as_markup(),
    )


@router_tgcheck.message(TelethonForm.api_id)
async def on_api_id(message: Message, u: dict, state: FSMContext) -> None:
    raw = (message.text or "").strip()
    if not raw.isdigit() or len(raw) < 4:
        await message.answer("⚠️ API_ID أرقام فقط، مثال: 1234567")
        return
    await state.update_data(api_id=raw)
    await state.set_state(TelethonForm.api_hash)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:tg"))
    await message.answer("🔑 هلق أرسل <b>API_HASH</b> (32 حرفاً).", reply_markup=kb.as_markup())


@router_tgcheck.message(TelethonForm.api_hash)
async def on_api_hash(message: Message, u: dict, state: FSMContext) -> None:
    data = await state.get_data()
    ok = save_api_credentials(data.get("api_id"), (message.text or "").strip())
    await state.clear()
    if not ok:
        await message.answer("⚠️ ما انحفظت. تأكد من API_HASH (32 حرفاً) وحاول مرة ثانية.")
        return
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="🕵️ لوحة الفحص", callback_data="adm:tg"))
    await message.answer("✅ تم حفظ بيانات API وتفعيلها فوراً.", reply_markup=kb.as_markup())


# ============================ فحص سطر واحد ============================
@router_tgcheck.callback_query(F.data == "adm:tg:one")
async def on_one(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], TG_PERM):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(TelethonForm.line)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:tg"))
    await render(
        cq,
        "🔎 أرسل الحساب الذي تريد فحصه:\n\n"
        "<code>+9665xxxxxxxx|كود الدخول</code>\n"
        "<code>+9665xxxxxxxx|كود الدخول|كلمة 2FA</code>\n"
        "<code>session:1BVtsOK…</code>",
        kb.as_markup(),
    )


@router_tgcheck.message(TelethonForm.line)
async def on_line(message: Message, u: dict, state: FSMContext) -> None:
    raw = (message.text or "").strip()
    if not raw:
        await message.answer("⚠️ أرسل بيانات الحساب.")
        return
    await state.clear()
    wait = await message.answer("⏳ جاري الفحص…")
    res = await check_line(raw)
    text = st_card(
        "نتيجة الفحص",
        [f"{st_status(res.get('ok'), status_label(res.get('status', '')))}"]
        + [f"📱 {res['phone']}" if res.get("phone") else "",
           f"👤 {st_text(res['name'])}" if res.get("name") else "",
           f"🆔 {res['uid']}" if res.get("uid") else "",
           f"🔗 @{st_text(res['username'])}" if res.get("username") else "",
           "💎 Premium" if res.get("premium") else "",
           "🔑 جلسة جاهزة للتسليم" if res.get("session") else "",
           st_note(f"السبب: {st_text(res['note'])}", "ℹ️") if res.get("note") else ""],
        emoji="🕵️",
        footer=st_note("هذه النتيجة للفحص فقط ولا تُضاف للمخزون.", "📌"),
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="🔎 فحص آخر", callback_data="adm:tg:one"))
    kb.row(InlineKeyboardButton(text="🕵️ لوحة الفحص", callback_data="adm:tg"))
    try:
        await wait.edit_text(text, reply_markup=kb.as_markup())
    except Exception:  # noqa: BLE001
        await message.answer(text, reply_markup=kb.as_markup())


# ============================ فحص مخزون منتج ============================
@router_tgcheck.callback_query(F.data == "adm:tg:prods")
async def on_tg_products(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], TG_PERM):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    await ack(cq)
    rows = await _tg_products_with_stock()
    kb = InlineKeyboardBuilder()
    if rows:
        for r in rows:
            kb.row(InlineKeyboardButton(
                text=f"📦 {st_text(r['title'], 26)} • {r['cnt']}",
                callback_data=f"adm:tg:scan:{r['id']}",
            ))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:tg"))
    text = (st_card("اختر المنتج لفحص مخزونه", [], emoji="🗃",
                    footer=st_note("الفحص يحذف الحسابات الميتة تلقائياً.", "🛡"))
            if rows else
            st_card("لا توجد عناصر مخزون",
                    [st_note("أضف عناصر مخزون لأي منتج أولاً، ثم ارجع هنا.", "ℹ️")],
                    emoji="🗃"))
    await render(cq, text, kb.as_markup())


@router_tgcheck.callback_query(F.data.startswith("adm:tg:scan:"))
async def on_scan(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], TG_PERM):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    try:
        pid = int((cq.data or "").split(":")[3])
    except (ValueError, IndexError):
        await answer_alert(cq, "⚠️")
        return
    await ack(cq)

    if not installed():
        await answer_alert(cq, "⚠️ Telethon غير مثبّت على السيرفر.")
        return
    if not creds_ready():
        await answer_alert(cq, "⚠️ ضبط API_ID / API_HASH أولاً.")
        return

    wait = await cq.message.answer("⏳ بدء الفحص…")
    last = {"t": ""}

    async def progress(idx, total, res):
        line = f"⏳ {idx}/{total} — {status_label(res.get('status', ''))}"
        if line != last["t"]:
            last["t"] = line
            try:
                await wait.edit_text(line)
            except Exception:  # noqa: BLE001
                pass

    rep = await verify_pending(pid, progress=progress)
    text = st_admin_report(rep["checked"], _tg_valid_count(rep["results"]),
                           rep["deleted"], rep["skipped"])
    extra = []
    if not rep["checked"]:
        extra.append(st_note("لا توجد عناصر تشبه بيانات تيليجرام في هذا المنتج.", "ℹ️"))
    if rep.get("upgraded"):
        extra.append(st_note(f"تم تجهيز {rep['upgraded']} جلسة للتسليم.", "🔑"))
    if extra:
        text += "\n" + st_divider(10) + "\n" + "\n".join(extra)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="🔁 فحص مرة أخرى", callback_data=f"adm:tg:scan:{pid}"))
    kb.row(InlineKeyboardButton(text="🗃 منتج آخر", callback_data="adm:tg:prods"))
    kb.row(InlineKeyboardButton(text="⬅️ لوحة الفحص", callback_data="adm:tg"))
    try:
        await wait.edit_text(text, reply_markup=kb.as_markup())
    except Exception:  # noqa: BLE001
        await cq.message.answer(text, reply_markup=kb.as_markup())


# ============================ تبديل الفحص التلقائي ============================
@router_tgcheck.callback_query(F.data == "adm:tg:tog")
async def on_toggle(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], TG_PERM):
        await answer_alert(cq, "⛔")
        return
    await state.clear()
    new_value = not auto_check()
    set_auto_check(new_value)
    await ack(cq, "✅ مفعّل" if new_value else "⏸ موقوف")
    await render(cq, await _tg_panel_text(), _tg_kb())


# ============================ خطاف: فحص بعد إضافة المخزون ============================
async def verify_after_add(message: Message, product_id: int, items) -> bool:
    """
    يُستدعى من شاشة إضافة عناصر المخزون.
    يفحص العناصر الجديدة فقط إن كانت تشبه بيانات تيليجرام.
    يعيد True إن جرى فحص فعلي.
    """
    lines = [str(i).strip() for i in (items or []) if str(i).strip()]
    if not lines or not auto_check() or not available():
        return False
    if not any(looks_like(line) for line in lines):
        return False

    wait = None
    try:
        wait = await message.answer("🔎 جاري فحص الحسابات المضافة…")
    except Exception:  # noqa: BLE001
        wait = None

    async def progress(idx, total, res):
        if wait is None:
            return
        try:
            await wait.edit_text(f"🔎 {idx}/{total} — "
                                 f"{status_label(res.get('status', ''))}")
        except Exception:  # noqa: BLE001
            pass

    try:
        rep = await verify_pending(product_id, payloads=lines, progress=progress)
    except Exception:  # noqa: BLE001
        return False

    text = st_admin_report(rep["checked"], _tg_valid_count(rep["results"]),
                           rep["deleted"], rep["skipped"])
    if rep.get("upgraded"):
        text += "\n" + st_note(f"تم تجهيز {rep['upgraded']} جلسة للتسليم.", "🔑")
    if wait is not None:
        try:
            await wait.edit_text(text)
            return True
        except Exception:  # noqa: BLE001
            pass
    try:
        await message.answer(text)
    except Exception:  # noqa: BLE001
        pass
    return True


# ======================================================================
#  الوحدة: app/handlers/admin/panel.py
# ======================================================================
"""لوحة الإدارة: الجذر، الإحصائيات، المستخدمون، المديرون، الإذاعة، القنوات، الإعدادات، التدقيق."""

from aiogram import Bot, F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder


router_panel = Router(name="admin_panel")

PAGE__panel = 8


# ============================ لوحة الجذر ============================
def panel_text() -> str:
    return (
        "🛡 <b>لوحة الإدارة — UNIQUE MARKET</b>\n\n"
        "اختر القسم الذي تريد إدارته من القائمة بالأسفل."
    )


async def panel_kb(tg_id: int):
    perms = await admin_perms(tg_id)
    owner = await db.fetchone("SELECT role FROM admins WHERE tg_id=?", (tg_id,))
    is_owner = bool(owner and owner.get("role") == "owner")

    def ok(p: str) -> bool:
        return is_owner or p in perms

    kb = InlineKeyboardBuilder()
    rows = []
    if ok("stats"):
        rows.append(("📊 الإحصائيات", "adm:stats"))
    if ok("users"):
        rows.append(("👥 المستخدمون", "adm:users:0"))
    if ok("admins"):
        rows.append(("🛡 المديرون", "adm:admins"))
    if ok("broadcast"):
        rows.append(("📢 إذاعة", "adm:bc"))
    if ok("catalog"):
        rows.append(("🗂 الأقسام", "adm:secs"))
        rows.append(("📦 المنتجات", "adm:prods"))
        rows.append(("🕵️ حسابات تيليجرام", "adm:tg"))
    if ok("buttons"):
        rows.append(("🔘 الأزرار", "adm:btns"))
    if ok("orders"):
        rows.append(("🧾 الطلبات", "adm:orders:0"))
        rows.append(("📱 طلبات الأرقام", "adm:nums:0"))
    if ok("recharges"):
        rows.append(("💳 طلبات الشحن", "adm:recs:0"))
    if ok("payments"):
        rows.append(("🏦 وسائل الدفع", "adm:pms"))
    if ok("welcome"):
        rows.append(("🎁 الترحيب", "adm:wel"))
    if ok("channels"):
        rows.append(("📡 القنوات", "adm:chs"))
    if ok("apis"):
        rows.append(("🔌 واجهات API", "adm:apis"))
    if ok("ledger"):
        rows.append(("💰 السجل المالي", "adm:ledger:0"))
    if ok("settings"):
        rows.append(("🧰 الإعدادات", "adm:set"))
        rows.append(("🔧 الصيانة", "adm:maint"))
    if ok("audit"):
        rows.append(("🗒 سجل التدقيق", "adm:audit:0"))

    for text, cb in rows:
        kb.row(InlineKeyboardButton(text=text, callback_data=cb))
    kb.row(InlineKeyboardButton(text="🏠 القائمة الرئيسية", callback_data="menu"))
    return kb.as_markup()


@router_panel.message(Command("admin"))
async def cmd_admin(message: Message, u: dict) -> None:
    if not await db.get_admin(u["tg_id"]):
        await message.answer("⛔")
        return
    await message.answer(panel_text(), reply_markup=await panel_kb(u["tg_id"]))


@router_panel.callback_query(F.data == "adm")
async def on_panel(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    await state.clear()
    if not await db.get_admin(u["tg_id"]):
        await answer_alert(cq, "⛔ لا تملك صلاحية الوصول للوحة الإدارة.")
        return
    await ack(cq)
    await render(cq, panel_text(), await panel_kb(u["tg_id"]))


# ============================ الإحصائيات ============================
@router_panel.callback_query(F.data == "adm:stats")
async def on_admin_stats(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "stats"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)

    d = await admin_stats()
    cur = settings.get("currency") or "USDT"
    text = (
        "📊 <b>إحصائيات دقيقة</b>\n\n"
        f"👥 المستخدمون: <b>{d['users']}</b> (محظور {d['banned']} • محقّق {d['verified']})\n"
        f"📦 المنتجات: <b>{d['products']}</b> (مفعّل {d['active_products']})\n\n"
        f"🧾 الطلبات: <b>{d['orders_total']}</b>\n"
        f"  • مسلّمة: <b>{d['orders_delivered']}</b>\n"
        f"  • معلّقة: <b>{d['orders_pending']}</b>\n"
        f"  • مستردة: <b>{d['orders_refunded']}</b>\n\n"
        f"💵 المبيعات (الطلبات المسلّمة): <b>{fmt_amount(d['sales'], cur)}</b>\n"
        f"↩️ المسترد: <b>{fmt_amount(d['refunded'], cur)}</b>\n"
        f"📈 صافي الإيراد: <b>{fmt_amount(d['net_revenue'], cur)}</b>\n\n"
        f"💳 إيداعات الشحن: <b>{fmt_amount(d['deposits'], cur)}</b>\n"
        f"<i>(الإيداعات ليست أرباحاً — هي أرصدة دخلت المحفظة)</i>\n"
        f"📱 مبالغ بيع الأرقام: <b>{fmt_amount(d['numbers_paid'], cur)}</b>\n"
        f"🛠 تعديلات إدارية (صافي): <b>{fmt_amount(d['adjustments'], cur)}</b>\n\n"
        f"💰 أرصدة المستخدمين الحالية: <b>{fmt_amount(d['balances'], cur)}</b>\n"
        f"🧮 عدد الحركات المالية: <b>{d['transactions']}</b>\n"
        f"⏳ معلّق: شحن {d['pending_recharges']} • أرقام {d['pending_numbers']}"
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="🔄 تحديث", callback_data="adm:stats"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, text, kb.as_markup())


# ============================ الصيانة ============================
@router_panel.callback_query(F.data == "adm:maint")
async def on_maint(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "settings"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    on = settings.get("maintenance") == "1"
    text = (
        "🔧 <b>وضع الصيانة</b>\n\n"
        f"الحالة الحالية: <b>{'✅ مفعّل' if on else '❌ متوقف'}</b>\n\n"
        "عند التفعيل: يُمنع المستخدمون العاديون من استخدام البوت، "
        "ويبقى المدراء قادرين على الدخول للوحة."
    )
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(
        text="إيقاف الصيانة ✅" if on else "تفعيل الصيانة 🛠",
        callback_data="adm:maint:tog",
    ))
    kb.row(InlineKeyboardButton(text="✏️ تعديل نص الصيانة (ع)", callback_data="adm:set:maintenance_text_ar"))
    kb.row(InlineKeyboardButton(text="✏️ Edit maintenance text (EN)", callback_data="adm:set:maintenance_text_en"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, text, kb.as_markup())


@router_panel.callback_query(F.data == "adm:maint:tog")
async def on_maint_toggle(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "settings"):
        await answer_alert(cq, "⛔")
        return
    current = await db.get_setting("maintenance", "0")
    new = "0" if current == "1" else "1"
    await db.set_setting("maintenance", new)
    await db.audit(u["tg_id"], "maintenance_toggle", new)
    await cq.answer("✅ " + ("مفعّل" if new == "1" else "متوقف"))
    settings = await db.settings()
    await on_maint(cq, u, settings)


# ============================ المستخدمون ============================
@router_panel.callback_query(F.data == "adm:usearch")
async def on_user_search(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(UserForm.search)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:users:0"))
    await render(cq, "🔎 أرسل آي دي المستخدم أو معرفه (@username):", kb.as_markup())


@router_panel.message(UserForm.search)
async def on_user_search_input(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    query = (message.text or "").strip()
    await state.clear()
    if not query:
        await message.answer("⚠️")
        return

    row = None
    if query.lstrip("-").isdigit():
        row = await db.fetchone("SELECT * FROM users WHERE tg_id=?", (int(query),))
    if not row:
        row = await db.fetchone(
            "SELECT * FROM users WHERE LOWER(username)=? ORDER BY id DESC LIMIT 1",
            (query.lstrip("@").lower(),),
        )
    if not row:
        await message.answer("⚠️ لا يوجد مستخدم بهذا المعرف.")
        return
    await _show_user(message, u, row)


async def _show_user(message: Message, u: dict, row: dict) -> None:
    balance = await get_balance(row["id"])
    orders = int(await db.scalar("SELECT COUNT(*) FROM orders WHERE user_id=?", (row["id"],)))
    text = (
        f"👤 <b>بطاقة المستخدم</b>\n\n"
        f"🆔 <code>{row['tg_id']}</code>\n"
        f"👤 @{esc(row.get('username') or '—')}\n"
        f"📝 الاسم: {esc(row.get('first_name') or '—')}\n"
        f"🌐 اللغة: {row.get('lang')}\n"
        f"✅ موثّق: {'نعم' if row.get('is_verified') else 'لا'}\n"
        f"🚫 محظور: {'نعم' if row.get('is_banned') else 'لا'}\n"
        f"💰 الرصيد: <b>{fmt_amount(balance)}</b>\n"
        f"🧾 الطلبات: <b>{orders}</b>\n"
        f"🕒 التسجيل: {row.get('created_at') or '—'}"
    )
    kb = InlineKeyboardBuilder()
    if row.get("is_banned"):
        kb.row(InlineKeyboardButton(text="✅ فك الحظر", callback_data=f"adm:u:unban:{row['tg_id']}"))
    else:
        kb.row(InlineKeyboardButton(text="🚫 حظر", callback_data=f"adm:u:ban:{row['tg_id']}"))
    kb.row(
        InlineKeyboardButton(text="➕ تعديل الرصيد", callback_data=f"adm:u:bal:{row['tg_id']}"),
        InlineKeyboardButton(text="🔄 تحديث", callback_data=f"adm:u:{row['tg_id']}"),
    )
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:users:0"))
    await message.answer(text, reply_markup=kb.as_markup())


@router_panel.callback_query(F.data.startswith("adm:users:"))
async def on_users_list(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await answer_alert(cq, "⛔")
        return
    try:
        page = int((cq.data or "adm:users:0").split(":")[2])
    except (ValueError, IndexError):
        page = 0
    await ack(cq)

    total = int(await db.scalar("SELECT COUNT(*) FROM users"))
    rows = await db.fetch("SELECT * FROM users ORDER BY id DESC LIMIT ? OFFSET ?", (PAGE__panel, page * PAGE__panel))

    kb = InlineKeyboardBuilder()
    for r in rows:
        mark = "🚫" if r.get("is_banned") else "👤"
        label = r.get("username") or r.get("first_name") or str(r["tg_id"])
        kb.row(InlineKeyboardButton(text=f"{mark} {label}"[:60], callback_data=f"adm:u:{r['tg_id']}"))

    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"adm:users:{page - 1}"))
    if (page + 1) * PAGE__panel < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"adm:users:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text="🔎 بحث", callback_data="adm:usearch"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))

    text = f"👥 <b>المستخدمون</b> — إجمالي <b>{total}</b>\nالصفحة {page + 1}"
    await render(cq, text, kb.as_markup())


@router_panel.callback_query(F.data.startswith("adm:u:ban:"))
async def on_ban(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await answer_alert(cq, "⛔")
        return
    tg_id = int((cq.data or "").split(":")[3])
    await db.execute("UPDATE users SET is_banned=1, ban_reason=? WHERE tg_id=?",
                     ("محظور من الإدارة", tg_id))
    await db.audit(u["tg_id"], "ban_user", str(tg_id))
    await cq.answer("🚫 تم الحظر")
    await _refresh_user(cq, tg_id)


@router_panel.callback_query(F.data.startswith("adm:u:unban:"))
async def on_unban(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await answer_alert(cq, "⛔")
        return
    tg_id = int((cq.data or "").split(":")[3])
    await db.execute("UPDATE users SET is_banned=0, ban_reason=NULL WHERE tg_id=?", (tg_id,))
    await db.audit(u["tg_id"], "unban_user", str(tg_id))
    await cq.answer("✅ تم فك الحظر")
    await _refresh_user(cq, tg_id)


@router_panel.callback_query(F.data.startswith("adm:u:bal:"))
async def on_balance_edit(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await answer_alert(cq, "⛔")
        return
    tg_id = int((cq.data or "").split(":")[3])
    await state.set_state(UserForm.balance)
    await state.update_data(target=tg_id)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data=f"adm:u:{tg_id}"))
    await render(
        cq,
        "💰 أرسل المبلغ المراد إضافته (أو بالسالب للخصم)، مثال: <code>5</code> أو <code>-2.5</code>",
        kb.as_markup(),
    )


@router_panel.message(UserForm.balance)
async def on_balance_input(message: Message, u: dict, settings: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    tg_id = data.get("target")
    await state.clear()
    if not tg_id:
        await message.answer("⚠️")
        return

    raw_text = (message.text or "").strip()
    negative = raw_text.startswith("-")
    amount = parse_amount(raw_text[1:].strip() if negative else raw_text,
                          min_cents=1, max_cents=MAX_AMOUNT_CENTS)
    if amount is None:
        await message.answer("⚠️ رقم غير صالح (أرقام فقط، بحد أقصى منزلتين عشريتين).")
        return
    delta = -amount if negative else amount

    row = await db.fetchone("SELECT id FROM users WHERE tg_id=?", (tg_id,))
    if not row:
        await message.answer("⚠️ المستخدم غير موجود.")
        return

    ok, new_balance = await change_balance(
        row["id"], delta, "adjust", "admin", u["id"], f"تعديل إداري بواسطة {u['tg_id']}"
    )
    if not ok:
        await message.answer("⚠️ العملية ستجعل الرصيد سالباً — مرفوضة.")
        return

    await db.audit(u["tg_id"], "adjust_balance", f"{tg_id} {delta}")
    cur = settings.get("currency") or "USDT"
    await message.answer(
        f"✅ تم التعديل.\nالرصيد الجديد: <b>{fmt_amount(new_balance, cur)}</b>"
    )
    try:
        await message.bot.send_message(
            tg_id,
            f"💰 تم تعديل رصيدك من الإدارة: <b>{'+' if delta > 0 else '−'}{fmt_amount(abs(delta), cur)}</b>\n"
            f"رصيدك الحالي: <b>{fmt_amount(new_balance, cur)}</b>",
        )
    except Exception:
        pass


@router_panel.callback_query(F.data.startswith("adm:u:"))
async def on_user_card(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "users"):
        await answer_alert(cq, "⛔")
        return
    try:
        tg_id = int((cq.data or "").split(":")[2])
    except (ValueError, IndexError):
        await cq.answer("⚠️")
        return
    await ack(cq)
    await _refresh_user(cq, tg_id)


async def _refresh_user(cq: CallbackQuery, tg_id: int) -> None:
    row = await db.fetchone("SELECT * FROM users WHERE tg_id=?", (tg_id,))
    if not row:
        await render(cq, "⚠️ المستخدم غير موجود.",
                     InlineKeyboardBuilder().row(
                         InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:users:0")
                     ).as_markup())
        return
    balance = await get_balance(row["id"])
    orders = int(await db.scalar("SELECT COUNT(*) FROM orders WHERE user_id=?", (row["id"],)))
    text = (
        f"👤 <b>بطاقة المستخدم</b>\n\n"
        f"🆔 <code>{row['tg_id']}</code>\n"
        f"👤 @{esc(row.get('username') or '—')}\n"
        f"📝 الاسم: {esc(row.get('first_name') or '—')}\n"
        f"🌐 اللغة: {row.get('lang')}\n"
        f"✅ موثّق: {'نعم' if row.get('is_verified') else 'لا'}\n"
        f"🚫 محظور: {'نعم' if row.get('is_banned') else 'لا'}\n"
        f"💰 الرصيد: <b>{fmt_amount(balance)}</b>\n"
        f"🧾 الطلبات: <b>{orders}</b>\n"
        f"🕒 التسجيل: {row.get('created_at') or '—'}"
    )
    kb = InlineKeyboardBuilder()
    if row.get("is_banned"):
        kb.row(InlineKeyboardButton(text="✅ فك الحظر", callback_data=f"adm:u:unban:{row['tg_id']}"))
    else:
        kb.row(InlineKeyboardButton(text="🚫 حظر", callback_data=f"adm:u:ban:{row['tg_id']}"))
    kb.row(
        InlineKeyboardButton(text="➕ تعديل الرصيد", callback_data=f"adm:u:bal:{row['tg_id']}"),
        InlineKeyboardButton(text="🔄 تحديث", callback_data=f"adm:u:{row['tg_id']}"),
    )
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:users:0"))
    await render(cq, text, kb.as_markup())


# ============================ المديرون ============================
@router_panel.callback_query(F.data == "adm:admins")
async def on_admins(cq: CallbackQuery, u: dict) -> None:
    if not await db.is_owner(u["tg_id"]):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    admins = await db.list_admins()
    lines = []
    kb = InlineKeyboardBuilder()
    for a in admins:
        role = "👑 مالك" if a.get("role") == "owner" else "🛡 مدير"
        lines.append(f"{role} — <code>{a['tg_id']}</code>")
        if a.get("role") != "owner":
            kb.row(InlineKeyboardButton(text=f"⚙️ صلاحيات {a['tg_id']}", callback_data=f"adm:adm:perm:{a['tg_id']}"),
                   )
            kb.row(InlineKeyboardButton(text=f"🗑 حذف {a['tg_id']}", callback_data=f"adm:adm:del:{a['tg_id']}"))
    kb.row(InlineKeyboardButton(text="➕ إضافة مدير", callback_data="adm:adm:add"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))

    text = "🛡 <b>المديرون</b>\n\n" + ("\n".join(lines) if lines else "لا يوجد مدراء.")
    await render(cq, text, kb.as_markup())


@router_panel.callback_query(F.data == "adm:adm:add")
async def on_admin_add(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await db.is_owner(u["tg_id"]):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(AdminForm.tg_id)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:admins"))
    await render(cq, "🛡 أرسل آي دي المستخدم الذي تريد إضافته كمدير:", kb.as_markup())


@router_panel.message(AdminForm.tg_id)
async def on_admin_add_input(message: Message, u: dict, state: FSMContext) -> None:
    if not await db.is_owner(u["tg_id"]):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    await state.clear()
    raw = (message.text or "").strip().lstrip("@")
    if not raw.isdigit():
        await message.answer("⚠️ أرسل آي دي رقمي.")
        return
    tg_id = int(raw)
    await db.add_admin(tg_id, [], u["tg_id"])
    await db.audit(u["tg_id"], "add_admin", str(tg_id))
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⚙️ تعديل الصلاحيات", callback_data=f"adm:adm:perm:{tg_id}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:admins"))
    await message.answer("✅ تمت الإضافة. حدّد الآن الصلاحيات:", reply_markup=kb.as_markup())


@router_panel.callback_query(F.data.startswith("adm:adm:perm:"))
async def on_admin_perms(cq: CallbackQuery, u: dict) -> None:
    if not await db.is_owner(u["tg_id"]):
        await answer_alert(cq, "⛔")
        return
    tg_id = int((cq.data or "").split(":")[3])
    row = await db.get_admin(tg_id)
    if not row:
        await cq.answer("⚠️ غير موجود")
        return
    if row.get("role") == "owner":
        await cq.answer("👑 المالك يملك كل الصلاحيات", show_alert=True)
        return
    current = row.get("perms") or []

    kb = InlineKeyboardBuilder()
    for key, label in PERMS.items():
        mark = "✅" if key in current else "⬜"
        kb.row(InlineKeyboardButton(text=f"{mark} {label}", callback_data=f"adm:adm:pt:{tg_id}:{key}"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:admins"))
    await ack(cq)
    text = f"⚙️ <b>صلاحيات المدير</b> <code>{tg_id}</code>\nاضغط على الصلاحية لتفعيلها/تعطيلها."
    await render(cq, text, kb.as_markup())


@router_panel.callback_query(F.data.startswith("adm:adm:pt:"))
async def on_admin_perm_toggle(cq: CallbackQuery, u: dict) -> None:
    if not await db.is_owner(u["tg_id"]):
        await answer_alert(cq, "⛔")
        return
    try:
        _, _, _, tg_id_s, key = (cq.data or "").split(":")
        tg_id = int(tg_id_s)
    except (ValueError, IndexError):
        await cq.answer("⚠️")
        return
    row = await db.get_admin(tg_id)
    if not row or row.get("role") == "owner":
        await cq.answer("⚠️")
        return
    perms = set(row.get("perms") or [])
    if key in perms:
        perms.discard(key)
    else:
        perms.add(key)
    await db.set_admin_perms(tg_id, sorted(perms))
    await db.audit(u["tg_id"], "admin_perms", f"{tg_id} {sorted(perms)}")
    await cq.answer("✅")
    await on_admin_perms(cq, u)


@router_panel.callback_query(F.data.startswith("adm:adm:del:"))
async def on_admin_del(cq: CallbackQuery, u: dict) -> None:
    if not await db.is_owner(u["tg_id"]):
        await answer_alert(cq, "⛔")
        return
    tg_id = int((cq.data or "").split(":")[3])
    await db.remove_admin(tg_id)
    await db.audit(u["tg_id"], "del_admin", str(tg_id))
    await cq.answer("🗑 تم الحذف")
    await on_admins(cq, u)


# ============================ الإذاعة ============================
@router_panel.callback_query(F.data == "adm:bc")
async def on_broadcast(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "broadcast"):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(BroadcastForm.content)
    await ack(cq)
    total = int(await db.scalar("SELECT COUNT(*) FROM users WHERE is_banned=0"))
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm"))
    await render(cq, f"📢 أرسل الآن الرسالة التي تريد بثها لـ <b>{total}</b> مستخدم.\n"
                     "(نص، صورة، فيديو، أو ملف — سيتم نسخها كما هي)", kb.as_markup())


@router_panel.message(BroadcastForm.content)
async def on_broadcast_content(message: Message, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "broadcast"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    await state.clear()
    total = int(await db.scalar("SELECT COUNT(*) FROM users WHERE is_banned=0"))
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text=f"✅ إرسال للكل ({total})", callback_data="adm:bc:go"),
        InlineKeyboardButton(text="❌ إلغاء", callback_data="adm"),
    )
    # نحفظ الرسالة كمرجع
    await db.execute(
        "INSERT INTO admin_log(admin_id, action, details, created_at) VALUES(?,?,?,?)",
        (u["tg_id"], "broadcast_prepare", f"{message.chat.id}:{message.message_id}", now_str()),
    )
    await message.answer(
        f"📢 سيتم إرسال الرسالة لـ <b>{total}</b> مستخدم.\nتأكيد؟",
        reply_markup=kb.as_markup(),
    )
    # نخزن المرجع في الذاكرة عبر state جديد بسيط
    BROADCAST_CACHE[u["tg_id"]] = (message.chat.id, message.message_id)


@router_panel.callback_query(F.data == "adm:bc:go")
async def on_broadcast_go(cq: CallbackQuery, u: dict, bot: Bot) -> None:
    if not await has_perm(u["tg_id"], "broadcast"):
        await answer_alert(cq, "⛔")
        return

    ref = BROADCAST_CACHE.pop(u["tg_id"], None)
    if not ref:
        await cq.answer("⚠️ لا توجد رسالة، أعد الإرسال.", show_alert=True)
        return

    await cq.answer("بدأ الإرسال…")
    await render(cq, "📢 جارٍ الإرسال…", None)

    import asyncio

    users = await db.fetch("SELECT tg_id FROM users WHERE is_banned=0")
    ok = fail = 0
    for row in users:
        try:
            await bot.copy_message(row["tg_id"], ref[0], ref[1])
            ok += 1
        except Exception:
            fail += 1
        await asyncio.sleep(BROADCAST_DELAY)

    await db.audit(u["tg_id"], "broadcast", f"ok={ok} fail={fail}")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await cq.message.answer(f"✅ تم الإرسال.\nنجح: <b>{ok}</b> • فشل: <b>{fail}</b>",
                            reply_markup=kb.as_markup())


# ============================ القنوات ============================
@router_panel.callback_query(F.data == "adm:chs")
async def on_channels(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "channels"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    rows = await db.fetch("SELECT * FROM force_channels ORDER BY sort, id")
    kb = InlineKeyboardBuilder()
    lines = []
    for ch in rows:
        state_mark = "✅" if ch["is_active"] else "⏸"
        lines.append(f"{state_mark} {esc(ch.get('title') or ch['chat_id'])} — <code>{ch['chat_id']}</code>")
        kb.row(
            InlineKeyboardButton(text=f"{'⏸' if ch['is_active'] else '▶️'} {str(ch['chat_id'])[:18]}",
                                 callback_data=f"adm:ch:tog:{ch['id']}"),
            InlineKeyboardButton(text="🗑", callback_data=f"adm:ch:del:{ch['id']}"),
        )
    kb.row(InlineKeyboardButton(text="➕ إضافة قناة", callback_data="adm:ch:new"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))

    text = ("📡 <b>قنوات الاشتراك الإجباري</b>\n\n"
            + ("\n".join(lines) if lines else "لا توجد قنوات.")
            + "\n\n⚠️ يجب أن يكون البوت مشرفاً في القناة ليعمل الفحص.")
    await render(cq, text, kb.as_markup())


@router_panel.callback_query(F.data == "adm:ch:new")
async def on_channel_new(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "channels"):
        await answer_alert(cq, "⛔")
        return
    await state.set_state(ChannelForm.chat)
    await ack(cq)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:chs"))
    await render(cq, "📡 أرسل معرف القناة:\n<code>@username</code> أو <code>-100xxxxxxxxxx</code>",
                 kb.as_markup())


@router_panel.message(ChannelForm.chat)
async def on_channel_input(message: Message, u: dict, bot: Bot, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "channels"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    await state.clear()
    raw = (message.text or "").strip()
    if not raw:
        await message.answer("⚠️")
        return

    title = raw
    link = ""
    try:
        chat = await bot.get_chat(raw)
        title = chat.title or raw
        if chat.invite_link:
            link = chat.invite_link
        elif chat.username:
            link = f"https://t.me/{chat.username}"
    except Exception:
        if raw.startswith("@"):
            link = f"https://t.me/{raw[1:]}"

    await db.execute(
        "INSERT INTO force_channels(chat_id, title, invite_link, sort, is_active) VALUES(?,?,?,?,1)",
        (raw, title, link, 100),
    )
    await db.audit(u["tg_id"], "add_channel", raw)
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:chs"))
    await message.answer(f"✅ تمت إضافة القناة: <b>{esc(title)}</b>\n{link}", reply_markup=kb.as_markup())


@router_panel.callback_query(F.data.startswith("adm:ch:tog:"))
async def on_channel_toggle(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "channels"):
        await answer_alert(cq, "⛔")
        return
    cid = int((cq.data or "").split(":")[3])
    await db.execute("UPDATE force_channels SET is_active = 1 - is_active WHERE id=?", (cid,))
    await cq.answer("✅")
    await on_channels(cq, u)


@router_panel.callback_query(F.data.startswith("adm:ch:del:"))
async def on_channel_del(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "channels"):
        await answer_alert(cq, "⛔")
        return
    cid = int((cq.data or "").split(":")[3])
    await db.execute("DELETE FROM force_channels WHERE id=?", (cid,))
    await cq.answer("🗑")
    await on_channels(cq, u)


# ============================ الإعدادات ============================
SETTINGS_MAP = {
    "store_name": ("🏪 اسم المتجر", "text"),
    "currency": ("💱 رمز العملة", "text"),
    "support_username": ("🆘 حساب الدعم (بدون @)", "text"),
    "updates_channel": ("📣 قناة التحديثات", "text"),
    "min_recharge": ("🔻 الحد الأدنى للشحن (مثال 1.00)", "amount"),
}


@router_panel.callback_query(F.data == "adm:set")
async def on_settings(cq: CallbackQuery, u: dict, settings: dict) -> None:
    if not await has_perm(u["tg_id"], "settings"):
        await answer_alert(cq, "⛔")
        return
    await ack(cq)
    kb = InlineKeyboardBuilder()
    for key, (label, kind) in SETTINGS_MAP.items():
        raw = settings.get(key) or "—"
        if kind == "amount" and str(raw).isdigit():
            shown = fmt_amount(int(raw))
        else:
            shown = str(raw)
        kb.row(InlineKeyboardButton(text=f"{label}: {shown[:20]}",
                                    callback_data=f"adm:set:{key}"))
    kb.row(InlineKeyboardButton(
        text=("✅ " if settings.get("captcha_enabled") == "1" else "⬜ ") + "CAPTCHA",
        callback_data="adm:tog:captcha_enabled"))
    kb.row(InlineKeyboardButton(
        text=("✅ " if settings.get("force_sub_enabled") == "1" else "⬜ ") + "الاشتراك الإجباري",
        callback_data="adm:tog:force_sub_enabled"))
    kb.row(InlineKeyboardButton(
        text=("✅ " if settings.get("public_stats") == "1" else "⬜ ") + "إحصائيات عامة للمستخدمين",
        callback_data="adm:tog:public_stats"))
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, "🧰 <b>الإعدادات</b>\nاضغط على أي إعداد لتعديله.", kb.as_markup())


@router_panel.callback_query(F.data.startswith("adm:tog:"))
async def on_setting_toggle(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "settings"):
        await answer_alert(cq, "⛔")
        return
    key = (cq.data or "").split(":")[2]
    if key not in ("captcha_enabled", "force_sub_enabled", "public_stats"):
        await cq.answer("⚠️")
        return
    current = await db.get_setting(key, "1")
    await db.set_setting(key, "0" if current == "1" else "1")
    await db.audit(u["tg_id"], "setting_toggle", key)
    await cq.answer("✅")
    settings = await db.settings()
    await on_settings(cq, u, settings)


@router_panel.callback_query(F.data.startswith("adm:set:"))
async def on_setting_edit(cq: CallbackQuery, u: dict, state: FSMContext) -> None:
    if not await has_perm(u["tg_id"], "settings"):
        await answer_alert(cq, "⛔")
        return
    key = (cq.data or "").split(":", 2)[2]
    if key not in SETTINGS_MAP and key not in ("maintenance_text_ar", "maintenance_text_en"):
        await cq.answer("⚠️")
        return
    await state.set_state(SettingForm.value)
    await state.update_data(key=key)
    await ack(cq)
    current = await db.get_setting(key, "")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="❌ إلغاء", callback_data="adm:set" if key in SETTINGS_MAP else "adm:maint"))
    await render(cq, f"✏️ أرسل القيمة الجديدة:\n\nالقيمة الحالية:\n<code>{esc(current)[:500]}</code>",
                 kb.as_markup())


@router_panel.message(SettingForm.value)
async def on_setting_value(message: Message, u: dict, state: FSMContext, bot: Bot) -> None:
    if not await has_perm(u["tg_id"], "settings"):
        await message.answer("⛔ ليس لديك صلاحية.")
        return
    data = await state.get_data()
    key = data.get("key")
    await state.clear()
    if not key:
        await message.answer("⚠️")
        return
    value = (message.text or "").strip()
    if key == "min_recharge":
        cents = parse_amount(value, min_cents=1, max_cents=MAX_AMOUNT_CENTS)
        if cents is None:
            await message.answer("⚠️ قيمة غير صالحة للحد الأدنى.")
            return
        value = str(cents)
    if key in ("store_name", "currency") and not value:
        await message.answer("⚠️ لا يمكن ترك هذا الحقل فارغاً.")
        return
    await db.set_setting(key, value)
    await db.audit(u["tg_id"], "setting_change", f"{key}={value[:100]}")
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm:set" if key in SETTINGS_MAP else "adm:maint"))
    await message.answer("✅ تم الحفظ.", reply_markup=kb.as_markup())


# ============================ سجل التدقيق ============================
@router_panel.callback_query(F.data.startswith("adm:audit:"))
async def on_audit(cq: CallbackQuery, u: dict) -> None:
    if not await has_perm(u["tg_id"], "audit"):
        await answer_alert(cq, "⛔")
        return
    try:
        page = int((cq.data or "adm:audit:0").split(":")[2])
    except (ValueError, IndexError):
        page = 0
    await ack(cq)
    total = int(await db.scalar("SELECT COUNT(*) FROM admin_log"))
    rows = await db.fetch("SELECT * FROM admin_log ORDER BY id DESC LIMIT ? OFFSET ?",
                          (PAGE__panel, page * PAGE__panel))
    lines = [
        f"• <code>{r['created_at'][:16]}</code> | <code>{r['admin_id']}</code> | <b>{esc(r['action'])}</b>"
        + (f"\n   <i>{esc(str(r['details'])[:80])}</i>" if r.get("details") else "")
        for r in rows
    ]
    kb = InlineKeyboardBuilder()
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"adm:audit:{page - 1}"))
    if (page + 1) * PAGE__panel < total:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"adm:audit:{page + 1}"))
    if nav:
        kb.row(*nav)
    kb.row(InlineKeyboardButton(text="⬅️ رجوع", callback_data="adm"))
    await render(cq, "🗒 <b>سجل التدقيق</b>\n\n" + ("\n".join(lines) if lines else "فارغ"),
                 kb.as_markup())


# ======================================================================
#  الوحدة: main.py
# ======================================================================
"""
UNIQUE MARKET — بوت متجر تيليجرام متكامل
نقطة التشغيل: python main.py

أول تشغيل: إن لم يكن التوكن مضبوطاً سيسألك عنه وعن آي دي المالك،
ويحفظهما في bot_config.json حتى لا يُطلبا كل مرة.
"""

import asyncio
import json
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage


logging.basicConfig(
    level=getattr(logging, str(LOG_LEVEL).upper(), logging.INFO),
    format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
)
log = logging.getLogger("unique-market")


def create_dispatcher() -> Dispatcher:
    dp = Dispatcher(storage=MemoryStorage())

    access = AccessMiddleware()
    dp.message.outer_middleware(access)
    dp.callback_query.outer_middleware(access)

    # ترتيب التسجيل مهم: البوابة أولاً، ثم لوحة الإدارة، ثم واجهة المستخدم، ثم الرد الافتراضي
    dp.include_routers(
        router_gate,
        router_panel,
        router_catalog,
        router_finance,
        router_content,
        router_tgcheck,
        router_menu,
        router_shop,
        router_wallet,
        router_numbers,
        router_misc,
        fallback_router,
    )
    return dp


async def ensure_owner() -> None:
    if not config.OWNER_ID:
        log.warning("OWNER_ID غير محدد — لن يتم إنشاء حساب المالك تلقائياً.")
        return
    row = await db.get_admin(config.OWNER_ID)
    if not row:
        await db.add_admin(config.OWNER_ID, ALL_PERMS, config.OWNER_ID, role="owner")
        log.info("تم إنشاء حساب المالك: %s", config.OWNER_ID)
    elif row.get("role") != "owner":
        await db.execute("UPDATE admins SET role='owner', perms=? WHERE tg_id=?",
                         (json.dumps(ALL_PERMS), config.OWNER_ID))
        log.info("تم ترقية الحساب %s إلى مالك.", config.OWNER_ID)


# ---------------------------------------------------------------------------
#  بيانات الدخول: لا نطبع رسالة خطأ ونخرج — نسأل مرة واحدة ونحفظ
# ---------------------------------------------------------------------------
def _interactive() -> bool:
    try:
        return sys.stdin is not None and sys.stdin.isatty()
    except Exception:
        return False


def ask_credentials() -> bool:
    """يطلب التوكن وآي دي المالك إن لم يكونا مضبوطين، ويحفظهما."""
    print("=" * 58)
    print("  UNIQUE MARKET — الإعداد الأول")
    print("=" * 58)
    print("لم أجد توكن البوت محفوظاً بعد. سنضبطه مرة واحدة فقط.")
    print("احصل على التوكن من @BotFather، وآي ديك من @userinfobot.\n")

    token = config.BOT_TOKEN
    for attempt in range(3):
        if not token_is_valid(token):
            try:
                token = input("1) الصق توكن البوت هنا: ").strip()
            except (EOFError, KeyboardInterrupt):
                return False
        if token_is_valid(token):
            break
        token = ""
        print("⚠️ التوكن غير صالح. الشكل الصحيح مثل: 123456789:AAH...")
    if not token_is_valid(token):
        print("\n❌ لم يتم إدخال توكن صالح.")
        print("   ضع التوكن في ملف .env بجانب main.py بهذا الشكل:")
        print("   BOT_TOKEN=123456789:AA...")
        return False

    owner = config.OWNER_ID
    for attempt in range(3):
        if not owner:
            try:
                raw = input("2) أرسل آي دي حسابك (رقم فقط): ").strip()
            except (EOFError, KeyboardInterrupt):
                return False
            if raw.isdigit():
                owner = int(raw)
        if owner:
            break
        print("⚠️ يجب أن يكون آي دي رقماً فقط.")

    if not owner:
        print("\n❌ لم يتم إدخال آي دي صالح. يمكنك رؤيته بأمر /id داخل البوت أو من @userinfobot.")
        return False

    config.BOT_TOKEN = token
    config.OWNER_ID = owner
    if config.save_credentials(token, owner):
        print(f"\n✅ تم الحفظ في {config.CREDENTIALS_FILE.name} — لن يُطلب منك مرة أخرى.\n")
    else:
        print("\n✅ سيُستخدم التوكن لهذه الجلسة (تعذّر حفظ الملف).\n")
    return True


async def create_bot() -> Bot:
    return Bot(token=config.BOT_TOKEN,
               default=DefaultBotProperties(parse_mode=ParseMode.HTML))


async def main() -> None:
    if not token_is_valid(config.BOT_TOKEN) or not config.OWNER_ID:
        if not _interactive():
            print("⚠️ الإعداد ناقص: ضع BOT_TOKEN و OWNER_ID في ملف .env بجانب main.py.")
            print("   (ملف .env.example موجود كمثال — انسخه واعدّل القيم.)")
            return
        # قد يكون التوكن محفوظاً والآي دي فقط ناقصاً (أو العكس)
        if not ask_credentials():
            return

    db.backup("startup")  # نسخة احتياطية قبل أي تشغيل يغيّر البيانات

    bot = await create_bot()
    await ensure_owner()

    dp = create_dispatcher()
    try:
        me = await bot.get_me()
        log.info("تم التشغيل: @%s (%s)", me.username, me.id)
    except Exception as exc:  # noqa: BLE001
        msg = str(exc)
        print(f"⚠️ تعذّر الاتصال بتيليجرام: {type(exc).__name__}")
        if "401" in msg or "Unauthorized" in msg:
            print("   التوكن غير صحيح أو تم إلغاؤه من BotFather.")
            if _interactive():
                config.save_credentials("", config.OWNER_ID)
                try:
                    config.CREDENTIALS_FILE.write_text(
                        json.dumps({"BOT_TOKEN": "", "OWNER_ID": config.OWNER_ID}),
                        encoding="utf-8")
                except Exception:
                    pass
                print("   أعد تشغيل البرنامج لإدخال توكن جديد.")
        await bot.session.close()
        return

    await bot.delete_webhook(drop_pending_updates=True)
    print("✅ UNIQUE MARKET يعمل الآن… اضغط Ctrl+C للإيقاف")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


async def diagnostics() -> None:
    """فحص سريع بدون تشغيل البوت: python main.py --check"""

    print("— فحص الإعدادات —")
    print("التوكن:", "موجود وصالح" if token_is_valid(config.BOT_TOKEN) else "غير مضبوط")
    print("المالك:", config.OWNER_ID or "غير مضبوط")
    print("القاعدة:", config.DB_PATH)
    print("التشفير:", crypto_info())
    users = await db.scalar("SELECT COUNT(*) FROM users")
    orders = await db.scalar("SELECT COUNT(*) FROM orders")
    print(f"المستخدمون: {users} | الطلبات: {orders}")


if __name__ == "__main__":
    try:
        if "--check" in sys.argv:
            asyncio.run(diagnostics())
        else:
            asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("\n👋 تم الإيقاف.")
    except Exception as exc:  # noqa: BLE001
        print(f"❌ خطأ: {type(exc).__name__}: {exc}")
        sys.exit(1)
