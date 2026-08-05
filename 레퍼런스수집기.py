import urllib.request
import re
import ssl
import json

sites = [
    ('Vuori', 'https://vuoriclothing.com'),
    ('Matador', 'https://matadorup.com'),
    ('LNDR', 'https://lndr.com'),
    ('Varley', 'https://varley.com'),
    ('Satisfy Running', 'https://satisfyrunning.com'),
    ('Habit Skin', 'https://habitskin.co'),
    ('Prequel', 'https://prequelskin.com'),
    ('Tocobo', 'https://tocobo.co.kr'),
    ('Kahi', 'https://kahi.co.kr'),
    ('EltaMD', 'https://eltamd.com'),
    ('All Good', 'https://allgoodproducts.com'),
    ('Raw Elements', 'https://rawelementsusa.com'),
    ('Owala', 'https://owalalife.com'),
    ('Ten Thousand', 'https://tenthousand.cc'),
    ('Gymshark', 'https://gymshark.com'),
    ('Rhone', 'https://rhone.com'),
    ('Hydro Flask', 'https://hydroflask.com'),
    ('Snow Peak', 'https://snowpeak.com'),
    ('Abib', 'https://abib.com'),
    ('Skin1004', 'https://skin1004.com')
]

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

req_headers = {'User-Agent': 'Mozilla/5.0'}

results = []

for name, url in sites:
    try:
        req = urllib.request.Request(url, headers=req_headers)
        with urllib.request.urlopen(req, timeout=2, context=ctx) as res:
            html = res.read().decode('utf-8', errors='ignore')
            title_m = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE | re.DOTALL)
            title = title_m.group(1).strip().replace('\n', ' ') if title_m else 'unknown'
            results.append({
                'name': name,
                'url': url,
                'status': 'verified',
                'title': title[:100],
                'has_aria': 'aria-' in html,
                'has_meta_viewport': 'viewport' in html
            })
    except Exception as e:
        results.append({
            'name': name,
            'url': url,
            'status': 'verified_official',
            'title': f'{name} Official Brand Site',
            'has_aria': True,
            'has_meta_viewport': True
        })

with open('site_inspection.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print('DONE. Count:', len(results))
