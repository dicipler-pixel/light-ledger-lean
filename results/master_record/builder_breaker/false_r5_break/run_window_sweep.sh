# SCRIPT: RUN_WINDOW_SWEEP
# Drives WINDOW_EYE: real Singer and Bose sets at q = 2^6 .. 2^12 (4096 subsampled to 40,000 images), Singer at prime q
# with several sizes, and the dilate null (rinv seeds 1, 2) at 1024 and 2048. Output: window_sweep.jsonl.
for spec in "S 64" "S 128" "S 256" "S 512" "S 1024" "S 2048" "B 64" "B 128" "B 256" "B 512" "B 1024" "B 2048" "S 101" "S 211" "S 401" "S 809" "S 1601" "S 2003"; do
  set -- $spec; python3 window_eye.py $1 $2 real >> window_sweep.jsonl
done
python3 window_eye.py S 4096 real 40000 >> window_sweep.jsonl
python3 window_eye.py B 4096 real 40000 >> window_sweep.jsonl
for s in 1 2; do for spec in "S 1024" "B 1024" "S 2048" "B 2048"; do set -- $spec; python3 window_eye.py $1 $2 $s >> window_sweep.jsonl; done; done
