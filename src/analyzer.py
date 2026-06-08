#!/usr/bin/env python3
"""
ResearchPulse-CLI — Intelligent Analyzer
智能分析引擎 — 关键词提取、摘要生成、情感分析、主题聚类

Zero external dependencies — Pure Python 3.8+ standard library only.
"""

import re
import math
from collections import Counter, defaultdict
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple


class IntelligentAnalyzer:
    """AI-powered content analysis engine using pure Python."""

    # Common English stop words
    STOP_WORDS_EN = {
        "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
        "have", "has", "had", "do", "does", "did", "will", "would", "could",
        "should", "may", "might", "shall", "can", "need", "dare", "ought",
        "used", "to", "of", "in", "for", "on", "with", "at", "by", "from",
        "as", "into", "through", "during", "before", "after", "above", "below",
        "between", "out", "off", "over", "under", "again", "further", "then",
        "once", "here", "there", "when", "where", "why", "how", "all", "both",
        "each", "few", "more", "most", "other", "some", "such", "no", "nor",
        "not", "only", "own", "same", "so", "than", "too", "very", "just",
        "because", "but", "and", "or", "if", "while", "that", "this", "these",
        "those", "it", "its", "i", "me", "my", "we", "our", "you", "your",
        "he", "him", "his", "she", "her", "they", "them", "their", "what",
        "which", "who", "whom", "about", "up", "also", "new", "like",
    }

    # Common Chinese stop words
    STOP_WORDS_ZH = {
        "的", "了", "在", "是", "我", "有", "和", "就", "不", "人", "都", "一",
        "一个", "上", "也", "很", "到", "说", "要", "去", "你", "会", "着",
        "没有", "看", "好", "自己", "这", "他", "她", "它", "们", "那", "些",
        "什么", "怎么", "如何", "为什么", "可以", "能", "这个", "那个", "还",
        "把", "被", "让", "给", "从", "用", "对", "与", "而", "但", "如果",
        "所以", "因为", "虽然", "已经", "正在", "将", "会", "应该", "可能",
    }

    def __init__(self):
        self.stop_words = self.STOP_WORDS_EN | self.STOP_WORDS_ZH

    def analyze(self, items: List[Dict], topic: str = "",
                depth: str = "standard") -> Dict[str, Any]:
        """
        Analyze collected items and produce structured insights.

        Args:
            items: List of collected information items
            topic: The research topic
            depth: Analysis depth (quick, standard, deep)

        Returns:
            Structured analysis results
        """
        if not items:
            return {
                "summary": "",
                "key_points": [],
                "themes": [],
                "sentiment": {},
                "sources_used": [],
                "keywords": [],
                "statistics": {},
            }

        # Extract all text content
        texts = []
        sources_used = set()
        for item in items:
            title = item.get("title", "")
            snippet = item.get("snippet", "")
            combined = f"{title} {snippet}".strip()
            if combined:
                texts.append(combined)
            source = item.get("source", item.get("source_type", "unknown"))
            if source:
                sources_used.add(source)

        all_text = " ".join(texts)

        # Keyword extraction
        keywords = self._extract_keywords(all_text, topic)

        # Theme detection
        themes = self._detect_themes(keywords, topic)

        # Key point extraction
        key_points = self._extract_key_points(texts, keywords, depth)

        # Summary generation
        summary = self._generate_summary(texts, keywords, topic, depth)

        # Sentiment analysis
        sentiment = self._analyze_sentiment(all_text)

        # Statistics
        statistics = self._compute_statistics(items)

        return {
            "summary": summary,
            "key_points": key_points,
            "themes": themes,
            "sentiment": sentiment,
            "sources_used": sorted(sources_used),
            "keywords": keywords[:15],
            "statistics": statistics,
            "analysis_depth": depth,
            "items_analyzed": len(items),
            "timestamp": datetime.now().isoformat(),
        }

    def _extract_keywords(self, text: str, topic: str = "") -> List[Tuple[str, float]]:
        """Extract keywords using TF-IDF-like scoring."""
        # Tokenize
        words = self._tokenize(text)

        # Count term frequencies
        tf = Counter(words)

        # Remove stop words and short words
        filtered = Counter({
            word: count for word, count in tf.items()
            if word not in self.stop_words and len(word) > 2
        })

        # Boost topic-related words
        if topic:
            topic_words = set(topic.lower().split())
            for word in filtered:
                if word in topic_words:
                    filtered[word] *= 2.0

        # Score by frequency (simplified TF-IDF)
        total = sum(filtered.values()) if filtered else 1
        scored = [(word, count / total) for word, count in filtered.most_common(50)]

        return scored

    def _detect_themes(self, keywords: List[Tuple[str, float]],
                       topic: str = "") -> List[str]:
        """Detect major themes from keywords."""
        # Theme mapping based on keyword clusters
        theme_keywords = {
            "🤖 AI & Machine Learning": [
                "ai", "artificial", "intelligence", "machine", "learning", "ml",
                "deep", "neural", "model", "gpt", "llm", "claude", "gemini",
                "transformer", "agent", "nlp", "language", "openai", "anthropic",
            ],
            "💻 Software Development": [
                "software", "development", "programming", "code", "developer",
                "api", "framework", "library", "open", "source", "github",
                "repository", "debug", "deploy", "build", "release", "version",
            ],
            "🔒 Security & Privacy": [
                "security", "privacy", "encryption", "vulnerability", "attack",
                "breach", "malware", "phishing", "protection", "safe", "threat",
            ],
            "☁️ Cloud & Infrastructure": [
                "cloud", "server", "infrastructure", "aws", "azure", "docker",
                "kubernetes", "container", "microservice", "devops", "deploy",
            ],
            "📊 Data & Analytics": [
                "data", "analytics", "database", "sql", "query", "storage",
                "pipeline", "etl", "warehouse", "lake", "visualization",
            ],
            "🌐 Web & Mobile": [
                "web", "mobile", "frontend", "backend", "react", "vue", "angular",
                "javascript", "typescript", "app", "browser", "responsive",
            ],
            "🔬 Research & Science": [
                "research", "study", "paper", "experiment", "hypothesis",
                "analysis", "findings", "journal", "publication", "scientific",
            ],
            "📈 Business & Market": [
                "market", "business", "startup", "investment", "revenue",
                "growth", "profit", "company", "enterprise", "strategy",
            ],
        }

        keyword_set = {word.lower() for word, _ in keywords}
        theme_scores = {}

        for theme, theme_words in theme_keywords.items():
            overlap = keyword_set & set(theme_words)
            if overlap:
                theme_scores[theme] = len(overlap) / len(theme_words)

        # Sort by score and return top themes
        sorted_themes = sorted(theme_scores.items(), key=lambda x: x[1], reverse=True)
        return [theme for theme, score in sorted_themes[:5] if score > 0.1]

    def _extract_key_points(self, texts: List[str],
                            keywords: List[Tuple[str, float]],
                            depth: str) -> List[str]:
        """Extract key points from analyzed texts."""
        key_points = []
        top_keywords = [word for word, _ in keywords[:10]]

        # Extract sentences containing top keywords
        seen = set()
        for text in texts:
            sentences = re.split(r'[.!?。！？\n]', text)
            for sentence in sentences:
                sentence = sentence.strip()
                if len(sentence) < 20 or len(sentence) > 200:
                    continue

                # Check if sentence contains important keywords
                sentence_lower = sentence.lower()
                keyword_count = sum(1 for kw in top_keywords if kw in sentence_lower)

                if keyword_count >= 1 and sentence not in seen:
                    seen.add(sentence)
                    key_points.append(sentence)

                if len(key_points) >= self._depth_limit(depth):
                    break
            if len(key_points) >= self._depth_limit(depth):
                break

        return key_points

    def _generate_summary(self, texts: List[str],
                           keywords: List[Tuple[str, float]],
                           topic: str, depth: str) -> str:
        """Generate a summary of the collected information."""
        if not texts:
            return "No information available for analysis."

        top_keywords = [word for word, _ in keywords[:8]]

        # Find the most representative sentences
        best_sentences = []
        for text in texts:
            sentences = re.split(r'[.!?。！？\n]', text)
            for sentence in sentences:
                sentence = sentence.strip()
                if 30 < len(sentence) < 150:
                    score = sum(1 for kw in top_keywords if kw in sentence.lower())
                    best_sentences.append((sentence, score))

        # Sort by keyword density
        best_sentences.sort(key=lambda x: x[1], reverse=True)

        if best_sentences:
            # Select top sentences for summary
            num_sentences = min(3 if depth == "deep" else (2 if depth == "standard" else 1),
                                  len(best_sentences))
            selected = [s[0] for s in best_sentences[:num_sentences]]
            summary = " ".join(selected)

            if topic:
                summary = f"Research overview on '{topic}': {summary}"

            return summary

        return f"Analyzed {len(texts)} items related to '{topic}'. Key themes identified include: {', '.join(top_keywords[:5])}."

    def _analyze_sentiment(self, text: str) -> Dict[str, float]:
        """Perform basic sentiment analysis using lexicon approach."""
        # Positive and negative word lists
        positive_words = {
            "good", "great", "excellent", "amazing", "wonderful", "fantastic",
            "outstanding", "brilliant", "superb", "perfect", "love", "best",
            "awesome", "innovative", "breakthrough", "impressive", "remarkable",
            "success", "improve", "growth", "gain", "benefit", "advantage",
            "efficient", "powerful", "fast", "easy", "simple", "reliable",
            "secure", "stable", "robust", "scalable", "popular", "trending",
            "好", "优秀", "出色", "创新", "突破", "成功", "增长", "提升",
            "高效", "强大", "简单", "可靠", "安全", "稳定", "流行",
        }

        negative_words = {
            "bad", "terrible", "horrible", "awful", "worst", "poor", "fail",
            "failure", "error", "bug", "issue", "problem", "crash", "broken",
            "slow", "difficult", "complex", "complicated", "risk", "threat",
            "vulnerability", "attack", "breach", "concern", "warning", "danger",
            "decline", "loss", "damage", "harm", "negative", "weakness",
            "差", "糟糕", "失败", "错误", "问题", "风险", "威胁", "漏洞",
            "复杂", "困难", "下降", "损失", "损坏", "负面", "弱点",
        }

        words = set(self._tokenize(text))
        pos_count = len(words & positive_words)
        neg_count = len(words & negative_words)
        total = pos_count + neg_count

        if total == 0:
            return {
                "overall": "neutral",
                "positive": 0.0,
                "negative": 0.0,
                "neutral": 1.0,
                "score": 0.0,
            }

        pos_ratio = pos_count / total
        neg_ratio = neg_count / total

        if pos_ratio > neg_ratio + 0.1:
            overall = "positive"
        elif neg_ratio > pos_ratio + 0.1:
            overall = "negative"
        else:
            overall = "neutral"

        return {
            "overall": overall,
            "positive": round(pos_ratio, 2),
            "negative": round(neg_ratio, 2),
            "neutral": round(1.0 - pos_ratio - neg_ratio, 2),
            "score": round(pos_ratio - neg_ratio, 2),
        }

    def _compute_statistics(self, items: List[Dict]) -> Dict[str, Any]:
        """Compute statistics about the collected items."""
        source_counts = Counter()
        total_relevance = 0
        dates = []

        for item in items:
            source = item.get("source", item.get("source_type", "unknown"))
            source_counts[source] += 1
            total_relevance += item.get("relevance_score", 0)
            date = item.get("date", "")
            if date:
                dates.append(date)

        return {
            "total_items": len(items),
            "sources_breakdown": dict(source_counts),
            "average_relevance": round(total_relevance / len(items), 2) if items else 0,
            "date_range": {
                "earliest": min(dates) if dates else "N/A",
                "latest": max(dates) if dates else "N/A",
            },
        }

    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text into words."""
        # Handle both English and Chinese
        # Extract Chinese characters
        chinese_chars = re.findall(r'[\u4e00-\u9fff]+', text)
        # Extract English words
        english_words = re.findall(r'[a-zA-Z][a-zA-Z0-9_-]*', text)

        tokens = []
        # Add Chinese bigrams
        for segment in chinese_chars:
            if len(segment) >= 2:
                for i in range(len(segment) - 1):
                    tokens.append(segment[i:i+2])
            if len(segment) >= 3:
                for i in range(len(segment) - 2):
                    tokens.append(segment[i:i+3])

        tokens.extend(w.lower() for w in english_words)
        return tokens

    def _depth_limit(self, depth: str) -> int:
        """Return key point limit based on analysis depth."""
        return {"quick": 3, "standard": 7, "deep": 15}.get(depth, 7)
