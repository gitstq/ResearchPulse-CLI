#!/usr/bin/env python3
"""
ResearchPulse-CLI — Unit Tests
单元测试 — 验证核心功能正常运行

Zero external dependencies — Pure Python 3.8+ standard library only.
"""

import sys
import os
import unittest
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.analyzer import IntelligentAnalyzer
from src.reporter import ReportGenerator
from src.config import ConfigManager
from src.utils import Color, format_duration, truncate, progress_bar


class TestIntelligentAnalyzer(unittest.TestCase):
    """Test cases for IntelligentAnalyzer."""

    def setUp(self):
        self.analyzer = IntelligentAnalyzer()

    def test_keyword_extraction(self):
        """Test keyword extraction from text."""
        text = "Python is a great programming language for machine learning and AI development"
        keywords = self.analyzer._extract_keywords(text)

        self.assertIsInstance(keywords, list)
        self.assertTrue(len(keywords) > 0)

        # Top keyword should be relevant
        top_word = keywords[0][0]
        self.assertIn(top_word.lower(), ["python", "programming", "machine", "learning", "development"])

    def test_keyword_extraction_with_topic_boost(self):
        """Test that topic words get boosted."""
        text = "Python is used for web development and data science"
        keywords = self.analyzer._extract_keywords(text, topic="Python")

        python_score = 0
        for word, score in keywords:
            if word == "python":
                python_score = score
                break

        self.assertGreater(python_score, 0)

    def test_theme_detection(self):
        """Test theme detection."""
        keywords = [
            ("ai", 0.15), ("machine", 0.12), ("learning", 0.10),
            ("python", 0.08), ("development", 0.07),
        ]
        themes = self.analyzer._detect_themes(keywords)

        self.assertIsInstance(themes, list)
        # Should detect AI theme
        theme_str = " ".join(themes).lower()
        self.assertTrue("ai" in theme_str or "machine" in theme_str)

    def test_sentiment_analysis_positive(self):
        """Test positive sentiment detection."""
        text = "This is a great and excellent product with amazing features"
        sentiment = self.analyzer._analyze_sentiment(text)

        self.assertEqual(sentiment["overall"], "positive")
        self.assertGreater(sentiment["score"], 0)

    def test_sentiment_analysis_negative(self):
        """Test negative sentiment detection."""
        text = "This is terrible and awful with many problems and failures"
        sentiment = self.analyzer._analyze_sentiment(text)

        self.assertEqual(sentiment["overall"], "negative")
        self.assertLess(sentiment["score"], 0)

    def test_sentiment_analysis_neutral(self):
        """Test neutral sentiment detection."""
        text = "The report contains information about the project"
        sentiment = self.analyzer._analyze_sentiment(text)

        self.assertEqual(sentiment["overall"], "neutral")

    def test_full_analysis(self):
        """Test full analysis pipeline."""
        items = [
            {
                "title": "Python Machine Learning Tutorial",
                "snippet": "Learn how to build machine learning models with Python",
                "source": "web",
                "relevance_score": 0.8,
                "date": "2025-06-08",
            },
            {
                "title": "AI Development Tools Review",
                "snippet": "A comprehensive review of AI development tools and frameworks",
                "source": "github",
                "relevance_score": 0.7,
                "date": "2025-06-07",
            },
        ]

        analysis = self.analyzer.analyze(items, topic="AI Development", depth="standard")

        self.assertIn("summary", analysis)
        self.assertIn("key_points", analysis)
        self.assertIn("themes", analysis)
        self.assertIn("sentiment", analysis)
        self.assertIn("keywords", analysis)
        self.assertIn("statistics", analysis)
        self.assertEqual(analysis["items_analyzed"], 2)

    def test_empty_analysis(self):
        """Test analysis with empty items."""
        analysis = self.analyzer.analyze([], topic="test")

        self.assertEqual(analysis["summary"], "")
        self.assertEqual(analysis["key_points"], [])
        self.assertEqual(analysis.get("items_analyzed", 0), 0)

    def test_tokenization(self):
        """Test text tokenization."""
        text = "Python programming 机器学习 AI"
        tokens = self.analyzer._tokenize(text)

        self.assertIsInstance(tokens, list)
        self.assertTrue(len(tokens) > 0)
        # Should contain English words
        self.assertTrue(any("python" in t for t in tokens))
        # Should contain Chinese bigrams
        self.assertTrue(any(len(t) >= 2 for t in tokens))

    def test_depth_limit(self):
        """Test analysis depth limits."""
        self.assertEqual(self.analyzer._depth_limit("quick"), 3)
        self.assertEqual(self.analyzer._depth_limit("standard"), 7)
        self.assertEqual(self.analyzer._depth_limit("deep"), 15)


class TestReportGenerator(unittest.TestCase):
    """Test cases for ReportGenerator."""

    def setUp(self):
        self.generator = ReportGenerator()

    def test_report_generation(self):
        """Test report generation."""
        analysis = {
            "summary": "Test summary about AI development.",
            "key_points": ["Point 1: AI is growing", "Point 2: Python is popular"],
            "themes": ["🤖 AI & Machine Learning", "💻 Software Development"],
            "sentiment": {
                "overall": "positive",
                "positive": 0.6,
                "negative": 0.2,
                "neutral": 0.2,
                "score": 0.4,
            },
            "keywords": [("ai", 0.15), ("python", 0.12), ("development", 0.10)],
            "sources_used": ["web", "github"],
            "statistics": {
                "total_items": 10,
                "sources_breakdown": {"web": 6, "github": 4},
                "average_relevance": 0.75,
                "date_range": {"earliest": "2025-06-01", "latest": "2025-06-08"},
            },
            "analysis_depth": "standard",
            "items_analyzed": 10,
            "timestamp": datetime.now().isoformat(),
        }

        output_path = "/tmp/test_report.md"
        path = self.generator.generate(analysis, topic="AI Development", output_path=output_path)

        self.assertEqual(path, output_path)
        self.assertTrue(os.path.exists(output_path))

        # Verify content
        with open(output_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn("AI Development", content)
        self.assertIn("Key Findings", content)
        self.assertIn("Sentiment", content)
        self.assertIn("Keyword", content)

        # Cleanup
        os.remove(output_path)

    def test_empty_analysis_report(self):
        """Test report with empty analysis."""
        analysis = {
            "summary": "",
            "key_points": [],
            "themes": [],
            "sentiment": {},
            "keywords": [],
            "sources_used": [],
            "statistics": {},
        }

        output_path = "/tmp/test_empty_report.md"
        path = self.generator.generate(analysis, topic="Empty Topic", output_path=output_path)

        self.assertTrue(os.path.exists(output_path))
        os.remove(output_path)


class TestConfigManager(unittest.TestCase):
    """Test cases for ConfigManager."""

    def setUp(self):
        self.config_dir = "/tmp/test_researchpulse_config"
        self.config = ConfigManager(config_dir=self.config_dir)

    def tearDown(self):
        """Cleanup test config files."""
        import shutil
        if os.path.exists(self.config_dir):
            shutil.rmtree(self.config_dir)

    def test_default_config(self):
        """Test default configuration values."""
        self.assertEqual(self.config.get("default_limit"), 10)
        self.assertEqual(self.config.get("default_depth"), "standard")
        self.assertEqual(self.config.get("history_enabled"), True)

    def test_set_and_get(self):
        """Test setting and getting config values."""
        self.config.set("test_key", "test_value")
        self.assertEqual(self.config.get("test_key"), "test_value")

    def test_list_settings(self):
        """Test listing all settings."""
        settings = self.config.list_settings()
        self.assertIsInstance(settings, dict)
        self.assertIn("default_limit", settings)
        self.assertIn("default_sources", settings)

    def test_history_management(self):
        """Test history add and retrieve."""
        self.config.add_history("search", "test query", 5)
        history = self.config.get_history()

        self.assertTrue(len(history) > 0)
        self.assertEqual(history[0]["type"], "search")
        self.assertEqual(history[0]["query"], "test query")

    def test_history_clear(self):
        """Test clearing history."""
        self.config.add_history("search", "test", 1)
        self.config.clear_history()
        history = self.config.get_history()
        self.assertEqual(len(history), 0)


class TestUtils(unittest.TestCase):
    """Test cases for utility functions."""

    def test_format_duration(self):
        """Test duration formatting."""
        self.assertEqual(format_duration(0.5), "500ms")
        self.assertEqual(format_duration(5.5), "5.5s")
        self.assertEqual(format_duration(125), "2m 5s")

    def test_truncate(self):
        """Test text truncation."""
        self.assertEqual(truncate("hello", 10), "hello")
        self.assertEqual(truncate("hello world", 8), "hello...")
        self.assertEqual(truncate("hi", 5, ".."), "hi")

    def test_progress_bar(self):
        """Test progress bar generation."""
        bar = progress_bar(5, 10, width=10)
        self.assertIn("50%", bar)

    def test_color_class(self):
        """Test Color class."""
        self.assertIsInstance(Color.RED, str)
        self.assertIsInstance(Color.BOLD, str)
        self.assertIsInstance(Color.RESET, str)


class TestCollectorBase(unittest.TestCase):
    """Test base collector functionality."""

    def test_import(self):
        """Test that collectors can be imported."""
        from src.collector import (
            BaseCollector, WebCollector, GitHubCollector,
            RSSCollector, HackerNewsCollector, MultiSourceCollector
        )
        self.assertTrue(issubclass(WebCollector, BaseCollector))
        self.assertTrue(issubclass(GitHubCollector, BaseCollector))
        self.assertTrue(issubclass(RSSCollector, BaseCollector))
        self.assertTrue(issubclass(HackerNewsCollector, BaseCollector))

    def test_strip_html(self):
        """Test HTML stripping."""
        from src.collector import BaseCollector
        collector = BaseCollector()
        self.assertEqual(collector._strip_html("<p>Hello</p>"), "Hello")
        self.assertEqual(collector._strip_html("<b>bold</b> text"), "bold text")

    def test_relevance_calculation(self):
        """Test relevance score calculation."""
        from src.collector import BaseCollector
        collector = BaseCollector()

        # Exact match
        score = collector._calculate_relevance("Python programming language", "Python")
        self.assertGreater(score, 0.5)

        # No match
        score = collector._calculate_relevance("JavaScript framework", "Python")
        self.assertEqual(score, 0.0)

        # Empty inputs
        self.assertEqual(collector._calculate_relevance("", "test"), 0.0)
        self.assertEqual(collector._calculate_relevance("test", ""), 0.0)


if __name__ == "__main__":
    print("=" * 60)
    print("🧪 ResearchPulse-CLI Unit Tests")
    print("=" * 60)
    print()
    unittest.main(verbosity=2)
