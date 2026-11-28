"""Verification display for the automated onset branch."""
import matplotlib.pyplot as plt
from matplotlib.widgets import Button


def confirm_onset(data, threshold, onset_time):
    """Show the computed onset for analyst verification (acceptance gate).

    Plots the force-time curve with the threshold and the computed onset
    marked, plus Continue and Discard buttons on the figure. Returns
    True when the analyst clicks Continue; False on Discard or on
    closing the window (the conservative default). This is an
    acceptance gate, not a hybrid method: the computed onset cannot be
    adjusted here; every accepted trial is recorded with the automated
    method that produced it.
    """
    fig, ax = plt.subplots()
    fig.subplots_adjust(bottom=0.18)
    ax.plot(data.Time, data.Fz)
    ax.axhline(y=threshold, color='k', linestyle='--', label='Threshold')
    ax.axvline(x=onset_time, color='r', linewidth=2, label='Onset')
    ax.set_title('Verify the computed onset, then Continue or Discard')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Force (N)')
    ax.grid(True, alpha=0.3)
    ax.legend()

    accepted = [False]

    def on_continue(event):
        accepted[0] = True
        plt.close(fig)

    def on_discard(event):
        plt.close(fig)

    continue_btn = Button(fig.add_axes([0.62, 0.03, 0.16, 0.06]), 'Continue')
    discard_btn = Button(fig.add_axes([0.81, 0.03, 0.16, 0.06]), 'Discard')
    continue_btn.on_clicked(on_continue)
    discard_btn.on_clicked(on_discard)

    plt.show()
    return accepted[0]
