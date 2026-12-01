# SCRIPT: RUN_CP_MODEL
# Runs cp_model_sim at the exact image counts M of each real family (Singer/Bose, q = 2048, 4096, 8192), 3 seeds each.
for spec in "S 2048 54498 4196353 2049" "B 2048 60016 4194303 2048" "S 4096 139968 16781313 4097" "B 4096 138240 16777215 4096" "S 8192 728208 67117057 8193" "B 8192 859950 67108863 8192"; do
  set -- $spec
  for seed in 1 2 3; do ./cp_model_sim $3 $seed $4 $5 > cpm_$1$2_s$seed.txt; done
  echo done $1 $2
done
