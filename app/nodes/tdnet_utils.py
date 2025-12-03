# app/nodes/tdnet_utils.py
import httpx
import xml.etree.ElementTree as ET
from typing import List

TDNET_RSS = "https://www.release.tdnet.info/inbs/rss/tdnetx.xml"


def fetch_tdnet_rss() -> str:
    """TDnetのRSSフィードを取得"""
    resp = httpx.get(TDNET_RSS, timeout=30.0)
    resp.raise_for_status()
    return resp.text


def parse_tdnet_rss_for_company(rss_xml: str, keyword: str) -> List[str]:
    """
    RSS XML を解析し、
    ・タイトル or 企業名に keyword が含まれる
    ・PDFリンクがある
    ものの URL を抽出する
    """
    root = ET.fromstring(rss_xml)
    items = root.findall(".//item")

    pdf_urls = []

    for item in items:
        title = item.find("title").text if item.find("title") is not None else ""
        link = item.find("link").text if item.find("link") is not None else ""

        if keyword in title:
            if link.lower().endswith(".pdf"):
                pdf_urls.append(link)

    return pdf_urls
