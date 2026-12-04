"""
Scrollable Chat History Component
Displays structured conversation message bubbles with avatars and timestamps.
"""

import time
from typing import Callable, Optional
import customtkinter as ctk
from gui.theme import Theme

class ChatHistoryView(ctk.CTkScrollableFrame):
    """Scrollable Cyborg-styled chat history list displaying User and SARA messages."""

    def __init__(self, master, on_speak_message: Optional[Callable[[str], None]] = None, **kwargs):
        kwargs.setdefault('fg_color', Theme.BG_DARK)
        kwargs.setdefault('corner_radius', Theme.CORNER_RADIUS)
        kwargs.setdefault('border_width', 1)
        kwargs.setdefault('border_color', Theme.BORDER_CYBER)
        super().__init__(master, **kwargs)
        self._on_speak_message = on_speak_message
        self._welcome_shown = False
        self.show_welcome_message()

    def show_welcome_message(self):
        """Display initial SARA boot greeting."""
        if self._welcome_shown:
            return
        self._welcome_shown = True
        self.add_message(
            sender="SARA",
            text="Hey sir, targeting systems online, ready to serve.",
            is_user=False
        )

    def add_message(self, sender: str, text: str, is_user: bool = False) -> None:
        """Append a new Cyborg-styled message bubble to the chat stream."""
        timestamp = time.strftime("%H:%M")

        # Message Container Frame (full width row)
        msg_frame = ctk.CTkFrame(self, fg_color="transparent")
        msg_frame.pack(fill="x", padx=Theme.PADDING_MEDIUM, pady=Theme.PADDING_SMALL)

        bubble_bg = "#0E294B" if is_user else Theme.SURFACE
        text_color = Theme.TEXT_MAIN
        border_w = 1
        border_col = Theme.BLUE_ACCENT if is_user else Theme.CYAN_ACCENT

        # Anchor wrapper to align bubble left or right
        anchor_frame = ctk.CTkFrame(msg_frame, fg_color="transparent")
        anchor_frame.pack(fill="x")

        # Inner Bubble Card
        bubble = ctk.CTkFrame(
            anchor_frame,
            fg_color=bubble_bg,
            corner_radius=Theme.CORNER_RADIUS,
            border_width=border_w,
            border_color=border_col
        )
        if is_user:
            bubble.pack(side="right", padx=(70, 0))
        else:
            bubble.pack(side="left", padx=(0, 70))

        # Header Row (Sender Tag + Timestamp + optional Speak button for SARA)
        header_row = ctk.CTkFrame(bubble, fg_color="transparent")
        header_row.pack(fill="x", padx=Theme.PADDING_MEDIUM, pady=(Theme.PADDING_SMALL, 0))

        header_text = f"YOU // {timestamp}" if is_user else f"◈ SARA // {timestamp}"
        header_color = Theme.TEXT_MUTED if is_user else Theme.CYAN_ACCENT
        header_lbl = ctk.CTkLabel(
            header_row,
            text=header_text,
            font=ctk.CTkFont(family=Theme.FONT_MONO, size=10, weight="bold"),
            text_color=header_color
        )
        header_lbl.pack(side="left")

        if not is_user and self._on_speak_message:
            speak_btn = ctk.CTkButton(
                header_row,
                text="🔊",
                width=24,
                height=18,
                corner_radius=6,
                fg_color=Theme.BG_DARK,
                hover_color=Theme.BLUE_ACCENT,
                text_color=Theme.CYAN_ACCENT,
                font=ctk.CTkFont(size=10),
                command=lambda t=text: self._on_speak_message(t)
            )
            speak_btn.pack(side="right", padx=(12, 0))

        # Body Text
        body_lbl = ctk.CTkLabel(
            bubble,
            text=text,
            font=Theme.FONT_BODY,
            text_color=text_color,
            wraplength=460,
            justify="left"
        )
        body_lbl.pack(anchor="w", padx=Theme.PADDING_MEDIUM, pady=(2, Theme.PADDING_SMALL))

        # Auto-scroll to bottom
        self.after(80, self._scroll_to_bottom)

    def _scroll_to_bottom(self):
        """Attempt to scroll scrollable frame to the bottom."""
        try:
            self._parent_canvas.yview_moveto(1.0)
        except Exception:
            pass
