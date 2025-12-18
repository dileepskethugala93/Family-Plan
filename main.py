import flet as ft
from datetime import datetime, timedelta
import calendar

def main(page: ft.Page):
    page.title = "Family Planner - Compact Pro"
    page.bgcolor = "#F1F8E9"
    page.window_maximized = True
    page.padding = 0
    page.spacing = 0

    calendar_row = ft.Row(spacing=10, alignment="start", vertical_alignment="start", wrap=True)

    def date_field(lbl, val=""):
        return ft.TextField(label=lbl, width=50, height=38, border_color="white24", color="white", bgcolor="#388E3C", text_size=11, value=val)

    lmd_d, lmd_m, lmd_y = date_field("DD", "29"), date_field("MM", "11"), date_field("YYYY", "2025")
    pre_d, pre_m, pre_y = date_field("DD", "27"), date_field("MM", "10"), date_field("YYYY", "2025")
    off_d, off_m, off_y = date_field("DD", "01"), date_field("MM", "12"), date_field("YYYY", "2025")

    def get_dt(d, m, y):
        try: return datetime(int(y.value), int(m.value), int(d.value))
        except: return None

    def sync_calendar(e):
        calendar_row.controls.clear()
        lmd, prev, off = get_dt(lmd_d, lmd_m, lmd_y), get_dt(pre_d, pre_m, pre_y), get_dt(off_d, off_m, off_y)

        if not (lmd and prev and off):
            page.snack_bar = ft.SnackBar(ft.Text("Invalid Dates!"), open=True)
            page.update()
            return

        cycle = (lmd - prev).days
        if not (20 < cycle < 45): cycle = 28
        l_set, f_set, p_set = [], [], []
        
        ref = off
        for _ in range(6):
            start = ref + timedelta(days=30 if _ % 2 == 0 else 24)
            for i in range(7): l_set.append((start + timedelta(days=i)).date())
            ref = start + timedelta(days=7)

        for i in range(6):
            p_day = lmd + timedelta(days=cycle * i)
            for d in range(4): p_set.append((p_day + timedelta(days=d)).date())
            ovu = p_day + timedelta(days=cycle - 14)
            for d in range(-3, 3): f_set.append((ovu + timedelta(days=d)).date())

        for year, month in [(2025, 12), (2026, 1), (2026, 2)]:
            # Height eka 175 ta adu kala, spacing 3 ta adu kala
            grid = ft.GridView(runs_count=7, max_extent=30, spacing=3, run_spacing=3, height=175, width=235)
            cal = calendar.Calendar(6)
            for day in cal.itermonthdays(year, month):
                if day == 0: grid.controls.append(ft.Container())
                else:
                    curr = datetime(year, month, day).date()
                    bg, txt = "#E0E0E0", "black"
                    if curr in p_set: bg, txt = "#FF5252", "white"
                    elif curr in l_set and curr in f_set: bg, txt = "#4CAF50", "white"
                    elif curr in f_set: bg, txt = "#FFEB3B", "black"
                    elif curr in l_set: bg, txt = "#2196F3", "white"
                    grid.controls.append(ft.Container(content=ft.Text(str(day), size=10, weight="bold", color=txt), alignment=ft.alignment.center, bgcolor=bg, border_radius=4))

            calendar_row.controls.append(
                ft.Container(content=ft.Column([
                    ft.Text(f"{calendar.month_name[month]} {year}".upper(), size=13, weight="bold", color="#1B5E20"),
                    ft.Row([ft.Text(w, size=8, width=30, text_align="center", weight="bold") for w in ["S","M","T","W","T","F","S"]], spacing=3),
                    grid], spacing=5), padding=8, bgcolor="white", border_radius=10, shadow=ft.BoxShadow(10, color="#D1D9D1"))
            )
        page.update()

    sidebar_content = ft.Column([
        ft.Text("FAMILY\nPLANNER", size=30, weight="bold", color="white", italic=True),
        ft.Divider(color="white24", height=10),
        ft.Text("Wife's Last Period", size=10, color="white", weight="bold"),
        ft.Row([lmd_d, lmd_m, lmd_y], spacing=4),
        ft.Text("Previous Period", size=10, color="white", weight="bold"),
        ft.Row([pre_d, pre_m, pre_y], spacing=4),
        ft.Text("Husband's Last Off", size=10, color="white", weight="bold"),
        ft.Row([off_d, off_m, off_y], spacing=4),
        ft.Container(height=10),
        ft.ElevatedButton("SYNC CALENDAR", on_click=sync_calendar, bgcolor="white", color="#2E7D32", width=220, height=40),
        ft.Container(expand=True),
        ft.Column([
            ft.Text("LEGEND:", size=10, color="white", weight="bold"),
            ft.Row([ft.Container(width=10, height=10, bgcolor="#FFEB3B"), ft.Text("Fertility", color="white", size=9)]),
            ft.Row([ft.Container(width=10, height=10, bgcolor="#2196F3"), ft.Text("Off", color="white", size=9)]),
            ft.Row([ft.Container(width=10, height=10, bgcolor="#4CAF50"), ft.Text("Match", color="white", size=9)]),
            ft.Row([ft.Container(width=10, height=10, bgcolor="#FF5252"), ft.Text("Period", color="white", size=9)]),
        ], spacing=5)
    ])

    left_panel = ft.Container(width=230, bgcolor="#2E7D32", padding=15, content=sidebar_content)

    main_view = ft.Stack([
        ft.Container(content=ft.Icon(name="people_rounded", size=350, color="#E1EEDD", opacity=0.5), alignment=ft.alignment.center, expand=True),
        ft.Container(expand=True, padding=20, content=calendar_row)
    ], expand=True)

    page.add(ft.Row([left_panel, main_view], expand=True))

ft.app(target=main)