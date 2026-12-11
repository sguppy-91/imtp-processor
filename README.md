# imtp-processor

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25086838.svg)](https://doi.org/10.5281/zenodo.25086838)

## Overview

`imtp-processor` is a Python package for analysing isometric mid-thigh pull (IMTP) force-time data using an analyst-in-the-loop workflow.

The package imports force-plate CSV files from multiple systems, standardises the data into a common format, and guides the analyst through weighing-period selection, countermovement screening, and force-onset identification. It then calculates commonly reported force-time variables and appends the results to a CSV file.

Force onset can be identified manually by the analyst or automatically using a bodyweight + 3 or 5 SD threshold. Manual identification is the default and the reference method. The methodological rationale for these approaches and other analytical decisions is described in [`docs/methods.md`](docs/methods.md).

## Status

`imtp-processor` v1.2.0 implements both the manual force-onset workflow and an opt-in automated branch based on a bodyweight + 3 SD or 5 SD threshold. Every results row records which onset method produced it and the parameters it was based on.

Manual force-onset identification remains the reference method and the workflow default. Onset values from the two methods are not interchangeable; see [`docs/methods.md`](docs/methods.md).

## Features

- **Multi-system force-plate import**. Imports CSV data from PASCO and Hawkin Dynamics systems, with a generic fallback for other CSV layouts.
- **Analyst-in-the-loop workflow**. Guides the analyst through weighing-period selection, countermovement screening, and force-onset identification before calculating force-time variables.
- **Choice of onset method**. Manual force-onset identification (the reference method) is the default. An automated method using a bodyweight + 3 SD or 5 SD threshold is available as an opt-in alternative, chosen once per analysis session.
- **Onset verification**. In automated mode, the computed onset is plotted on the force-time curve with the threshold before each trial is accepted, so the analyst checks every detection.
- **Onset-method audit trail**. Each results row records the onset method used, the onset time, the weighing-period start, and the bodyweight statistics behind the threshold.
- **Countermovement screening**. Screens trials for a countermovement before force onset and alerts the analyst when one is detected.
- **Sampling-rate independent processing**. Time-based analytical procedures are applied consistently across different sampling frequencies.
- **Incremental results export**. Completed trials are appended to a results CSV, allowing multiple trials to be processed within the same analysis session.

## Installation

`imtp-processor` requires Python 3.

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/sguppy-91/imtp-processor.git
cd imtp-processor
python3 -m venv .venv
source .venv/bin/activate
```

Install the package with the dependencies required for the graphical interface:

```bash
pip install -e ".[gui]"
```

## Usage

Launch the interactive window from the command line:

```bash
imtp-gui                         # installed entry point
```

Alternatively, on macOS, launch the application by double-clicking:
```
scripts/launch-imtp-gui.command
```
The launcher can be copied to another location, such as the Desktop. It remembers the previously selected project location and will prompt for the project folder if it cannot be found.

To analyse IMTP trials:

1. Choose an existing results CSV or create a new one.
2. Choose the onset method for the session: manual (default), automated (bodyweight + 3 SDs), or automated (bodyweight + 5 SDs). The choice applies to every trial in the session.
3. Select a force-plate CSV file. Multi-run PASCO exports are loaded as separate trials.
4. Enter the participant, session, and trial identifiers.
5. Select the start of the weighing period.
6. Review the countermovement screening result.
7. Identify force onset:
   - **Manual**: position the red line at force onset and click **Save**.
   - **Automated**: the onset is computed from the threshold and displayed on the force-time curve. Click **Continue** to accept it or **Discard** to skip the trial.
8. Review the calculated variables, which are appended to the selected CSV.

Repeat the process for additional trials, or cancel the file-selection dialog to finish the analysis session.

## Outputs

For each analysed trial, `imtp-processor` reports net force at 50, 100, 150, 200, and 250 ms after force onset, together with peak net force. Results are appended to the selected results CSV as one row per trial. Each row also records the onset method used (manual, bodyweight + 3 SDs, or bodyweight + 5 SDs), the onset time, the weighing-period start, and the bodyweight statistics the threshold was based on.

Results files created by older versions of `imtp-processor` have a different column layout; the software will not append new results to them and will ask you to use a new results file.

Definitions of the reported variables and their calculations are described in [`docs/methods.md`](docs/methods.md).

## Methods

The analytical methods implemented in `imtp-processor`, including bodyweight determination, countermovement screening, force-onset identification, and calculation of force-time variables, are described in [`docs/methods.md`](docs/methods.md).

The methods documentation also provides the methodological rationale and supporting literature for the analytical procedures used by the pipeline.

## Testing

`imtp-processor` includes an automated test suite covering data import, analytical procedures, data models, and results export. Regression testing verifies that the analysis engine reproduces reference outputs, using fully synthetic force-time data.

## Acknowledgments

The development of `imtp-processor` was supported by a NSCA Foundation Young Investigator Grant.

## Development and Generative AI Use Disclosure

I use generative AI during the development of this software, specifically Z.ai's GLM 5 model family (hosted by Mistral AI, France) and Mistral AI's Large 4. These tools are used for iterative planning, code generation and refinement, test development, debugging, and documentation. I specify the analytical methods, make the methodological decisions, and design the overall software architecture. AI-generated code is critically reviewed, tested, and revised before incorporation into the analysis workflow. 

I retain responsibility for the scientific methods implemented within the software and the correctness of their implementation.
