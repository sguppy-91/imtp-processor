# Methods

This document describes the analytical methods implemented in `imtp-processor` and the rationale for the methodological decisions used by the package.

The methods described here apply to v1.2.0, which supports manual force-onset identification and an opt-in automated alternative based on a bodyweight + 3 or 5 SD threshold. Analytical methods may be extended in future releases as additional force-onset detection approaches are implemented.

## Data processing

`imtp-processor` imports force-time data from supported force-plate CSV files and standardises the imported data into a common time and vertical force representation for analysis. Where force is recorded using separate left and right force plates, the vertical force signals are summed to produce the combined vertical ground reaction force used for subsequent analysis.

Analysis procedures are based on elapsed time rather than sample number so that the same time-based procedures can be applied to data collected at different sampling frequencies.

## Bodyweight determination

Bodyweight is determined from a 1 s weighing period selected by the analyst before the initiation of the isometric mid-thigh pull (IMTP). The mean vertical force recorded during this period is used as the estimate of bodyweight for the trial. This value provides the baseline from which net force and the countermovement screening threshold are calculated. The standard deviation of the force recorded during the same period is retained as an estimate of force-plate noise and provides the basis for the automated onset threshold described below.

The analyst selects the beginning of the weighing period through visual inspection of the force-time curve. This analyst-in-the-loop allows the weighing period to be positioned within a stable portion of the pre-onset force trace rather than assuming that a predetermined section of every imported file represents quiet standing.

## Countermovement screening

Following determination of bodyweight, the pre-onset force trace is screened for evidence of a countermovement. A trial is flagged when vertical force falls more than 50 N below the calculated bodyweight before force onset. The screening procedure is intended to draw the analyst's attention to trials that may not represent a purely isometric initiation of force production.

The screening result is presented to the analyst as part of the analysis workflow rather than being used to automatically determine force onset. Screening remains an analyst-controlled step in both the manual and automated onset modes.

## Force-onset identification

`imtp-processor` offers two methods for identifying force onset. The method is chosen once at the start of an analysis session and applies to every trial appended during that session; mixing methods within a session is not permitted. The method used, and the parameters it was based on, are recorded with every exported result (see "Results file and audit trail").

### Manual onset identification (reference method)

The analyst visually inspects the force-time curve and positions the onset marker at the point judged to represent the initiation of the pull.

Manual identification is retained as the default method and the reference ("gold standard") methodology, in line with the procedure used by Tillin et al. (2013) and evaluated by Guppy et al. (2024). The onset selected by the analyst defines time zero for the subsequent calculation of the force-time variables.

### Automated onset identification (opt-in)

The automated method identifies onset as the first point at which force rises above a threshold of bodyweight + n SDs, where n is 3 or 5. The bodyweight + 3 SD threshold follows the convention of Guppy et al. (2024); the bodyweight + 5 SD threshold follows the convention of Dos'Santos et al. (2017) and is the default when the automated method is used.

The threshold is relative rather than absolute: the SD is taken from the same 1 s weighing period as bodyweight, so a noisier weighing period produces a larger absolute threshold. The SD multiplier is therefore a genuine per-session decision, not a universal constant. An absolute threshold of 40 N above bodyweight was considered and excluded by design, as it showed fixed bias against manual onset identification (Guppy et al., 2024).

The automated method applies three rules:

- **Search region.** The threshold is only searched for between the end of the weighing period and the point of peak force. A rise in force during the weighing period itself contaminates the bodyweight and SD estimates, so it is never accepted as an onset; such trials fail and are skipped rather than analysed against a corrupted threshold. Force after peak force is not searched.
- **Persistence.** A single sample spiking above the threshold does not constitute an onset. Force must remain continuously above the threshold for at least 10 ms. The persistence window is defined by time rather than sample number, so the rule behaves identically at any sampling frequency.
- **Failure.** If force never rises sustainably above the threshold before peak force, no onset is identified and the trial is skipped with a warning. There is no fallback to another criterion.

The automated method keeps the analyst in the loop. The computed onset is displayed on the force-time curve together with the threshold line, and the analyst accepts (Continue) or rejects (Discard) each detection before results are calculated. Rejecting a detection skips the trial. The computed onset cannot be adjusted within this version, and an accepted trial is recorded with the automated method: verification is an acceptance check, not a hybrid method.

## Force-time variables

Force is expressed as net force relative to the bodyweight determined during the weighing period.

**Net force = vertical ground reaction force - bodyweight**

`imtp-processor` reports force at:

- 50 ms after force onset;
- 100 ms after force onset;
- 150 ms after force onset;
- 200 ms after force onset;
- 250 ms after force onset;

Peak net force is also extracted from the analysed force-time curve.

Force at a specified time after onset divided by the elapsed time is numerically equivalent to the average rate of force development (RFD) over the interval from force onset to that time:

**Average RFD = net force at time / t**

For example, net force at 250 ms can therefore be used to calculate average RFD from 0-250 ms by dividing the corresponding force value by 0.250 s.

The use of time-specific force characteristics and the implementation of force-time analysis in Python are further discussed by Smith et al. (2025).

The force-time variables are calculated identically in the manual and automated onset modes; the only difference between the modes is how the onset time is obtained.

## Results file and audit trail

Results accumulate in a CSV file, one row per trial. Alongside the force-time variables, each row records how the trial was analysed:

- `OnsetMethod`: the onset method used (`manual`, `bw+3sd`, or `bw+5sd`);
- `OnsetTime_s`: the onset time used, whether analyst-selected or computed;
- `WeighStart_s`: the weighing-period start time;
- `Bodyweight_N`: the mean force over the weighing period;
- `BW_SD_N`: the standard deviation of the weighing period;
- `OnsetThreshold_N`: bodyweight + n SDs (blank for manual rows, where no threshold applies).

This makes every result self-describing: the onset method and the bodyweight statistics behind it can be recovered from the results file alone. The software will not append results to a file with a different column layout, so rows from different versions of the software are never mixed silently.

## Interpretation and reproducibility

The analytical choices used to process force-time curve data form part of the measurement procedure and should be reported when results generated by `imtp-processor` are used in research or practice. In particular, force-onset methodology should be considered when comparing time-dependent force characteristics between analyses. Results obtained using different onset-identification methods should not automatically be considered interchangeable (Guppy et al., 2024). Values at 50-150 ms after onset are the most sensitive to the onset method, because small shifts in onset time move these measurement windows along the rising limb of the force-time curve.

To support reproducibility, users should report the version of `imtp-processor` that is used for analysis along with the relevant analytical procedures.

## References

Dos'Santos, T., Jones, P. A., Comfort, P., & Thomas, C. (2017). Effect of different onset thresholds on isometric mid-thigh pull force-time variables. _Journal of Strength and Conditioning Research_, _31_(12), 3463–3473. 

Guppy, S. N., Brady, C. J., Kotani, Y., Connolly, S., Comfort, P., Lake, J. P., & Haff, G. G. (2024). A comparison of manual and automatic force-onset identification methodologies and their effect on force-time characteristics in the isometric midthigh pull. _Sports Biomechanics_, _23_(10), 1663-1680.

Tillin, N. A., Pain, M. T. G., & Folland, J. (2013). Identification of contraction onset during explosive contractions. Response to Thompson et al. "Consistency of rapid muscle force characteristics: Influence of muscle contraction onset detection methodology [J Electromyogr Kinesiol 2012; 22(6): 893-900]. _Journal of Electromyography and Kinesiology_, _23_(4), 991–994. 

Smith, J. C., Nagatani, T., Guppy, S. N., & Haff, G. G. (2025). Using Python to analyze isometric force-time curves. _Strength & Conditioning Journal_, _47_(3), 287-301.
