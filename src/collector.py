#!/usr/bin/env python3
"""
ResearchPulse-CLI — Multi-Source Information Collector
多源信息采集器 — 从Web、GitHub Trending、RSS等来源聚合信息

Zero external dependencies — Pure Python 3.8+ standard library only.
"""

import json
import time
import urllib.request
import urllib.parse
import urllib.error
import re
import html
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any


class BaseCollector:
    """Base class for all collectors."""

    name: str = "base"
    base_url: str = ""

    def __init__(self, timeout: int = 15):
        self.timeout = timeout
        self.headers = {
            "User-Agent": "ResearchPulse-CLI/1.0 (Information Aggregation Engine)",
            "Accept": "application/json, text/html, */*",
            "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
        }

    def _fetch(self, url: str, params: Optional[Dict] = None) -> Optional[str]:
        """Fetch URL content with error handling."""
        try:
            if params:
                url = f"{url}?{urllib.parse.urlencode(params)}"

            req = urllib.request.Request(url, headers=self.headers)
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                charset = resp.headers.get_content_charset() or "utf-8"
                return resp.read().decode(charset, errors="replace")
        except urllib.error.URLError as e:
            return None
        except urllib.error.HTTPError as e:
            return None
        except Exception:
            return None

    def _fetch_json(self, url: str, params: Optional[Dict] = None) -> Optional[Dict]:
        """Fetch and parse JSON response."""
        content = self._fetch(url, params)
        if content:
            try:
                return json.loads(content)
            except (json.JSONDecodeError, TypeError):
                return None
        return None

    def _strip_html(self, text: str) -> str:
        """Remove HTML tags and decode entities."""
        text = re.sub(r"<[^>]+>", "", text)
        text = html.unescape(text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def _calculate_relevance(self, text: str, query: str) -> float:
        """Calculate simple relevance score based on keyword matching."""
        if not text or not query:
            return 0.0

        query_lower = query.lower()
        text_lower = text.lower()

        # Exact phrase match
        if query_lower in text_lower:
            return 0.9

        # Word-level matching
        query_words = set(query_lower.split())
        text_words = set(text_lower.split())
        overlap = query_words & text_words

        if not overlap:
            return 0.0

        return min(len(overlap) / len(query_words), 1.0) * 0.8

    def search(self, query: str, limit: int = 10) -> List[Dict]:
        """Search for information. Override in subclasses."""
        raise NotImplementedError

    def get_trending(self, limit: int = 10) -> List[Dict]:
        """Get trending items. Override in subclasses."""
        raise NotImplementedError


class WebCollector(BaseCollector):
    """Web search collector using DuckDuckGo Lite (no API key needed)."""

    name = "web"
    base_url = "https://lite.duckduckgo.com/lite"

    def search(self, query: str, limit: int = 10) -> List[Dict]:
        """Search using DuckDuckGo Lite."""
        results = []

        # Try DuckDuckGo Lite HTML version
        content = self._fetch("https://lite.duckduckgo.com/lite/", params={"q": query})
        if content:
            results = self._parse_ddg_lite(content, query, limit)

        # Fallback: try HTML version
        if not results:
            content = self._fetch("https://html.duckduckgo.com/html/", params={"q": query})
            if content:
                results = self._parse_ddg_html(content, query, limit)

        return results[:limit]

    def _parse_ddg_lite(self, html_content: str, query: str, limit: int) -> List[Dict]:
        """Parse DuckDuckGo Lite HTML response."""
        results = []

        # Extract result links and titles
        link_pattern = re.compile(
            r'<a[^>]+rel="nofollow"[^>]+href="([^"]+)"[^>]*>(.*?)</a>',
            re.DOTALL
        )
        snippet_pattern = re.compile(
            r'<td[^>]+class="result-snippet"[^>]*>(.*?)</td>',
            re.DOTALL
        )

        links = link_pattern.findall(html_content)
        snippets = snippet_pattern.findall(html_content)

        for i, (url, title_raw) in enumerate(links):
            if i >= limit:
                break

            title = self._strip_html(title_raw)
            url = html.unescape(url)

            # Skip non-result links
            if not url.startswith("http") or "duckduckgo" in url.lower():
                continue

            snippet = ""
            if i < len(snippets):
                snippet = self._strip_html(snippets[i])

            relevance = self._calculate_relevance(f"{title} {snippet}", query)

            results.append({
                "title": title,
                "url": url,
                "snippet": snippet,
                "source": "web",
                "relevance_score": relevance,
                "date": datetime.now().strftime("%Y-%m-%d"),
            })

        return results

    def _parse_ddg_html(self, html_content: str, query: str, limit: int) -> List[Dict]:
        """Parse DuckDuckGo HTML response."""
        results = []

        # Extract result blocks
        result_pattern = re.compile(
            r'<div[^>]+class="result[^"]*"[^>]*>(.*?)</div>\s*</div>',
            re.DOTALL
        )

        for match in result_pattern.finditer(html_content):
            if len(results) >= limit:
                break

            block = match.group(1)

            # Extract title and URL
            title_match = re.search(r'<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>', block, re.DOTALL)
            snippet_match = re.search(r'<a[^>]+class="result__snippet"[^>]*>(.*?)</a>', block, re.DOTALL)

            if title_match:
                url = html.unescape(title_match.group(1))
                title = self._strip_html(title_match.group(2))
                snippet = self._strip_html(snippet_match.group(1)) if snippet_match else ""

                if url.startswith("http") and "duckduckgo" not in url.lower():
                    relevance = self._calculate_relevance(f"{title} {snippet}", query)
                    results.append({
                        "title": title,
                        "url": url,
                        "snippet": snippet,
                        "source": "web",
                        "relevance_score": relevance,
                        "date": datetime.now().strftime("%Y-%m-%d"),
                    })

        return results

    def get_trending(self, limit: int = 10) -> List[Dict]:
        """Get trending topics from web sources."""
        results = []
        content = self._fetch("https://trends.google.com/trending?geo=US")
        if content:
            # Parse Google Trends (simplified)
            topic_pattern = re.compile(r'<div[^>]+class="feed-item-title"[^>]*>(.*?)</div>', re.DOTALL)
            for match in topic_pattern.finditer(content):
                if len(results) >= limit:
                    break
                title = self._strip_html(match.group(1))
                if title:
                    results.append({
                        "title": title,
                        "source": "web",
                        "stats": "",
                        "url": "",
                    })

        return results


class GitHubCollector(BaseCollector):
    """GitHub Trending and search collector."""

    name = "github"
    base_url = "https://api.github.com"

    def __init__(self, timeout: int = 15):
        super().__init__(timeout)
        self.headers["Accept"] = "application/vnd.github.v3+json"

    def search(self, query: str, limit: int = 10) -> List[Dict]:
        """Search GitHub repositories."""
        results = []
        data = self._fetch_json(
            "https://api.github.com/search/repositories",
            params={"q": query, "sort": "stars", "order": "desc", "per_page": min(limit, 30)}
        )

        if data and "items" in data:
            for item in data["items"][:limit]:
                relevance = self._calculate_relevance(
                    f"{item.get('name', '')} {item.get('description', '')}",
                    query
                )
                results.append({
                    "title": item.get("full_name", ""),
                    "url": item.get("html_url", ""),
                    "snippet": item.get("description", "") or "",
                    "source": "github",
                    "relevance_score": relevance,
                    "date": item.get("updated_at", "")[:10] if item.get("updated_at") else "",
                    "extra": {
                        "stars": item.get("stargazers_count", 0),
                        "forks": item.get("forks_count", 0),
                        "language": item.get("language", ""),
                    },
                })

        return results

    def get_trending(self, limit: int = 10) -> List[Dict]:
        """Get trending repositories from GitHub."""
        results = []

        # Fetch GitHub trending page
        content = self._fetch("https://github.com/trending")
        if content:
            results = self._parse_trending_page(content, limit)

        return results

    def _parse_trending_page(self, html_content: str, limit: int) -> List[Dict]:
        """Parse GitHub trending page."""
        results = []

        # Extract repository entries
        repo_pattern = re.compile(
            r'<article[^>]+class="Box-row"[^>]*>(.*?)</article>',
            re.DOTALL
        )

        for match in repo_pattern.finditer(html_content):
            if len(results) >= limit:
                break

            block = match.group(1)

            # Extract repo name
            name_match = re.search(r'<h2[^>]*>.*?<a[^>]+href="(/[^"]+)"[^>]*>(.*?)</a>', block, re.DOTALL)
            # Extract description
            desc_match = re.search(r'<p[^>]+class="col-9[^"]*"[^>]*>(.*?)</p>', block, re.DOTALL)
            # Extract stars
            stars_match = re.search(r'<a[^>]+href="[^"]+/stargazers"[^>]*>\s*([\d,]+)\s*</a>', block)
            # Extract language
            lang_match = re.search(r'<span[^>]+itemprop="programmingLanguage"[^>]*>(.*?)</span>', block)

            if name_match:
                repo_path = name_match.group(1).strip("/")
                title = self._strip_html(name_match.group(2))
                desc = self._strip_html(desc_match.group(1)) if desc_match else ""
                stars = stars_match.group(1).replace(",", "") if stars_match else "0"
                lang = self._strip_html(lang_match.group(1)) if lang_match else ""

                results.append({
                    "title": f"{repo_path} — {title}",
                    "url": f"https://github.com/{repo_path}",
                    "snippet": desc,
                    "source": "github",
                    "stats": f"⭐ {stars}" + (f" | {lang}" if lang else ""),
                })

        return results


class RSSCollector(BaseCollector):
    """RSS/Atom feed collector."""

    name = "rss"
    base_url = ""

    # Built-in popular tech RSS feeds
    DEFAULT_FEEDS = [
        "https://hnrss.org/frontpage",
        "https://hnrss.org/newest",
        "https://feeds.bbci.co.uk/news/technology/rss.xml",
        "https://www.reddit.com/r/technology/.rss",
        "https://www.reddit.com/r/programming/.rss",
    ]

    def search(self, query: str, limit: int = 10) -> List[Dict]:
        """Search through RSS feeds for matching items."""
        results = []

        for feed_url in self.DEFAULT_FEEDS[:3]:  # Use top 3 feeds for speed
            items = self._parse_feed(feed_url, query, limit)
            results.extend(items)

        # Sort by relevance
        results.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)
        return results[:limit]

    def _parse_feed(self, feed_url: str, query: str, limit: int) -> List[Dict]:
        """Parse RSS/Atom feed."""
        results = []
        content = self._fetch(feed_url)

        if not content:
            return results

        # Parse RSS 2.0
        items = re.findall(r"<item>(.*?)</item>", content, re.DOTALL)

        for item in items[:limit]:
            title_match = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", item, re.DOTALL)
            link_match = re.search(r"<link>(.*?)</link>", item, re.DOTALL)
            desc_match = re.search(r"<description>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</description>", item, re.DOTALL)
            date_match = re.search(r"<pubDate>(.*?)</pubDate>", item, re.DOTALL)

            if title_match:
                title = self._strip_html(title_match.group(1))
                link = self._strip_html(link_match.group(1)) if link_match else ""
                desc = self._strip_html(desc_match.group(1)) if desc_match else ""
                date_str = self._strip_html(date_match.group(1)) if date_match else ""

                relevance = self._calculate_relevance(f"{title} {desc}", query)

                if relevance > 0.1:  # Only include somewhat relevant results
                    results.append({
                        "title": title,
                        "url": link,
                        "snippet": desc[:200],
                        "source": "rss",
                        "relevance_score": relevance,
                        "date": date_str[:10] if date_str else "",
                    })

        return results

    def get_trending(self, limit: int = 10) -> List[Dict]:
        """Get trending from RSS feeds (latest items)."""
        results = []

        for feed_url in self.DEFAULT_FEEDS[:2]:
            content = self._fetch(feed_url)
            if not content:
                continue

            items = re.findall(r"<item>(.*?)</item>", content, re.DOTALL)
            for item in items[:limit]:
                title_match = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", item, re.DOTALL)
                if title_match:
                    title = self._strip_html(title_match.group(1))
                    results.append({
                        "title": title,
                        "source": "rss",
                        "stats": "",
                        "url": "",
                    })

        return results[:limit]


class HackerNewsCollector(BaseCollector):
    """Hacker News collector via public API."""

    name = "hn"
    base_url = "https://hacker-news.firebaseio.com/v0"

    def search(self, query: str, limit: int = 10) -> List[Dict]:
        """Search Hacker News (fetch top stories and filter)."""
        results = []

        # Get top story IDs
        data = self._fetch_json("https://hacker-news.firebaseio.com/v0/topstories.json")
        if not data:
            return results

        # Check each story for relevance
        for story_id in data[:50]:  # Check top 50
            if len(results) >= limit:
                break

            story = self._fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json")
            if not story:
                continue

            title = story.get("title", "")
            relevance = self._calculate_relevance(title, query)

            if relevance > 0.2:
                results.append({
                    "title": title,
                    "url": story.get("url", f"https://news.ycombinator.com/item?id={story_id}"),
                    "snippet": "",
                    "source": "hn",
                    "relevance_score": relevance,
                    "date": datetime.fromtimestamp(story.get("time", 0)).strftime("%Y-%m-%d"),
                    "extra": {
                        "score": story.get("score", 0),
                        "comments": story.get("descendants", 0),
                        "author": story.get("by", ""),
                    },
                })

        results.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)
        return results[:limit]

    def get_trending(self, limit: int = 10) -> List[Dict]:
        """Get trending stories from Hacker News."""
        results = []

        data = self._fetch_json("https://hacker-news.firebaseio.com/v0/topstories.json")
        if not data:
            return results

        for story_id in data[:limit]:
            story = self._fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json")
            if story:
                results.append({
                    "title": story.get("title", ""),
                    "url": story.get("url", f"https://news.ycombinator.com/item?id={story_id}"),
                    "source": "hn",
                    "stats": f"▲ {story.get('score', 0)} | 💬 {story.get('descendants', 0)}",
                })

        return results


class MultiSourceCollector:
    """Orchestrates multiple collectors for unified search."""

    COLLECTORS = {
        "web": WebCollector,
        "github": GitHubCollector,
        "rss": RSSCollector,
        "hn": HackerNewsCollector,
    }

    def __init__(self, timeout: int = 15):
        self.timeout = timeout
        self._collectors = {}

    def _get_collector(self, name: str) -> BaseCollector:
        if name not in self._collectors:
            cls = self.COLLECTORS.get(name)
            if cls:
                self._collectors[name] = cls(timeout=self.timeout)
        return self._collectors.get(name)

    def search(self, query: str, sources: Optional[List[str]] = None,
               limit: int = 10) -> Dict[str, List[Dict]]:
        """Search across multiple sources concurrently."""
        if sources is None:
            sources = list(self.COLLECTORS.keys())

        results = {}
        for source in sources:
            collector = self._get_collector(source)
            if collector:
                try:
                    items = collector.search(query, limit=limit)
                    results[source] = items
                except Exception:
                    results[source] = []

        return results

    def get_trending(self, category: str = "all", limit: int = 10) -> Dict[str, List[Dict]]:
        """Get trending from all sources."""
        results = {}

        # GitHub always included
        gh_collector = self._get_collector("github")
        if gh_collector:
            try:
                results["github"] = gh_collector.get_trending(limit=limit)
            except Exception:
                results["github"] = []

        # Hacker News
        hn_collector = self._get_collector("hn")
        if hn_collector:
            try:
                results["hackernews"] = hn_collector.get_trending(limit=limit)
            except Exception:
                results["hackernews"] = []

        # RSS
        rss_collector = self._get_collector("rss")
        if rss_collector:
            try:
                results["rss"] = rss_collector.get_trending(limit=limit)
            except Exception:
                results["rss"] = []

        return results
