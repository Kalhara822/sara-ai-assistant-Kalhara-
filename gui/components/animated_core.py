
import math
import tkinter as tk
import customtkinter as ctk
from gui.theme import Theme

class IronManArcReactor(ctk.CTkFrame):
    """Large animated Iron Man-style Arc Reactor for SARA."""

    def __init__(self, master, size: int = 280, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)

        self.size = size
        self.canvas_size = size + 30
        self.center = self.canvas_size / 2

        self.canvas = tk.Canvas(
            self,
            width=self.canvas_size,
            height=self.canvas_size,
            bg=Theme.BG_DARK,
            highlightthickness=0
        )
        self.canvas.pack(expand=True, fill="both")

        self.angle = 0.0
        self.inner_angle = 0.0
        self.pulse = 0.0
        self.pulse_dir = 1

        self.status = "ONLINE"
        self.active = False
        self._is_animating = True

        self._animate()

    def set_status(self, status: str):
        self.status = status.upper()

        # Blue when idle, red whenever a conversation is active.
        self.active = self.status in {
            "LISTENING",
            "THINKING",
            "SPEAKING",
            "CONVERSATION",
            "ACTIVE"
        }

    def set_conversation_active(self, active: bool):
        self.active = bool(active)
        self.status = "ACTIVE" if active else "ONLINE"

    def _animate(self):
        if not self.winfo_exists() or not self._is_animating:
            return

        self.canvas.delete("all")

        # Color and animation speed
        if self.active:
            core_color = "#FF2525"
            glow_color = "#FF5555"
            outer_color = "#8B1010"
            speed = 0.105
            pulse_speed = 0.055
        else:
            core_color = "#00CFFF"
            glow_color = "#38BFFF"
            outer_color = "#075C9C"
            speed = 0.035
            pulse_speed = 0.025

        self.angle += speed
        self.inner_angle -= speed * 0.55

        self.pulse += pulse_speed * self.pulse_dir

        if self.pulse >= 1.0 or self.pulse <= 0.0:
            self.pulse_dir *= -1

        cx = self.center
        cy = self.center

        # Reactor dimensions
        r_outer = self.size * 0.46
        r_ring = self.size * 0.37
        r_middle = self.size * 0.28
        r_core = self.size * 0.19

        # 1. Outer energy glow rings
        for i in range(3):
            radius = r_outer + i * 4
            self.canvas.create_oval(
                cx - radius, cy - radius,
                cx + radius, cy + radius,
                outline=outer_color,
                width=1
            )

        # 2. Main outer rotating segmented ring
        for i in range(24):
            theta = self.angle + i * (math.tau / 24)

            start = math.degrees(theta)
            self.canvas.create_arc(
                cx - r_ring, cy - r_ring,
                cx + r_ring, cy + r_ring,
                start=start,
                extent=9,
                style="arc",
                outline=core_color,
                width=4
            )

        # 3. Rotating mechanical spokes
        for i in range(12):
            theta = self.inner_angle + i * (math.tau / 12)

            x1 = cx + r_middle * math.cos(theta)
            y1 = cy + r_middle * math.sin(theta)

            x2 = cx + (r_middle - 17) * math.cos(theta)
            y2 = cy + (r_middle - 17) * math.sin(theta)

            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=glow_color,
                width=4
            )

        # 4. Middle energy ring
        mid_pulse = self.pulse * 5

        self.canvas.create_oval(
            cx - r_middle - mid_pulse,
            cy - r_middle - mid_pulse,
            cx + r_middle + mid_pulse,
            cy + r_middle + mid_pulse,
            outline=glow_color,
            width=2
        )

        # 5. Inner rotating triangle
        triangle_radius = r_core * 0.85
        points = []

        for i in range(3):
            theta = self.angle * 0.5 + i * (math.tau / 3)

            points.extend([
                cx + triangle_radius * math.cos(theta),
                cy + triangle_radius * math.sin(theta)
            ])

        self.canvas.create_polygon(
            points,
            fill="",
            outline=core_color,
            width=4
        )

        # 6. Central reactor housing
        self.canvas.create_oval(
            cx - r_core, cy - r_core,
            cx + r_core, cy + r_core,
            fill="#101C2A",
            outline=core_color,
            width=4
        )

        # 7. Central energy core
        core_radius = 15 + self.pulse * 7

        self.canvas.create_oval(
            cx - core_radius,
            cy - core_radius,
            cx + core_radius,
            cy + core_radius,
            fill=core_color,
            outline="#FFFFFF",
            width=2
        )

        # 8. Six outer energy nodes
        for i in range(6):
            theta = self.angle + i * (math.tau / 6)

            nx = cx + (r_middle + 12) * math.cos(theta)
            ny = cy + (r_middle + 12) * math.sin(theta)

            node_radius = 4 + self.pulse * 2

            self.canvas.create_oval(
                nx - node_radius,
                ny - node_radius,
                nx + node_radius,
                ny + node_radius,
                fill=glow_color,
                outline=""
            )

        # 9. Reactor status
        status_text = "CONVERSATION ACTIVE" if self.active else "SARA ONLINE"

        self.canvas.create_text(
            cx,
            cy + r_outer + 17,
            text=status_text,
            fill=core_color,
            font=("Consolas", 10, "bold")
        )

        self.after(33, self._animate)

    def destroy(self):
        self._is_animating = False
        super().destroy()

class AnimatedAICore(ctk.CTkFrame):
    """Cyborg Neural HUD wrapping the Iron Man Arc Reactor."""

    def __init__(self, master, size: int = 280, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)

        # Top Cyborg HUD Telemetry Strip
        self._hud_top = ctk.CTkFrame(
            self, fg_color=Theme.BG_DARK, corner_radius=8,
            border_width=1, border_color=Theme.BORDER_CYBER, height=28
        )
        self._hud_top.pack(fill="x", padx=12, pady=(4, 0))
        self._hud_top.pack_propagate(False)

        self._core_tag = ctk.CTkLabel(
            self._hud_top,
            text="◈ CYBORG NEURAL CORE // MK-VII",
            font=ctk.CTkFont(family=Theme.FONT_MONO, size=10, weight="bold"),
            text_color=Theme.CYAN_ACCENT
        )
        self._core_tag.pack(side="left", padx=10)

        self._pulse_tag = ctk.CTkLabel(
            self._hud_top,
            text="SYNC: 99.8%",
            font=ctk.CTkFont(family=Theme.FONT_MONO, size=10),
            text_color=Theme.SUCCESS
        )
        self._pulse_tag.pack(side="right", padx=10)

        # Iron Man Arc Reactor (unchanged core geometry)
        self.arc_reactor = IronManArcReactor(
            self,
            size=size
        )
        self.arc_reactor.pack(
            expand=True,
            fill="both",
            padx=5,
            pady=2
        )

        # Bottom Cyborg Neural Readout
        self._hud_bottom = ctk.CTkLabel(
            self,
            text="[ NEURAL LINK: STANDBY // VOICE: SARA ]",
            font=ctk.CTkFont(family=Theme.FONT_MONO, size=10),
            text_color=Theme.TEXT_MUTED
        )
        self._hud_bottom.pack(pady=(0, 4))

    def set_status(self, status: str):
        self.arc_reactor.set_status(status)
        s = status.upper()
        if s == "THINKING":
            self._hud_top.configure(border_color="#FF1744")
            self._core_tag.configure(text_color="#FF1744")
            self._pulse_tag.configure(text="OVERDRIVE", text_color="#FF1744")
            self._hud_bottom.configure(text="[ NEURAL LINK: DEEP ANALYSIS // RED ]", text_color="#FF5252")
        elif s == "LISTENING":
            self._hud_top.configure(border_color=Theme.SUCCESS)
            self._core_tag.configure(text_color=Theme.SUCCESS)
            self._pulse_tag.configure(text="AUDIO IN", text_color=Theme.SUCCESS)
            self._hud_bottom.configure(text="[ AUDIO CAPTURE: ACTIVE ]", text_color=Theme.SUCCESS)
        elif s == "SPEAKING":
            self._hud_top.configure(border_color=Theme.CYAN_ACCENT)
            self._core_tag.configure(text_color=Theme.CYAN_ACCENT)
            self._pulse_tag.configure(text="VOICE OUT", text_color=Theme.CYAN_ACCENT)
            self._hud_bottom.configure(text="[ VOCAL SYNTHESIS: SARA ]", text_color=Theme.CYAN_ACCENT)
        else:
            self._hud_top.configure(border_color=Theme.BORDER_CYBER)
            self._core_tag.configure(text_color=Theme.CYAN_ACCENT)
            self._pulse_tag.configure(text="SYNC: 99.8%", text_color=Theme.SUCCESS)
            self._hud_bottom.configure(text="[ NEURAL LINK: STANDBY // VOICE: SARA ]", text_color=Theme.TEXT_MUTED)

    def set_conversation_active(self, active: bool):
        self.arc_reactor.set_conversation_active(active)

    def react_to_text(self, text: str):
        """Briefly pulse neural readout when SARA generates a response."""
        preview = (text[:28] + "...") if len(text) > 28 else text
        preview = preview.replace("\n", " ")
        self._hud_bottom.configure(text=f"[ TX: {preview} ]", text_color=Theme.CYAN_ACCENT)