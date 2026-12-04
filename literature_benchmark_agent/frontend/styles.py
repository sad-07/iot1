"""Custom dark-theme CSS and HTML helper components for Streamlit."""

from __future__ import annotations

import html

import streamlit as st


def inject_custom_styles() -> None:
    """Apply a modern dark interface stylesheet across the application."""
    st.markdown(
        """
        <style>
        /* Root layout & typography */
        .stApp {
            background: radial-gradient(circle at top right, #111b33 0%, #0b0f19 48%, #090d16 100%);
            color: #f3f4f6;
        }
        [data-testid="stSidebar"] {
            background: #0d1322;
            border-right: 1px solid #1e293b;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1200px;
        }

        /* Hero / page header */
        .lba-hero {
            background: linear-gradient(135deg, rgba(30, 41, 59, 0.72), rgba(15, 23, 42, 0.92));
            border: 1px solid #1e293b;
            border-radius: 16px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1.5rem;
        }
        .lba-eyebrow {
            display: inline-block;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #38bdf8;
            background: rgba(56, 189, 248, 0.12);
            border: 1px solid rgba(56, 189, 248, 0.28);
            border-radius: 999px;
            padding: 0.2rem 0.65rem;
            margin-bottom: 0.6rem;
        }
        .lba-hero h1 {
            margin: 0;
            font-size: 1.85rem;
            font-weight: 700;
            color: #f8fafc;
            letter-spacing: -0.02em;
        }
        .lba-hero p {
            margin: 0.45rem 0 0 0;
            color: #94a3b8;
            font-size: 0.96rem;
            line-height: 1.5;
        }

        /* Metric cards */
        .lba-metric-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.1rem 1.25rem;
            height: 100%;
        }
        .lba-metric-label {
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #94a3b8;
            margin-bottom: 0.45rem;
        }
        .lba-metric-value {
            font-size: 1.75rem;
            font-weight: 700;
            color: #f8fafc;
            line-height: 1.1;
        }
        .lba-metric-sub {
            margin-top: 0.4rem;
            font-size: 0.8rem;
            color: #64748b;
        }

        /* Section panels & cards */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: #111827;
            border: 1px solid #1f2937 !important;
            border-radius: 14px !important;
            padding: 0.45rem 0.65rem;
        }
        .lba-panel {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.25rem 1.35rem;
            margin-bottom: 1rem;
        }
        .lba-section-title {
            font-size: 1.08rem;
            font-weight: 650;
            color: #f8fafc;
            margin: 0 0 0.25rem 0;
        }
        .lba-section-subtitle {
            font-size: 0.86rem;
            color: #94a3b8;
            margin: 0 0 1rem 0;
        }

        /* Paper row cards */
        .lba-paper-row {
            background: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 0.9rem 1.1rem;
            margin-bottom: 0.65rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
        }
        .lba-paper-name {
            font-weight: 600;
            color: #f1f5f9;
            font-size: 0.95rem;
            word-break: break-word;
        }
        .lba-paper-meta {
            color: #94a3b8;
            font-size: 0.8rem;
            margin-top: 0.2rem;
        }

        /* Status pills */
        .lba-badge {
            display: inline-block;
            font-size: 0.74rem;
            font-weight: 600;
            padding: 0.22rem 0.62rem;
            border-radius: 999px;
            white-space: nowrap;
        }
        .lba-badge-info {
            color: #38bdf8;
            background: rgba(56, 189, 248, 0.12);
            border: 1px solid rgba(56, 189, 248, 0.28);
        }
        .lba-badge-pending {
            color: #fbbf24;
            background: rgba(251, 191, 36, 0.12);
            border: 1px solid rgba(251, 191, 36, 0.28);
        }
        .lba-badge-muted {
            color: #94a3b8;
            background: rgba(148, 163, 184, 0.1);
            border: 1px solid rgba(148, 163, 184, 0.22);
        }

        /* Empty state box */
        .lba-empty {
            border: 1px dashed #334155;
            background: rgba(15, 23, 42, 0.55);
            border-radius: 12px;
            padding: 1.5rem 1.25rem;
            text-align: center;
            color: #94a3b8;
        }
        .lba-empty strong {
            display: block;
            color: #e2e8f0;
            font-size: 0.96rem;
            margin-bottom: 0.3rem;
        }

        /* Sidebar brand & status */
        .lba-brand {
            padding: 0.25rem 0 1rem 0;
            border-bottom: 1px solid #1e293b;
            margin-bottom: 1rem;
        }
        .lba-brand-title {
            font-size: 1.08rem;
            font-weight: 700;
            color: #f8fafc;
            margin: 0;
        }
        .lba-brand-sub {
            font-size: 0.78rem;
            color: #64748b;
            margin-top: 0.2rem;
        }
        .lba-sidebar-card {
            background: #111827;
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 0.85rem 1rem;
            margin-top: 1.25rem;
            font-size: 0.82rem;
            color: #94a3b8;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero(eyebrow: str, title: str, subtitle: str) -> None:
    """Render a consistent top page header."""
    st.markdown(
        f"""
        <div class="lba-hero">
            <span class="lba-eyebrow">{html.escape(eyebrow)}</span>
            <h1>{html.escape(title)}</h1>
            <p>{html.escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(label: str, value: str, subtext: str) -> None:
    """Render a dark KPI card."""
    st.markdown(
        f"""
        <div class="lba-metric-card">
            <div class="lba-metric-label">{html.escape(label)}</div>
            <div class="lba-metric-value">{html.escape(value)}</div>
            <div class="lba-metric-sub">{html.escape(subtext)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
