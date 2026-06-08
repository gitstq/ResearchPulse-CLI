#!/usr/bin/env python3
"""
ResearchPulse-CLI — Main Entry Point
轻量级终端AI多源信息聚合与深度研究引擎

Usage:
    python -m src.cli search <query> [--sources web,rss,github] [--limit 10]
    python -m src.cli trending [--category all] [--limit 10]
    python -m src.cli digest <topic> [--depth quick|standard|deep]
    python -m src.cli report <topic> [--output report.md] [--sources web,rss,github]
    python -m src.cli config [--set KEY=VALUE] [--list]
    python -m src.cli history [--clear] [--limit 20]
"""

import sys
import os
import argparse
import json
import time
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.collector import MultiSourceCollector
from src.analyzer import IntelligentAnalyzer
from src.reporter import ReportGenerator
from src.config import ConfigManager
from src.utils import (
    print_banner, print_success, print_error, print_info,
    print_warning, print_table, Color
)


def cmd_search(args):
    """Search across multiple information sources."""
    print_info(f"🔍 Searching for: {Color.BOLD}{args.query}{Color.RESET}")
    print_info(f"📡 Sources: {args.sources}")
    print_info(f"📊 Limit: {args.limit} results per source")
    print()

    sources = [s.strip() for s in args.sources.split(",")]
    collector = MultiSourceCollector()
    results = collector.search(args.query, sources=sources, limit=args.limit)

    if not results:
        print_warning("No results found. Try different keywords or sources.")
        return

    # Display results
    total = 0
    for source, items in results.items():
        if items:
            print_info(f"📂 {Color.BOLD}{source.upper()}{Color.RESET} ({len(items)} results)")
            total += len(items)
            for i, item in enumerate(items, 1):
                title = item.get("title", "Untitled")
                url = item.get("url", "")
                snippet = item.get("snippet", "")
                score = item.get("relevance_score", 0)
                date = item.get("date", "")

                print(f"  {Color.CYAN}{i}.{Color.RESET} {Color.BOLD}{title}{Color.RESET}")
                if url:
                    print(f"     {Color.DIM}{url}{Color.RESET}")
                if snippet:
                    print(f"     {Color.DIM}{snippet[:120]}{Color.RESET}")
                if score:
                    print(f"     {Color.GREEN}Relevance: {score:.0%}{Color.RESET}")
                if date:
                    print(f"     {Color.YELLOW}📅 {date}{Color.RESET}")
                print()

    print_success(f"✅ Found {total} results across {len([r for r in results.values() if r])} sources")

    # Save to history
    config = ConfigManager()
    config.add_history("search", args.query, total)


def cmd_trending(args):
    """Fetch trending topics from various sources."""
    print_info(f"🔥 Fetching trending topics...")
    print_info(f"📂 Category: {args.category}")
    print()

    collector = MultiSourceCollector()
    trends = collector.get_trending(category=args.category, limit=args.limit)

    if not trends:
        print_warning("No trending topics found.")
        return

    for source, items in trends.items():
        if items:
            print_info(f"📈 {Color.BOLD}{source.upper()}{Color.RESET}")
            for i, item in enumerate(items, 1):
                title = item.get("title", "")
                stats = item.get("stats", "")
                url = item.get("url", "")

                print(f"  {Color.CYAN}{i}.{Color.RESET} {Color.BOLD}{title}{Color.RESET}")
                if stats:
                    print(f"     {Color.GREEN}{stats}{Color.RESET}")
                if url:
                    print(f"     {Color.DIM}{url}{Color.RESET}")
            print()

    print_success(f"✅ Fetched trending topics from {len([t for t in trends.values() if t])} sources")

    config = ConfigManager()
    config.add_history("trending", args.category, len(trends))


def cmd_digest(args):
    """Generate an intelligent digest for a topic."""
    depth_map = {
        "quick": "⚡ Quick Scan",
        "standard": "🔍 Standard Analysis",
        "deep": "🧠 Deep Research"
    }
    depth_label = depth_map.get(args.depth, args.depth)

    print_info(f"🧠 Generating {depth_label} for: {Color.BOLD}{args.topic}{Color.RESET}")
    print()

    collector = MultiSourceCollector()
    analyzer = IntelligentAnalyzer()

    # Collect information
    sources = ["web", "github"]
    raw_results = collector.search(args.topic, sources=sources, limit=15)

    # Flatten results
    all_items = []
    for source, items in raw_results.items():
        for item in items:
            item["source_type"] = source
            all_items.append(item)

    if not all_items:
        print_warning("No information found for this topic.")
        return

    # Analyze
    analysis = analyzer.analyze(all_items, topic=args.topic, depth=args.depth)

    # Display digest
    print_info(f"{'='*60}")
    print_info(f"📋 {Color.BOLD}INTELLIGENT DIGEST: {args.topic.upper()}{Color.RESET}")
    print_info(f"{'='*60}")
    print()

    summary = analysis.get("summary", "")
    if summary:
        print(f"{Color.BOLD}📝 Summary:{Color.RESET}")
        print(f"  {summary}")
        print()

    key_points = analysis.get("key_points", [])
    if key_points:
        print(f"{Color.BOLD}🔑 Key Points:{Color.RESET}")
        for i, point in enumerate(key_points, 1):
            print(f"  {Color.CYAN}{i}.{Color.RESET} {point}")
        print()

    themes = analysis.get("themes", [])
    if themes:
        print(f"{Color.BOLD}🏷️  Themes:{Color.RESET}")
        for theme in themes:
            print(f"  • {Color.YELLOW}{theme}{Color.RESET}")
        print()

    sentiment = analysis.get("sentiment", {})
    if sentiment:
        print(f"{Color.BOLD}📊 Sentiment Analysis:{Color.RESET}")
        for key, value in sentiment.items():
            print(f"  • {key}: {Color.GREEN if value > 0 else Color.RED}{value}{Color.RESET}")
        print()

    sources_used = analysis.get("sources_used", [])
    if sources_used:
        print(f"{Color.BOLD}📡 Sources Analyzed:{Color.RESET}")
        for s in sources_used:
            print(f"  • {s}")
        print()

    print_success(f"✅ Digest complete — {len(all_items)} items analyzed")

    config = ConfigManager()
    config.add_history("digest", args.topic, len(all_items))


def cmd_report(args):
    """Generate a full research report."""
    print_info(f"📝 Generating research report for: {Color.BOLD}{args.topic}{Color.RESET}")
    print()

    collector = MultiSourceCollector()
    analyzer = IntelligentAnalyzer()
    reporter = ReportGenerator()

    # Collect
    sources = [s.strip() for s in args.sources.split(",")]
    raw_results = collector.search(args.topic, sources=sources, limit=20)

    all_items = []
    for source, items in raw_results.items():
        for item in items:
            item["source_type"] = source
            all_items.append(item)

    if not all_items:
        print_warning("No information found. Cannot generate report.")
        return

    # Analyze
    analysis = analyzer.analyze(all_items, topic=args.topic, depth="deep")

    # Generate report
    output_path = args.output or f"report_{args.topic.replace(' ', '_')}.md"
    report_path = reporter.generate(analysis, topic=args.topic, output_path=output_path)

    print_success(f"✅ Report generated: {Color.BOLD}{report_path}{Color.RESET}")
    print_info(f"📊 {len(all_items)} items analyzed, {len(analysis.get('key_points', []))} key points extracted")

    config = ConfigManager()
    config.add_history("report", args.topic, report_path)


def cmd_config(args):
    """Manage configuration."""
    config = ConfigManager()

    if args.list or not args.set:
        settings = config.list_settings()
        print_info(f"⚙️  {Color.BOLD}Current Configuration{Color.RESET}")
        print()
        for key, value in settings.items():
            print(f"  {Color.CYAN}{key}:{Color.RESET} {value}")
        print()
        print_success(f"✅ {len(settings)} settings displayed")
    elif args.set:
        for pair in args.set:
            if "=" in pair:
                key, value = pair.split("=", 1)
                config.set(key.strip(), value.strip())
                print_success(f"✅ Set {key.strip()} = {value.strip()}")


def cmd_history(args):
    """View or clear search history."""
    config = ConfigManager()

    if args.clear:
        config.clear_history()
        print_success("✅ History cleared")
        return

    history = config.get_history(limit=args.limit)
    if not history:
        print_warning("No history found.")
        return

    print_info(f"📜 {Color.BOLD}Recent Activity{Color.RESET}")
    print()
    rows = []
    for entry in history:
        rows.append([
            entry.get("timestamp", ""),
            entry.get("type", ""),
            entry.get("query", ""),
            str(entry.get("result", ""))
        ])

    print_table(rows, headers=["Time", "Type", "Query", "Result"])
    print_success(f"✅ Showing {len(history)} entries")


def main():
    parser = argparse.ArgumentParser(
        prog="researchpulse",
        description="🔍 ResearchPulse-CLI — Lightweight Terminal AI Multi-Source Information Aggregation & Deep Research Engine"
    )
    parser.add_argument("-v", "--version", action="version", version=f"ResearchPulse-CLI v1.0.0")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # search
    p_search = subparsers.add_parser("search", help="🔍 Search across multiple sources")
    p_search.add_argument("query", help="Search query")
    p_search.add_argument("--sources", default="web,github", help="Comma-separated sources: web,rss,github,hn")
    p_search.add_argument("--limit", type=int, default=10, help="Results per source (default: 10)")

    # trending
    p_trending = subparsers.add_parser("trending", help="🔥 Fetch trending topics")
    p_trending.add_argument("--category", default="all", help="Category: all,tech,ai,science")
    p_trending.add_argument("--limit", type=int, default=10, help="Results per source (default: 10)")

    # digest
    p_digest = subparsers.add_parser("digest", help="🧠 Generate intelligent digest")
    p_digest.add_argument("topic", help="Topic to analyze")
    p_digest.add_argument("--depth", default="standard", choices=["quick", "standard", "deep"],
                           help="Analysis depth (default: standard)")

    # report
    p_report = subparsers.add_parser("report", help="📝 Generate full research report")
    p_report.add_argument("topic", help="Report topic")
    p_report.add_argument("--output", "-o", help="Output file path")
    p_report.add_argument("--sources", default="web,github", help="Comma-separated sources")

    # config
    p_config = subparsers.add_parser("config", help="⚙️  Manage configuration")
    p_config.add_argument("--set", nargs="+", help="Set KEY=VALUE pairs")
    p_config.add_argument("--list", action="store_true", help="List all settings")

    # history
    p_history = subparsers.add_parser("history", help="📜 View search history")
    p_history.add_argument("--clear", action="store_true", help="Clear all history")
    p_history.add_argument("--limit", type=int, default=20, help="Number of entries (default: 20)")

    args = parser.parse_args()

    if not args.command:
        print_banner()
        parser.print_help()
        return

    print_banner()

    commands = {
        "search": cmd_search,
        "trending": cmd_trending,
        "digest": cmd_digest,
        "report": cmd_report,
        "config": cmd_config,
        "history": cmd_history,
    }

    cmd_func = commands.get(args.command)
    if cmd_func:
        try:
            cmd_func(args)
        except KeyboardInterrupt:
            print_warning("\n⚠️  Operation cancelled by user")
            sys.exit(1)
        except Exception as e:
            print_error(f"❌ Error: {e}")
            sys.exit(1)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
