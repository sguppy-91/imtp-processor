"""Session-level onset-mode selection dialog."""
import PySimpleGUI as sg

# Session onset modes: manual (the reference method) or the opt-in
# automated BW + n SDs branch (n = 3 or 5 SDs of the weighing window).
MANUAL = 'manual'
BW3SD = 'bw+3sd'
BW5SD = 'bw+5sd'

# SD multiplier for each automated mode (kept in sync with the audit
# trail's OnsetMethod labels; manual rows record no threshold).
SD_MULTIPLIERS = {BW3SD: 3, BW5SD: 5}


def select_onset_mode():
    """Ask once per session how force onset will be identified.

    The choice is fixed for the whole session (one onset method per
    session, by design): manual onset (the reference method, Guppy et
    al., 2024 — default) or the automated BW + 3/5 SDs branch. Returns
    one of MANUAL, BW3SD, BW5SD; MANUAL when the window is closed
    without a choice.
    """
    layout = [
        [sg.Text('Select the onset identification method for this session',
                 font=('Helvetica', 12, 'bold'))],
        [sg.Text('(the choice applies to every trial appended this session)')],
        [sg.Button('Manual onset (reference method — default)',
                   key=MANUAL, size=(38, 1))],
        [sg.Button('Automated: BW + 3 SDs', key=BW3SD, size=(38, 1))],
        [sg.Button('Automated: BW + 5 SDs', key=BW5SD, size=(38, 1))],
    ]
    window = sg.Window('Onset Mode', layout)
    event, _ = window.read()
    window.close()
    if event in SD_MULTIPLIERS:
        return event
    return MANUAL
