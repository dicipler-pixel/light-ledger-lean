# SCRIPT: RUN_ORBIT_MODEL
# Runs orbit_model_sim at the exact image counts M of each real family, 3 seeds each.
for spec in "S2048 54498" "B2048 60016" "S4096 139968" "B4096 138240" "S8192 728208" "B8192 859950"; do
  set -- $spec
  for seed in 1 2 3; do ./orbit_model_sim window_$1.txt $2 $seed > om_$1_s$seed.txt; done
  echo done $1
done
