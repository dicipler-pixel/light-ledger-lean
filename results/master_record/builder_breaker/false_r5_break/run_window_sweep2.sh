# SCRIPT: RUN_WINDOW_SWEEP2
# Second part of the WINDOW_EYE sweep (the first, run_window_sweep.sh, was stopped after 13 complete rows because
# its prime-q rows used q-2 resonance zones and ran too long; WINDOW_EYE now keeps only the zone 0 for p > 13).
# Prime q subsampled to 20,000 images; 4096 to 40,000; dilate null (rinv seeds 1, 2) at 1024 and 2048.
for spec in "S 211" "S 401" "S 809" "S 1601" "S 2003"; do set -- $spec; python3 window_eye.py $1 $2 real 20000 >> window_sweep.jsonl; done
python3 window_eye.py S 4096 real 40000 >> window_sweep.jsonl
python3 window_eye.py B 4096 real 40000 >> window_sweep.jsonl
for s in 1 2; do for spec in "S 2048" "B 2048" "S 1024" "B 1024"; do set -- $spec; python3 window_eye.py $1 $2 $s >> window_sweep.jsonl; done; done
python3 window_eye.py S 101 real 20000 >> window_sweep.jsonl
