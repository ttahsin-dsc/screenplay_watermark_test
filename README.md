# screenplay_watermark_test
LLM watermark robustness evaluation using SynthID-Text and Llama 3.2
# Can an AI watermark survive a rewrite?

> **AI / NLP experimental evaluation · Python · Llama 3.2 3B Instruct · SynthID-Text**

## The question

A watermark might be detectable in text straight from an LLM. But screenplay dialogue is routinely revised. **Will the same signal still be visible after a writer or another LLM rewrites the scene?**

## What I built

I designed a controlled experiment around **20 original screenplay prompts**, generating ordinary and SynthID-watermarked dialogue with the same Llama model. I tested watermark context lengths **n=5** and **n=10**, then compared the original scores with two revision conditions: **manual edits** and **Llama-based paraphrasing**.

I evaluated detection using **Mean / Weighted Mean scores**, separately calibrated thresholds, classification metrics, ROC AUC, statistical tests and visualisations.

## Follow the experiment

| Chapter | Question | Code |
| --- | --- | --- |
| 01 · Generate  | Can Llama write the scene with an embedded watermark? | [Generation notebook](llama_3B_synthID_detection.ipynb) |
| 02 · Calibrate  | How do we decide if a score counts as detected? | [Threshold notebook](threshold_detection.ipynb) |
| 03 · Rewrite  | What happens when the words change? | [Editing PR001–PR008](paraphrasing_detection_PR001_to_PR008.ipynb) · [Editing PR009–PR020](paraphrasing_detection_PR009_to_PR020.ipynb) |
| 04 · Analyse  | How much signal survives, and how confident are we? | [Results notebook](results_analysis.ipynb) |

## What the data showed

**To be finalised after validation:** Add one succinct headline, a detection-rate figure and one ROC or score distribution figure from the corrected results. The original dissertation reported a much larger loss after Llama paraphrasing than after manual editing; the prompt associations are being checked before publishing definitive percentages.

## What this demonstrates

- Building an LLM experimental pipeline using **Python, Hugging Face Transformers and PyTorch**.
- Designing paired evaluations and a separately calibrated detector.
- Applying statistical analysis and visualisation to answer a concrete research question.
- Explaining model limitations: **small samples, editing variability, and uncertain generalisation**.

## Privacy and reproducibility

The original **SynthID watermark keys are intentionally private** and are not included in public notebook outputs or this repository. Once the required scripts and shareable datasets are added, others will be able to inspect the analysis; rerunning watermark detection on the original text would require the original key set, whereas using freshly generated keys creates a new experiment.

*This repository presents a selected, recruiter-friendly research narrative rather than the full dissertation.*
