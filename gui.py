"""gui.py - Classic BIOS / UEFI Setup Utility front end (pure tkinter). All logic lives in scheduler.py."""

import tkinter as tk
from tkinter import filedialog, ttk
from models import ValidationError, validate_processes, validate_quantum
from presets import PRESETS, load_file
from scheduler import run_fcfs, run_round_robin, run_sjf, verify_timeline

<<<<<<< HEAD
# ---------- Authentic Dark BIOS / UEFI Color Palette ----------
BG_WINDOW = "#181A1F"       # classic dark BIOS slate
BG_PANEL = "#1E2128"        # flat panel/box surface
BG_FIELD = "#14161B"        # recessed input & canvas surface
BG_ROW_ALT = "#242832"      # subtle alternating table row
BG_HIGHLIGHT = "#3B4252"    # BIOS hover / selection bar
BG_ACTIVE_BAR = "#D1D5DB"   # classic BIOS inverted selection fill
FG_ACTIVE_BAR = "#111317"   # crisp dark text on inverted selection bar

BORDER_BOX = "#4A505C"      # crisp single-line box border
BORDER_MUTED = "#6C7585"    # emphasized border

TEXT_PRIMARY = "#E5E7EB"    # crisp light gray/off-white
TEXT_MUTED = "#9CA3AF"      # secondary/label text
TEXT_DIM = "#6B7280"        # disabled/dim text

ACCENT_AMBER = "#D4A24C"    # restrained BIOS highlight / RR quantum
ACCENT_CYAN = "#7CC4D8"     # restrained timeline marker / heading
ACCENT_VALID = "#52A675"    # valid / conservation / VERIFIED
ACCENT_ERROR = "#E05260"    # inline validation error / INVALID INPUT
BG_ERROR_TINT = "#2A181C"

# Restrained, flat, high-contrast Gantt block palette
SLICE_PALETTE = (
    "#7CC4D8",  # Soft Cyan
    "#D4A24C",  # Muted Amber
    "#52A675",  # Muted Sage
    "#93A8D4",  # Slate Blue
    "#C98A96",  # Dusty Rose
    "#8FB87A",  # Moss Green
    "#B39CD0",  # Soft Lilac
    "#D19A66",  # Warm Ochre
)

FONT_MONO = "Consolas"


class BiosBox(tk.Frame):
    """Flat BIOS setup pane with crisp 1px border and monospaced header bar."""

    def __init__(self, parent, title: str, tag: str = "", **kwargs):
        super().__init__(
            parent,
            bg=BG_PANEL,
            highlightbackground=BORDER_BOX,
            highlightthickness=1,
            bd=0,
            **kwargs,
        )
        hdr = tk.Frame(self, bg=BG_HIGHLIGHT)
        hdr.pack(fill="x")

        self._title_lbl = tk.Label(
            hdr,
            text=f" {title} ",
            bg=BG_HIGHLIGHT,
            fg=TEXT_PRIMARY,
            font=(FONT_MONO, 9, "bold"),
            anchor="w",
            padx=6,
            pady=4,
        )
        self._title_lbl.pack(side="left")

        self._tag_lbl = tk.Label(
            hdr,
            text=tag,
            bg=BG_HIGHLIGHT,
            fg=TEXT_MUTED,
            font=(FONT_MONO, 8),
            anchor="e",
            padx=8,
            pady=4,
        )
        self._tag_lbl.pack(side="right")

        tk.Frame(self, bg=BORDER_BOX, height=1).pack(fill="x")

        self.body = tk.Frame(self, bg=BG_PANEL)
        self.body.pack(fill="both", expand=True, padx=10, pady=8)

    def set_tag(self, tag: str, fg: str = TEXT_MUTED):
        self._tag_lbl.configure(text=tag, fg=fg)


class BiosSummaryCard(tk.Frame):
    """Flat, well-padded BIOS readout box so metric values never clip."""

    def __init__(self, parent, title: str, subtitle: str, fg_accent: str):
        super().__init__(
            parent,
            bg=BG_FIELD,
            highlightbackground=BORDER_BOX,
            highlightthickness=1,
        )
        inner = tk.Frame(self, bg=BG_FIELD, padx=12, pady=8)
        inner.pack(fill="both", expand=True)

        tk.Label(
            inner, text=title, bg=BG_FIELD, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold"), anchor="w"
        ).pack(fill="x")

        self._val_lbl = tk.Label(
            inner, text="--", bg=BG_FIELD, fg=fg_accent, font=(FONT_MONO, 16, "bold"), anchor="w"
        )
        self._val_lbl.pack(fill="x", pady=(3, 1))

        tk.Label(
            inner, text=subtitle, bg=BG_FIELD, fg=TEXT_DIM, font=(FONT_MONO, 8), anchor="w"
        ).pack(fill="x")

    def set_value(self, text: str):
        self._val_lbl.configure(text=text)


def _make_bios_button(
    parent,
    text: str,
    command,
    bg_idle: str = BG_HIGHLIGHT,
    fg_idle: str = TEXT_PRIMARY,
    bg_hover: str = BG_ACTIVE_BAR,
    fg_hover: str = FG_ACTIVE_BAR,
    font=(FONT_MONO, 8, "bold"),
    padx: int = 8,
    pady: int = 3,
    width: int | None = None,
):
    """Flat, single-line bordered BIOS button with classic inverted hover bar."""
    opts = dict(
        text=text,
        command=command,
        bg=bg_idle,
        fg=fg_idle,
        activebackground=bg_hover,
        activeforeground=fg_hover,
        disabledforeground=TEXT_DIM,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=BORDER_BOX,
        highlightcolor=BORDER_MUTED,
        font=font,
        padx=padx,
        pady=pady,
        cursor="hand2",
    )
    if width is not None:
        opts["width"] = width
    btn = tk.Button(parent, **opts)
    btn.bind(
        "<Enter>",
        lambda _e: btn.configure(bg=bg_hover, fg=fg_hover) if btn["state"] != "disabled" else None,
    )
    btn.bind(
        "<Leave>",
        lambda _e: btn.configure(bg=bg_idle, fg=fg_idle) if btn["state"] != "disabled" else None,
    )
    return btn
=======
# Gantt block colors in process order: blue, green, orange first, then extras for P4+
PALETTE = ["#3b9eff", "#5fd35f", "#f7a531", "#a78bfa", "#f472b6", "#22d3ee", "#facc15", "#fb7185"]

# Dark purple theme
BG = "#17132c"  # window background
PANEL = "#211b3b"  # panels and cards
FIELD = "#1a1531"  # text boxes and table cells
BORDER = "#3a3263"  # thin outlines
FG = "#f4f2fb"  # main text
MUTED = "#b4add3"  # secondary text and column headers
ACCENT = "#8b5cf6"  # violet buttons, focus and selection
ACCENT_DARK = "#7c3aed"  # violet when hovered
ACCENT_DEEP = "#6d28d9"  # violet when pressed
HOVER = "#2c2350"  # outlined buttons when hovered
SUMMARY = "#2d2257"  # average-time cards
SUMMARY_EDGE = "#4b3b8f"  # average-time card outline
IDLE = "#c9c8d1"  # idle Gantt block
BLOCK_TEXT = "#14112a"  # text on Gantt blocks
>>>>>>> bb5e436ca0d8a3cd45c3c961bdc342de6c9e4254


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BIOS / CPU SCHEDULER SETUP — CS 3104N • GROUP 9")
        self.configure(bg=BG_WINDOW)
        self.geometry("1280x820")
        self.minsize(1080, 700)

        self.entry_rows = []  # [(frame, pid_var, at_var, bt_var)]
        self.algo = tk.StringVar(value="FCFS")
        self.tq = tk.StringVar(value="2")
<<<<<<< HEAD
        self.animate_var = tk.BooleanVar(value=True)
        self._anim_after_id = None
        self._last_result = None
        self._seg_meta = {}
        self._algo_buttons = {}
=======
        self._style()
        self._build()
        self.set_rows(PRESETS["Sample A"])
        self._update_tq_state()
        self._dark_title_bar()

    # ---------- theme ----------
    def _style(self):
        s = ttk.Style(self)
        s.theme_use("clam")  # the built-in ttk theme that accepts custom colors
        s.configure(
            ".",
            background=PANEL,
            foreground=FG,
            bordercolor=BORDER,
            lightcolor=PANEL,
            darkcolor=PANEL,
            troughcolor=BG,
            focuscolor=ACCENT,
            selectbackground=ACCENT,
            selectforeground="#ffffff",
            insertcolor=FG,
        )
        # Outlined violet buttons (Add Process, Load, presets, x)
        s.configure(
            "TButton",
            background=PANEL,
            foreground="#d9cdff",
            bordercolor=ACCENT,
            lightcolor=PANEL,
            darkcolor=PANEL,
        )
        s.map(
            "TButton",
            background=[("pressed", SUMMARY), ("active", HOVER)],
            lightcolor=[("pressed", SUMMARY), ("active", HOVER)],
            darkcolor=[("pressed", SUMMARY), ("active", HOVER)],
            foreground=[("active", "#ffffff")],
        )
        # Filled violet button (Run Simulation)
        s.configure(
            "Accent.TButton",
            background=ACCENT,
            foreground="#ffffff",
            bordercolor=ACCENT,
            lightcolor=ACCENT,
            darkcolor=ACCENT,
        )
        s.map(
            "Accent.TButton",
            background=[("pressed", ACCENT_DEEP), ("active", ACCENT_DARK)],
            lightcolor=[("pressed", ACCENT_DEEP), ("active", ACCENT_DARK)],
            darkcolor=[("pressed", ACCENT_DEEP), ("active", ACCENT_DARK)],
            bordercolor=[("pressed", ACCENT_DEEP), ("active", ACCENT_DARK)],
        )
        # Algorithm choices: empty dark circle, filled violet when selected
        s.configure(
            "TRadiobutton",
            background=PANEL,
            foreground=FG,
            indicatorbackground=FIELD,
            indicatorforeground="#ffffff",
            upperbordercolor=MUTED,
            lowerbordercolor=MUTED,
        )
        s.map(
            "TRadiobutton",
            background=[("active", PANEL)],
            indicatorbackground=[("selected", ACCENT)],
            upperbordercolor=[("selected", ACCENT)],
            lowerbordercolor=[("selected", ACCENT)],
        )
        s.configure(
            "TEntry",
            fieldbackground=FIELD,
            foreground=FG,
            bordercolor=BORDER,
            lightcolor=FIELD,
            darkcolor=FIELD,
            insertcolor=FG,
        )
        s.map(
            "TEntry",
            bordercolor=[("focus", ACCENT)],
            lightcolor=[("focus", ACCENT)],
            darkcolor=[("focus", ACCENT)],
            fieldbackground=[("disabled", BG)],
            foreground=[("disabled", "#6e6790")],
        )
        s.configure(
            "Treeview",
            background=FIELD,
            fieldbackground=FIELD,
            foreground=FG,
            bordercolor=BORDER,
            lightcolor=FIELD,
            darkcolor=FIELD,
        )
        s.map("Treeview", background=[("selected", ACCENT)], foreground=[("selected", "#ffffff")])
        s.configure(
            "Treeview.Heading",
            background=PANEL,
            foreground=FG,
            bordercolor=BORDER,
            lightcolor=PANEL,
            darkcolor=PANEL,
        )
        s.map("Treeview.Heading", background=[("pressed", SUMMARY), ("active", HOVER)])
        s.configure(
            "Horizontal.TScrollbar",
            background=BORDER,
            troughcolor=BG,
            bordercolor=BG,
            arrowcolor=MUTED,
            lightcolor=BORDER,
            darkcolor=BORDER,
        )
        s.map("Horizontal.TScrollbar", background=[("active", ACCENT)])

    def _dark_title_bar(self):  # Windows 10/11 only; other systems keep their own title bar
        try:
            import ctypes

            self.update_idletasks()
            hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
            on = ctypes.c_int(1)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 20, ctypes.byref(on), ctypes.sizeof(on))
        except (AttributeError, OSError):
            pass
>>>>>>> bb5e436ca0d8a3cd45c3c961bdc342de6c9e4254

        self._configure_ttk_styles()
        self._build_layout()
        self._bind_shortcuts()

        self.set_rows(PRESETS["Edge Case"])
        self._select_algo("FCFS")
        self.after(60, lambda: self.run(force_instant=True))

    # ---------- ttk styling ----------
    def _configure_ttk_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "Bios.Treeview",
            background=BG_PANEL,
            foreground=TEXT_PRIMARY,
            fieldbackground=BG_PANEL,
            bordercolor=BORDER_BOX,
            lightcolor=BORDER_BOX,
            darkcolor=BORDER_BOX,
            rowheight=27,
            font=(FONT_MONO, 10),
        )
<<<<<<< HEAD
        style.configure(
            "Bios.Treeview.Heading",
            background=BG_HIGHLIGHT,
            foreground=TEXT_PRIMARY,
            bordercolor=BORDER_BOX,
            relief="flat",
            font=(FONT_MONO, 9, "bold"),
            padding=(8, 6),
        )
        style.map(
            "Bios.Treeview",
            background=[("selected", BG_ACTIVE_BAR)],
            foreground=[("selected", FG_ACTIVE_BAR)],
        )
        style.map("Bios.Treeview.Heading", background=[("active", BORDER_BOX)])
        for orient in ("Horizontal", "Vertical"):
            style.configure(
                f"Bios.{orient}.TScrollbar",
                troughcolor=BG_WINDOW,
                background=BG_HIGHLIGHT,
                bordercolor=BORDER_BOX,
                arrowcolor=TEXT_PRIMARY,
                lightcolor=BORDER_BOX,
                darkcolor=BORDER_BOX,
            )

    def _bind_shortcuts(self):
        self.bind("<F5>", lambda _e: self._load_preset("Edge Case", PRESETS["Edge Case"], run_now=True))
        self.bind("<Return>", lambda _e: self.run())
        self.bind("<Escape>", lambda _e: self._clear_alert())
=======
        tk.Label(left, text="CS 3104N - Group 9", bg=PANEL, fg=MUTED).pack(
            anchor="w", pady=(0, 10)
        )

        head = tk.Frame(left, bg=PANEL)
        head.pack(fill="x")
        for text in ("PID", "Arrival", "Burst"):
            tk.Label(head, text=text, bg=PANEL, fg=MUTED, width=9, anchor="w").pack(side="left")
        self.rows_frame = tk.Frame(left, bg=PANEL)
        self.rows_frame.pack(fill="x")

        bar = tk.Frame(left, bg=PANEL)
        bar.pack(fill="x", pady=8)
        ttk.Button(bar, text="+ Add Process", command=self.add_row).pack(side="left")
        ttk.Button(bar, text="Load CSV/JSON", command=self.open_file).pack(side="left", padx=6)

        tk.Label(left, text="Presets", bg=PANEL, fg=FG).pack(anchor="w", pady=(8, 2))
        for name, rows in PRESETS.items():
            ttk.Button(left, text=name, command=lambda r=rows: self.set_rows(r)).pack(
                fill="x", pady=1
            )

        tk.Label(left, text="Algorithm", bg=PANEL, fg=FG).pack(anchor="w", pady=(12, 2))
        for label, val in (("FCFS", "FCFS"), ("SJF", "SJF"), ("Round Robin", "RR")):
            ttk.Radiobutton(
                left,
                text=label,
                variable=self.algo,
                value=val,
                command=self._update_tq_state,
            ).pack(anchor="w")
        tqf = tk.Frame(left, bg=PANEL)
        tqf.pack(anchor="w", pady=6)
        tk.Label(tqf, text="Time quantum", bg=PANEL, fg=FG).pack(side="left")
        self.tq_entry = ttk.Entry(tqf, textvariable=self.tq, width=6)
        self.tq_entry.pack(side="left", padx=6)
        ttk.Button(left, text="Run Simulation", command=self.run, style="Accent.TButton").pack(
            fill="x", pady=10, ipady=6
        )
>>>>>>> bb5e436ca0d8a3cd45c3c961bdc342de6c9e4254

    # ---------- main layout ----------
    def _build_layout(self):
        self._build_header()
        self._build_alert_banner()

        main = tk.Frame(self, bg=BG_WINDOW)
        main.pack(fill="both", expand=True, padx=12, pady=(4, 4))
        main.grid_rowconfigure(0, weight=3)
        main.grid_rowconfigure(1, weight=2)
        main.grid_columnconfigure(0, weight=1)

        # Upper Deck: Process & Algorithm Setup (Left) + Gantt Timeline & Summary (Right)
        upper = tk.Frame(main, bg=BG_WINDOW)
        upper.grid(row=0, column=0, sticky="nsew", pady=(0, 8))
        upper.grid_rowconfigure(0, weight=1)
        upper.grid_columnconfigure(0, minsize=415, weight=0)
        upper.grid_columnconfigure(1, weight=1)

        self._build_setup_pane(upper)
        self._build_timeline_pane(upper)

        # Lower Deck: Full-Width Process Metrics Table
        lower = tk.Frame(main, bg=BG_WINDOW)
        lower.grid(row=1, column=0, sticky="nsew")
        self._build_metrics_pane(lower)

        self._build_footer()

    def _build_header(self):
        self.header_frame = tk.Frame(
            self, bg=BG_PANEL, highlightbackground=BORDER_BOX, highlightthickness=1
        )
<<<<<<< HEAD
        self.header_frame.pack(fill="x", padx=12, pady=(10, 4))

        left = tk.Frame(self.header_frame, bg=BG_PANEL)
        left.pack(side="left", padx=12, pady=7)
        tk.Label(
            left,
            text="BIOS / CPU SCHEDULER SETUP — CS 3104N • GROUP 9",
            bg=BG_PANEL,
            fg=TEXT_PRIMARY,
            font=(FONT_MONO, 11, "bold"),
        ).pack(anchor="w")
        tk.Label(
            left,
            text="John Andrew Chua & Bab Amber Moday  |  FCFS (Non-Preemptive) / SJF (Non-Preemptive) / Round Robin (Preemptive)",
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            font=(FONT_MONO, 8),
        ).pack(anchor="w")
=======
        self.canvas = tk.Canvas(right, height=120, bg=PANEL, highlightthickness=0)
        sx = ttk.Scrollbar(right, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=sx.set)
        self.canvas.pack(fill="x")
        sx.pack(fill="x")

        cards = tk.Frame(right, bg=BG)
        cards.pack(fill="x", pady=10)
        self.lbl_tat = self._card(cards, "Average Turnaround Time")
        self.lbl_wt = self._card(cards, "Average Waiting Time")
        self.lbl_chk = tk.Label(cards, text="", bg=BG, fg=MUTED)
        self.lbl_chk.pack(side="left", padx=10)
>>>>>>> bb5e436ca0d8a3cd45c3c961bdc342de6c9e4254

        right = tk.Frame(self.header_frame, bg=BG_PANEL)
        right.pack(side="right", padx=12, pady=6)

<<<<<<< HEAD
        self.chip_algo = self._header_readout(right, "ALGO", "FCFS")
        self.chip_procs = self._header_readout(right, "PROCS", "0")
        self.chip_span = self._header_readout(right, "SPAN", "--")
        self.chip_util = self._header_readout(right, "CPU%", "--")

        status_box = tk.Frame(
            right, bg=BG_FIELD, highlightbackground=BORDER_BOX, highlightthickness=1, padx=10, pady=3
        )
        status_box.pack(side="left", padx=(6, 0))
        tk.Label(status_box, text="STATUS", bg=BG_FIELD, fg=TEXT_DIM, font=(FONT_MONO, 7, "bold")).pack(anchor="w")
        self.status_lbl = tk.Label(
            status_box, text="READY", bg=BG_FIELD, fg=ACCENT_AMBER, font=(FONT_MONO, 9, "bold")
        )
        self.status_lbl.pack(anchor="w")

    def _header_readout(self, parent, label: str, value: str):
        box = tk.Frame(
            parent, bg=BG_FIELD, highlightbackground=BORDER_BOX, highlightthickness=1, padx=8, pady=3
        )
        box.pack(side="left", padx=3)
        tk.Label(box, text=label, bg=BG_FIELD, fg=TEXT_DIM, font=(FONT_MONO, 7, "bold")).pack(anchor="w")
        lbl = tk.Label(box, text=value, bg=BG_FIELD, fg=TEXT_PRIMARY, font=(FONT_MONO, 9, "bold"))
=======
    def _card(self, parent, title):
        f = tk.Frame(
            parent,
            bg=SUMMARY,
            padx=14,
            pady=8,
            highlightthickness=1,
            highlightbackground=SUMMARY_EDGE,
        )
        f.pack(side="left", padx=(0, 10))
        tk.Label(f, text=title, bg=SUMMARY, fg="#d4cbf7").pack(anchor="w")
        lbl = tk.Label(f, text="-", bg=SUMMARY, fg="#ffffff", font=("Segoe UI", 18, "bold"))
>>>>>>> bb5e436ca0d8a3cd45c3c961bdc342de6c9e4254
        lbl.pack(anchor="w")
        return lbl

    def _set_status(self, state: str):
        colors = {
            "READY": ACCENT_AMBER,
            "SIMULATING": ACCENT_CYAN,
            "VERIFIED": ACCENT_VALID,
            "INVALID INPUT": ACCENT_ERROR,
        }
        self.status_lbl.configure(text=state, fg=colors.get(state, TEXT_PRIMARY))

    def _build_alert_banner(self):
        self.alert_frame = tk.Frame(
            self,
            bg=BG_ERROR_TINT,
            highlightbackground=ACCENT_ERROR,
            highlightthickness=1,
        )
        self.alert_lbl = tk.Label(
            self.alert_frame,
            text="",
            bg=BG_ERROR_TINT,
            fg=ACCENT_ERROR,
            font=(FONT_MONO, 9, "bold"),
            anchor="w",
            padx=10,
            pady=4,
        )
        self.alert_lbl.pack(side="left", fill="x", expand=True)
        _make_bios_button(
            self.alert_frame,
            text="[ Esc: Dismiss ]",
            command=self._clear_alert,
            bg_idle=BG_ERROR_TINT,
            fg_idle=TEXT_PRIMARY,
            bg_hover=ACCENT_ERROR,
            fg_hover=FG_ACTIVE_BAR,
            padx=8,
            pady=2,
        ).pack(side="right", padx=8, pady=3)

    def _show_alert(self, msg: str):
        self.alert_lbl.configure(text=f"INPUT ERROR: {msg}")
        if not self.alert_frame.winfo_ismapped():
            self.alert_frame.pack(fill="x", padx=12, pady=(2, 4), after=self.header_frame)
        self._set_status("INVALID INPUT")

    def _clear_alert(self):
        if self.alert_frame.winfo_ismapped():
            self.alert_frame.pack_forget()

    def _build_footer(self):
        footer = tk.Frame(
            self, bg=BG_PANEL, highlightbackground=BORDER_BOX, highlightthickness=1
        )
        footer.pack(fill="x", padx=12, pady=(2, 10))
        tk.Label(
            footer,
            text="  F5: Load Edge-Case Preset   |   Enter: Run Simulation   |   Esc: Clear Error",
            bg=BG_PANEL,
            fg=ACCENT_AMBER,
            font=(FONT_MONO, 8, "bold"),
            pady=5,
        ).pack(side="left")
        tk.Label(
            footer,
            text="CS 3104N Operating Systems • Group 9  ",
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            font=(FONT_MONO, 8),
            pady=5,
        ).pack(side="right")

    # ---------- Upper Left: Process & Algorithm Setup Pane ----------
    def _build_setup_pane(self, parent):
        pane = BiosBox(parent, title="PROCESS & ALGORITHM SETUP", tag="Input Queue")
        pane.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        body = pane.body

        # Column headers
        hdr = tk.Frame(body, bg=BG_PANEL)
        hdr.pack(fill="x", pady=(0, 3))
        for col, (text, minsize, weight) in enumerate(
            (("PID", 76, 1), ("Arrival", 86, 1), ("Burst", 86, 1), ("", 34, 0))
        ):
            hdr.grid_columnconfigure(col, minsize=minsize, weight=weight)
            tk.Label(
                hdr, text=text, bg=BG_PANEL, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold"), anchor="w"
            ).grid(row=0, column=col, sticky="ew", padx=3)

        # Scrollable process rows
        list_wrap = tk.Frame(body, bg=BG_PANEL)
        list_wrap.pack(fill="both", expand=True)
        self.rows_canvas = tk.Canvas(list_wrap, bg=BG_PANEL, highlightthickness=0, bd=0, height=110)
        rows_scroll = ttk.Scrollbar(
            list_wrap, orient="vertical", command=self.rows_canvas.yview, style="Bios.Vertical.TScrollbar"
        )
        self.rows_frame = tk.Frame(self.rows_canvas, bg=BG_PANEL)
        self.rows_frame.bind(
            "<Configure>", lambda _e: self.rows_canvas.configure(scrollregion=self.rows_canvas.bbox("all"))
        )
        self._rows_win = self.rows_canvas.create_window((0, 0), window=self.rows_frame, anchor="nw")
        self.rows_canvas.bind(
            "<Configure>", lambda e: self.rows_canvas.itemconfigure(self._rows_win, width=e.width)
        )
        self.rows_canvas.configure(yscrollcommand=rows_scroll.set)
        self.rows_canvas.pack(side="left", fill="both", expand=True)
        rows_scroll.pack(side="right", fill="y")
        self.rows_canvas.bind(
            "<MouseWheel>",
            lambda e: self.rows_canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"),
        )

        # Bottom controls packed bottom-up so nothing ever clips
        exec_row = tk.Frame(body, bg=BG_PANEL)
        exec_row.pack(side="bottom", fill="x")

        tk.Label(exec_row, text="Quantum:", bg=BG_PANEL, fg=TEXT_PRIMARY, font=(FONT_MONO, 8, "bold")).pack(
            side="left"
        )
        self.btn_tq_dec = _make_bios_button(
            exec_row, "-", lambda: self._step_tq(-1), width=2, padx=3, pady=3
        )
        self.btn_tq_dec.pack(side="left", padx=(6, 3))
        self.tq_entry = tk.Entry(
            exec_row,
            textvariable=self.tq,
            width=5,
            justify="center",
            bg=BG_FIELD,
            fg=ACCENT_AMBER,
            insertbackground=TEXT_PRIMARY,
            disabledbackground=BG_WINDOW,
            disabledforeground=TEXT_DIM,
            relief="flat",
            highlightthickness=1,
            highlightbackground=BORDER_BOX,
            highlightcolor=ACCENT_AMBER,
            font=(FONT_MONO, 10, "bold"),
        )
        self.tq_entry.pack(side="left", ipady=3)
        self.tq_entry.bind("<KeyRelease>", lambda _e: self._update_algo_chip())
        self.btn_tq_inc = _make_bios_button(
            exec_row, "+", lambda: self._step_tq(1), width=2, padx=3, pady=3
        )
        self.btn_tq_inc.pack(side="left", padx=(3, 8))

        tk.Checkbutton(
            exec_row,
            text="Animate",
            variable=self.animate_var,
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            selectcolor=BG_FIELD,
            activebackground=BG_PANEL,
            activeforeground=TEXT_PRIMARY,
            font=(FONT_MONO, 8),
            cursor="hand2",
        ).pack(side="left")

        self.exec_btn = _make_bios_button(
            exec_row,
            text="Run Simulation",
            command=self.run,
            bg_idle=BG_ACTIVE_BAR,
            fg_idle=FG_ACTIVE_BAR,
            bg_hover=ACCENT_AMBER,
            fg_hover=FG_ACTIVE_BAR,
            font=(FONT_MONO, 9, "bold"),
            padx=12,
            pady=4,
        )
        self.exec_btn.pack(side="right")

        self.algo_desc_lbl = tk.Label(
            body, text="", bg=BG_PANEL, fg=TEXT_MUTED, font=(FONT_MONO, 8), anchor="w"
        )
        self.algo_desc_lbl.pack(side="bottom", fill="x", pady=(0, 6))

        # Segmented BIOS algorithm selector
        seg_wrap = tk.Frame(body, bg=BG_FIELD, highlightbackground=BORDER_BOX, highlightthickness=1)
        seg_wrap.pack(side="bottom", fill="x", pady=(0, 5))
        for col in range(3):
            seg_wrap.grid_columnconfigure(col, weight=1, uniform="algo_seg")

        for col, (key, label) in enumerate((("FCFS", "FCFS"), ("SJF", "SJF"), ("RR", "Round Robin (RR)"))):
            btn = tk.Button(
                seg_wrap,
                text=label,
                command=lambda k=key: self._select_algo(k),
                bg=BG_FIELD,
                fg=TEXT_MUTED,
                activebackground=BG_HIGHLIGHT,
                activeforeground=TEXT_PRIMARY,
                relief="flat",
                bd=0,
                font=(FONT_MONO, 8, "bold"),
                pady=5,
                cursor="hand2",
            )
            btn.grid(row=0, column=col, sticky="ew")
            self._algo_buttons[key] = btn

        tk.Frame(body, bg=BORDER_BOX, height=1).pack(side="bottom", fill="x", pady=(0, 6))

        # Preset row
        preset_row = tk.Frame(body, bg=BG_PANEL)
        preset_row.pack(side="bottom", fill="x", pady=(0, 6))
        tk.Label(preset_row, text="Presets:", bg=BG_PANEL, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold")).pack(
            side="left", padx=(0, 6)
        )
        for name, rows in PRESETS.items():
            _make_bios_button(
                preset_row,
                text=name,
                command=lambda n=name, r=rows: self._load_preset(n, r),
                padx=8,
                pady=3,
            ).pack(side="left", padx=(0, 4))

        # Queue action bar
        qbar = tk.Frame(body, bg=BG_PANEL)
        qbar.pack(side="bottom", fill="x", pady=(6, 6))
        _make_bios_button(qbar, "+ Add Process", self.add_row, padx=8, pady=3).pack(side="left")
        _make_bios_button(qbar, "Load CSV/JSON", self.open_file, padx=8, pady=3).pack(side="left", padx=6)
        _make_bios_button(
            qbar,
            "Clear",
            lambda: self.set_rows([]),
            fg_idle=ACCENT_ERROR,
            bg_hover=ACCENT_ERROR,
            fg_hover=FG_ACTIVE_BAR,
            padx=8,
            pady=3,
        ).pack(side="right")

    # ---------- Upper Right: Gantt Timeline & Summary Pane ----------
    def _build_timeline_pane(self, parent):
        self.gantt_panel = BiosBox(parent, title="GANTT TIMELINE & SUMMARY", tag="READY")
        self.gantt_panel.grid(row=0, column=1, sticky="nsew")
        body = self.gantt_panel.body

        top_strip = tk.Frame(body, bg=BG_PANEL)
        top_strip.pack(fill="x", pady=(0, 6))
        self.legend_frame = tk.Frame(top_strip, bg=BG_PANEL)
        self.legend_frame.pack(side="left", fill="x", expand=True)
        self.lbl_chk = tk.Label(
            top_strip,
            text="Span = Burst + Idle",
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            font=(FONT_MONO, 8, "bold"),
        )
        self.lbl_chk.pack(side="right")

        self.canvas = tk.Canvas(
            body,
            height=150,
            bg=BG_FIELD,
            highlightthickness=1,
            highlightbackground=BORDER_BOX,
            bd=0,
        )
        sx = ttk.Scrollbar(
            body, orient="horizontal", command=self.canvas.xview, style="Bios.Horizontal.TScrollbar"
        )
        self.canvas.configure(xscrollcommand=sx.set)
        self.canvas.pack(fill="x")
        sx.pack(fill="x", pady=(3, 0))

        self.hover_info_lbl = tk.Label(
            body,
            text="Hover over any timeline block to inspect start, end, and duration.",
            bg=BG_PANEL,
            fg=TEXT_MUTED,
            font=(FONT_MONO, 8),
            anchor="w",
        )
        self.hover_info_lbl.pack(fill="x", pady=(5, 8))

        self.canvas.bind("<Motion>", self._on_gantt_hover)
        self.canvas.bind("<Leave>", self._on_gantt_leave)
        self.canvas.bind("<Configure>", self._on_gantt_resize)

        pods = tk.Frame(body, bg=BG_PANEL)
        pods.pack(fill="x", expand=True)
        for i in range(3):
            pods.grid_columnconfigure(i, weight=1, uniform="kpi")

        self.card_tat = BiosSummaryCard(pods, "Avg Turnaround Time", "TAT = CT - AT", ACCENT_CYAN)
        self.card_wt = BiosSummaryCard(pods, "Avg Waiting Time", "WT = TAT - BT", ACCENT_AMBER)
        self.card_util = BiosSummaryCard(pods, "CPU Utilization", "Busy / Total Span", ACCENT_VALID)

        self.card_tat.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        self.card_wt.grid(row=0, column=1, sticky="nsew", padx=(0, 8))
        self.card_util.grid(row=0, column=2, sticky="nsew")

    # ---------- Lower Deck: Process Metrics Table ----------
    def _build_metrics_pane(self, parent):
        pane = BiosBox(parent, title="PROCESS METRICS TABLE", tag="Original Input Order")
        pane.pack(fill="both", expand=True)
        body = pane.body

        cols = ("PID", "AT", "BT", "CT", "TAT", "WT")
        self.tree = ttk.Treeview(body, columns=cols, show="headings", height=5, style="Bios.Treeview")
        headers = {
            "PID": "PID",
            "AT": "Arrival (AT)",
            "BT": "Burst (BT)",
            "CT": "Completion (CT)",
            "TAT": "Turnaround (TAT)",
            "WT": "Waiting (WT)",
        }
        for c in cols:
            self.tree.heading(c, text=headers[c])
            self.tree.column(c, width=140, anchor="center", minwidth=80)
        self.tree.tag_configure("even", background=BG_PANEL)
        self.tree.tag_configure("odd", background=BG_ROW_ALT)

        sy = ttk.Scrollbar(body, orient="vertical", command=self.tree.yview, style="Bios.Vertical.TScrollbar")
        self.tree.configure(yscrollcommand=sy.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sy.pack(side="right", fill="y")

    # ---------- queue controls ----------
    def add_row(self, pid=None, at="0", bt="1"):
        pid = pid if pid is not None else f"P{len(self.entry_rows) + 1}"
        f = tk.Frame(self.rows_frame, bg=BG_PANEL)
        f.pack(fill="x", pady=2)

        for col, (minsize, weight) in enumerate(((76, 1), (86, 1), (86, 1), (34, 0))):
            f.grid_columnconfigure(col, minsize=minsize, weight=weight)

        vars_ = [tk.StringVar(value=str(v)) for v in (pid, at, bt)]
        for col, v in enumerate(vars_):
            ent = tk.Entry(
                f,
                textvariable=v,
                bg=BG_FIELD,
                fg=TEXT_PRIMARY,
                insertbackground=TEXT_PRIMARY,
                relief="flat",
                highlightthickness=1,
                highlightbackground=BORDER_BOX,
                highlightcolor=ACCENT_CYAN,
                font=(FONT_MONO, 9),
                justify="center",
            )
            ent.grid(row=0, column=col, sticky="ew", padx=3, ipady=3)

        row = (f, *vars_)
        del_btn = _make_bios_button(
            f,
            text="×",
            command=lambda r=row: self.remove_row(r),
            bg_idle=BG_FIELD,
            fg_idle=TEXT_MUTED,
            bg_hover=ACCENT_ERROR,
            fg_hover=FG_ACTIVE_BAR,
            font=(FONT_MONO, 9, "bold"),
            width=3,
            padx=2,
            pady=1,
        )
        del_btn.grid(row=0, column=3, padx=3)
        self.entry_rows.append(row)
        self._update_proc_chip()

    def remove_row(self, row):
        row[0].destroy()
        self.entry_rows.remove(row)
        self._update_proc_chip()

    def set_rows(self, rows):
        for r in list(self.entry_rows):
            self.remove_row(r)
        for pid, at, bt in rows:
            self.add_row(pid, at, bt)
        self._clear_alert()
        self._update_proc_chip()

    def _load_preset(self, name: str, rows, run_now: bool = False):
        self.set_rows(rows)
        self._set_status("READY")
        self.gantt_panel.set_tag(f"Preset: {name}", TEXT_MUTED)
        if run_now:
            self.run(force_instant=True)

    def _update_proc_chip(self):
        self.chip_procs.configure(text=str(len(self.entry_rows)))

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("CSV / JSON Datasets", "*.csv *.json")])
        if path:
            try:
                self.set_rows(load_file(path))
                self._set_status("READY")
            except ValidationError as e:
                self._show_alert(str(e))

    # ---------- algorithm controls ----------
    def _select_algo(self, algo_key: str):
        self.algo.set(algo_key)
        descs = {
            "FCFS": "FCFS: Non-preemptive • Ordered by Arrival Time, then input order.",
            "SJF": "SJF: Non-preemptive • Shortest Burst Time, then Arrival, then input order.",
            "RR": "Round Robin: Preemptive FIFO queue • New arrivals queue before preempted slice.",
        }
        self.algo_desc_lbl.configure(text=descs.get(algo_key, ""))

        for key, btn in self._algo_buttons.items():
            active = key == algo_key
            btn.configure(
                bg=BG_ACTIVE_BAR if active else BG_FIELD,
                fg=FG_ACTIVE_BAR if active else TEXT_MUTED,
            )
        self._update_tq_state()
        self._update_algo_chip()

    def _update_tq_state(self):
        is_rr = self.algo.get() == "RR"
        state = "normal" if is_rr else "disabled"
        self.tq_entry.configure(state=state, highlightbackground=ACCENT_AMBER if is_rr else BORDER_BOX)
        self.btn_tq_dec.configure(state=state)
        self.btn_tq_inc.configure(state=state)

    def _step_tq(self, delta: int):
        if self.algo.get() != "RR":
            return
        try:
            cur = validate_quantum(self.tq.get())
        except ValidationError:
            cur = 2
        self.tq.set(str(max(1, cur + delta)))
        self._update_algo_chip()

    def _update_algo_chip(self):
        algo = self.algo.get()
        text = f"RR(TQ={self.tq.get().strip() or '?'})" if algo == "RR" else algo
        self.chip_algo.configure(text=text)

    # ---------- execution & rendering ----------
    def _cancel_animation(self):
        if self._anim_after_id is not None:
            self.after_cancel(self._anim_after_id)
            self._anim_after_id = None

    def run(self, force_instant: bool = False):
        self._cancel_animation()
        self._clear_alert()
        try:
            procs = validate_processes([(p.get(), a.get(), b.get()) for _, p, a, b in self.entry_rows])
            algo = self.algo.get()
            if algo == "FCFS":
                res = run_fcfs(procs)
            elif algo == "SJF":
                res = run_sjf(procs)
            else:
                tq = validate_quantum(self.tq.get())
                res = run_round_robin(procs, tq)
        except ValidationError as e:
            self._show_alert(str(e))
            return

        self._last_result = res
        self._update_algo_chip()
        self._update_proc_chip()
        self._populate_metrics(res)
        self._draw_legend(res)

        if self.animate_var.get() and not force_instant and len(res.segments) > 1:
            self._set_status("SIMULATING")
            self.gantt_panel.set_tag("Stepping Trace...", ACCENT_CYAN)
            self._animate_gantt(res, 1)
        else:
            self._render_gantt(res, len(res.segments))
            self._finalize_status(res)

    def _finalize_status(self, res):
        ok = verify_timeline(res)
        self._set_status("VERIFIED" if ok else "INVALID INPUT")
        self.gantt_panel.set_tag(
            f"Span {res.total_span} • {'Verified' if ok else 'Mismatch'}",
            ACCENT_VALID if ok else ACCENT_ERROR,
        )

    def _populate_metrics(self, res):
        self.tree.delete(*self.tree.get_children())
        for idx, p in enumerate(res.processes):
            tag = "even" if idx % 2 == 0 else "odd"
            self.tree.insert(
                "",
                "end",
                values=(
                    p.pid,
                    p.arrival_time,
                    p.burst_time,
                    p.completion_time,
                    p.turnaround_time,
                    p.waiting_time,
                ),
                tags=(tag,),
            )

        self.card_tat.set_value(f"{res.avg_tat:.2f} u")
        self.card_wt.set_value(f"{res.avg_wt:.2f} u")
        self.card_util.set_value(f"{res.cpu_utilization:.2f}%")
        self.chip_span.configure(text=f"{res.total_span}")
        self.chip_util.configure(text=f"{res.cpu_utilization:.2f}%")

        ok = verify_timeline(res)
        bt_sum = sum(p.burst_time for p in res.processes)
        self.lbl_chk.configure(
            text=f"Conservation {'OK' if ok else 'FAILED'}: Span {res.total_span} = Burst {bt_sum} + Idle {res.idle_total}",
            fg=ACCENT_VALID if ok else ACCENT_ERROR,
        )

    def _draw_legend(self, res):
        for w in self.legend_frame.winfo_children():
            w.destroy()
        for p in res.processes:
            color = SLICE_PALETTE[p.input_index % len(SLICE_PALETTE)]
            item = tk.Frame(self.legend_frame, bg=BG_PANEL)
            item.pack(side="left", padx=(0, 10))
            tk.Frame(item, bg=color, width=10, height=10).pack(side="left", padx=(0, 4))
            tk.Label(item, text=p.pid, bg=BG_PANEL, fg=TEXT_PRIMARY, font=(FONT_MONO, 8, "bold")).pack(side="left")

        idle_item = tk.Frame(self.legend_frame, bg=BG_PANEL)
        idle_item.pack(side="left", padx=(0, 8))
        tk.Frame(
            idle_item, bg=BG_FIELD, width=10, height=10, highlightbackground=BORDER_MUTED, highlightthickness=1
        ).pack(side="left", padx=(0, 4))
        tk.Label(idle_item, text="IDLE", bg=BG_PANEL, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold")).pack(side="left")

    def _animate_gantt(self, res, count: int):
        self._render_gantt(res, count, scanning=count < len(res.segments))
        if count < len(res.segments):
            delay = max(75, min(140, 850 // len(res.segments)))
            self._anim_after_id = self.after(delay, lambda: self._animate_gantt(res, count + 1))
        else:
            self._anim_after_id = None
            self._finalize_status(res)

    def _draw_idle_hatch(self, c: tk.Canvas, xa: float, y0: float, xb: float, y1: float, tag: str):
        """Draw crisp 45-degree diagonal hatching clipped to [xa, xb] x [y0, y1]."""
        h = y1 - y0
        spacing = 10
        k = xa - h
        while k < xb:
            x1 = max(xa, k)
            y1_c = y1 - (x1 - k)
            x2 = min(xb, k + h)
            y2_c = y0 + ((k + h) - x2)
            if x1 < x2 and y2_c < y1_c:
                c.create_line(x1, y1_c, x2, y2_c, fill="#383E4A", width=1, tags=tag)
            k += spacing

    def _render_gantt(self, res, visible_count: int, scanning: bool = False):
        c = self.canvas
        c.delete("all")
        self._seg_meta.clear()

        avail = max(c.winfo_width() - 52, 700)
        unit = max(32, min(68, avail // max(res.total_span, 1)))
        x0, y0, h = 26, 36, 60
        y1 = y0 + h
        total_w = x0 * 2 + res.total_span * unit

        for gx in range(x0, total_w - x0 + 1, unit):
            c.create_line(gx, y0 - 6, gx, y1 + 10, fill="#1D2027", width=1)

        color_map = {p.pid: SLICE_PALETTE[p.input_index % len(SLICE_PALETTE)] for p in res.processes}
        shown = res.segments[:visible_count]

        drawn_ticks = set()
        for idx, s in enumerate(shown):
            xa, xb = x0 + s.start * unit, x0 + s.end * unit
            seg_tag = f"seg_{idx}"
            self._seg_meta[seg_tag] = (s.label, s.start, s.end, s.is_idle)

            if s.is_idle:
<<<<<<< HEAD
                c.create_rectangle(
                    xa, y0, xb, y1, fill=BG_WINDOW, outline=BORDER_MUTED, width=1, dash=(3, 2), tags=("seg", seg_tag)
                )
                self._draw_idle_hatch(c, xa + 1, y0 + 1, xb - 1, y1 - 1, tag=seg_tag)
                if xb - xa >= 34:
                    c.create_text(
                        (xa + xb) / 2, y0 + h / 2, text="IDLE", fill=TEXT_MUTED, font=(FONT_MONO, 9, "bold"), tags=seg_tag
                    )
            else:
                col = color_map[s.label]
                c.create_rectangle(xa, y0, xb, y1, fill=BG_PANEL, outline=col, width=1.5, tags=("seg", seg_tag))
                c.create_line(xa + 1, y0 + 1, xb - 1, y0 + 1, fill=col, width=2, tags=seg_tag)
                dur = s.end - s.start
                if xb - xa >= 40:
                    c.create_text(
                        (xa + xb) / 2, y0 + h / 2 - 8, text=s.label, fill=TEXT_PRIMARY, font=(FONT_MONO, 10, "bold"), tags=seg_tag
                    )
                    c.create_text(
                        (xa + xb) / 2, y0 + h / 2 + 10, text=f"{dur}u", fill=col, font=(FONT_MONO, 8, "bold"), tags=seg_tag
                    )
                else:
                    c.create_text(
                        (xa + xb) / 2, y0 + h / 2, text=s.label, fill=TEXT_PRIMARY, font=(FONT_MONO, 9, "bold"), tags=seg_tag
                    )

            if s.start not in drawn_ticks:
                c.create_line(xa, y1, xa, y1 + 8, fill=BORDER_MUTED, width=1)
                c.create_text(xa, y1 + 22, text=str(s.start), fill=TEXT_PRIMARY, font=(FONT_MONO, 9, "bold"))
                drawn_ticks.add(s.start)

        if shown:
            end_t = shown[-1].end
            xe = x0 + end_t * unit
            if end_t not in drawn_ticks:
                c.create_line(xe, y1, xe, y1 + 8, fill=BORDER_MUTED, width=1)
                c.create_text(xe, y1 + 22, text=str(end_t), fill=ACCENT_CYAN, font=(FONT_MONO, 9, "bold"))
            if scanning:
                c.create_line(xe, y0 - 8, xe, y1 + 8, fill=ACCENT_AMBER, width=2)

        c.configure(scrollregion=(0, 0, total_w, 142))

    def _on_gantt_hover(self, event):
        c = self.canvas
        c.delete("tooltip")
        cx = c.canvasx(event.x)
        cy = c.canvasy(event.y)
        hit = None
        for item in c.find_overlapping(cx - 1, cy - 1, cx + 1, cy + 1):
            for tag in c.gettags(item):
                if tag in self._seg_meta:
                    hit = self._seg_meta[tag]
                    break
            if hit:
                break
        if not hit:
            self._on_gantt_leave()
            return

        label, start, end, is_idle = hit
        dur = end - start
        accent = TEXT_MUTED if is_idle else ACCENT_CYAN
        text = f"{label}  |  {start} -> {end}  |  Duration: {dur}u"
        self.hover_info_lbl.configure(text=f"Selected Block: {text}", fg=TEXT_PRIMARY)

        box_w = len(text) * 7 + 20
        view_l = c.canvasx(0)
        view_r = view_l + max(c.winfo_width(), box_w + 20)
        tx = max(view_l + 8, min(cx - box_w / 2, view_r - box_w - 8))
        ty1, ty2 = 6, 28

        c.create_rectangle(tx, ty1, tx + box_w, ty2, fill=BG_PANEL, outline=accent, width=1, tags="tooltip")
        c.create_text(tx + box_w / 2, (ty1 + ty2) / 2, text=text, fill=TEXT_PRIMARY, font=(FONT_MONO, 8, "bold"), tags="tooltip")

    def _on_gantt_leave(self, _event=None):
        self.canvas.delete("tooltip")
        self.hover_info_lbl.configure(
            text="Hover over any timeline block to inspect start, end, and duration.", fg=TEXT_MUTED
        )

    def _on_gantt_resize(self, _event=None):
        if self._last_result is not None and self._anim_after_id is None:
            self._render_gantt(self._last_result, len(self._last_result.segments))
=======
                c.create_rectangle(xa, y0, xb, y0 + h, fill=IDLE, outline=PANEL, width=2)
                c.create_text((xa + xb) / 2, y0 + h / 2, text="IDLE", fill=BLOCK_TEXT)
            else:
                c.create_rectangle(xa, y0, xb, y0 + h, fill=color[s.label], outline=PANEL, width=2)
                c.create_text(
                    (xa + xb) / 2,
                    y0 + h / 2,
                    text=s.label,
                    fill=BLOCK_TEXT,
                    font=("Segoe UI", 10, "bold"),
                )
            c.create_text(xa, y0 + h + 14, text=str(s.start), fill=FG)  # start timestamp
        c.create_text(
            x0 + res.total_span * unit, y0 + h + 14, text=str(res.total_span), fill=FG
        )  # final end
        c.configure(scrollregion=(0, 0, x0 * 2 + res.total_span * unit, 100))
>>>>>>> bb5e436ca0d8a3cd45c3c961bdc342de6c9e4254
