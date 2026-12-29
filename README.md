Last updated: 2026-12-06

# مكتبة pure_pcapy3 للغة APL

مكتبة pure_pcapy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pure_pcapy`.

## التثبيت

```
عمار مكتبة تحميل pure_pcapy3
```

أو من داخل مشروعك:

```apl
استورد pure_pcapy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pure_pcapy`، فلازم تكون متسطبة:

```
pip install pure-pcapy3
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 28، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بور_بكابي_افتح_ليف` | `pure_pcapy.open_live` | دالة |
| `بور_بكابي_افتح_وفلين` | `pure_pcapy.open_offline` | دالة |
| `بور_بكابي_بف` | `pure_pcapy.Bpf` | دالة |
| `بور_بكابي_بف_صفّي` | `pure_pcapy.Bpf.filter` | دالة |
| `بور_بكابي_بكاب_خطأ` | `pure_pcapy.PcapError` | دالة |
| `بور_بكابي_بكثدر` | `pure_pcapy.Pkthdr` | دالة |
| `بور_بكابي_بكثدر_جيتس` | `pure_pcapy.Pkthdr.getts` | دالة |
| `بور_بكابي_بكثدر_جيتكابلين` | `pure_pcapy.Pkthdr.getcaplen` | دالة |
| `بور_بكابي_بكثدر_جيتلين` | `pure_pcapy.Pkthdr.getlen` | دالة |
| `بور_بكابي_دومبير` | `pure_pcapy.Dumper` | دالة |
| `بور_بكابي_دومبير_فرّغ` | `pure_pcapy.Dumper.dump` | دالة |
| `بور_بكابي_ريدير` | `pure_pcapy.Reader` | دالة |
| `بور_بكابي_ريدير_التالي` | `pure_pcapy.Reader.next` | دالة |
| `بور_بكابي_ريدير_جيتماسك` | `pure_pcapy.Reader.getmask` | دالة |
| `بور_بكابي_ريدير_جيتنونبلوك` | `pure_pcapy.Reader.getnonblock` | دالة |
| `بور_بكابي_ريدير_جيتنيت` | `pure_pcapy.Reader.getnet` | دالة |
| `بور_بكابي_ريدير_داتالينك` | `pure_pcapy.Reader.datalink` | دالة |
| `بور_بكابي_ريدير_ديسباتش` | `pure_pcapy.Reader.dispatch` | دالة |
| `بور_بكابي_ريدير_سيتنونبلوك` | `pure_pcapy.Reader.setnonblock` | دالة |
| `بور_بكابي_ريدير_فرّغ_افتح` | `pure_pcapy.Reader.dump_open` | دالة |
| `بور_بكابي_ريدير_لوب` | `pure_pcapy.Reader.loop` | دالة |
| `بور_بكابي_فيكسوب_سوابيد_شورت` | `pure_pcapy.fixup_swapped_short` | دالة |
| `بور_بكابي_فيكسوب_سوابيد_لونج` | `pure_pcapy.fixup_swapped_long` | دالة |
| `بور_بكابي_فيكسوب_يدينتيكال_شورت` | `pure_pcapy.fixup_identical_short` | دالة |
| `بور_بكابي_فيكسوب_يدينتيكال_لونج` | `pure_pcapy.fixup_identical_long` | دالة |
| `بور_بكابي_فيندالديفس` | `pure_pcapy.findalldevs` | دالة |
| `بور_بكابي_كومبيل` | `pure_pcapy.compile` | دالة |
| `بور_بكابي_لوكوبديف` | `pure_pcapy.lookupdev` | دالة |
| `بور_بكابي_DLT_ATM_رفك1483` | `pure_pcapy.DLT_ATM_RFC1483` | ثابت |
| `بور_بكابي_DLT_C_HDLC` | `pure_pcapy.DLT_C_HDLC` | ثابت |
| `بور_بكابي_DLT_FDDI` | `pure_pcapy.DLT_FDDI` | ثابت |
| `بور_بكابي_DLT_LINUX_SLL` | `pure_pcapy.DLT_LINUX_SLL` | ثابت |
| `بور_بكابي_DLT_LOOP` | `pure_pcapy.DLT_LOOP` | ثابت |
| `بور_بكابي_DLT_LTALK` | `pure_pcapy.DLT_LTALK` | ثابت |
| `بور_بكابي_DLT_NULL` | `pure_pcapy.DLT_NULL` | ثابت |
| `بور_بكابي_DLT_PPP` | `pure_pcapy.DLT_PPP` | ثابت |
| `بور_بكابي_DLT_PPP_ETHER` | `pure_pcapy.DLT_PPP_ETHER` | ثابت |
| `بور_بكابي_DLT_PPP_سيريال` | `pure_pcapy.DLT_PPP_SERIAL` | ثابت |
| `بور_بكابي_DLT_RAW` | `pure_pcapy.DLT_RAW` | ثابت |
| `بور_بكابي_DLT_SLIP` | `pure_pcapy.DLT_SLIP` | ثابت |
| `بور_بكابي_DLT_اركنيت` | `pure_pcapy.DLT_ARCNET` | ثابت |
| `بور_بكابي_DLT_ي802` | `pure_pcapy.DLT_IEEE802` | ثابت |
| `بور_بكابي_DLT_ي802_11` | `pure_pcapy.DLT_IEEE802_11` | ثابت |
| `بور_بكابي_DLT_ين10مب` | `pure_pcapy.DLT_EN10MB` | ثابت |
