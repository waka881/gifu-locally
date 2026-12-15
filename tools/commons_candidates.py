"""Commonsで記事ごとの写真候補を探し、ライセンス情報つきで出力する（Actionsで実行）。"""
import json, re, urllib.parse, urllib.request
Q = {
    "nakao-kamakura-festival": "かまくら 中尾 OR Nakao Okuhida OR 新穂高温泉 冬 OR kamakura Gifu",
    "hirayu-otaki-ice-festival": "Hirayu Otaki OR 平湯大滝 OR Hirayu falls OR 平湯温泉",
    "mino-matsuri": "美濃まつり OR Mino Matsuri OR 花みこし 美濃 OR Mino udatsu",
    "ena-gorge-cruise": "Enakyo OR 恵那峡 OR Ena Gorge OR 恵那峡遊覧船",
    "sekigahara-battlefield": "Sekigahara battlefield OR 関ケ原古戦場 OR 関ヶ原 決戦地 OR Sekigahara Battlefield Memorial Museum",
    "gifu-ukai": "長良川鵜飼 OR Ukai Nagara River OR cormorant fishing Gifu",
    "shirakawa-go-in-autumn": "Shirakawa-go autumn OR 白川郷 紅葉 OR Ogimachi autumn",
    "okuhida-in-winter": "Okuhida snow OR 新穂高 雪 OR 福地温泉 OR 平湯 雪",
    "shirakawa-go-in-may": "Shirakawa-go summer",
    "shirakawa-go-in-april": "Shirakawa-go spring",
    "shirakawa-go-in-march": "Shirakawa-go March",
    "shirakawa-go-in-december": "白川郷 雪",
    "shirakawa-go-in-january": "Shirakawa-go snow night",
    "takayama-in-december": "Nakabashi Takayama snow",
    "takayama-in-february": "平湯大滝",
    "takayama-weather-by-month": "高山市 雪",
    "snow-day-trip-from-nagoya": "牧歌の里",
    "magome-tsumago-tour-from-nagoya": "Magome-juku",
    "furukawa-festival": "Furukawa Matsuri",
    "takayama-in-spring": "Takayama Spring Festival",
    "tateyama-kurobe-alpine-route-from-takayama": "Tateyama Kurobe Alpine Route",
    "gifu-cherry-blossom-spots": "荘川桜",
    "usuzumi-cherry-blossom": "Usuzumi-zakura",
    "shirakawa-go-practical-tips": "Shirakawa-go Ogimachi",
    "iwamura-castle-town": "岩村町本通り",
    "ogaki-castle": "Ogaki Castle",
    "yoro-park-site-of-reversible-destiny": "Site of Reversible Destiny Yoro",
    "kakamigahara-air-space-museum": "Kakamigahara Aerospace Science Museum",
    "gero-onsen-winter-fireworks": "Gero Onsen",
    "hida-folk-village-winter-illumination": "Hida Folk Village",
    "gifu-castle": "金華山ロープウェー",
    "kusakabe-folk-museum": "Kusakabe House Takayama",
    "gero-onsen-gassho-village": "下呂温泉合掌村",
    "nagoya-or-gifu-city-base": "Gifu city view from Mount Kinka",
    "takayama-festival-floats-exhibition-hall": "Takayama Yatai Kaikan float",
    "where-to-stay-for-shirakawa-go": "Shirakawa-go Ogimachi gassho house",
    "takayama-day-trip-from-kanazawa": "Takayama Gifu old town",
    "one-day-in-takayama": "Miyagawa morning market Takayama",
    "is-takayama-worth-visiting": "Takayama Sanmachi Suji",
    "shirakawa-go-tour-from-takayama": "Shirakawa-go Shiroyama observatory",
    "takayama-to-gujo-hachiman": "Gujo Hachiman Yoshida River",
    "gifu-to-takayama": "JR Gifu Station",
    "takayama-to-gero-onsen": "Limited Express Hida HC85",
    "osaka-kyoto-to-gero-onsen": "Gero Station Gifu",
    "narita-haneda-to-takayama": "Narita Express Narita Airport station",
    "kansai-airport-to-takayama": "Haruka Kansai Airport Station",
    "tokyo-to-shirakawa-go": "Hokuriku Shinkansen Toyama",
    "osaka-kyoto-to-shirakawa-go": "Shirakawa-go gassho house",
    "takayama-or-kanazawa": "Higashi Chaya Kanazawa",
    "toyama-to-takayama": "Toyama Station",
    "where-to-stay-okuhida": "Hirayu Onsen",
    "takayama-jinya": "Takayama Jinya",
    "gujo-hachiman-food-samples": "Gujo Hachiman food sample",
    "gokayama-vs-shirakawa-go": "Ainokura Gokayama",
    "takayama-new-year": "Takayama snow Sanmachi",
    "takayama-sake-breweries": "Takayama sake brewery sugidama",
    "skiing-near-nagoya": "Dynaland ski Gifu",
    "matsumoto-to-takayama": "Matsumoto Castle",
    "osaka-kyoto-to-takayama": "Takayama Station Gifu",
    "tokyo-to-takayama": "HC85 Hida limited express",
    "monets-pond-from-nagoya": "Monet's Pond",
    "shirakawa-go-overnight-stay": "Shirakawa-go gassho minshuku",
    "hida-folk-village": "Hida Folk Village Takayama",
    "takayama-festival": "Takayama Festival yatai",
    "takayama-morning-market": "Miyagawa morning market Takayama",
    "is-gero-onsen-worth-visiting": "Gero Onsen Gifu",
    "hida-furukawa-or-takayama": "Hida Furukawa Seto river",
    "takayama-to-kanazawa-bus": "Kanazawa Station Tsuzumi gate",
 "shirakawa-go-light-up": "Shirakawa-go light up",
 "where-to-stay-takayama": "Takayama Miyagawa",
 "japan-esim-gifu": "Takayama station Gifu",
 "shirakawa-go-from-nagoya": "Shirakawa-go gassho village",
 "takayama-from-nagoya": "Takayama Sanmachi old town",
 "hida-beef-takayama": "Hida beef",
 "gero-onsen-guide": "Gero Onsen Hida River",
 "gujo-hachiman-day-trip": "Gujo Hachiman",
 "gifu-city-one-day": "Gifu Castle Mount Kinka",
 "gifu-winter-guide": "Shirakawa-go snow",
 "nagoya-day-trips": "Gifu Castle",
 "seki-knife-guide": "Seki Gifu sword",
 "mino-washi-day-trip": "Mino Udatsu",
 "magome-tsumago-walk": "Tsumago-juku",
 "where-to-stay-gifu-city": "Nagara River Gifu",
 "gifu-morning-service": "Japanese coffee morning set",
 "is-shirakawa-go-worth-visiting": "Shirakawa-go Ogimachi",
 "best-time-to-visit-shirakawa-go": "Shirakawa-go autumn",
 "gero-vs-okuhida-onsen": "Okuhida onsen rotenburo",
 "shinhotaka-ropeway": "Shinhotaka Ropeway",
 "takayama-in-winter": "Takayama snow winter",
 "kamikochi-from-takayama": "Kamikochi Kappa bridge",
 "takayama-gero-okuhida-ryokan": "Okuhida onsen rotenburo",
}
OK = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain)", re.I)
UA = {"User-Agent": "gifu-locally-image-check/1.0 (https://gifugourmand.com/)"}
def api(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({**params, "format": "json"})
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()
import os
ONLY = set(filter(None, os.environ.get("ONLY", "").split(",")))
out = {}
for slug, q in Q.items():
    if ONLY and slug not in ONLY:
        continue
    d = api({"action": "query", "generator": "search", "gsrsearch": f"{q} filetype:bitmap", "gsrnamespace": 6, "gsrlimit": 20,
             "prop": "imageinfo", "iiprop": "extmetadata|size"})
    cands = []
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
        ii = (p.get("imageinfo") or [{}])[0]; m = ii.get("extmetadata", {})
        lic = clean(m.get("LicenseShortName", {}).get("value"))
        if not OK.match(lic) or ii.get("width", 0) < 1200 or ii.get("width", 0) < ii.get("height", 0):
            continue
        cands.append({"file": p["title"][5:], "license": lic, "artist": clean(m.get("Artist", {}).get("value"))[:80],
                      "desc": clean(m.get("ImageDescription", {}).get("value"))[:120], "w": ii["width"], "h": ii["height"]})
        if len(cands) == 5: break
    out[slug] = cands
print("CANDIDATES_JSON_START"); print(json.dumps(out, ensure_ascii=False, indent=1)); print("CANDIDATES_JSON_END")
