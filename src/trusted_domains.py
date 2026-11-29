"""
Lop whitelist ten mien dang tin cay cho PhishGuard.

Muc dich: mo hinh chi nhin cau truc chuoi URL nen co the cham diem phishing cao
cho URL that cua cac trang lon (vi du youtube.com/watch?v=...&list=...).
Lop nay chay TRUOC ket qua cuoi cung de ha diem cac ten mien da biet.

Cac chot an toan de whitelist khong bi lam dung:
  1. Khop theo ranh gioi dau cham, khong khop theo chuoi con.
  2. Khong tin cac host cho phep nguoi dung dang noi dung (sites.google.com...).
  3. Khong ap dung neu URL nhung URL khac (redirect), co ky tu @, hoac dung IP.
"""
import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRUSTED_FILE = os.path.join(ROOT_DIR, "data", "trusted_domains.txt")

# Danh sach du phong neu khong doc duoc file
DEFAULT_TRUSTED = [
    "youtube.com", "youtu.be", "google.com", "github.com",
    "wikipedia.org", "microsoft.com", "apple.com", "facebook.com",
]

# Host cho phep nguoi dung tu dang noi dung -> ke tan cong co the lam dung,
# khong bao gio duoc coi la dang tin du ten mien me nam trong whitelist.
ABUSE_PRONE_HOSTS = {
    "sites.google.com", "docs.google.com", "drive.google.com",
    "script.google.com", "forms.gle", "storage.googleapis.com",
    "googleusercontent.com", "github.io", "githubusercontent.com",
    "blogspot.com", "firebaseapp.com", "web.app", "appspot.com",
    "pages.dev", "netlify.app", "vercel.app", "herokuapp.com",
}


def load_trusted_domains(path=TRUSTED_FILE):
    domains = set()
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.split("#", 1)[0].strip().lower().rstrip(".")
                if line:
                    domains.add(line)
    except OSError:
        pass
    return domains or set(DEFAULT_TRUSTED)


TRUSTED_DOMAINS = load_trusted_domains()


def _host_matches(host, domain):
    return host == domain or host.endswith("." + domain)


def check_trusted_domain(hostname, features):
    """
    Tra ve (is_trusted, matched_domain).
    hostname: hostname da lowercase; features: dict 19 dac trung cua URL.
    """
    host = (hostname or "").lower().rstrip(".")
    if not host:
        return False, None

    # Chot an toan 3: dau hieu redirect / danh tinh gia / IP thi khong tin
    if (
        features.get("host_is_ip")
        or features.get("has_at_symbol")
        or features.get("nested_url_count", 0) > 0
        or features.get("has_encoded_url")
        or features.get("has_punycode")
    ):
        return False, None

    # Chot an toan 2: host de bi lam dung
    if any(_host_matches(host, bad) for bad in ABUSE_PRONE_HOSTS):
        return False, None

    # Chot an toan 1: khop theo ranh gioi dau cham
    for domain in TRUSTED_DOMAINS:
        if _host_matches(host, domain):
            return True, domain

    return False, None
