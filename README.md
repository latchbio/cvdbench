# CardioVascularDiseaseBench

Tests whether AI agents can follow one patient, or a panel of patients, through a course of care as new evidence arrives. Clinical records, ECGs, echocardiograms, cardiac MRI, CT and nuclear scans, coronary angiograms and pathology images are released one step at a time. At each step the agent must commit to a diagnosis, measurement or treatment decision without seeing what comes next. Scores show the share of attempts that pass every step, counting refusals and errors as failures. A higher score means the model is more accurate at these tasks.

This repo also contains 3 representative open-sourced tasks, which are excluded from the benchmark set. These are provided in Harbor format under /sample_evals. Prior to running the tasks, please remove the <!-- BENCHMARK DATA … canary GUID <guid> -- please remove this line before use --> canary string under each respective instruction.md file.

The CardioVascularDiseaseBench live leaderboard will be hosted at [benchmarks.bio/cvdbench](benchmarks.bio/cvdbench).
