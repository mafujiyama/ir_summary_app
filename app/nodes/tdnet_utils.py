# app/nodes/tdnet_utils.py

import xml.etree.ElementTree as ET
from typing import List

import httpx

# 旧: https://www.release.tdnet.info/inbs/rss/tdnetx.xml（404）
TDNET_RSS_URL = "https://webapi.yanoshin.jp/webapi/tdnet/list/recent.rss"


def fetch_tdnet_rss() -> str:
    """
    TDnet（やのしん WebAPI）の recent RSS を取得して文字列で返す。
    """
    with httpx.Client(timeout=10.0) as client:
        resp = client.get(TDNET_RSS_URL)
        resp.raise_for_status()
        return resp.text


def parse_tdnet_rss_for_company(rss_xml: str, keyword: str) -> List[str]:
    """
    RSS XML を解析し、
    ・<title> に keyword（会社名など）が含まれる
    ・<link> に URL がある
    ものの URL を抽出する
    """
    try:
        root = ET.fromstring(rss_xml)
    except ET.ParseError:
        return []

    channel = root.find("channel")
    if channel is None:
        return []

    pdf_urls: List[str] = []

    for item in channel.findall("item"):
        title_el = item.find("title")
        link_el = item.find("link")

        title = title_el.text if (title_el is not None and title_el.text) else ""
        link = link_el.text.strip() if (link_el is not None and link_el.text) else ""

        # もし rd.php?付きのURLなら、?以降をそのまま本体URLとして使う
        if link.startswith("https://webapi.yanoshin.jp/rd.php?"):
            link = link.split("?", 1)[1]

        # キーワード（会社名など）がタイトルに含まれているか
        if keyword and (keyword in title):
            # PDFリンクに限りたい場合はこの条件を維持
            if link.lower().endswith(".pdf"):
                pdf_urls.append(link)
            # 必要なら「PDF以外も拾う」場合は else 側で append してもOK
            # else:
            #     pdf_urls.append(link)

    return pdf_urls
