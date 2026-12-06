"""مولّد تلقائياً — مكتبة pure_pcapy3 لـ APL.

مكتبة pure_pcapy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pure_pcapy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PURE_PCAPY3_FUNCS = {
    "بور_بكابي_افتح_ليف": "pure_pcapy.open_live",
    "بور_بكابي_افتح_وفلين": "pure_pcapy.open_offline",
    "بور_بكابي_بف": "pure_pcapy.Bpf",
    "بور_بكابي_بف_صفّي": "pure_pcapy.Bpf.filter",
    "بور_بكابي_بكاب_خطأ": "pure_pcapy.PcapError",
    "بور_بكابي_بكثدر": "pure_pcapy.Pkthdr",
    "بور_بكابي_بكثدر_جيتس": "pure_pcapy.Pkthdr.getts",
    "بور_بكابي_بكثدر_جيتكابلين": "pure_pcapy.Pkthdr.getcaplen",
    "بور_بكابي_بكثدر_جيتلين": "pure_pcapy.Pkthdr.getlen",
    "بور_بكابي_دومبير": "pure_pcapy.Dumper",
    "بور_بكابي_دومبير_فرّغ": "pure_pcapy.Dumper.dump",
    "بور_بكابي_ريدير": "pure_pcapy.Reader",
    "بور_بكابي_ريدير_التالي": "pure_pcapy.Reader.next",
    "بور_بكابي_ريدير_جيتماسك": "pure_pcapy.Reader.getmask",
    "بور_بكابي_ريدير_جيتنونبلوك": "pure_pcapy.Reader.getnonblock",
    "بور_بكابي_ريدير_جيتنيت": "pure_pcapy.Reader.getnet",
    "بور_بكابي_ريدير_داتالينك": "pure_pcapy.Reader.datalink",
    "بور_بكابي_ريدير_ديسباتش": "pure_pcapy.Reader.dispatch",
    "بور_بكابي_ريدير_سيتنونبلوك": "pure_pcapy.Reader.setnonblock",
    "بور_بكابي_ريدير_فرّغ_افتح": "pure_pcapy.Reader.dump_open",
    "بور_بكابي_ريدير_لوب": "pure_pcapy.Reader.loop",
    "بور_بكابي_فيكسوب_سوابيد_شورت": "pure_pcapy.fixup_swapped_short",
    "بور_بكابي_فيكسوب_سوابيد_لونج": "pure_pcapy.fixup_swapped_long",
    "بور_بكابي_فيكسوب_يدينتيكال_شورت": "pure_pcapy.fixup_identical_short",
    "بور_بكابي_فيكسوب_يدينتيكال_لونج": "pure_pcapy.fixup_identical_long",
    "بور_بكابي_فيندالديفس": "pure_pcapy.findalldevs",
    "بور_بكابي_كومبيل": "pure_pcapy.compile",
    "بور_بكابي_لوكوبديف": "pure_pcapy.lookupdev",
}

PURE_PCAPY3_CONSTS = {
    "بور_بكابي_DLT_ATM_رفك1483": "pure_pcapy.DLT_ATM_RFC1483",
    "بور_بكابي_DLT_C_HDLC": "pure_pcapy.DLT_C_HDLC",
    "بور_بكابي_DLT_FDDI": "pure_pcapy.DLT_FDDI",
    "بور_بكابي_DLT_LINUX_SLL": "pure_pcapy.DLT_LINUX_SLL",
    "بور_بكابي_DLT_LOOP": "pure_pcapy.DLT_LOOP",
    "بور_بكابي_DLT_LTALK": "pure_pcapy.DLT_LTALK",
    "بور_بكابي_DLT_NULL": "pure_pcapy.DLT_NULL",
    "بور_بكابي_DLT_PPP": "pure_pcapy.DLT_PPP",
    "بور_بكابي_DLT_PPP_ETHER": "pure_pcapy.DLT_PPP_ETHER",
    "بور_بكابي_DLT_PPP_سيريال": "pure_pcapy.DLT_PPP_SERIAL",
    "بور_بكابي_DLT_RAW": "pure_pcapy.DLT_RAW",
    "بور_بكابي_DLT_SLIP": "pure_pcapy.DLT_SLIP",
    "بور_بكابي_DLT_اركنيت": "pure_pcapy.DLT_ARCNET",
    "بور_بكابي_DLT_ي802": "pure_pcapy.DLT_IEEE802",
    "بور_بكابي_DLT_ي802_11": "pure_pcapy.DLT_IEEE802_11",
    "بور_بكابي_DLT_ين10مب": "pure_pcapy.DLT_EN10MB",
}

IMPORT_MODULES = ['pure_pcapy']
IMPORT_CHECK = r"(?<![\w.])(?:pure_pcapy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PURE_PCAPY3_HELP = [
    "# pure_pcapy3 - مكتبة pure_pcapy للغة APL",
]

_PURE_PCAPY3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pure_pcapy3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PURE_PCAPY3_CONSTS:
        return PURE_PCAPY3_CONSTS[word]
    if word in PURE_PCAPY3_FUNCS:
        return PURE_PCAPY3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PURE_PCAPY3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PURE_PCAPY3_TOKEN.sub(_pure_pcapy3_replace, text)
