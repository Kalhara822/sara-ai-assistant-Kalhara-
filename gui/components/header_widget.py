"""
HUD Top Header Widget
Displays system status indicator, digital clock, date, and weather info.
"""

import time
import customtkinter as ctk
from gui.theme import Theme

class HeaderWidget(ctk.CTkFrame):
    """Header bar with real-time status and digital clock."""

    def __init__(self, master, on_voice_change=None, on_mute_toggle=None, **kwargs):
        super().__init__(
            master,
            fg_color=Theme.CARD_BG,
            corner_radius=Theme.CORNER_RADIUS,
            border_width=1,
            border_color=Theme.CYAN_ACCENT,
            height=62,
            **kwargs
        )
        self.pack_propagate(False)
        self._on_voice_change = on_voice_change
        self._on_mute_toggle = on_mute_toggle
        self._is_muted = False

        # Left Section: Title & Status Indicator
        self.left_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.left_frame.pack(side="left", padx=Theme.PADDING_LARGE, fill="y")

        self.title_label = ctk.CTkLabel(
            self.left_frame,
            text="◈ S.A.R.A // CYBORG",
            font=ctk.CTkFont(family=Theme.FONT_MONO, size=18, weight="bold"),
            text_color=Theme.CYAN_ACCENT
        )
        self.title_label.pack(side="left", padx=(0, Theme.PADDING_MEDIUM))

        # Glowing Status Badge
        self.status_badge = ctk.CTkButton(
            self.left_frame,
            text="● ONLINE",
            font=Theme.FONT_STATUS,
            fg_color=Theme.BG_DARK,
            border_width=1,
            border_color=Theme.BORDER_CYBER,
            text_color=Theme.CYAN_ACCENT,
            hover=False,
            height=28,
            corner_radius=14
        )
        self.status_badge.pack(side="left")

        # Clickable Voice Mute/Unmute Toggle Badge
        self.voice_badge = ctk.CTkButton(
            self.left_frame,
            text="🔊 VOICE: ON",
            width=112,
            height=28,
            corner_radius=14,
            fg_color=Theme.BG_DARK,
            hover_color=Theme.SURFACE,
            border_width=1,
            border_color=Theme.BORDER_CYBER,
            text_color=Theme.CYAN_ACCENT,
            font=ctk.CTkFont(family=Theme.FONT_MONO, size=11, weight="bold"),
            command=self._toggle_mute
        )
        self.voice_badge.pack(side="left", padx=(Theme.PADDING_MEDIUM, 0))

        # Center Section: System Notice Banner (replaces chat system logs)
        self.center_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.center_frame.pack(side="left", expand=True, fill="both", padx=Theme.PADDING_MEDIUM)

        self.notice_label = ctk.CTkLabel(
            self.center_frame,
            text="",
            font=ctk.CTkFont(family=Theme.FONT_MONO, size=10),
            text_color=Theme.ALERT_WARN
        )
        self.notice_label.pack(expand=True)

        # Right Section: Clock & Date
        self.right_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.right_frame.pack(side="right", padx=Theme.PADDING_LARGE, fill="y")

        self.clock_label = ctk.CTkLabel(
            self.right_frame,
            text="00:00:00",
            font=Theme.FONT_SUBHEADER,
            text_color=Theme.TEXT_MAIN
        )
        self.clock_label.pack(anchor="e")

        self.date_label = ctk.CTkLabel(
            self.right_frame,
            text="Mon 00 Jan 2026",
            font=Theme.FONT_SMALL,
            text_color=Theme.TEXT_MUTED
        )
        self.date_label.pack(anchor="e")

        self._is_running = True
        self._update_clock()

    def _toggle_mute(self):
        """Toggle SARA auto-speak voice output on/off."""
        self._is_muted = not self._is_muted
        if self._is_muted:
            self.voice_badge.configure(
                text="🔇 VOICE: OFF",
                text_color=Theme.ALERT_WARN,
                border_color=Theme.ALERT_WARN
            )
        else:
            self.voice_badge.configure(
                text="🔊 VOICE: ON",
                text_color=Theme.CYAN_ACCENT,
                border_color=Theme.BORDER_CYBER
            )
        if self._on_mute_toggle:
            self._on_mute_toggle(self._is_muted)

    def _on_voice_selected(self, choice: str = "default"):
        """SARA operates exclusively with her dedicated female voice."""
        if self._on_voice_change:
            self._on_voice_change("default")

    def show_system_notice(self, text: str, duration_ms: int = 6000):
        """Display system status notice/warning banner on header bar instead of chat window."""
        self.notice_label.configure(text=f"⚡ {text}")
        self.after(duration_ms, lambda: self.notice_label.configure(text=""))

    def set_status(self, status: str):
        """Update active status badge string and Cyborg HUD header border color."""
        if status == "LISTENING":
            self.status_badge.configure(text="● LISTENING", text_color=Theme.SUCCESS, border_color=Theme.SUCCESS)
            self.configure(border_color=Theme.SUCCESS)
        elif status == "THINKING":
            self.status_badge.configure(text="● THINKING", text_color="#FF1744", border_color="#FF1744")
            self.configure(border_color="#FF1744")
        elif status == "SPEAKING":
            self.status_badge.configure(text="● SPEAKING", text_color=Theme.CYAN_ACCENT, border_color=Theme.CYAN_ACCENT)
            self.configure(border_color=Theme.CYAN_ACCENT)
        else:
            self.status_badge.configure(text="● ONLINE", text_color=Theme.CYAN_ACCENT, border_color=Theme.BORDER_CYBER)
            self.configure(border_color=Theme.CYAN_ACCENT)

    def _update_clock(self):
        """Tick digital clock once per second."""
        if not self.winfo_exists() or not self._is_running:
            return

        now = time.strftime("%H:%M:%S")
        date_str = time.strftime("%a, %b %d %Y")

        self.clock_label.configure(text=now)
        self.date_label.configure(text=date_str)

        self.after(1000, self._update_clock)

    def destroy(self):
        self._is_running = False
        super().destroy()
