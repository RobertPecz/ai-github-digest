"""Coordinate the digest use case through injected service functions."""
from collections.abc import Callable
from contextlib import closing
import sqlite3

from .history import prepare_history, record_delivery, repository_key
from .generation import generate_report
from .models import DigestContent, Report, Repository
from .rendering import render
from .storage import write_reports
from .validation import validate_report
from .settings import Settings

# Small callable contracts keep the use case independent of API implementations.
RepositorySource = Callable[[str, dict[str, list[str]]], tuple[list[Repository], list[str]]]
ReportGenerator = Callable[[list[Repository]], Report]
MailSender = Callable[[str, str, str], str]


def run_digest(
    settings: Settings,
    content: DigestContent,
    *,
    repository_source: RepositorySource,
    ai_generator: ReportGenerator | None = None,
    mail_sender: MailSender | None = None,
) -> str:
    repos, warnings = repository_source(settings.github_token, content.categories)
    history_path = settings.history_path or settings.reports_dir.parent / ".digest-state/history.sqlite3"
    history_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(history_path)) as db:
        db.execute("BEGIN IMMEDIATE")
        seen = prepare_history(db)
        repos = [repo for repo in repos if repository_key(repo) not in seen][:100]
        if len(repos) < 10:
            if warnings:
                raise RuntimeError(f"Too few new repositories after incomplete search: {warnings}")
            print(f"Only {len(repos)} new repositories. Skipping this edition.")
            return "skipped"
        report, engine = generate_report(
            repos, content.categories, content.fallback,
            ai_generator=ai_generator, force_fallback=settings.force_fallback,
        )
        lookup = validate_report(report, repos)
        subject, plain, rich = render(report, lookup, warnings, engine, content.rendering)
        write_reports(settings.reports_dir, report, engine, plain, rich)
        print(f'Digest generated with {engine}; {len(report["items"])} repositories.')
        if settings.dry_run:
            print("Dry run: report generated; email was not sent.")
        else:
            if mail_sender is None:
                raise RuntimeError("Missing mail sender")
            mail_sender(subject, plain, rich)
            record_delivery(db, [lookup[item["name"]] for item in report["items"]])
        return engine
