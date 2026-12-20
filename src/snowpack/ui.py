"""Terminal UI interface for Snowpack, powered by Prism."""

from __future__ import annotations

from prism import (
    UI,
    Spinner,
    add_agent_args,
    add_color_args,
    apply_agent_args,
    apply_color_args,
    confirm_input,
    detect_color_support,
    get_agent_env,
    get_json_env,
    get_terminal_columns,
    handle_agent_args,
    handle_color_args,
    multiselect_menu,
    prompt_input,
    render_error_panel,
    render_panel,
    select_menu,
    spinner_context,
    strip_ansi,
    visual_len,
)

try:
    from prism import (
        HelpBuilder,
        encode_toon,
        get_toon_env,
        handle_version_arg,
        render_help,
        render_status_card,
        render_table,
        searchbox,
    )
except ImportError:
    HelpBuilder = None  # type: ignore
    encode_toon = None  # type: ignore
    get_toon_env = None  # type: ignore
    handle_version_arg = None  # type: ignore
    render_help = None  # type: ignore
    render_status_card = None  # type: ignore
    render_table = None  # type: ignore
    searchbox = None  # type: ignore

ui = UI(app_name="snowpack", icon=" 📝", badge_color="1;34")

__all__ = [
    "ui",
    "UI",
    "Spinner",
    "spinner_context",
    "detect_color_support",
    "add_agent_args",
    "apply_agent_args",
    "handle_agent_args",
    "get_agent_env",
    "get_json_env",
    "get_toon_env",
    "encode_toon",
    "add_color_args",
    "apply_color_args",
    "handle_color_args",
    "handle_version_arg",
    "HelpBuilder",
    "render_help",
    "render_panel",
    "render_error_panel",
    "render_status_card",
    "render_table",
    "searchbox",
    "prompt_input",
    "confirm_input",
    "select_menu",
    "multiselect_menu",
    "strip_ansi",
    "visual_len",
    "get_terminal_columns",
]
