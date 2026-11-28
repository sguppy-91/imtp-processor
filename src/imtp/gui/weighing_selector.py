"""Weighing-period selection plot with visual confirmation.

The analyst clicks to place the 1 s weighing window: the window is drawn
on the trace as a shaded span before the selection is accepted, so the
averaged period is confirmed visually rather than taken on trust from a
single blind click. Mirrors cmj-processor's weighing-window selection.
"""
import matplotlib.pyplot as plt
from matplotlib.widgets import Button

from ..processing.bodyweight import WEIGH_WINDOW_S


def select_weighing_start(data):
    """Place and confirm the 1 s weighing window on the force trace.

    Click on the trace to position the window (zoom/pan first if
    needed; clicks are ignored while a toolbar mode is active); the
    shaded span shows exactly which 1 s of data will be averaged.
    Snap toggles rounding the placement to the nearest whole second.

    Returns the weighing-window start time in seconds, or None when
    cancelled. Closing the window accepts the current placement.
    """
    duration = WEIGH_WINDOW_S
    t_min = float(data.Time.iloc[0])
    max_start = float(data.Time.iloc[-1]) - duration

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(data.Time, data.Fz, lw=0.8)
    ax.set_title('Click on the trace to place the 1 s weighing window '
                 '(zoom/pan first if needed), then Accept')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Force (N)')
    ax.grid(True, alpha=0.3)

    state = {'start': None, 'snap': False}
    artists = []

    def redraw():
        for a in artists:
            a.remove()
        artists.clear()
        if state['start'] is not None:
            artists.append(ax.axvspan(state['start'], state['start'] + duration,
                                      color='green', alpha=0.15))
            artists.append(ax.axvline(state['start'], color='green', lw=1.5))

    def on_click(event):
        if event.inaxes is not ax or event.xdata is None:
            return
        toolbar = fig.canvas.toolbar
        if toolbar and toolbar.mode:
            return  # zoom/pan in progress: inspecting must not move the window
        x = float(event.xdata)
        if state['snap']:
            x = float(round(x))
        state['start'] = min(max(x, t_min), max_start)
        redraw()
        fig.canvas.draw_idle()

    def on_accept(event):
        if state['start'] is None:
            ax.set_title('Place the window first: click on the trace, '
                         'then Accept')
            fig.canvas.draw_idle()
            return
        plt.close(fig)

    def on_cancel(event):
        state['start'] = None
        plt.close(fig)

    def on_snap(event):
        state['snap'] = not state['snap']
        snap_btn.label.set_text(f"Snap: {'on' if state['snap'] else 'off'}")
        fig.canvas.draw_idle()

    fig.canvas.mpl_connect('button_press_event', on_click)

    snap_btn = Button(fig.add_axes([0.83, 0.02, 0.10, 0.05]),
                      'Snap: off')
    snap_btn.on_clicked(on_snap)
    accept_btn = Button(fig.add_axes([0.71, 0.02, 0.10, 0.05]),
                        'Accept', color='palegreen')
    accept_btn.on_clicked(on_accept)
    cancel_btn = Button(fig.add_axes([0.94, 0.02, 0.10, 0.05]),
                        'Cancel', color='lightcoral')
    cancel_btn.on_clicked(on_cancel)
    # matplotlib's callback registry holds only weak references to
    # Button widgets; pin them on the figure so they stay alive.
    fig._imtp_buttons = [snap_btn, accept_btn, cancel_btn]

    plt.show(block=True)
    return state['start']
